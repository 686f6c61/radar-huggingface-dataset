# pastashrimps/NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ4e-Vision-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ4e-Vision-MTP es una cuantizacion en formato MLX del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, una variante "uncensored" del Mistral NemoChonk Nano Preview. La conversion la firma el usuario pastashrimps y esta pensada para ejecucion en Apple silicon mediante la libreria MLX y el motor oMLX (version 0.8.9, motor MLX VLM). El paquete incluye el encoder de vision en BF16, el proyector de vision y una capa borrador de multi-token prediction (MTP).

El modelo es un Mixture of Experts (MoE) de 95B parametros totales con 7B activos (segun la nomenclatura A7B del identificador), con 28 bancos de 512 expertos enrutados y seleccion de 10 expertos por token. Los expertos enrutados conservan sus pesos y escalas originales en MXFP4 con grupos de 32, mientras que el resto de pesos de lenguaje se cuantizan en oQ4e (4 bits en grupos de 64, con excepciones a 8 bits para embeddings y cabeza de salida). El repo ocupa 58,5 GB y los archivos de pesos suman 58.472.941.045 bytes.

Su relevancia es practica: permite ejecutar un MoE de 95B con vision y decodificacion especulativa nativa en un Mac con memoria unificada de 256 GiB, con tasas de decodificacion de 130-154 tokens/s medidas por el autor. La licencia es la mistral-5-ecosystem-open-weight-license, con restricciones comerciales que deben revisarse antes de usar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con encoder de vision y capa MTP; familia mistral_large5 |
| Parametros totales | 95B (segun identificador; recuento no verificado) |
| Parametros activos | 7B (segun identificador A7B; recuento no verificado) |
| Longitud de contexto | no disponible (el autor ha probado prompts de hasta 65.536 tokens) |
| Tipos de cuantizacion | oQ4e (4 bits, grupos de 64; excepciones a 8 bits), MXFP4 nativo en expertos enrutados (grupos de 32), BF16 en vision y proyector |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors en formato MLX (12 shards) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 28 bancos de 512 expertos enrutados; cada capa enrutada selecciona 10 expertos por token. Los expertos enrutados ocupan 47,916 GB y mantienen el formato MXFP4 original con grupos de 32, verificado byte a byte frente a la fuente. El resto de pesos de lenguaje (atencion, routers, expertos compartidos, capas densas y normalizacion) ocupan 3,655 GB. Los embeddings y la cabeza de salida son dos matrices separadas de 262.144 x 3.072 en grupos afines de 8 bits (1,711 GB).

La capa borrador de MTP incluye 41 tensores, con su propio banco de 512 expertos enrutados, y una profundidad de borrador de tres segun la configuracion (1,815 GB). El encoder de vision tiene 30 capas transformer con parches de 14 x 14 pixeles en BF16 (3,274 GB) y el proyector de vision son cuatro tensores BF16 (0,065 GB). El total de archivos de ejecucion es de 58.472.941.045 bytes en 20 archivos.

Sobre el entrenamiento: el autor indica que OpenUncensored modifico 72 tensores en los bloques 8 a 35 del Mistral NemoChonk Nano Preview para reducir rechazos. La conversion se hizo sin aplicar una ablacion adicional. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion oQ4e se genero con el conjunto de calibracion `oqe_code_multilingual`, recogiendo estadisticas de activacion de 128 secuencias de 512 tokens.

## Capacidades

- Generacion de texto conversacional en un pipeline image-text-to-text.
- Comprension de imagenes mediante encoder de vision de 30 capas y proyector BF16.
- Razonamiento multi-paso y generacion de codigo (el autor reporta pruebas con prompts de codigo Python).
- Multi-token prediction (MTP) nativo con capa borrador incluida, activable como "Lightning MTP", con tasas de aceptacion del 70,4% al 88,0% en las pruebas publicadas.
- Capacidades multilingues: el conjunto de calibracion se denomina `oqe_code_multilingual`, pero no se detallan los idiomas soportados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo "uncensored": la variante base reduce rechazos mediante la modificacion de 72 tensores en los bloques 8 a 35.

## Casos de uso

- Asistente de codigo local en Mac: el modelo alcanza 130,8-153,8 tokens/s de decodificacion en un M5 Ultra con 256 GiB de memoria unificada, lo que permite usarlo como asistente interactivo de programacion en Python sin depender de la nube.
- Analisis de imagenes con descripcion textual: el paquete incluye encoder de vision BF16 y proyector, por lo que puede procesar imagenes y generar texto asociado en pipelines image-text-to-text.
- Procesamiento de documentos largos: el autor ha probado prompts de hasta 65.536 tokens con prefill de 4.519 tok/s y primer token en 14,50 s, adecuado para resumen o extraccion sobre documentos extensos.
- Generacion acelerada con decodificacion especulativa: la capa MTP incluida permite activar Lightning MTP y obtener aceptacion de borradores del 70-88%, util en entornos donde la latencia de decodificacion es critica.
- Investigacion sobre alineacion y censura: al ser una variante "uncensored" derivada de Mistral NemoChonk Nano Preview, sirve para estudiar el efecto de modificar 72 tensores en bloques 8-35 sobre la tasa de rechazos.
- Despliegue local en Apple silicon para prototipado: con oMLX 0.8.9 y el motor MLX VLM se carga directamente desde el directorio de modelos, sin necesidad de parches ZeroPruned.
- Evaluacion comparativa de cuantizaciones: el repo documenta el ahorro de 4,854 GB frente a los cuatro shards originales (63,29 GB a 58,44 GB), util como referencia para estudiar el impacto de oQ4e en un MoE de 95B.

## Benchmarks y rendimiento

El autor publica resultados del benchmark "Code (Python)" de una sola peticion en un M5 Ultra con 64 nucleos GPU y 256 GiB de memoria unificada, con modelo caliente, Lightning MTP activado y sin tokens de prompt en cache. Cada fila es una ejecucion de 128 tokens generados.

| Tokens de prompt | Prefill (tok/s) | Decodificacion (tok/s) | Primer token | Memoria pico | Aceptacion de borrador |
|---:|---:|---:|---:|---:|---:|
| 8.192 | 4.547,6 | 131,7 | 1,80 s | 58,3 GiB | 79,0% |
| 16.384 | 4.642,1 | 141,0 | 3,53 s | 58,2 GiB | 73,8% |
| 32.768 | 4.621,4 | 130,8 | 7,09 s | 58,4 GiB | 70,4% |
| 65.536 | 4.519,2 | 153,8 | 14,50 s | 58,8 GiB | 88,0% |

En el caso de 65.536 tokens se aceptaron 66 de 75 tokens borrador propuestos. El autor advierte que la aceptacion varia con el texto y que los resultados miden throughput de texto, no calidad de respuestas ni comprension de imagenes. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el autor reporta un pico de 58,2-58,8 GiB de asignacion en memoria unificada durante las pruebas, con los pesos ocupando 58,47 GB en disco. Es necesario dejar margen para macOS, otras aplicaciones y contextos mayores.
- GPU recomendadas: Apple silicon con memoria unificada amplia; el autor uso un M5 Ultra con 64 nucleos GPU y 256 GiB. No se dispone de datos para GPUs NVIDIA (A100, H100, RTX 4090) porque el formato MLX es especifico de Apple silicon.
- Cabe en GPU de consumo: no se dispone de informacion para GPUs de consumo; en Apple silicon requiere equipos con al menos ~64 GiB de memoria unificada para el pico medido de 58,8 GiB.
- Opciones de despliegue: oMLX 0.8.9 con motor MLX VLM (metodo documentado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: prefill de 4.519-4.642 tok/s; decodificacion de 130,8-153,8 tok/s; primer token entre 1,80 s (8.192 tokens) y 14,50 s (65.536 tokens), todo medido en M5 Ultra con Lightning MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ4e-Vision-MTP (este) | 95B totales / 7B activos (segun identificador) | no disponible | 130,8-153,8 tok/s decodificacion en M5 Ultra (datos del autor) | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos (segun identificador) | no disponible | no disponible | no disponible | Hugging Face, 4 shards nativos (63,29 GB) |
| Mistral NemoChonk Nano Preview (mistralai/NemoChonk-Nano-95B-A7B-Preview) | 95B totales / 7B activos (segun identificador) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La variante "uncensored" reduce rechazos mediante la modificacion de 72 tensores en los bloques 8 a 35; esto puede aumentar la probabilidad de generar contenido inapropiado o no filtrado y debe evaluarse antes de exponerlo a usuarios finales.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad de respuestas; los benchmarks del autor solo miden throughput de texto.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto oficial.
- El recuento de parametros (95B totales, 7B activos) procede del identificador y no esta verificado, segun la propia ficha de Hugging Face.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y contiene restricciones; es obligatorio revisar LICENSE.md antes de cualquier uso comercial.
- El formato MLX es especifico de Apple silicon; no es directamente desplegable en GPUs NVIDIA sin reconversion.
- El pico de memoria de 58,8 GiB deja poco margen en equipos de 64 GiB de memoria unificada si se amplia el contexto o se ejecutan otras aplicaciones.
- La aceptacion de borradores MTP varia con el texto (70,4%-88,0% en las pruebas); no debe asumirse que prompts mas largos impliquen mayor velocidad.
- El autor indica que los resultados miden throughput de texto y no comprension de imagenes, pese a que el pipeline es image-text-to-text.

## Enlaces

- Hugging Face: https://huggingface.co/pastashrimps/NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ4e-Vision-MTP
- Archivos del modelo: https://huggingface.co/pastashrimps/NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ4e-Vision-MTP/tree/main
- Checksums: https://huggingface.co/pastashrimps/NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ4e-Vision-MTP/blob/main/SHA256SUMS
- Configuracion: https://huggingface.co/pastashrimps/NemoChonk-Nano-95B-A7B-Uncensored-MLX-oQ4e-Vision-MTP/blob/main/config.json
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Revision fijada del modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/tree/e8f8f8e19d6f05dd78541d4a5ab81e3bfd7517fb
- Mistral NemoChonk Nano Preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Benchmark 8.192 tokens: https://omlx.ai/benchmarks/performance/vtpso6cl
- Benchmark 16.384 tokens: https://omlx.ai/benchmarks/performance/05dia5to
- Benchmark 32.768 tokens: https://omlx.ai/benchmarks/performance/g9atkr2u
- Benchmark 65.536 tokens: https://omlx.ai/benchmarks/performance/y9lic2au
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
