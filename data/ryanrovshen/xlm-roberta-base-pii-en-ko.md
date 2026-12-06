# ryanrovshen/xlm-roberta-base-pii-en-ko

## Resumen

xlm-roberta-base-pii-en-ko es un modelo de clasificación de tokens (token-classification) obtenido mediante fine-tuning de FacebookAI/xlm-roberta-base, un transformer encoder de 277 millones de parámetros. Lo desarrolla el usuario ryanrovshen y su propósito es detectar datos personales identificables (PII) en textos en inglés y coreano, cubriendo siete tipos de entidad: nombres de personas, teléfonos, correos electrónicos, tarjetas de pago, direcciones postales, números de cuenta bancaria y números de registro de residente coreano.

El modelo está diseñado como la capa de modelo de una pasarela que enmascara datos personales antes de enviar un mensaje a un LLM alojado. En ese contexto se ejecuta en CPU junto a una capa de reglas, con una latencia mediana de 32 ms por texto en un portátil con dos hilos y ONNX Runtime. Se distribuye en dos formatos: pesos completos en safetensors (1,1 GB) para transformers y una versión ONNX (533 MB) con la tabla de embeddings en 8 bits.

Es relevante ahora porque ofrece una alternativa ligera y desplegable en CPU para tareas de privacidad y cumplimiento en pipelines de LLM, con resultados publicados de recall y precisión sobre tres conjuntos de prueba, incluido un conjunto adversarial. Su licencia MIT permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) para token classification |
| Parametros totales | 277.464.591 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (ventana de entrada del modelo base; textos más largos requieren ventanas solapadas) |
| Tipos de cuantizacion | Pesos completos en 32 bits (safetensors) y ONNX con tabla de embeddings en 8 bits; cuantización completa en 8 bits no publicada |
| Idiomas soportados | Inglés y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model.emb8.onnx + model.emb8.onnx.data) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder de 277 millones de parámetros, y se afina como clasificador de tokens con 15 etiquetas en formato BIO. Se actualizaron todos los pesos durante el fine-tuning. La salida se decodifica de etiquetas BIO a spans de caracteres, con recorte de partículas y puntuación en la pasarela de referencia.

Los datos de entrenamiento provienen del dataset ai4privacy/pii-masking-openpii-1.5m y son completamente sintéticos: cada valor fue generado. La model card indica 8.000 ejemplos de entrenamiento (el dato aparece truncado en la información disponible). No se menciona uso de RLHF ni DPO, algo esperable en un modelo encoder de clasificación. La innovación técnica destacable es la compresión de la tabla de embeddings a 8 bits en la versión ONNX: al ser una tabla que solo se consulta y nunca se multiplica, la pérdida de rendimiento es de como máximo 0,1 puntos, mientras que cuantizar todos los pesos a 8 bits perdía 2 puntos de recall en el conjunto principal y 12 en el externo.

## Capacidades

- Detección de entidades PII de siete tipos: PERSON, PHONE, EMAIL, CARD, ADDRESS, ACCOUNT y KR_RRN (números de registro de residente y extranjero coreanos).
- Clasificación de tokens con etiquetas BIO y decodificación a spans de caracteres.
- Funcionamiento en inglés y coreano.
- Inferencia en CPU sin PyTorch mediante ONNX Runtime, con latencia mediana de 32 ms por texto.
- Integración con la librería transformers mediante pipeline de token-classification.
- Diseñado para combinarse con una capa de reglas que mejora el recall (del 97,8 % al 99,6 % en el conjunto principal).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un modelo encoder de clasificación, no generativo.

## Casos de uso

- Enmascaramiento de PII antes de enviar prompts a un LLM alojado: el modelo detecta nombres, teléfonos, correos y cuentas en el texto del usuario y la pasarela los sustituye antes de la llamada a la API, reduciendo la exposición de datos personales a terceros.
- Cumplimiento de privacidad en atención al cliente: integrado en el backend de un chatbot, filtra datos personales de los mensajes entrantes y permite registrar conversaciones con datos anonimizados, con la capa de reglas como refuerzo para alcanzar un recall del 99,6 % en el conjunto principal.
- Redacción de documentos y logs: procesa textos en inglés y coreano por ventanas de 512 tokens para eliminar PII de registros, transcripciones o informes antes de almacenarlos o compartirlos.
- Preprocesado en pipelines de datos para entrenamiento: limpia datasets que contienen información personal antes de usarlos en el ajuste de otros modelos, con la ventaja de ejecutarse en CPU y no requerir GPU.
- Detección específica de identificadores coreanos: el tipo KR_RRN cubre números de registro de residente y extranjero, útil en aplicaciones dirigidas al mercado coreano donde estos identificadores aparecen con frecuencia en formularios y correos.
- Filtrado en pasarelas de correo o mensajería: al tener una latencia mediana de 32 ms por texto en CPU, puede procesar mensajes en tiempo real dentro de un servicio de enrutamiento o moderación sin añadir infraestructura de GPU.
- Validación previa a la subida de ficheros: en un portal web, el modelo marca campos de texto libre con posibles datos personales antes de que el usuario los envíe, combinado con reglas para cuentas bancarias sin palabra clave cercana.

## Benchmarks y rendimiento

Resultados en vista de fuga (leak view): una entidad se considera detectada solo si todos sus caracteres quedan cubiertos por spans predichos. Recall / precisión en porcentaje.

| Conjunto de prueba | Modelo solo | Con capa de reglas |
|---|---|---|
| Principal: 1.000 ejemplos, 2.012 entidades | 97,8 / 99,1 | 99,6 / 99,0 |
| Externo: 300 filas fuente, 724 entidades | 79,1 / 99,5 | 79,6 / 99,0 |
| Adversarial: 77 ejemplos escritos a mano, 91 entidades | no medido | 91,2 / 100,0 |

Rendimiento del modelo solo por tipo de entidad:

| Tipo | Principal (recall / precisión) | Externo (recall / precisión) |
|---|---|---|
| PERSON | 99,6 / 98,6 | 59,7 / 98,7 |
| PHONE | 98,7 / 100 | 98,4 / 100 |
| EMAIL | 100 / 100 | 98,6 / 100 |
| CARD | 100 / 99,4 | 94,4 / 100 |
| ADDRESS | 100 / 99,2 | 62,0 / 100 |
| ACCOUNT | 95,1 / 100 | sin ejemplos |
| KR_RRN | 87,9 / 97,9 | 100 / 100 |

Falsos positivos en ejemplos sin datos personales: 4 de 120 en el conjunto principal y 1 de 24 en el externo. El intervalo de confianza al 95 % para el recall en el conjunto principal es 97,1–98,4.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ONNX ocupa 533 MB en disco y puede ejecutarse en CPU.
- GPU recomendadas: no necesarias. Cualquier GPU con al menos 1 GB de memoria libre puede ejecutar la versión safetensors en 32 bits (1,1 GB).
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en portátiles sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (recomendado, sin PyTorch), transformers con pipeline de token-classification, y exportación a otros runtimes compatibles con ONNX.
- Latencia: 32 ms por texto en mediana en CPU de portátil con dos hilos (ONNX Runtime). El throughput no se especifica en la información disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base XLM-RoBERTa base (277 millones de parámetros, licencia MIT) es el punto de partida, pero no está especializado en PII. La comparación con otros detectores de PII disponibles en Hugging Face no puede realizarse sin datos publicados en esta información.

| Modelo | Parámetros | Contexto | Licencia | Especialización |
|---|---|---|---|---|
| xlm-roberta-base-pii-en-ko | 277 M | 512 tokens | MIT | PII en inglés y coreano |
| FacebookAI/xlm-roberta-base | 277 M | 512 tokens | MIT | Modelo base multilingüe, sin fine-tuning de PII |
| Otros detectores de PII | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: en el conjunto externo, con nombres y direcciones escritos de forma distinta a la del entrenamiento, se pierden aproximadamente dos de cada cinco entidades de tipo PERSON y ADDRESS.
- Los números de cuenta bancaria sin una palabra cercana como "account" o "계좌" se escapan tanto al modelo como a las reglas (1 de 7 en el conjunto adversarial).
- Solo inglés y coreano: aunque el modelo base conoce un centenar de idiomas, el fine-tuning cubre únicamente dos.
- Una sola ejecución de entrenamiento y una sola semilla: el intervalo de confianza al 95 % para el recall en el conjunto principal es 97,1–98,4, lo que indica variabilidad no medida entre semillas.
- Los textos de más de 512 tokens deben dividirse en ventanas solapadas por parte del usuario.
- Reduce la cantidad de datos personales que salen de un sistema, pero no es una garantía ni una herramienta de cumplimiento por sí sola.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la detección, con las tasas indicadas en los benchmarks.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos a los evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryanrovshen/xlm-roberta-base-pii-en-ko
- Space de demostración: https://huggingface.co/spaces/mryaryyev/pii-gateway
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
