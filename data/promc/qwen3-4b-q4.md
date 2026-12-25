# promc/qwen3-4b-q4

## Resumen

`promc/qwen3-4b-q4` es una distribucion de pesos cuantizada en INT4 de Qwen3-4B, el modelo de lenguaje denso de 4.000 millones de parametros desarrollado por el equipo Qwen de Alibaba. El autor, promc, parte del checkpoint oficial de Qwen3-4B (revision `1cfa9a7208912126459214e8b04321603b3df60c`) en BF16 y aplica una cuantizacion asimetrica por grupos de 128 canales de entrada, manteniendo embeddings y normalizacion en FP16.

La particularidad de esta release es su serializacion modular: los pesos se reparten en ficheros separados por bloques de capas (`layers-01-09`, `layers-10-18`, ..., `layers-36-36`), lo que permite descargas parciales de entre 2,2 y 2,7 GB segun la capacidad que se quiera habilitar. El autor declara compatibilidad con WebGPU para acondicionamiento de texto de FLUX.2 Klein 4B, y deja pendientes de validacion en runtime el acondicionamiento de Z-Image y la generacion autoregresiva completa.

Es relevante porque demuestra una via de compresion de Qwen3-4B independiente del motor de inferencia y no basada en GPTQ ni AWQ, pensada para escenarios donde se necesita reutilizar partes del modelo (por ejemplo, estados ocultos intermedios para modelos de difusion) sin cargar el checkpoint completo. Con 51 descargas y creado el 22 de diciembre de 2026, es un artefacto muy reciente y poco validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), subyacente a Qwen/Qwen3-4B |
| Parametros totales | 4,0 mil millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 asimetrica min/max por grupos de 128 canales (U8 empaquetado, escalas F16, zeros U8); embeddings y normalizacion en FP16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors modular (embedding, 5 grupos de capas, output, config/tokenizer JSON y manifest.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3-4B: un transformer denso de 36 capas (los ficheros cubren las capas 1 a 36) con embeddings atados a la proyeccion de salida. El autor no documenta cambios estructurales, solo de serializacion y precision numerica. Cada matriz lineal `[N, K]` se cuantiza de forma independiente en grupos de 128 canales de entrada, con tres tensores por parametro: `weights` (U8, shape `[N, K/128, 64]`, dos valores de 4 bits por byte con el nibble bajo primero), `scales` (F16, `[N, K/128]`) y `zeros` (U8, `[N, K/256]`, mismo empaquetado entre grupos adyacentes). La des-cuantizacion es `w = (q - zero) * scale`.

No se aporta informacion sobre composicion del dataset de entrenamiento, numero de tokens, ni si el modelo base paso por RLHF o DPO; esos datos corresponden al informe tecnico de Qwen3, no a esta ficha. La innovacion tecnica destacable es la segmentacion por bloques de capas con un `manifest.json` que declara tamanos, hashes SHA-256, procedencia y dependencias de capacidad: las capas 1-27 (2,205 GB) sirven para el acondicionamiento de FLUX.2 Klein 4B via estados ocultos tras las capas 9, 18 y 27; las capas 1-35 (2,625 GB) para Z-Image; y 1-36 mas la normalizacion final (2,677 GB) para generacion completa. La conversion se reproduce con `scripts/export_q4.py` en Python 3.12, PyTorch 2.13.0+cu130, Safetensors 0.8.0 y huggingface_hub 1.33.0, con salida CPU no verificada byte a byte.

## Capacidades

- Generacion de texto autoregresiva: capacidad prevista para el modelo completo (capas 1-36 mas `output.safetensors`), con validacion en runtime pendiente segun la model card.
- Acondicionamiento de texto para difusion: proporciona estados ocultos raw tras las capas 9, 18 y 27 para FLUX.2 Klein 4B, probado de forma nativa en WebGPU.
- Acondicionamiento para Z-Image: requiere un adaptador especifico de prompt y estados ocultos; runtime pendiente de validacion.
- Descarga parcial: carga selectiva de bloques de capas compartiendo embedding y tokenizer.
- Independencia de runtime: el formato no depende de vLLM, llama.cpp ni de un layout de tiles hardware-especifico.
- Capacidades heredadas de Qwen3-4B (razonamiento, codigo, matematicas, tool calling, multilingue): no documentadas explicitamente en esta model card y, por tanto, no verificadas para estos pesos.
- No incluye transformer de difusion ni VAE.

## Casos de uso

- Acondicionamiento de texto en pipelines FLUX.2 Klein 4B: cargando solo las capas 1-27 (2,205 GB) mas embeddings, se obtienen los estados ocultos intermedios en un navegador con WebGPU, evitando descargar el modelo completo.
- Despliegue frontend en WebGPU: el formato de safetensors con cuantizacion explicita y sin layout especifico permite ejecutar el modelo en navegador, util en asistentes client-side donde no se quiere backend propio.
- Integracion en entornos con memoria limite: los 2,7 GB del repo completo frente al checkpoint BF16 original reducen sustancialmente la huella en disco y RAM, adecuado para contenedores pequenos o equipos de desarrollo modestos.
- Reutilizacion de estados ocultos para tareas multimodales emergentes: el reparto por capas 9/18/27 facilita experimentar con modelos de difusion o adaptadores que consumen representaciones intermedias.
- Generacion de texto embebida en aplicaciones de escritorio: con un runtime autoregresivo compatible y la proyeccion de salida atada, puede servir para resumenes o clasificacion local sin GPU dedicada, siempre que se valide la calidad frente al BF16.
- Investigacion en tecnicas de cuantizacion: al ser una cuantizacion min/max asimetrica independiente de GPTQ/AWQ, sirve como referencia para estudiar el impacto numerico frente al checkpoint original.
- Descarga incremental en CI: el `manifest.json` con hashes SHA-256 permite verificar integridad y descargar solo los bloques necesarios en pipelines de testing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la calificacion numerica y visual frente al checkpoint BF16 original sigue en curso y no aporta metricas de MMLU, HumanEval, GSM8K ni perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo completo ocupa 2,677 GB, por lo que en FP16 de activaciones y KV cache el pico real dependera del runtime y de la longitud de contexto.
- La carga parcial de FLUX.2 (capas 1-27) requiere unos 2,205 GB de pesos.
- GPU recomendadas: no documentadas por el autor; al estar orientado a WebGPU, apunta a GPUs de consumo con soporte WebGPU (serie RTX, Apple Silicon, integradas modernas).
- Cabe en GPU de consumo: previsiblemente si, para cuantizacion INT4 de 4B, aunque no hay mediciones publicadas en la model card.
- Opciones de despliegue: no es un checkpoint cargable directamente con Transformers, ni proporciona integracion con vLLM, llama.cpp, Ollama o TGI. Requiere un runtime compatible con este formato modular y des-cuantizacion propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| promc/qwen3-4b-q4 | 4B | No disponible | INT4 modular safetensors | Apache 2.0 | Release experimental, runtime parcialmente validado |
| Qwen/Qwen3-4B | 4B | No disponible en esta ficha | BF16 | Apache 2.0 | Checkpoint oficial y ampliamente soportado |
| Qwen3-4B-GGUF (comunidad) | 4B | No disponible en esta ficha | GGUF Q4/Q5/Q8 | Apache 2.0 | Compatible con llama.cpp y Ollama |

## Limitaciones y advertencias

- No es un checkpoint estandar cargable por Transformers ni un motor de inferencia: exige un runtime que implemente la des-cuantizacion descrita (`weights`/`scales`/`zeros`).
- La generacion de lenguaje completa y el acondicionamiento de Z-Image estan declarados como capacidades previstas, no validadas en runtime.
- La compatibilidad WebGPU no implica optimizacion de pesos para WebGPU.
- La salida de la conversion en CPU no se ha verificado byte a byte; los hashes serializados pueden variar con versiones de librerias y aritmetica del dispositivo.
- Calidad numerica y visual frente al checkpoint BF16 sin cualificar todavia.
- No incluye transformer de difusion ni VAE.
- Metodologia de cuantizacion min/max asimetrica sin calibrar con GPTQ/AWQ: puede degradar tareas sensibles (matematicas, codigo) respecto al original.
- Licencia Apache 2.0 permite uso comercial, pero hereda las limitaciones y sesgos del modelo Qwen3-4B, que no se detallan en esta card.
- Muy poca adopcion (51 descargas, 0 likes) y publicacion muy reciente: sin evidencia comunitaria de estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/promc/qwen3-4b-q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Script de exportacion referenciado: `scripts/export_q4.py` dentro del repositorio del modelo
- Manifiesto de ficheros y checksums: `manifest.json` dentro del repositorio del modelo
