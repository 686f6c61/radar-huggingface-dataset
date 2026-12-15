# Thaneesh22/KiranaKhata-4B

## Resumen

KiranaKhata-4B es un modelo de lenguaje de 4.000 millones de parámetros derivado de Qwen/Qwen3-4B-Base mediante un proceso de adaptación de dominio realizado en la plataforma Adaption Labs para el concurso Adaptive Intelligence Challenge. Su propósito es convertir notas y transcripciones orales de tenderos de ultramarinos (kirana) escritas en una mezcla de código romanizado kannada-hindi-inglés en entradas contables JSON estructuradas con seis claves: customer, item, quantity, unit, amount y type.

El modelo resuelve un problema muy concreto: la extracción estructurada de transacciones a partir de lenguaje natural ruidoso y multilingüe en un dominio comercial local. Fue entrenado con 1.802 ejemplos (800 semilla más expansión con Adaptive Data) durante 3 épocas y 69 pasos, con una pérdida de evaluación final de 1,343. Es relevante porque demuestra cómo un ajuste ligero sobre un modelo base pequeño y abierto puede especializarse en una tarea de extracción JSON con formato estricto sin perder capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Base) |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), kannada (kn), hindi (hi); mezcla de código romanizada kannada-hindi-inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer denso de 4.000 millones de parámetros, y se somete a una adaptación de dominio en Adaption Labs (run ID `adaption_qwen3_4b_base_kirana_khata_clean_800_r_88709c25`). El entrenamiento se realizó durante 3 épocas y 69 pasos, con una pérdida de evaluación final de 1,343.

El conjunto de datos semilla consta de 800 filas de enunciados romanizados de contabilidad kirana emparejados con matrices JSON estrictas. Cubre tres tipos de transacción (cash, udhaar y jama), palabras numéricas locales como ondu (1), eradu (2), mooru (3), aadha (0,5) y paav (0,25), y enunciados con múltiples productos y pagos divididos, con valores null para precios o nombres ausentes. La expansión con Adaptive Data llevó el total a 1.802 ejemplos, mezclando enunciados de dominio con instrucciones generales de replay para evitar el olvido catastrófico y reforzar el formato JSON estricto.

## Capacidades

- Extracción estructurada de entidades a partir de texto romanizado en mezcla de código kannada-hindi-inglés.
- Generación de matrices JSON con un esquema fijo de seis claves (customer, item, quantity, unit, amount, type).
- Clasificación de transacciones en tres tipos: cash, udhaar (crédito) y jama (pago recibido o depósito).
- Interpretación de palabras numéricas locales en kannada romanizado.
- Descomposición de pedidos con varios productos en filas JSON independientes.
- Manejo de pagos divididos y de campos ausentes mediante valores null.
- Soporte multilingüe limitado a inglés, kannada y hindi, con énfasis en la variante romanizada.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Digitalización de libretas de tenderos: el modelo convierte notas manuscritas transcritas o dictados orales en filas JSON listas para insertar en una base de datos de contabilidad, gracias a su esquema fijo de seis claves.
- Automatización de crédito (udhaar) en comercio minorista: permite registrar de forma estructurada las deudas de clientes a partir de frases como las que un tendero pronuncia al vender fiado, clasificando cada entrada como udhaar.
- Registro de cobros y depósitos: identifica transacciones de tipo jama e incorpora el importe recibido, facilitando la conciliación diaria de caja.
- Integración en aplicaciones de punto de venta: el JSON de salida se puede consumir directamente en pipelines de facturación o en sistemas de inventario sin postprocesado adicional.
- Análisis de ventas por producto: al separar pedidos multi-producto en filas independientes, permite agregar ventas por artículo (azúcar, cuajada, etc.) para informes de reposición.
- Procesamiento de pedidos con pagos divididos: gestiona enunciados en los que un cliente paga parte en efectivo y parte a crédito, generando las filas correspondientes con el tipo adecuado.
- Prototipado de asistentes de voz para comercio local: combinado con un sistema de reconocimiento de voz, extrae la transacción de una grabación en mezcla de código romanizada.

## Benchmarks y rendimiento

Evaluación en el benchmark AutoScientist de Adaption Labs frente al modelo base sin entrenar:

| Modelo | AutoScientist Win Rate | Ganancia sobre la base |
|---|---|---|
| Qwen/Qwen3-4B-Base (base sin entrenar) | 19,0% | — |
| KiranaKhata-4B (_88709c25) | 81,0% | +62,0 puntos porcentuales |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo denso de 4B en fp16 se sitúa habitualmente en torno a 8-9 GB, y en cuantizaciones de 4 bits alrededor de 2,5-3 GB, aunque estos valores no están confirmados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por tamaño, un modelo de 4B suele caber en GPU de consumo con cuantización, pero no hay datos publicados.
- Opciones de despliegue: no disponible (los pesos están en safetensors; no se documentan conversiones a GGUF ni integración con vLLM, Ollama o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KiranaKhata-4B | 4B | no disponible | 81,0% win rate en AutoScientist | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B-Base | 4B | no disponible | 19,0% win rate en AutoScientist | Apache 2.0 | Hugging Face (modelo base público) |
| Alternativas de extracción JSON multilingüe | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente a su propio modelo base. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy estrecho (contabilidad de tiendas kirana en mezcla de código romanizada); su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación en campos ausentes: aunque el entrenamiento incluye valores null, no hay garantía de que el modelo no invente importes o nombres de cliente en entradas ambiguas.
- Cobertura lingüística limitada a inglés, kannada y hindi; no se documenta soporte para otras lenguas ni para escritura kannada o devanagari no romanizada.
- El conjunto de entrenamiento es pequeño (1.802 ejemplos), lo que puede limitar la generalización a vocabulario, productos o expresiones no vistas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Base impone sus propias condiciones que deben verificarse.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad ni de uso en producción.
- No se documentan la longitud de contexto, los tipos de cuantización ni el pipeline de inferencia, lo que dificulta la planificación de despliegues.
- Los resultados del benchmark AutoScientist son internos de Adaption Labs y no equivalen a benchmarks estándar de la industria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thaneesh22/KiranaKhata-4B
- Aplicación interactiva Ledger Extraction Studio: https://my-app-rbhgsf.adaptionlabs.app
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
