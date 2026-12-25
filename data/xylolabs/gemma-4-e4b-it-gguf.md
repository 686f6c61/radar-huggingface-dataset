# Xylolabs/gemma-4-E4B-it-GGUF

## Resumen

Xylolabs/gemma-4-E4B-it-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo google/gemma-4-E4B-it, preparada por Xylolabs para su uso con llama.cpp. El paquete incluye pesos cuantizados en una amplia gama de precisiones (desde Q8_0 hasta IQ1_S) y proyectores multimodales cuantizados (Q8_0 y BF16), lo que permite ejecutar inferencia tanto de texto como multimodal en entornos locales.

El modelo base es un modelo conversacional de Google con 7.518.069.290 parametros totales segun los metadatos del Hub, orientado a generacion de texto y con soporte de razonamiento opcional mediante etiquetas think. Esta ficha se centra en la variante cuantizada GGUF, que facilita el despliegue en hardware de consumo y en infraestructura autoalojada.

Su relevancia actual radica en que ofrece una via practica para ejecutar un modelo de aproximadamente 7.500 millones de parametros en GPUs consumer mediante llama.cpp, con documentacion detallada de la divergencia KL frente a BF16 y advertencias explicitas sobre que cuantizaciones producen resultados poco fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E4B-it; arquitectura detallada no especificada) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa -c 8192, pero no se confirma como maximo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_S, IQ3_M, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; proyectores multimodales en Q8_0 y BF16 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); imatrix adjunta (gemma-4-E4B-it.imatrix, 8,89 MB) |

## Arquitectura y entrenamiento

La arquitectura del modelo base no se detalla en la informacion disponible. Los metadatos del Hub indican 7.518.069.290 parametros totales y no especifican si se trata de un transformer denso, un modelo MoE u otra variante. El paquete GGUF conserva los pesos del modelo base google/gemma-4-E4B-it y anade proyectores multimodales cuantizados (Q8_0 y BF16) para entrada de imagenes mediante llama-mtmd-cli.

El proceso de cuantizacion se apoya en una matriz de importancia (imatrix) propia y en una evaluacion sistematica de la divergencia KL frente a BF16 en tres conjuntos: respuestas de chat (120 preguntas), WikiText-2 y texto held-out en coreano y codigo. Segun los datos de la model card, las cuantizaciones desde Q4_K_M hacia arriba mantienen una KL de chat entre 0,0013 y 0,0097 y responden 31/33 + 5/7 preguntas, igual que BF16. Las cuantizaciones IQ2_S e inferiores degradan gravemente la calidad; IQ1_S no acierta ninguna respuesta (0/33) y IQ1_M solo 6/33. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni uso de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Modo de razonamiento opcional mediante etiquetas think; la model card indica que se puede desactivar con --chat-template-kwargs '{"enable_thinking":false}' para responder directamente.
- Capacidad multimodal de entrada: los proyectores mmproj permiten procesar imagenes con llama-mtmd-cli.
- Soporte multilingue limitado a ingles y coreano (en, ko).
- Compatible con el chat template de llama.cpp mediante --jinja.
- No se documentan capacidades de tool calling, function calling ni razonamiento agentico multi-paso en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: usar la cuantizacion Q5_K_M o Q4_K_M con llama-cli o llama-server para asistentes conversacionales en local, manteniendo una divergencia KL frente a BF16 por debajo de 0,02.
- Aplicaciones de chat en tiempo real en hardware consumer: con Q4_K_M (4,977 GB) el modelo cabe en GPUs de 8-12 GB de VRAM y ofrece respuestas comparables a BF16 en 31/33 + 5/7 preguntas de chat.
- Procesamiento de imagenes en local: combinando el modelo con mmproj-gemma-4-E4B-it-Q8_0.gguf mediante llama-mtmd-cli se pueden construir asistentes visuales sin servicios externos.
- Escenarios con presupuesto de memoria muy ajustado: IQ2_M (3,545 GB) mantiene 32/33 + 5/7 respuestas correctas, siendo la opcion minima recomendada por el autor.
- Analisis de texto en coreano: el modelo incluye coreano entre sus idiomas declarados y la evaluacion held-out incluye texto en coreano.
- Servicios autoalojados compatibles con OpenAI: la etiqueta endpoints_compatible sugiere integracion con endpoints tipo API a traves de llama-server.
- Investigacion de cuantizacion: los datos de KL y tasas de acierto por cuantizacion permiten estudiar compromisos precision-tamano en modelos de ~7.500 millones de parametros.

## Benchmarks y rendimiento

La model card reporta divergencia KL frente a BF16 y tasa de respuestas correctas (33 preguntas directas + 7 de razonamiento). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | Chat KL | WikiText-2 KL | Held-out KL | Respuestas |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | no disponible | - | - | - | 31/33 + 5/7 |
| Q8_0 | 8,031 GB | 0,0013 | 0,0033 | 0,0032 | 31/33 + 5/7 |
| Q6_K | 7,073 GB | 0,0014 | 0,0035 | 0,0039 | 31/33 + 5/7 |
| Q5_K_M | 5,482 GB | 0,0044 | 0,0085 | 0,0095 | 31/33 + 5/7 |
| Q4_K_M | 4,977 GB | 0,0097 | 0,0169 | 0,0173 | 31/33 + 5/7 |
| IQ4_XS | 4,715 GB | 0,0111 | 0,0201 | 0,0236 | 31/33 + 4/7 |
| IQ3_M | 3,717 GB | 0,0463 | 0,0816 | 0,0866 | 31/33 + 5/7 |
| IQ2_M | 3,545 GB | 0,0702 | 0,1159 | 0,1190 | 32/33 + 5/7 |
| IQ2_S | 3,317 GB | 0,5563 | 1,0165 | 0,8764 | 23/33 + 6/7 |
| IQ1_S | 2,932 GB | 2,9921 | 4,2477 | 3,8139 | 0/33 + 0/7 |

Las cuantizaciones IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M e IQ1_S estan marcadas como no fiables por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas overhead de contexto y cache KV. Por ejemplo, Q8_0 ronda 8 GB de pesos; Q4_K_M unos 5 GB; IQ2_M unos 3,5 GB.
- GPU recomendadas: segun la cuantizacion, desde GPUs consumer de 8 GB (Q4_K_M) hasta 12-16 GB para Q6_K/Q8_0; no se especifican modelos concretos como A100 o H100 en la informacion disponible.
- Cabe en GPU consumer: si, con cuantizaciones Q4_K_M o inferiores en tarjetas de 8-12 GB; Q8_0 requiere al menos ~10-12 GB considerando cache KV.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama-mtmd-cli para multimodal), con soporte de release b12531 o posterior. No se mencionan vLLM, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa -c 8192 -ngl 99, lo que sugiere descarga completa de capas en GPU.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica comparacion interna posible es entre cuantizaciones del propio modelo (ver tabla de benchmarks), donde Q5_K_M y superiores mantienen comportamiento equivalente a BF16 en las respuestas evaluadas, mientras que cuantizaciones por debajo de IQ2_M pierden fiabilidad notablemente.

## Limitaciones y advertencias

- Cuantizaciones no fiables: IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M e IQ1_S producen muchas respuestas incorrectas o bucles; IQ1_S no responde correctamente a ninguna de las 33 preguntas directas.
- Recomendacion del autor: usar IQ2_M o superior; la calidad optima se obtiene desde Q5_K_M.
- Idiomas limitados a ingles y coreano; no se declara soporte de castellano.
- No se documentan capacidades de tool calling ni agentes, lo que limita su uso en pipelines automatizados complejos.
- La arquitectura exacta, la longitud maxima de contexto y los datos de entrenamiento del modelo base no estan disponibles en la ficha, lo que dificulta evaluar riesgos de alucinacion y sesgo especificos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E4B-it en su propio repositorio.
- El modo de razonamiento (etiquetas think) aumenta el numero de tokens generados y puede incrementar la latencia; se puede desactivar explicitamente.
- Requiere llama.cpp b12531 o posterior y --jinja para el chat template correcto.
- El repositorio ocupa 84,7 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario con --include.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
