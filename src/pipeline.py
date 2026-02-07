from etl import run_etl
import logging

logging.basicConfig(level=logging.INFO)

def main():
    logging.info("Starting Healthcare Supply Chain Pipeline")
    run_etl("supply_chain.csv", "supply_chain_orders")
    logging.info("Pipeline completed successfully")

if __name__ == "__main__":
    main()
