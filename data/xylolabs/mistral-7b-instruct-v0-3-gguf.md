# Xylolabs/Mistral-7B-Instruct-v0.3-GGUF

## Resumen

Xylolabs/Mistral-7B-Instruct-v0.3-GGUF es una colección de cuantizaciones en formato GGUF del modelo mistralai/Mistral-7B-Instruct-v0.3, publicada por Xylolabs para su uso con llama.cpp en CPU, CUDA y Metal. El modelo base es un transformer denso de 7.248 millones de parámetros con 32.768 tokens de contexto, ajustado para instrucciones y orientado a generación de texto conversacional.

La ficha resulta relevante porque Xylolabs documenta métricas de degradación por cuantización medias frente a la referencia BF16 (divergencia KL media y acuerdo top-1), algo poco habitual en repositorios GGUF de terceros. Incluye variantes Q5_K_M, Q4_K_M e IQ4_XS, esta última con y sin imatrix, lo que permite elegir el compromiso entre tamaño en disco y fidelidad numérica.

El repositorio ocupa 17,4 GB y acumula 4142 descargas. Está etiquetado con los idiomas inglés y coreano, licencia Apache 2.0 y compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral 7B Instruct v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (hasta 32K segun la model card; ejemplo de ejecucion con `-c 8192`) |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamaños de archivo documentados:

| Cuantizacion | Tamano | KL media vs BF16 | Coincidencia top-1 vs BF16 |
|---|---:|---:|---:|
| Q5_K_M | 5,14 GB | 0,00665 | 96,36% |
| Q4_K_M | 4,37 GB | 0,01916 | 93,99% |
| IQ4_XS (sin imatrix) | 3,95 GB | 0,02416 | 93,11% |
| IQ4_XS-imat | 3,91 GB | 0,01906 | 93,79% |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 7.248 millones de parámetros de Mistral AI, en su versión Instruct v0.3. Xylolabs no ha entrenado ni ajustado el modelo: ha convertido los pesos originales a GGUF y los ha cuantizado con llama.cpp. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO en el modelo base; esa información corresponde a la documentación de mistralai/Mistral-7B-Instruct-v0.3.

La innovación destacable de este repositorio es la documentación de precisión de las cuantizaciones: las métricas se midieron con `llama-perplexity`, `-ngl 99`, sobre WikiText-2 (80x512) y texto retenido (40x512), comparando contra una referencia GGUF en BF16. La variante IQ4_XS-imat reduce la KL media de 0,02416 a 0,01906 respecto a IQ4_XS sin imatrix, con un archivo ligeramente menor (3,91 GB frente a 3,95 GB). El repositorio incluye además BENCHMARKS.md y accuracy-by-size.csv con comparativas frente a cuantizadores de terceros.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat (se recomienda `--jinja` en llama.cpp).
- Razonamiento y respuesta a instrucciones en inglés y coreano.
- Generación de código y tareas de matemáticas básicas, heredadas del modelo base Mistral 7B Instruct v0.3.
- Soporte de contexto largo de hasta 32.768 tokens, útil para documentos extensos y conversaciones con historial amplio.
- Ejecución local en CPU, CUDA y Metal mediante llama.cpp (`llama-cli`, `llama-server`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No dispone de visión, audio ni modo de razonamiento explícito (etiquetas think) según la información disponible.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con Q4_K_M (4,37 GB) cabe en GPU de 8 GB y permite mantener conversaciones multi-turno con historial de hasta 8K-32K tokens sin depender de la nube.
- Generación de código en entornos sin conexión: el modelo base está ajustado para instrucciones y puede usarse como autocompletado o explicación de código dentro de un IDE local con llama-server.
- Procesamiento de documentos largos en inglés: la ventana de 32.768 tokens permite resumir o extraer información de contratos, informes o artículos sin trocear en exceso.
- Atención al cliente en coreano e inglés: el etiquetado bilingüe (en, ko) lo hace adecuado para soporte automatizado en esos dos idiomas, con la salvedad de que no hay evaluación publicada de calidad en coreano.
- Despliegue en Apple Silicon: la model card indica que Q5_K_M (5,1 GB) cabe en Macs con Apple Silicon hasta 32K de contexto, útil para prototipos y demos en portátil.
- Evaluación de cuantizaciones en pipelines de ML: las métricas KL y top-1 publicadas permiten comparar el impacto de la cuantización en tareas downstream antes de fijar una variante en producción.
- Servidor de inferencia ligero con llama-server: la compatibilidad con endpoints y el formato GGUF facilitan montar una API HTTP local para aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de fidelidad de cuantización frente a BF16:

| Cuantizacion | Tamano | KL media vs BF16 | Top-1 vs BF16 |
|---|---:|---:|---:|
| Q5_K_M | 5,14 GB | 0,00665 | 96,36% |
| Q4_K_M | 4,37 GB | 0,01916 | 93,99% |
| IQ4_XS (sin imatrix) | 3,95 GB | 0,02416 | 93,11% |
| IQ4_XS-imat | 3,91 GB | 0,01906 | 93,79% |

Medición realizada con `llama-perplexity`, `-ngl 99`, sobre WikiText-2 (80x512) y texto retenido (40x512).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,1 GB para Q5_K_M, 4,4 GB para Q4_K_M y 3,9 GB para IQ4_XS-imat, más overhead de contexto KV (crece con la longitud de contexto configurada).
- GPU recomendadas: la model card indica que Q5_K_M cabe en GPU de 8 GB o más y en Apple Silicon; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti 8 GB) usando Q4_K_M o IQ4_XS-imat.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) en CPU, CUDA o Metal. Se requiere el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-GGUF | 7,25B | 32.768 | GGUF (Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat) | Apache 2.0 | Cuantizaciones con métricas KL y top-1 publicadas |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25B | 32.768 | safetensors (original) | Apache 2.0 | Modelo base sin cuantizar; requiere GPU con más VRAM |
| Mistral 7B Instruct v0.2 | 7,25B | 32.768 | safetensors / GGUF de terceros | Apache 2.0 | Versión anterior; sin soporte de tool calling según la documentación de Mistral |
| Llama 3 8B Instruct | 8,03B | 8.192 | safetensors / GGUF de terceros | Llama 3 Community License | Contexto menor y licencia con restricciones comerciales |

La comparativa se limita a características estructurales; no hay benchmarks de tareas publicados en este repositorio que permitan comparar calidad de forma directa.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a un modelo de 7B; no se han publicado evaluaciones de fiabilidad en este repositorio.
- Idiomas: solo inglés y coreano están etiquetados; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- La cuantización introduce degradación numérica medible: Q4_K_M pierde aproximadamente un 6% de coincidencia top-1 frente a BF16, e IQ4_XS sin imatrix alrededor de un 7%.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar el archivo LICENSE y citar el modelo base según indica la model card.
- La model card no documenta sesgos conocidos del modelo base; deben consultarse las limitaciones publicadas por Mistral AI.
- Requiere una versión concreta de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior); versiones antiguas pueden no cargar correctamente las cuantizaciones IQ4_XS con imatrix.
- El repositorio tiene 0 likes y un historial corto (creado en noviembre de 2026), por lo que la validación comunitaria es limitada.
- El contexto máximo de 32K puede no ser alcanzable en configuraciones de VRAM ajustadas por el coste del KV cache.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/blob/main/accuracy-by-size.csv
