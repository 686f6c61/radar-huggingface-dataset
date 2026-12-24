# paulccg/NemoChonk-Nano-95B-A7B-Preview-mmproj-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-mmproj-GGUF es un archivo de proyección multimodal (mmproj) en formato GGUF para llama.cpp, derivado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario paulccg como conversión independiente y experimental: contiene únicamente el codificador de imagen (vision encoder) y el proyector necesarios para que llama.cpp pueda procesar imágenes junto a un archivo de texto GGUF del mismo modelo base. No es un modelo autónomo: no puede responder preguntas por sí solo y requiere emparejarse con los pesos de lenguaje.

El archivo ocupa 1.073.666.624 bytes (algo menos de 1 GiB) y está cuantizado con una mezcla de formatos (91 matrices Q4_K, 99 Q5_K y 22 IQ4_XS; las dos matrices de proyección finales en Q5_K) para reducir el consumo de memoria frente a las alternativas Q8_0 y BF16 publicadas por ggml-org y Unsloth. Con un límite de 256 tokens por imagen, llama.cpp planifica 1.122 MiB de memoria CPU adicional, frente a 1.841 MiB de Q8_0 y 3.317 MiB de BF16.

Su relevancia es práctica: permite ejecutar visión local en equipos con poca memoria dentro del ecosistema llama.cpp, a cambio de una pérdida medible de fidelidad en los vectores de imagen (similitud coseno media de 0,96183 frente a BF16 en 28 imágenes de prueba).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagen y proyector multimodal (mmproj) para llama.cpp; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (el nombre del modelo base indica 95B, dato no verificado; el repo ocupa 1,1 GB) |
| Parametros activos | No disponible (el nombre del modelo base indica A7B, dato no verificado) |
| Longitud de contexto | No disponible para el mmproj; el ejemplo de ejecución usa 4096 tokens de contexto de texto |
| Tipos de cuantizacion | Mezcla Q4_K, Q5_K e IQ4_XS (91 Q4_K, 99 Q5_K, 22 IQ4_XS); proyecciones finales en Q5_K; 65 tensores F32 sin cambios |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (mmproj), compatible con llama.cpp |

## Arquitectura y entrenamiento

El archivo contiene el codificador de imagen y el proyector del modelo base, empaquetados como mmproj para llama.cpp. La conversión parte del archivo BF16 de visión de Unsloth. Para elegir los formatos de cuantización se usaron ocho imágenes de calibración que aportaron estadísticas de canales de entrada; se puntuaron cinco codificaciones sobre 192 filas por matriz y se seleccionaron los formatos bajo un presupuesto de 1 GiB. El resultado mezcla 91 matrices Q4_K, 99 Q5_K y 22 IQ4_XS, con ambas matrices de proyección final en Q5_K.

La verificación se hizo con un decodificador independiente que comprobó los 1.651.507.200 pesos convertidos; los 65 tensores F32 permanecieron idénticos byte a byte. No hay información sobre el entrenamiento del modelo base (datos, tokens, RLHF/DPO) en la información disponible.

## Capacidades

- Extracción de características de imagen (pipeline declarado: image-feature-extraction) para su uso con llama.cpp.
- Procesamiento multimodal imagen-texto cuando se combina con los pesos de lenguaje del modelo base; el mmproj por sí solo no responde preguntas.
- Límite de tokens por imagen configurable (ejemplo con 256 tokens; el límite por defecto permite 2.116 patches).
- Compatibilidad con llama-server de llama.cpp (versión b13638 en las pruebas) mediante la opción `--mmproj`.
- Soporte multilingüe, tool calling, agentes o modo de razonamiento: no disponible en la información proporcionada (dependerían del modelo de texto).

## Casos de uso

- Análisis de gráficos y diagramas en local: con un límite de 256 tokens por imagen, el mmproj procesa ChartQA y similares usando 1.122 MiB de memoria CPU, adecuado para equipos con RAM limitada.
- Asistente de visión en portátil o estación de trabajo sin GPU dedicada: la ejecución de ejemplo usa `-ngl 0` (sin offload a GPU) y Flash Attention en CPU, pensada para entornos con poca VRAM.
- OCR y extracción de información de documentos escaneados: el codificador convierte la imagen en vectores que el modelo de texto interpreta; útil en pipelines locales de digitalización.
- Clasificación y búsqueda de imágenes: el pipeline image-feature-extraction permite generar vectores para indexar o comparar imágenes.
- Prototipado de aplicaciones multimodales con llama.cpp: permite probar el flujo imagen-texto con un archivo de menos de 1 GiB antes de comprometer más memoria con Q8_0 o BF16.
- Despliegue en contenedores o entornos con cuota de memoria estricta: el ahorro de 719 MiB frente a Q8_0 y 2.195 MiB frente a BF16 facilita encajar el componente de visión en presupuestos ajustados.
- Evaluación comparativa de cuantizaciones: el repositorio incluye los datos de similitud coseno por imagen (features.csv) para decidir entre Mixed y Q8_0 según la memoria disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la información disponible. Sí hay una evaluación de fidelidad de los vectores de imagen frente a BF16 (6.590 vectores de patch por archivo, 3.072 valores por patch, límite de 256 tokens):

| Imagenes | Mixed mean cosine | Q8_0 mean cosine |
|---|---:|---:|
| 24 graficos ChartQA | 0,96090 | 0,98502 |
| 4 ejemplos de scikit-image | 0,96743 | 0,99114 |
| Todas (28) | 0,96183 | 0,98590 |

La similitud coseno mínima por imagen fue 0,92787 para Mixed y 0,95859 para Q8_0. El autor indica que no se han probado las respuestas generadas, solo la parte de visión.

## Requisitos de hardware

- Memoria adicional en CPU con límite de 256 tokens por imagen: 1.122 MiB (Mixed), 1.841 MiB (Q8_0), 3.317 MiB (BF16).
- Memoria adicional con el límite por defecto (2.116 patches): 1.836 MiB (Mixed), 2.555 MiB (Q8_0), 4.032 MiB (BF16).
- Descarga del archivo: 1.023,93 MiB (Mixed).
- GPU recomendadas: no disponible; el ejemplo de ejecución usa CPU con `-ngl 0` y `--no-mmproj-offload`.
- Cabe en equipos consumer: sí, en CPU, siempre que se reserve espacio para el modelo de texto, el contexto, el runtime y el sistema operativo.
- Opciones de despliegue: llama.cpp (b13638 en las pruebas), llama-server con `--mmproj`; vLLM, Ollama o TGI no están mencionados.
- Latencia y throughput: no medidos (el autor indica que no ha medido pico de RAM, VRAM ni velocidad).
- Nota: las cifras de memoria se planificaron con llama.cpp b13638 en Linux CPU con Flash Attention; el comando de ejemplo aún no se ha probado con los pesos completos de lenguaje.

## Comparativa con modelos similares

| Archivo mmproj | Descarga | 256 tokens/imagen | Limite por defecto |
|---|---:|---:|---:|
| Mixed (este repo) | 1.023,93 MiB | 1.122 MiB | 1.836 MiB |
| ggml-org Q8_0 | 1.742,54 MiB | 1.841 MiB | 2.555 MiB |
| Unsloth BF16 | 3.219,11 MiB | 3.317 MiB | 4.032 MiB |

Frente a Q8_0, este archivo ahorra 719 MiB con una similitud coseno media de 0,96183 frente a 0,98590; frente a BF16 ahorra 2.195 MiB. El autor recomienda Q8_0 si hay memoria suficiente, por su mayor fidelidad.

## Limitaciones y advertencias

- No es un modelo autónomo: sin los pesos de texto del modelo base no puede responder preguntas.
- La cuantización Mixed altera los vectores de imagen (coseno medio 0,96183 frente a BF16; mínimo 0,92787 en una imagen); no se han evaluado las respuestas generadas.
- Un límite de tokens por imagen menor puede perder detalle fino.
- La comparación de características incluye diferencias entre publicadores de los archivos.
- La licencia mistral-5-ecosystem-open-weight-license tiene secciones 2 y 3 que afectan a negocios de modelo como servicio, licenciatarios y afiliados con ingresos agregados superiores a 1.000 millones de dólares en 12 meses consecutivos, con excepciones; revisar antes de usar o redistribuir.
- El repositorio tiene 0 descargas y 0 likes, y el comando de ejemplo no se ha probado con los pesos completos de lenguaje.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponible (dependen del modelo base).
- El recuento de parámetros del nombre (95B-A7B) no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paulccg/NemoChonk-Nano-95B-A7B-Preview-mmproj-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0559a4da5683056bcc5547f0a2a18
- Archivo GGUF de visión: https://huggingface.co/paulccg/NemoChonk-Nano-95B-A7B-Preview-mmproj-GGUF/resolve/main/mmproj-NemoChonk-Nano-95B-A7B-Preview-Mixed-Q4_K_M.gguf?download=true
- Planificador de RAM: https://paul-cch.github.io/which-gguf/mistral-5-nano/?build=unsloth%2FUD-IQ2_XXS&ctx=4096&kv=f16&vision=7&cap=256#images
- ggml-org Q8_0: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/f3fb9c7ea5b4f026692ac12c81666e7692a6ed2b/mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf
- Unsloth BF16: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/230bd63684ec5070de38c6feecec8ce2767de429/mmproj-BF16.gguf
- Unsloth UD-IQ2_XXS: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/230bd63684ec5070de38c6feecec8ce2767de429/NemoChonk-Nano-95B-A7B-Preview-UD-IQ2_XXS.gguf
- llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Comprobador de plantilla de chat: https://huggingface.co/spaces/paulccg/mistral-5-nano-gguf-check
- Procedimiento de prueba: https://github.com/paul-cch/which-gguf/blob/5a72db9e27dc4f3935400b6e82441dcf11378512/tools/nemo/fit.md#compare-the-image-features
- Reconstrucción del archivo: https://github.com/paul-cch/which-gguf/blob/5a72db9e27dc4f3935400b6e82441dcf11378512/tools/nemo/fit.md
- Código fuente de la conversión: https://github.com/paul-cch/which-gguf/tree/5a72db9e27dc4f3935400b6e82441dcf11378512/tools/nemo
