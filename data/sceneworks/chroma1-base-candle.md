# SceneWorks/chroma1-base-candle

## Resumen

chroma1-base-candle es una conversión al formato nativo de Candle (framework de inferencia en Rust del ecosistema Hugging Face) del modelo de difusión SceneWorks/chroma1-base-mlx, que a su vez deriva de un modelo base de generación de imágenes. El repositorio publica "tiers" GGML cuantizados del transformer de difusión, pensados para ejecutarse con la librería `candle` en Windows y Linux, mientras que la versión MLX original queda reservada para macOS. Lo desarrolla SceneWorks y se publica bajo licencia "other", con los términos concretos recogidos en el fichero LICENSE de cada carpeta de tier.

El interés técnico del artefacto es doble. Por un lado, ofrece pesos en `safetensors` junto con bloques GGML (`gguf-blocks`) empaquetados como tensores U8 con forma `[out, in/32, block_bytes]`, una representación que permite cargar cuantizaciones Q4_1 y Q8_0 directamente en Candle sin depender de llama.cpp. Por otro, documenta explícitamente el origen de cada tier: q4 se convierte sin pérdida desde el tier q4 de MLX y q8 se cuantiza desde los pesos bf16, mientras que el text encoder y el VAE permanecen densos.

La información disponible es escasa: no hay pipeline declarado, ni idiomas, ni datos de benchmarks, ni métricas de rendimiento. El repositorio ocupa 25,4 GB y no registra descargas ni likes en el momento de la consulta. Esta ficha recoge únicamente lo que la model card y los metadatos permiten afirmar, marcando como "no disponible" todo lo demás.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (transformer de difusión cuantizado; text encoder y VAE densos); detalles de bloques no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo de generación de imágenes, no de texto) |
| Tipos de cuantización | Q4_1 (q4, convertido sin pérdida desde MLX q4) y Q8_0 (q8, desde bf16); text encoder y VAE en denso |
| Idiomas soportados | no disponible |
| Licencia | other (ver fichero LICENSE dentro de cada carpeta de tier; mismos términos que el repo origen) |
| Formato de pesos | safetensors, GGML blocks (tensores U8 con forma `[out, in/32, block_bytes]`), diffusers |

## Arquitectura y entrenamiento

El modelo es una conversión de pesos, no un entrenamiento nuevo. El transformer de difusión de SceneWorks/chroma1-base-mlx (commit e7330dda29d00ffdeeb719b28e92ee74cff0884c) se ha trasladado a dos tiers GGML: el tier q4 se obtiene por conversión sin pérdida desde el tier q4 de MLX y el tier q8 se cuantiza a Q8_0 partiendo de los pesos bf16. Cada capa lineal cuantizada se almacena como un único tensor U8 `{base}.weight` con forma `[out, in/32, block_bytes]`, y `config.json` declara `quantization: {bits, storage: ggml}`. El text encoder y el VAE se mantienen en precisión densa.

La herramienta de conversión es `candle_gen::ggml_tier`, del repositorio SceneWorks/inference. No se documentan en la información disponible ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo RLHF, DPO o cualquier otra fase de alineamiento. Tampoco se detalla el tipo de transformer de difusión (DiT, UNet u otra variante) ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de imágenes a partir de texto: es la función propia de un modelo de difusión base; el pipeline no está declarado en los metadatos, pero la presencia de text encoder y VAE densos junto al transformer cuantizado apunta a text-to-image.
- Inferencia nativa en Candle: los tiers están construidos para ejecutarse con la librería `candle` en Windows y Linux.
- Cuantización seleccionable: dos niveles, q4 (Q4_1) y q8 (Q8_0), para ajustar memoria y calidad.
- Compatibilidad de ecosistema: pesos en `safetensors` y configuración estilo `diffusers`, lo que facilita la integración con herramientas del ecosistema Hugging Face.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de imágenes en aplicaciones de escritorio para Windows y Linux: el tier q4 permite cargar el transformer cuantizado con Candle en equipos sin GPU de gran capacidad, reduciendo el peso del modelo respecto a bf16.
- Servicios de generación de imágenes autoalojados: el tier q8 ofrece una opción de mayor fidelidad para servidores con más memoria, manteniendo el text encoder y el VAE en denso para preservar la calidad de la codificación textual y la decodificación final.
- Integración en pipelines Rust: al ser nativo de Candle, encaja en servicios backend escritos en Rust sin necesidad de un runtime Python, lo que simplifica el despliegue y reduce la superficie de dependencias.
- Prototipado de productos creativos: la disponibilidad de dos niveles de cuantización permite empezar con q4 en estaciones de trabajo y subir a q8 en producción según los requisitos de calidad.
- Evaluación comparativa de cuantizaciones: el repositorio documenta el origen exacto de cada tier (conversión sin pérdida desde MLX q4 y cuantización desde bf16), lo que facilita medir el impacto de Q4_1 frente a Q8_0 en la calidad de imagen.
- Investigación sobre formatos GGML en difusión: los bloques `[out, in/32, block_bytes]` son un caso de estudio útil para quienes implementan carga de cuantizaciones GGML fuera de llama.cpp.
- Flujos multiplataforma: combinado con los tiers MLX del repo origen, permite cubrir macOS (MLX) y Windows/Linux (Candle) con una misma familia de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 25,4 GB e incluye varios tiers, por lo que la VRAM real depende del tier cargado y de si se mantienen text encoder y VAE en denso.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; el tier q4 es la opción más plausible para GPUs de consumo, pero no se aportan cifras de memoria.
- Opciones de despliegue: Candle (librería nativa del repo) en Windows y Linux; MLX en macOS mediante los tiers del repo origen; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia es "other" y los términos concretos están en el fichero LICENSE de cada carpeta de tier; es imprescindible revisarlos antes de cualquier uso comercial.
- No se declaran idiomas soportados, lo que impide garantizar cobertura multilingüe en los prompts.
- No hay benchmarks ni métricas de calidad publicadas; no se puede afirmar que el tier q4 preserve la calidad del bf16 más allá de que la conversión desde MLX q4 sea sin pérdida.
- El pipeline no está declarado en los metadatos, por lo que la integración con `diffusers` u otras librerías debe validarse manualmente.
- El repositorio no registra descargas ni likes, señal de que no ha sido validado por la comunidad.
- Al ser una conversión de pesos y no un modelo entrenado por el autor del repo, los sesgos y riesgos de alucinación visual heredan los del modelo base, sobre los que no se aporta información.
- El soporte se limita a Candle en Windows/Linux y MLX en macOS; no hay garantías para otros runtimes.
- El tamaño del repo (25,4 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SceneWorks/chroma1-base-candle
- Repo origen en MLX: https://huggingface.co/SceneWorks/chroma1-base-mlx
- Commit de referencia del repo origen: e7330dda29d00ffdeeb719b28e92ee74cff0884c
- Repositorio de inferencia del autor: SceneWorks/inference (sin URL directa en la información disponible)
- Paper, blog o demo: no disponibles en la información proporcionada.
