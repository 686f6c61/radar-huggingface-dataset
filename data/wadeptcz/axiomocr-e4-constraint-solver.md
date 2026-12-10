# WadePTCZ/AxiomOCR-E4-constraint-solver

## Resumen

AxiomOCR E4 es la etapa de resolución de restricciones y capa de conocimiento de una pipeline de OCR y extracción de campos orientada a facturas y recibos de Taiwán. No es un modelo generativo ni un VLM: es un paquete de inferencia que combina los modelos de detección y reconocimiento de PaddleOCR (PP-OCRv6_medium_det, PP-OCRv6_medium_rec y ch_RepSVTR_rec) con un solver de restricciones MAP, una capa de conocimiento basada en el registro mercantil del Ministerio de Hacienda taiwanés y varios rankers entrenados con gradient boosting y un LiLT afinado.

El objetivo del modelo es resolver la ambigüedad del OCR en documentos financieros: dado un conjunto de candidatos de lectura para cada campo, E4 busca la combinación que satisface simultáneamente restricciones aritméticas (cantidad × precio = importe, suma de líneas = subtotal, IVA del 5 %, total), el dígito de control del número de identificación fiscal, la gramática de fechas y la correspondencia entre el total en cifras y su forma en letras. La capa de conocimiento K1–K9 selecciona o deriva valores a partir de tablas externas (registro de empresas, callejero, compradores conocidos) sin generar caracteres nuevos.

Es relevante porque demuestra una vía de extracción de información estructurada con cero VLM y cero LLM en producción, con un coste de inferencia muy inferior al de un modelo multimodal de gran tamaño. El paquete ocupa 979 MB (1,0 GB de repositorio) e incluye pesos de terceros sin modificar, parámetros propios del solver y artefactos de ranking. La licencia es mixta: los pesos de PaddleOCR son Apache-2.0, el registro mercantil usa la licencia de datos abiertos del gobierno taiwanés y los artefactos propios quedan bajo "axiomocr-mixed" con derechos reservados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR (detección CTC + reconocimiento CTC) con solver de restricciones MAP, capa de conocimiento y rankers de gradient boosting; LiLT para ranking de línea de vendedor |
| Parametros totales | No disponible (el paquete son pesos de varios modelos; no se declara un recuento agregado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto, no autoregresivo) |
| Tipos de cuantizacion | No disponible; LiLT se distribuye en fp16; pesos PaddleOCR en su formato nativo |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | axiomocr-mixed (pesos PaddleOCR Apache-2.0; datos del registro bajo licencia de datos abiertos del gobierno taiwanés; artefactos propios con derechos reservados) |
| Formato de pesos | safetensors, pickle (.pkl de scikit-learn), SQLite (registry.sqlite), JSON (solver_params.json, E4_gate.json) |

## Arquitectura y entrenamiento

La pipeline encadena detección de texto con PP-OCRv6_medium_det, reconocimiento CTC con PP-OCRv6_medium_rec y un segundo reconocedor (ch_RepSVTR_rec) que aporta candidatos adicionales para campos de tipo fecha. Sobre esos candidatos, E4 ejecuta un solver de restricciones que busca la asignación MAP que satisface el conjunto de reglas aritméticas y de validación del documento (Q×P=importe, Σ de líneas=subtotal, IVA del 5 %, total, dígito de control del ID fiscal, gramática de fechas y total en letras). La capa de conocimiento K1–K9 consulta el registro mercantil (registry.sqlite), el callejero (streets.json) y compradores conocidos (known_parties.json) para elegir o derivar valores entre los candidatos existentes, sin generar texto nuevo.

Los componentes propios incluyen un ranker de roles de campo para documentos extranjeros (kie_ranker.pkl, gradient boosting), un ranker de línea de dirección (addr_ranker.pkl), un clasificador de claves (kv_keys.pkl) y un ranker de línea de vendedor (seller_ranker.pkl, gradient boosting) con un LiLT afinado como respaldo, entrenado sobre WildReceipt train y plantillas FATURA en fp16. No se documenta el volumen de tokens ni la composición exacta del dataset de entrenamiento de los rankers; la model card indica únicamente las fuentes (WildReceipt, FATURA) y que los pesos de terceros no fueron modificados.

## Capacidades

- Detección y reconocimiento de texto en imágenes y PDF de facturas, recibos y documentos financieros.
- Extracción de pares clave-valor con tolerancia a errores de lectura de la clave y soporte de casillas de verificación.
- Resolución de restricciones aritméticas y de validación: cantidad × precio = importe, suma de líneas = subtotal, IVA del 5 %, total, dígito de control del ID fiscal, fechas y total en letras.
- Capa de conocimiento con registro mercantil taiwanés, callejero, compradores conocidos y gramática de fechas.
- Relleno de campos fijos de liquidación (fecha, total, vendedor, ID fiscal) mediante slots y checks.
- Ranking de roles de campo en documentos extranjeros y ranking de línea de vendedor con LiLT.
- Salida JSON estructurada por página con campos, líneas, celdas, resumen, esquema y marcas de verificación.
- Soporte de entrada de imagen o PDF multipágina.
- No incluye generación de texto libre, razonamiento conversacional, tool calling ni capacidades de agente.

## Casos de uso

- Automatización de contabilidad de facturas taiwanesas: el solver valida que el total coincida con la suma de líneas y el IVA del 5 %, reduciendo errores de digitación antes de registrar el asiento.
- Procesamiento de recibos de caja en comercio minorista: la extracción de clave-valor con tolerancia a errores de clave permite capturar importes y fechas de tickets con formatos variables.
- Validación fiscal previa al envío: el dígito de control del ID fiscal y la correspondencia entre total en cifras y en letras actúan como control de calidad antes de declarar.
- Digitalización de archivos históricos de facturas: la entrada multipágina en PDF y la salida JSON por página facilitan la ingesta por lotes en un pipeline de datos.
- Enriquecimiento de datos de proveedores: la capa de conocimiento con el registro mercantil permite normalizar el nombre del vendedor y la dirección a partir de los candidatos OCR.
- Procesamiento de documentos extranjeros: el ranker de roles de campo (kie_ranker.pkl) ordena los campos en facturas no taiwanesas para su extracción.
- Despliegue en entornos con recursos limitados: al no requerir VLM ni LLM, la inferencia cabe en CPU o GPU modesta y evita el coste de un modelo multimodal.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Resultado |
|---|---|---|
| Benchmark sintético de pedidos de Taiwán | Precisión | 99,31 % |
| Conjunto de desarrollo NTNU (10 documentos, 182 campos) | E4 + capa de conocimiento | 97,8 % |
| FATURA, plantillas de test, campos fijos | Precisión | 97,5 % |
| Documentos taiwaneses no vistos (40, test pre-registrado Fase 21) | Campos de liquidación | 58,2 % |
| Documentos taiwaneses no vistos (40, test pre-registrado Fase 21) | Pares clave-valor | 37,9 % (79,2 % en desarrollo) |

Los errores en el conjunto no visto se concentran en la correspondencia clave-valor de formatos nuevos; el OCR lee correctamente el valor en el 96 % de los casos. Los datos de evaluación, la metodología y las limitaciones se documentan en el `findings.md` del repositorio de GitHub. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete completo ocupa 979 MB, por lo que la inferencia en fp32 de los modelos PaddleOCR y el LiLT en fp16 requiere del orden de 2–4 GB de VRAM en función del lote y la resolución de imagen.
- GPU recomendadas: no se especifican; al ser una pipeline OCR, una GPU consumer como RTX 3060 o superior es suficiente para inferencia interactiva.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: PaddleOCR (librería nativa), servidor web incluido en el repositorio (`webapp/app.py`, por defecto en http://127.0.0.1:8000/demo) y uso programático mediante la clase `Pipeline` del módulo `runner`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|
| AxiomOCR E4 | Pipeline OCR + solver de restricciones | zh, en | axiomocr-mixed | Cero VLM/LLM, restricciones aritméticas y capa de conocimiento |
| AxiomOCR E5 | Pipeline E4 + modelo de decisión H2O-Lightning-4B | zh, en | no disponible | Selección entre candidatos con un LLM pequeño |
| AxiomOCR E6 | Fusión de doble lector (E4/E5 + OCRia-1) | zh, en | no disponible | Fusión de dos lectores OCR |
| PaddleOCR (PP-OCRv6) | OCR base | multilingüe | Apache-2.0 | Detección y reconocimiento sin extracción estructurada |

La comparación con soluciones de extracción de información de documentos basadas en VLM (por ejemplo, pipelines con modelos multimodales) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento cae de forma notable en documentos taiwaneses de formatos no vistos: 58,2 % en campos de liquidación y 37,9 % en pares clave-valor, frente al 79,2 % en desarrollo.
- Los errores se concentran en la correspondencia clave-valor de formatos nuevos, aunque el OCR lee el valor correctamente en el 96 % de los casos.
- El modelo está orientado a documentos de Taiwán y a los idiomas zh y en; no cubre otros mercados ni idiomas.
- La licencia "axiomocr-mixed" no está estandarizada: los artefactos propios tienen derechos reservados sin licencia seleccionada, lo que puede impedir el uso comercial sin autorización expresa del autor.
- Los archivos `.pkl` son pickles de scikit-learn y deben cargarse solo desde fuentes de confianza por riesgo de ejecución de código.
- La capa de conocimiento depende de datos del registro mercantil taiwanés y de tablas externas, cuya actualización y cobertura condicionan la precisión.
- Riesgo de alucinación bajo en la generación de texto (no genera texto libre), pero posible selección errónea de candidatos cuando las restricciones no discriminan.
- No se han publicado resultados de benchmarks estándar ni métricas de latencia y throughput.
- El repositorio registra 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WadePTCZ/AxiomOCR-E4-constraint-solver
- Repositorio de código: https://github.com/wadePTCZ/AxiomOCR
- Modelo E1: https://huggingface.co/WadePTCZ/AxiomOCR-E1-fullpage-ocr
- Modelo E1b: https://huggingface.co/WadePTCZ/AxiomOCR-E1b-roi-rec-once
- Modelo E2: https://huggingface.co/WadePTCZ/AxiomOCR-E2-tta-multitrack-vote
- Modelo E3: https://huggingface.co/WadePTCZ/AxiomOCR-E3-charset-ctc-nbest
- Modelo E5: https://huggingface.co/WadePTCZ/AxiomOCR-E5-decider-h2o-lightning-4b
- Modelo E6: https://huggingface.co/WadePTCZ/AxiomOCR-E6-dual-reader-ocria1
- PaddleOCR en Hugging Face: https://huggingface.co/PaddlePaddle
- LiLT base: https://huggingface.co/nielsr/lilt-xlm-roberta-base
- Licencia: https://huggingface.co/WadePTCZ/AxiomOCR-E4-constraint-solver/blob/main/README.md
