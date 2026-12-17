# Xylolabs/granite-3.3-8b-base-GGUF

## Resumen

Xylolabs/granite-3.3-8b-base-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo base ibm-granite/granite-3.3-8b-base de IBM, calibradas con matrices de importancia (imatrix) para su uso en llama.cpp. El repositorio ofrece una horquilla de cuantizaciones desde Q2_K (3,10 GB) hasta Q8_0 (8,68 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta estaciones con 24 GB de VRAM.

El modelo subyacente es un transformer denso de 8.170.835.968 parámetros (aproximadamente 8,17 mil millones) con licencia Apache 2.0, lo que lo hace apto para uso comercial sin restricciones adicionales. Al tratarse de la variante base, está orientado a generación de texto y a servir como punto de partida para fine-tuning, no como modelo de chat instruido.

Su relevancia actual radica en que combina una licencia permisiva, un tamaño manejable en GPUs de consumo y una familia de cuantizaciones con métricas de degradación publicadas (KL divergence y top-1 agreement frente a la referencia BF16), lo que facilita la elección del nivel de compresión según el presupuesto de memoria y la tolerancia a pérdida de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según modelo base granite-3.3-8b-base) |
| Parametros totales | 8.170.835.968 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K según la model card del repositorio GGUF |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el proceso de entrenamiento del modelo base; únicamente indica que se trata de una cuantización del checkpoint `ibm-granite/granite-3.3-8b-base` (revisión `cfb7adb4`). Por tanto, los detalles sobre número de tokens de entrenamiento, composición del dataset o técnicas de alineación (RLHF, DPO) no están disponibles en la información proporcionada.

La innovación técnica del repositorio reside en el proceso de cuantización: se han generado cuantizaciones GGUF calibradas con matrices de importancia (imatrix) para llama.cpp, y se publican métricas de fidelidad frente a la referencia BF16 en dos conjuntos de evaluación (WikiText-2 y prosa reservada). Estas métricas permiten cuantificar la degradación introducida por cada nivel de compresión, algo poco habitual en repositorios de cuantizaciones de terceros.

## Capacidades

- Generación de texto autoregresiva en modo base (completado de secuencias, no instrucciones).
- Punto de partida para fine-tuning supervisado y ajuste de instrucciones.
- Ejecución en llama.cpp mediante `llama-cli`, `llama-server` o bindings compatibles.
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible` en el Hub).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling, agentes o modo thinking: no disponible (el modelo es base, no instruido).

## Casos de uso

- Completado de texto y generación de documentos: el modelo base puede utilizarse para tareas de continuación de texto en pipelines de generación controlada, con la ventaja de que las cuantizaciones Q4_K_M y Q5_K_M mantienen más del 92 % de acuerdo top-1 con la referencia BF16.
- Punto de partida para fine-tuning: al ser un modelo base con licencia Apache 2.0, es adecuado para ajustar sobre dominios específicos (legal, sanitario, técnico) sin restricciones comerciales.
- Despliegue en GPUs de consumo: la cuantización Q4_K_M (4,94 GB) cabe en GPUs de 8 GB de VRAM, lo que permite ejecutar el modelo en equipos de sobremesa para prototipado e investigación.
- Inferencia en Apple Silicon: la model card indica que el modelo cabe en Macs con Apple Silicon hasta 32K de contexto usando Q8_0 (8,68 GB), lo que facilita el desarrollo local en portátiles.
- Servidores de inferencia ligeros: con llama.cpp y `llama-server` se puede exponer una API compatible con OpenAI para integrar el modelo en aplicaciones internas de generación de texto.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten seleccionar el nivel de compresión óptimo según el equilibrio calidad/memoria en experimentos de investigación.
- Generación de datos sintéticos: el modelo base puede emplearse para producir corpus de texto en pipelines de aumento de datos, siempre que se valide la calidad de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio sí publica métricas de fidelidad de las cuantizaciones frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,221830 | 80,48 % | 0,352184 | 72,08 % |
| Q3_K_M | 4,00 GB | 0,076613 | 88,48 % | 0,087755 | 85,02 % |
| IQ4_XS | 4,43 GB | 0,027557 | 93,09 % | 0,029445 | 90,87 % |
| Q4_K_S | 4,69 GB | 0,026113 | 93,17 % | 0,026606 | 91,51 % |
| Q4_K_M | 4,94 GB | 0,021326 | 93,83 % | 0,021222 | 92,57 % |
| Q5_K_M | 5,80 GB | 0,008197 | 95,75 % | 0,008204 | 95,20 % |
| Q6_K | 6,71 GB | 0,002839 | 97,56 % | 0,003299 | 97,06 % |
| Q8_0 | 8,68 GB | 0,000843 | 98,68 % | 0,001109 | 98,14 % |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,10 GB (Q2_K) y 8,68 GB (Q8_0) solo para los pesos; hay que añadir memoria para la caché KV, que crece con la longitud de contexto.
- GPU recomendadas: la model card indica que el modelo cabe en GPUs de 24 GB o más (por ejemplo, RTX 3090, RTX 4090, A5000) y en Apple Silicon Macs hasta 32K de contexto con Q8_0.
- GPU de consumo: las cuantizaciones Q4_K_M (4,94 GB) y Q5_K_M (5,80 GB) caben en GPUs de 8 GB y 12 GB respectivamente, siempre que se ajuste la longitud de contexto.
- Opciones de despliegue: llama.cpp (principal, con `llama-cli` y `llama-server`), y cualquier runtime compatible con GGUF (Ollama, LM Studio, bindings de Python como llama-cpp-python). vLLM y TGI no son compatibles de forma nativa con GGUF en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-3.3-8b-base-GGUF | 8,17 B | Hasta 32K | Apache 2.0 | GGUF | Cuantizaciones imatrix con métricas KL publicadas |
| ibm-granite/granite-3.3-8b-base | 8,17 B | No disponible en la informacion | Apache 2.0 | Safetensors (modelo original) | Referencia BF16 del repositorio |
| Llama 3.1 8B | 8 B | 128K | Llama 3.1 Community License | Safetensors, GGUF | Licencia con restricciones comerciales adicionales |
| Mistral 7B v0.3 | 7,3 B | 32K | Apache 2.0 | Safetensors, GGUF | Alternativa densa con licencia permisiva |

## Limitaciones y advertencias

- Al ser un modelo base, no está alineado para instrucciones ni conversación; las salidas pueden ser incoherentes si se usa con plantillas de chat.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_M) muestran una degradación notable: Q2_K cae al 80,48 % de acuerdo top-1 en WikiText-2 y al 72,08 % en prosa reservada, por lo que no se recomienda para producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de evaluación en la información disponible.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingüe sin evaluación previa.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base de IBM puede tener consideraciones adicionales que no se detallan en el repositorio de cuantizaciones.
- El repositorio ocupa 71,6 GB en total por incluir todas las cuantizaciones; conviene descargar solo el archivo GGUF necesario.
- No se han publicado datos de latencia ni throughput, por lo que el rendimiento en producción debe medirse en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Repositorio del autor en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
