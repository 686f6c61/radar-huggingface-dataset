# wolframko/privacy-filter-ru-v4

## Resumen

Privacy Filter RU v4 es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) y secretos en textos en ruso, inglés y francés. Lo desarrolla el usuario independiente wolframko y se construye mediante fine-tuning supervisado (SFT) sobre el modelo base `openai/privacy-filter`. Resuelve el problema de la redacción automática y la prevención de fugas de datos (DLP) en documentos y conversaciones, con especial énfasis en el dominio del ruso, donde las taxonomías de PII habituales están poco cubiertas.

La arquitectura es un transformer bidireccional con mezcla dispersa de expertos (MoE) de 8 capas, 128 expertos y enrutamiento top-4, con 1.500 millones de parámetros totales y aproximadamente 50 millones activos por token. Dispone de una ventana de contexto de 128.000 tokens y funciona en un único pase directo, sin generación autorregresiva, lo que lo hace apto para inferencia de baja latencia.

Su relevancia actual radica en la combinación de una taxonomía de 18 categorías ortogonales (73 etiquetas BIOES) adaptada a documentos rusos —pasaporte con serie y número separados, SNILS, INN/KPP/OGRN personales frente a corporativos, cuentas bancarias y BIK, matrículas y VIN— junto con credenciales de desarrollador y claves API. El checkpoint prioriza la precisión y minimiza los falsos positivos en documentos limpios, lo que lo hace adecuado para pipelines de redacción en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional con MoE dispersa (OpenAIPrivacyFilterForTokenClassification), 8 capas, 128 expertos, enrutamiento top-4 |
| Parámetros totales | 1.399.512.505 (~1,5B) |
| Parámetros activos | ~50M por token |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantización | BF16 (precisión completa) y Q4_0 (evaluado en CPU); otras cuantizaciones no disponibles |
| Idiomas soportados | Ruso (ru), inglés (en), francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos dispersa y bidireccional: 8 capas con 128 expertos y enrutamiento top-4, lo que activa aproximadamente 50M de parámetros por token sobre un total de 1,5B. Al ser un modelo de clasificación de tokens, realiza un único pase directo sin decodificación autorregresiva, lo que reduce la latencia y el coste computacional frente a modelos generativos del mismo tamaño. La ventana de contexto alcanza los 128.000 tokens.

El entrenamiento parte del modelo base `openai/privacy-filter` mediante fine-tuning supervisado sobre el dataset `wolframko/pii-dataset-2026-v4`. La model card menciona que el checkpoint complementario `privacy-filter-ru-v4-grpo` incorpora una segunda etapa de GRPO a nivel de documento junto con decodificación Viterbi con calibración, orientada a minimizar la tasa de fuga documental. El checkpoint v4 que nos ocupa usa sesgos `default` (todos a 0.0) y optimiza precisión y falsos positivos en documentos limpios. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Detección de PII en 18 categorías ortogonales con 73 etiquetas BIOES, incluyendo pasaporte ruso (serie y número separados), SNILS, INN/KPP/OGRN personales y corporativos, cuentas bancarias, BIK, matrículas y VIN.
- Detección de secretos y credenciales de desarrollador (claves API, tokens) en texto y código.
- Procesamiento de chats informales en ruso y texto ofuscado o con erratas.
- Clasificación de tokens multilingüe en ruso, inglés y francés.
- Soporte de decodificación Viterbi calibrada mediante `viterbi_calibration.json`, con puntos de operación alternativos.
- Inferencia en un único pase directo, sin generación autorregresiva.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento; es exclusivamente un modelo de etiquetado de tokens.

## Casos de uso

- Redacción automática de documentos legales y de RR. HH.: el modelo detecta pasaportes, SNILS e INN en contratos y expedientes rusos, permitiendo enmascarar los datos antes de almacenarlos o compartirlos, gracias a su taxonomía específica para documentos rusos.
- Prevención de fugas de datos (DLP) en correo corporativo: con una ventana de 128K tokens puede analizar hilos completos y adjuntos de texto, marcando cuentas bancarias, BIK y matrículas con una tasa de fuga documental del 5,2% en el benchmark Hivetrace.
- Escaneo de repositorios de código en busca de secretos: detecta claves API y credenciales en texto y código, con 0,0% de falsos positivos en documentos limpios en el benchmark eGemma Secrets (BF16), lo que lo hace apto para integrarse en pipelines de CI/CD.
- Anonimización de conversaciones de soporte al cliente: procesa chats informales rusos con erratas y texto ofuscado, permitiendo redactar datos personales antes de usar las conversaciones para analítica o entrenamiento.
- Cumplimiento normativo y auditoría: clasificación por lotes de grandes volúmenes documentales para identificar qué registros contienen PII y requieren tratamiento conforme a la legislación de protección de datos.
- Enmascaramiento previo a la inferencia con LLM: actuar como filtro de entrada que redacta PII antes de enviar texto a un modelo generativo externo, reduciendo el riesgo de exposición de datos.
- Procesamiento en CPU sin GPU: con cuantización Q4_0 y aproximadamente 1,0 GiB de RAM, puede desplegarse en entornos sin acelerador, con latencias de 15 a 48 ms por documento según el benchmark.

## Benchmarks y rendimiento

Resultados standalone en CPU con cuantización Q4_0, sin reglas regex de posprocesado. Métricas de detección de spans solapados (Any-Span), tasa de fuga documental (Doc Leak) y falsos positivos en documentos limpios (Clean-Doc FPR).

| Benchmark | Modelo | Any-Span F1 | Recall | Precision | Doc Leak | Clean-Doc FPR | Latencia CPU |
|---|---|---:|---:|---:|---:|---:|---:|
| CastelStudio RU (260 docs, 1.170 spans) | openai/privacy-filter | 96,0% | 98,8% | 93,3% | 5,5% | 52,5% | 47,2 ms/doc |
| | apararti/privacy-filter-ru | 95,7% | 98,8% | 92,7% | 5,9% | 85,0% | 48,0 ms/doc |
| | **wolframko/privacy-filter-ru-v4** | **99,1%** | 98,5% | **99,7%** | 6,8% | **2,5%** | 44,4 ms/doc |
| Hivetrace PII-Bench (1.810 docs, 1.667 spans) | openai/privacy-filter | 92,5% | 89,1% | 96,2% | 12,2% | 5,3% | 15,6 ms/doc |
| | apararti/privacy-filter-ru | 94,4% | 92,1% | 96,8% | 8,9% | 4,0% | 17,5 ms/doc |
| | **wolframko/privacy-filter-ru-v4** | **96,9%** | 95,5% | **98,4%** | 5,2% | **1,9%** | 19,2 ms/doc |
| RedMadRobot PII (2.841 docs, 3.745 spans) | openai/privacy-filter | 77,5% | 72,8% | 82,8% | 36,4% | 22,0% | 23,9 ms/doc |
| | apararti/privacy-filter-ru | 78,8% | 76,7% | 80,9% | 32,3% | 31,1% | 34,2 ms/doc |
| | **wolframko/privacy-filter-ru-v4** | **89,7%** | 89,4% | **90,0%** | 13,4% | **17,5%** | 35,8 ms/doc |
| eGemma Secrets (219 docs, 148 spans) | **wolframko/privacy-filter-ru-v4** | **93,1%** | 91,2% | **95,1%** | 8,4% | **0,0%** | 16,9 ms/doc |

Puntos de operación en precisión completa BF16 (sesgos `default` a 0.0):

| Benchmark | Strict-Span F1 | Any-Span F1 | Any Recall | Any Precision | Doc Leak | Clean-Doc FPR |
|---|---:|---:|---:|---:|---:|---:|
| CastelStudio RU | 94,6% | 99,2% | 98,6% | 99,7% | 5,9% | 0,0% |
| eGemma Secrets | 94,1% | 94,1% | 91,9% | 96,5% | 7,7% | 0,0% |
| Hivetrace | 83,6% | 96,7% | 95,3% | 98,1% | 5,4% | 2,1% |
| RedMadRobot | 79,3% | 89,7% | 89,2% | 90,1% | 13,5% | 17,7% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en BF16 (repo de 5,6 GB con pesos completos); en Q4_0 requiere ~1,0 GiB de RAM y 0 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 (RTX 3050, RTX 4060, T4); A100 o H100 para lotes grandes y máximo throughput.
- Cabe en GPU de consumo: sí, en BF16 en tarjetas con 4 GB o más; en Q4_0 funciona íntegramente en CPU.
- Opciones de despliegue: transformers (librería declarada), con compatibilidad de endpoints; vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: 15 a 48 ms por documento en CPU con Q4_0 según el benchmark; el throughput en GPU no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CastelStudio RU F1 / Leak / FPR | Hivetrace F1 / Leak / FPR | Licencia |
|---|---|---|---|---|---|
| wolframko/privacy-filter-ru-v4 | 1,5B totales, ~50M activos | 128K | 99,1% / 6,8% / 2,5% | 96,9% / 5,2% / 1,9% | Apache 2.0 |
| openai/privacy-filter (base) | no disponible | no disponible | 96,0% / 5,5% / 52,5% | 92,5% / 12,2% / 5,3% | no disponible |
| apararti/privacy-filter-ru | no disponible | no disponible | 95,7% / 5,9% / 85,0% | 94,4% / 8,9% / 4,0% | no disponible |
| wolframko/privacy-filter-ru-v4-grpo | 1,5B totales, ~50M activos | 128K | 99,3% / 2,3% / 2,5% | 97,4% / 3,2% / 3,7% | Apache 2.0 |

El checkpoint v4 destaca por la mayor precisión y la menor tasa de falsos positivos en documentos limpios frente al modelo base y a la variante de apararti, mientras que el checkpoint grpo del mismo autor reduce la tasa de fuga documental a costa de un ligero aumento de falsos positivos en algunos conjuntos.

## Limitaciones y advertencias

- Es un modelo de clasificación de tokens: no genera texto, no razona de forma multi-paso y no soporta tool calling ni agentes.
- El rendimiento óptimo está demostrado en ruso; el soporte de inglés y francés existe pero los benchmarks publicados se centran en conjuntos rusos y de secretos.
- La tasa de fuga documental no es nula (5,2% en Hivetrace y 6,8% en CastelStudio RU en Q4_0); para pipelines DLP estrictos la model card recomienda el checkpoint grpo.
- Los falsos positivos en documentos limpios, aunque bajos, varían según el benchmark (hasta 17,5% en RedMadRobot en Q4_0), por lo que conviene calibrar los umbrales con `viterbi_calibration.json`.
- No se detalla la composición del dataset de entrenamiento ni el número de tokens, lo que limita la evaluación de posibles sesgos de dominio.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de errores de etiquetado (spans perdidos o mal delimitados) en texto muy ofuscado o fuera de distribución.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base `openai/privacy-filter` antes de desplegarlo en producción.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/privacy-filter-ru-v4
- Checkpoint complementario GRPO: https://huggingface.co/wolframko/privacy-filter-ru-v4-grpo
- Modelo base: https://huggingface.co/openai/privacy-filter
- Dataset de entrenamiento: https://huggingface.co/datasets/wolframko/pii-dataset-2026-v4
- Modelo comparable de terceros: https://huggingface.co/apararti/privacy-filter-ru
