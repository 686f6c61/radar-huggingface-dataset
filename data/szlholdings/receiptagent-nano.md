# SZLHOLDINGS/ReceiptAgent-Nano

## Resumen

ReceiptAgent-Nano es un pequeño perceptron multicapa (MLP) de cuatro clases publicado por SZL Holdings en Hugging Face bajo el identificador SZLHOLDINGS/ReceiptAgent-Nano. No es un modelo de lenguaje ni un LLM: es un artefacto de referencia sintetico que propone una de cuatro etiquetas de politica (ALLOW, WARN, BLOCKED o ESCALATE) a partir de 24 caracteristicas numericas derivadas de un recibo. Su implementacion, segun la propia model card, es un archivo NumPy "desnudo" (receipt_agent.npz de 6.014 bytes) cuya carga y forward pass residen en el paquete externo szl_khipu, no en el repositorio de Hugging Face.

El proposito declarado es servir como fixture de pruebas sintetico para validar esquemas de salida de cuatro clases junto a un verificador determinista de reglas (rule_check) que sigue siendo la autoridad real de admision. La model card es explicita: el modelo carece de loader empaquetado, de config.json y de contrato de inferencia verificado, y se etiqueta como SOFTWARE / REFERENCE / TEST FIXTURE, no como modelo de produccion. El unico dato de rendimiento es una concordancia sintetica reportada de 0,905 frente a rule_check, con seed 20260721, marcada como REPORTED y no reproducida de forma independiente.

Su relevancia es, por tanto, metodologica mas que tecnica: ejemplifica un patron de publicacion con trazabilidad (hashes SHA-256, recepciones de entrenamiento, etiquetas de honestidad epistemicas) y advierte explicitamente contra interpretar sus cifras como precision de produccion. Para cualquier evaluacion practica, debe tratarse como un objeto de software de 6 KB, no como un modelo utilizable en tareas de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP denso con topologia 24-16-8-4 (tres capas lineales con sesgo) |
| Parametros totales | 16x24 + 16 + 8x16 + 8 + 4x8 + 4 = 604 parametros (float64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia; entrada fija de 24 caracteristicas) |
| Tipos de cuantizacion | No disponible; pesos almacenados en float64 sin cuantizacion documentada |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | Archivo NumPy NPZ (receipt_agent.npz, 6.014 bytes) con arrays W1, b1, W2, b2, W3, b3 en float64 |

## Arquitectura y entrenamiento

La arquitectura es un perceptron multicapa estrictamente secuencial de tres transformaciones lineales: W1 de forma [16, 24] y b1 de [16], W2 de [8, 16] y b2 de [8], y W3 de [4, 8] y b3 de [4]. Todas las matrices y vectores estan en float64. El numero de neuronas de salida (4) corresponde a las clases indexadas en la implementacion revisada como 0=ALLOW, 1=WARN, 2=BLOCKED y 3=ESCALATE. La model card advierte que un resumen anterior del paquete nombraba un conjunto de etiquetas distinto, que no debe sustituirse.

No se documentan detalles del conjunto de entrenamiento: ni numero de muestras, ni composicion del dataset, ni uso de tecnicas de alineacion como RLHF o DPO (inexistentes en un clasificador de este tipo). Existe una recepcion de entrenamiento compartida (TRAINING_RECEIPT.json) con seed 20260721, pero la propia card senala que no vincula una revision exacta de entrenamiento o fuente, el mapeo de clases, el numero de muestras de holdout ni un digest de particion al archivo. La concordancia de 0,905 frente a rule_check es un resultado sintetico reportado, no una exactitud auditada. Como innovacion tecnica, la card no declara ninguna: se limita a registrar integridad (SHA-256 de los pesos: 8aca4d24c90d6159cbb2bb885c7a94822d715899437f58abe69fb5c9664a1381) y una politica de etiquetado de honestidad epistemica (etiquetas SYNTHETIC, UNAVAILABLE, REPORTED) propia de la doctrina v11 del autor.

## Capacidades

- Clasificacion de un vector de 24 caracteristicas numericas en una de cuatro clases (ALLOW, WARN, BLOCKED, ESCALATE).
- Emision de predicciones con caracter consultivo (advisory) para validar esquemas de salida frente a un verificador de reglas determinista externo.
- Integracion como fixture de pruebas en pipelines de software (especificamente el paquete szl_khipu).
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesa lenguaje natural.
- No incluye thinking mode, audio ni ningun modo especial de inferencia.
- No proporciona loader empaquetado ni config.json; el cargador y el forward pass deben provenir del paquete externo.

## Casos de uso

- Pruebas de esquema de politicas: validar que un sistema de recepcion emite correctamente etiquetas ALLOW/WARN/BLOCKED/ESCALATE con el formato esperado, usando el MLP como generador sintetico de salidas controladas.
- Test de regresion de software: comprobar que los cambios en el verificador determinista rule_check se comparan de forma estable contra un oraculo sintetico de concordancia conocida (0,905 reportado).
- Desarrollo de la capa de carga de szl_khipu: verificar que el loader NumPy (numpy.load con allow_pickle=False) recupera matrices finitas de formas [16, 24], [8, 16] y [4, 8] y sesgos correspondientes.
- Pruebas unitarias de serializacion: usar los arrays float64 como fixture para comprobar rutas de serializacion, hashing (SHA-256 de 8aca4d24...) y comparacion de artefactos.
- Documentacion de contratos de inferencia: servir de ejemplo negativo sobre cuando un artefacto de Hug Face sin config.json ni loader no debe desplegarse, para auditorias de gobernanza de IA.
- Validacion de integridad de paquetes: cruzar el tamano del archivo (6.014 bytes), la forma de los arrays y el digest reportado para detectar manipulaciones o sustituciones de etiquetas.

## Benchmarks y rendimiento

La unica metrica reportada en la model card es la concordancia sintetica frente a rule_check:

| Metrica | Valor | Notas |
|---|---|---|
| Concordancia reportada vs rule_check | 0,905 | Resultado sintetico reportado (seed 20260721); no reproducido de forma independiente |
| SHA-256 de los pesos | 8aca4d24c90d6159cbb2bb885c7a94822d715899437f58abe69fb5c9664a1381 | Digest reportado en la recepcion, no recomputado en naguna revision |
| Numero de parametros | 604 | Calculado a partir de las formas de los arrays |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni equivalentes de clasificacion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el archivo de pesos ocupa 6.014 bytes en disco y los arrays float64 suman 604 valores (4.832 bytes).
- GPU recomendadas: ninguna; ejecuta indistintamente en CPU con NumPy.
- Compatibilidad con GPU de consumo: si cabe en cualquier GPU, incluso integrada, asi como en microcontroladores con Python y NumPy.
- Opciones de despliegue: Python con NumPy y el paquete szl_khipu para cargar receipt_agent.npz. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un transformer ni un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; la card no reporta mediciones, y la unica referencia es un endpoint ilustrativo POST /api/infer de una demo aplicativa sin endpoint alojado declarado.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. ReceiptAgent-Nano no es un LLM y no tiene categoria equivalente directa; la propia card lo distingue explicitamente del "MLP financiero de cuatro caracteristicas de Atelier" y del "agente de 1.5B", ambos referenciados como trabajos distintos del mismo autor.

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| ReceiptAgent-Nano | MLP 24-16-8-4 | 604 | No aplica | Apache-2.0 | Fixture sintetico en Hub |
| Atelier MLP | MLP de cuatro caracteristicas (segun la card) | No disponible | No disponible | No disponible | No disponible |
| Agente 1.5B | No especificado | 1.500 millones (segun nombre) | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un fixture de pruebas sintetico, no un modelo de produccion; la card lo etiqueta como "SOFTWARE / REFERENCE / TEST FIXTURE".
- Sus predicciones son consultivas y no sustituyen al verificador determinista rule_check, que sigue siendo la autoridad de admision.
- El resultado de concordancia 0,905 procede de una recepcion sintetica no verificada de forma independiente; no puede interpretarse como exactitud en datos reales.
- No hay config.json, loader empaquetado ni contrato de inferencia verificado en el repositorio; cualquier uso exige reconstruir la carga desde szl_khipu.
- Desajuste documentado de etiquetas: un resumen del paquete nombraba un conjunto de clases distinto (0=ALLOW, 1=WARN, 2=BLOCKED, 3=ESCALATE segun la implementacion revisada); no debe mezclarse con el anterior.
- La recepcion de entrenamiento no vincula revision de fuente exacta, mapeo de clases, numero de muestras de holdout ni digest de particion, por lo que la reproducibilidad historica no esta garantizada.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero no autentica autor ni fiabilidad; el digest SHA-256 no esta firmado.
- Las siguientes afirmaciones de la card son explicitamente no demostradas: energia en julios (UNAVAILABLE salvo medidor firmado), unicidad de Lambda (conjetura abierta), GGUF como objeto firmado (FALSO).
- No hay benchmarks independientes, evaluacion de sesgos ni validacion fuera de dominio; el conjunto de caracteristicas es sintetico y especifico de recibos.
- No dispone de endpoint alojado ni garantia de despliegue: la ruta POST /api/infer citada es contexto ilustrativo de una demo.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/ReceiptAgent-Nano
- Snapshot inmutable revisado de la model card: https://huggingface.co/SZLHOLDINGS/ReceiptAgent-Nano/blob/463df555fee339b776b938846238327100f573ab/README.md
- Repositorio canonico: https://github.com/szl-holdings/szl-khipu
- Fuente revisada de la model card en GitHub: https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/hf/ReceiptAgent-Nano/README.md
- Implementacion revisada del clasificador (receipt_agent.py): https://github.com/szl-holdings/szl-khipu/blob/e53e3d24b22e356eb986c373aee27b3b3e7947ec/szl_khipu/train/receipt_agent.py
- Version de la card en GitHub (revision e53e3d24): https://github.com/szl-holdings/szl-khipu/blob/e53e3d24b22e356eb986c373aee27b3b3e7947ec/hf/ReceiptAgent-Nano/README.md
- Demo aplicativa Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- ORCID del autor: https://orcid.org/0009-0001-0110-4173
