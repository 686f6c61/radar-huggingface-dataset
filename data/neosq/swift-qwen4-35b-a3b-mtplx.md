# NeosQ/Swift-Qwen4-35B-A3B-MTPLX

## Resumen

Swift-Qwen4-35B-A3B-MTPLX es un paquete de cuantizacion mixta en formato MLX publicado por NeosQ, derivado del modelo base ukisai/Swift-Qwen4-35B-A3B, una variante de Qwen4-35B-A3B con ajuste fino orientado a razonamiento eficiente ("Swift"). El modelo conserva la arquitectura MoE del original (35B parametros totales, con aproximadamente 3B activos segun la nomenclatura A3B) e incorpora soporte nativo de decodificacion especulativa mediante cabezas MTP (multi-token prediction) y una tabla n-gram de 20B en SSD.

El paquete se distribuye en dos variantes de cuantizacion: Optimized-Quality (cuerpo en 8-bit g64, 49 GiB de descarga, unos 38,5 GB residentes) y Optimized-Speed (expertos en 4-bit g32, atencion en 8-bit, 35 GiB de descarga, unos 24,0 GB residentes). Ambas mantienen el torre de vision en BF16 (333 tensores) y la tabla n-gram en 4-bit g32, y estan pensadas para ejecutarse en Apple Silicon mediante la libreria mtplx 3.0.1 o superior.

Su relevancia actual radica en que demuestra decodificacion especulativa nativa con MTP sobre macOS, alcanzando hasta 171,8 tok/s en generacion de codigo con la variante Speed (2,32x frente a desactivar MTP) en un MacBook Pro M5 Max de 128 GB, con contexto declarado de 1M tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con torre de vision BF16 y cabezas MTP nativas |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 1M tokens (declarado en la model card y verificado en carga con MTPLX 3.0.1) |
| Tipos de cuantizacion | Optimized-Quality: 8-bit g64 cuerpo + 8-bit MTP; Optimized-Speed: 4-bit g32 expertos + 8-bit atencion + 4-bit MTP; tabla n-gram 4-bit g32; vision tower y parametros sensibles en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX, libreria mtplx) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token. Sobre esa base, el autor del modelo base (ukisai) aplico un ajuste fino de "pensamiento eficiente" (Swift), que modifica el comportamiento de razonamiento pero no elimina los mecanismos de rechazo del modelo original. El paquete MTPLX anade cabezas MTP nativas para decodificacion especulativa, un torre de vision completo en BF16 (333 tensores) y una tabla n-gram de 20B tokens almacenada en SSD con lectura en streaming.

La cuantizacion se realizo con recetas mixtas: la variante Quality usa 8-bit con grupo de 64 para el cuerpo y 8-bit para la cabeza MTP; la variante Speed usa 4-bit con grupo de 32 para los expertos, 8-bit para capas de atencion sensibles y 4-bit para la cabeza MTP. Los parametros de hiperconexion, normalizacion, recurrencia y convolucion GDN, asi como el torre de vision, se mantienen en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el ajuste fino.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (desactivado, por defecto y maximo).
- Generacion de codigo, con tasas de aceptacion de borradores especulativos superiores al 90% en escenarios de codigo.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al torre de vision BF16.
- Decodificacion especulativa nativa mediante cabezas MTP con profundidades D1, D2 y D3.
- Contexto largo de hasta 1M tokens.
- Compatibilidad con API OpenAI y Anthropic a traves de `mtplx serve`.
- Soporte multilingue: no disponible (la model card no detalla idiomas; el modelo base es de la familia Qwen, pero no se confirma en la informacion proporcionada).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo asistida en local sobre macOS: la variante Speed con profundidad D2 alcanza 171,8 tok/s en escenarios de codigo con MTP activo, lo que la hace adecuada para autocompletado y generacion de funciones en entornos de desarrollo sin conexion a la nube.
- Razonamiento con modo de pensamiento controlable: el modelo permite alternar entre pensamiento desactivado, por defecto y maximo, util para tareas de analisis donde se quiere equilibrar latencia y profundidad de razonamiento.
- Procesamiento de documentos con imagenes: el torre de vision BF16 permite tareas image-text-to-text como extraccion de informacion de capturas, diagramas o documentos escaneados.
- Analisis de contexto largo: con 1M tokens de ventana, el modelo puede procesar repositorios completos, libros tecnicos o historiales extensos en una sola pasada.
- Servicio local con API compatible OpenAI/Anthropic: `mtplx serve` expone un endpoint en `http://127.0.0.1:8000` que permite integrar el modelo en aplicaciones existentes sin cambiar el cliente.
- Evaluacion de decodificacion especulativa en investigacion: el paquete incluye datos de aceptacion de borradores por profundidad y escenario, util para estudiar el rendimiento de MTP en Apple Silicon.
- Prototipado de asistentes de razonamiento en Mac: la variante Quality con D1/D2 ofrece mayor precision con 98,8 a 100,8 tok/s en texto largo, adecuada para tareas donde prima la calidad sobre la velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si incluye mediciones de velocidad de decodificacion en un MacBook Pro M5 Max de 128 GB con macOS 27.2.1, perfil `turbo`, tabla n-gram en SSD y limite de 768 tokens:

| Variante | Escenario | Pensamiento | Sin MTP | Mejor con MTP | Profundidad | Aceleracion |
|---|---|---|---:|---:|---|---:|
| Speed | Texto largo | Off | 79,3 | 153,8 | D2 | 1,94x |
| Speed | Texto largo | Default | 69,6 | 120,8 | D2 | 1,74x |
| Speed | Codigo | Off | 74,2 | 171,8 | D2 | 2,32x |
| Speed | Codigo | Default | 75,0 | 158,1 | D2 | 2,11x |
| Quality | Texto largo | Off | 65,8 | 100,8 | D2 | 1,53x |
| Quality | Codigo | Off | 65,0 | 164,4 | D3 | 2,53x |
| Quality | Codigo | Default | 68,1 | 129,7 | D2 | 1,91x |

Tasas de aceptacion de borradores destacadas (Speed, codigo): 91% en D1, 93% en D2 y 92% en D3 con pensamiento desactivado; 94% en D1 y D2 con pensamiento por defecto. En texto largo las tasas bajan al 66-73%. La variante Speed es aproximadamente un 25-40% mas rapida que Quality en la misma configuracion.

## Requisitos de hardware

- Optimized-Speed: unos 24,0 GB de pesos residentes, 48 GB+ de memoria recomendada; descarga de 35 GiB.
- Optimized-Quality: unos 38,5 GB de pesos residentes, 64 GB+ de memoria recomendada; descarga de 49 GiB.
- Plataforma objetivo: Apple Silicon (macOS) con la libreria mtplx 3.0.1 o superior. Las mediciones se realizaron en un MacBook Pro M5 Max de 128 GB.
- No se proporcionan datos de despliegue en GPU NVIDIA (vLLM, TGI) ni en llama.cpp u Ollama; el formato es MLX y la libreria especifica es mtplx.
- Latencia y throughput medidos: hasta 171,8 tok/s (Speed, codigo, D2) y 164,4 tok/s (Quality, codigo, D3) en el hardware de referencia.
- `mtplx serve` descarga por defecto un DFlash2 block drafter de unos 769 MB; puede omitirse con `--no-drafter`.
- Los pesos estan en subdirectorios (`Optimized-Speed/` y `Optimized-Quality/`); es necesario descargar el subdirectorio y apuntar a la ruta local, ya que el repositorio raiz no contiene `config.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-MTPLX (este) | 35B totales / ~3B activos | 1M | Apache 2.0 | Hugging Face, formato MLX | Cuantizacion mixta con MTP nativo para Apple Silicon |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache 2.0 (segun modelo base) | Hugging Face | Modelo base sin cuantizar; origen del ajuste fino Swift |
| NeosQ/Qwen4-35B-A3B-Uncensored-MTPLX | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face | Misma receta de cuantizacion MTPLX pero sobre una variante sin censura |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos provienen de un ajuste fino de pensamiento eficiente (Swift); el comportamiento de rechazo del modelo base no se ha eliminado, por lo que deben respetarse las restricciones de uso del modelo original.
- El contrato de ejecucion esta marcado como no verificado (`verified_on` vacio, `exactness_baseline = pending_full_load`); no existe sello de verificacion oficial.
- La cuantizacion puede alterar el comportamiento de rechazo y de razonamiento del modelo fuente; se recomienda evaluacion propia antes de uso en produccion.
- Las mediciones de velocidad provienen de un unico equipo (MacBook Pro M5 Max de 128 GB) con prompts cortos de 40-60 tokens; no deben extrapolarse a otros Mac ni a contextos largos, entradas de vision o procesamiento por lotes concurrente, que no se cubrieron.
- El limite de 768 tokens usado en las pruebas trunca algunas salidas en modo de pensamiento maximo; las cifras solo comparan velocidad, no calidad.
- Los pesos estan en subdirectorios y el repositorio raiz no tiene `config.json`; `mtplx serve --model <repo-id>` devuelve 404 si no se descarga primero el subdirectorio.
- `mtplx serve` descarga por defecto un DFlash2 block drafter de unos 769 MB; debe usarse `--no-drafter` si no se desea.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni riesgos de alucinacion especificos de esta variante.
- Requiere Apple Silicon y macOS; no hay soporte documentado para GPU NVIDIA ni para formatos GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeosQ/Swift-Qwen4-35B-A3B-MTPLX
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante relacionada con la misma receta: https://huggingface.co/NeosQ/Qwen4-35B-A3B-Uncensored-MTPLX
- README en ingles: ./README.en.md (dentro del repositorio)
- Subdirectorios de cuantizacion: ./Optimized-Quality y ./Optimized-Speed (dentro del repositorio)
