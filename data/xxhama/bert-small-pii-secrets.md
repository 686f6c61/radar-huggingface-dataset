# xxhama/bert-small-pii-secrets

## Resumen

bert-small-pii-secrets es un modelo de clasificación de tokens (token-classification) especializado en la detección de datos personales (PII) y secretos filtrados en líneas de log y textos cortos. Lo desarrolla el usuario xxhama como un fine-tuning de gravitee-io/bert-small-pii-detection, un BERT de tamano pequeno (28,5 millones de parametros) orientado a tareas de reconocimiento de entidades nombradas en entornos de seguridad y observabilidad. El modelo resuelve un problema concreto: los pipelines de redaccion de logs suelen dejar escapar secretos (claves de API, tokens, contrasenas) y, al mismo tiempo, generan demasiadas falsas alarmas sobre lineas de log legitimas.

La propuesta del autor es usar este modelo como segunda capa despues del procesador `redact` de Elastic o de patrones propios, no como sustituto. Mantiene las 25 etiquetas del modelo base (personas, contacto, identificadores financieros y gubernamentales, red y dispositivo) y anade cinco nuevas para secretos: `API_KEY`, `ACCESS_TOKEN`, `JWT`, `PRIVATE_KEY` y `CONNECTION_STRING`, ademas de `PASSWORD`. La relevancia actual esta en la reduccion de falsos positivos en logs de sistemas no vistos durante el entrenamiento: el autor reporta una bajada del 59,4% al 7,0% de lineas limpias con al menos una falsa alarma.

El modelo es monolingue (ingles), tiene una ventana de contexto de 512 tokens y se distribuye con licencia Apache-2.0 en formato safetensors, con un repositorio de 0,1 GB. Es un modelo muy ligero, pensado para integrarse en pipelines de ingesta de logs y en Elasticsearch mediante Eland.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), fine-tuning para token-classification |
| Parametros totales | 28.532.285 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser BERT pequeno es viable cuantizar a int8/GGUF con herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT de tamano pequeno (bert-small) con cabeza de clasificacion de tokens para NER. Se inicializa desde gravitee-io/bert-small-pii-detection y se afina sobre aproximadamente 267.000 filas durante 3 epocas, con learning rate 5e-5 y batch size 64. El dataset combina 60.000 filas de gravitee-io/pii-detection-dataset (que a su vez agrega beki/privy, gretel-pii-masking-en-v1, synthetic_pii_finance_multilingual, synthetic-pii-ner-mistral-v1 y kiji-pii-training-data) con lineas de log y frases generadas que incluyen secretos falsos en formatos tomados de las reglas de Gitleaks.

La innovacion principal no esta en la arquitectura, sino en la composicion del dataset: se incorporan formatos de log reales (loghub HPC y Thunderbird) y patrones de secretos derivados de Gitleaks, lo que permite al modelo distinguir entre cadenas que parecen secretos y cadenas que son ruido operativo habitual en logs. Todos los secretos de las filas generadas son ficticios. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Deteccion de entidades de tipo persona y contacto: `PERSON`, `EMAIL_ADDRESS`, `PHONE_NUMBER`, `LOCATION`, `AGE`, `TITLE`, `HONORIFIC`, `NRP`, `ORGANIZATION`.
- Deteccion de identificadores financieros y gubernamentales: `CREDIT_CARD`, `US_BANK_NUMBER`, `IBAN_CODE`, `FINANCIAL`, `US_SSN`, `US_ITIN`, `US_PASSPORT`, `US_DRIVER_LICENSE`, `US_LICENSE_PLATE`.
- Deteccion de datos de red y dispositivo: `IP_ADDRESS`, `MAC_ADDRESS`, `IMEI`, `URL`, `COORDINATE`, `DATE_TIME`.
- Deteccion de secretos: `PASSWORD`, `API_KEY`, `ACCESS_TOKEN`, `JWT`, `PRIVATE_KEY`, `CONNECTION_STRING`.
- Etiquetado BIO (`B-` e `I-`) para cada clase, lo que permite delimitar entidades de varios tokens.
- Integracion con Elasticsearch mediante Eland (`--task-type ner`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo discriminativo de etiquetado, no generativo.
- Capacidad multilingue limitada al ingles; las etiquetas de identificadores gubernamentales corresponden a formatos de EE. UU.

## Casos de uso

- Redaccion de logs en produccion: se ejecuta como segunda capa tras el procesador `redact` de Elastic o tras patrones propios para marcar PII y secretos que las reglas no capturan, con una tasa de falsas alarmas reportada del 7,0% en lineas limpias de sistemas no vistos.
- Ingesta en Elasticsearch: el modelo se importa con Eland como tarea NER y se aplica en el pipeline de ingesta para anotar documentos antes de indexarlos, permitiendo buscar y auditar exposiciones de datos.
- Deteccion de credenciales filtradas en repositorios y pipelines CI/CD: al reconocer formatos de `API_KEY`, `ACCESS_TOKEN`, `JWT` y `PRIVATE_KEY` derivados de Gitleaks, puede integrarse como paso de escaneo sobre artefactos de texto y salidas de build.
- Auditoria de cumplimiento y privacidad: etiquetar `US_SSN`, `IBAN_CODE`, `CREDIT_CARD` y similares en exportaciones de logs para generar inventarios de datos personales antes de compartir conjuntos de datos.
- Analisis forense de incidentes: procesar lineas de log de sistemas comprometidos para localizar contrasenas y cadenas de conexion expuestas, con la advertencia de que el modelo no sustituye una revision manual.
- Enmascaramiento previo a comparticion de datos: usar las etiquetas para reemplazar entidades detectadas antes de enviar logs a terceros o a entornos de desarrollo, aceptando que no cubre todos los casos.
- Clasificacion de texto corto en formularios o tickets: al tener ventana de 512 tokens, es adecuado para campos individuales (mensajes, descripciones) donde se quiere detectar PII sin procesar documentos largos.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card son los siguientes. La prueba "fresca" se construyo despues del entrenamiento y se puntuo una sola vez.

| Prueba | Tamano | Modelo base | Este modelo |
|---|---|---|---|
| Datos personales y contrasenas encontrados | 601 elementos | 87,0% | 95,8% |
| Solo contrasenas | 87 elementos | 50,6% | 78,2% |
| Lineas de log limpias con falsa alarma (menor es mejor) | 500 lineas | 59,4% | 7,0% |

Los 601 elementos cubren nombres, correos, IPs, telefonos, tarjetas, SSN y direcciones, en formatos de log escritos a mano y en lineas de los logs loghub HPC y Thunderbird. Las claves, tokens y cadenas de conexion no estaban en la prueba fresca; en una prueba generada anterior usada tambien durante el desarrollo, los 150 secretos se marcaron como algun tipo de secreto y 142 con la etiqueta exacta. El propio autor advierte que las pruebas las escribio el mismo que los generadores de entrenamiento, por lo que cabe esperar puntuaciones inferiores en logs propios. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 28,5 millones de parametros; aproximadamente 0,3 GB en fp16 y menos de 0,2 GB en int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; RTX 3060, RTX 4090, T4, L4, A10, A100 o H100 son sobradas. Tambien es viable en CPU para volumenes moderados.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline de token-classification), Eland para Elasticsearch, ONNX Runtime, y exportacion a GGUF para llama.cpp aunque el soporte de NER en llama.cpp es limitado. vLLM y TGI no estan orientados a token-classification.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en lote sobre GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| xxhama/bert-small-pii-secrets | 28,5 M | 512 | en | apache-2.0 | PII + secretos en logs |
| gravitee-io/bert-small-pii-detection (modelo base) | no disponible | 512 | en | no disponible en la informacion | PII en texto general |
| Microsoft Presidio (spaCy + reglas) | variable segun pipeline | no aplica | multi | MIT | PII mediante reglas y NER |
| Modelos NER genericos tipo dslim/bert-base-NER | ~110 M | 512 | en | MIT/Apache segun variante | NER general (PER, ORG, LOC, MISC) |

La comparativa se limita a alternativas conocidas por categoria; no se dispone de datos de benchmarks cruzados entre estos modelos en la informacion proporcionada. La ventaja diferencial de bert-small-pii-secrets frente al modelo base es la cobertura de secretos y la reduccion de falsos positivos en logs; frente a Presidio, ofrece un modelo unico entrenado para logs en lugar de una combinacion de reglas y NER generico, aunque Presidio cubre mas idiomas.

## Limitaciones y advertencias

- Contrasenas en ubicaciones inusuales se pierden, por ejemplo tras `login pw` o en pares `user/password`.
- Algunos formatos de log siguen generando falsas alarmas: secuencias de numeros pueden parecer numeros de tarjeta o SSN, y `user@host` puede confundirse con una contrasena.
- `API_KEY` y `ACCESS_TOKEN` se confunden facilmente entre si; el autor recomienda tratarlas como una sola clase.
- Solo ingles, y las etiquetas de identificadores gubernamentales corresponden a formatos de EE. UU.
- El texto mas alla de 512 tokens no se procesa; hay que dividir campos largos antes de la inferencia.
- El modelo no captura todo: no debe usarse como unica garantia para compartir datos de forma segura.
- Las pruebas las diseno el mismo autor que los generadores de entrenamiento, por lo que el rendimiento en logs reales propios sera probablemente inferior al reportado.
- La integracion con Elasticsearch via Eland se ha verificado solo en local, no en un cluster real; hay que probarla sobre una copia de los datos.
- Riesgo de sesgo: al entrenarse con datasets sinteticos y de terceros, puede heredar sesgos de representacion en nombres, localizaciones y formatos.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de origen (beki/privy es MIT; otros se listan como Apache-2.0 o sin licencia explicita en la informacion disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xxhama/bert-small-pii-secrets
- Modelo base: https://huggingface.co/gravitee-io/bert-small-pii-detection
- Dataset principal: https://huggingface.co/datasets/gravitee-io/pii-detection-dataset
- Dataset beki/privy: https://huggingface.co/datasets/beki/privy
- Dataset gretel-pii-masking-en-v1: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset synthetic_pii_finance_multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset synthetic-pii-ner-mistral-v1: https://huggingface.co/datasets/urchade/synthetic-pii-ner-mistral-v1
- Dataset kiji-pii-training-data: https://huggingface.co/datasets/DataikuNLP/kiji-pii-training-data
- Reglas de Gitleaks: https://github.com/gitleaks/gitleaks
