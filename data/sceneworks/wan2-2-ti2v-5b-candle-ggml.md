# SceneWorks/wan2.2-ti2v-5b-candle-ggml

## Resumen

SceneWorks/wan2.2-ti2v-5b-candle-ggml es una distribucion cuantizada del modelo de difusion Wan2.2-TI2V-5B, publicada por SceneWorks. Se trata de una conversion de los pesos del transformer de Wan-AI/Wan2.2-TI2V-5B-Diffusers a formatos GGML (Q4_1 y Q8_0) para su uso nativo con la libreria Candle, el framework de inferencia en Rust del ecosistema Hugging Face. El modelo base es un generador texto-a-video (TI2V: text/image-to-video) de 5 mil millones de parametros.

La relevancia de este repositorio es de infraestructura mas que de modelado: ofrece pesos ya cuantizados y listos para ejecutarse con Candle en Windows y Linux, evitando al usuario tener que realizar la conversion desde safetensors. El tier q4 se convierte sin perdida desde el tier MLX q4 del mismo autor, mientras que el tier q8 se cuantiza a Q8_0 directamente desde los pesos bf16. La model card indica que macOS debe usar los tiers MLX en lugar de estos.

El repositorio ocupa 22,7 GB e incluye el transformer cuantizado junto con el text_encoder y el VAE en precision densa. No se publican datos sobre contexto, idiomas soportados ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (modelo base Wan2.2-TI2V-5B, texto/imagen a video) |
| Parametros totales | 5B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_1 (tier q4, convertido sin perdida desde MLX q4) y Q8_0 (tier q8, desde bf16); text_encoder y VAE en precision densa |
| Idiomas soportados | no disponible |
| Licencia | other (ver fichero LICENSE dentro de cada carpeta de tier; mismos terminos que el repositorio de origen) |
| Formato de pesos | safetensors y GGML por bloques (un U8 `{base}.weight` de forma [out, in/32, block_bytes] por capa lineal cuantizada); config.json con `quantization: {bits, storage: ggml}` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: redistribuye los pesos del transformer de Wan-AI/Wan2.2-TI2V-5B-Diffusers (commit b8fff7315c768468a5333511427288870b2e9635) en dos tiers cuantizados. El tier q4 se obtiene por conversion sin perdida desde el tier MLX q4 de SceneWorks/wan2.2-ti2v-5b-candle (commit 9b173dc8660334a87a11e67de58939afe68f8cb2), y el tier q8 se cuantiza a Q8_0 desde los pesos bf16 del transformer. Cada capa lineal cuantizada se almacena como un unico tensor U8 con forma [out, in/32, block_bytes].

La herramienta de conversion es candle_gen::ggml_tier, del repositorio SceneWorks/inference. El text_encoder y el VAE se mantienen en precision densa (no cuantizados). No se detallan en la informacion disponible los datos de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto e imagen (TI2V), heredada del modelo base Wan2.2-TI2V-5B.
- Inferencia nativa con Candle (Rust) en Windows y Linux.
- Dos niveles de cuantizacion para ajustar calidad y requisitos de memoria (q4 y q8).
- Ejecucion con pesos GGML por bloques, compatible con el pipeline de SceneWorks.
- Capacidades multilingues: no disponible.
- Soporte de tool calling, agentes o thinking mode: no aplicable (modelo generativo de video, no de lenguaje).

## Casos de uso

- Generacion de clips de video desde prompts de texto en estaciones de trabajo Windows o Linux: el tier q4 reduce la huella de memoria respecto a bf16, lo que permite ejecutar el modelo en equipos con menos VRAM.
- Prototipado de pipelines de video generativo en Rust: la integracion nativa con Candle permite incorporar el modelo a aplicaciones sin depender de Python.
- Animacion de imagenes fijas (image-to-video): util para dar movimiento a ilustraciones o fotografias en flujos de preproduccion.
- Pruebas de concepto en entornos con GPU de gama alta pero sin soporte CUDA/PyTorch: el formato GGML y Candle amplian las plataformas de ejecucion.
- Evaluacion comparativa de calidad entre q4 y q8: el repositorio ofrece ambos tiers, lo que facilita medir el impacto de la cuantizacion en la fidelidad del video generado.
- Despliegue en servidores Linux con requisitos de licencia heredados del modelo base: al mantener los mismos terminos que el repositorio de origen, encaja en flujos que ya cumplen esa licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 22,7 GB e incluye transformer cuantizado mas text_encoder y VAE densos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del repositorio sugiere que el tier q4 es la opcion mas viable en equipos con memoria limitada.
- Opciones de despliegue: Candle (libreria nativa), con pesos GGML por bloques; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota de plataforma: Windows y Linux usan estos tiers; macOS debe usar los tiers MLX del repositorio SceneWorks/wan2.2-ti2v-5b-candle.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SceneWorks/wan2.2-ti2v-5b-candle-ggml | 5B | no disponible | GGML (q4/q8) + safetensors | other | Hugging Face |
| SceneWorks/wan2.2-ti2v-5b-candle | 5B | no disponible | MLX (tiers q4 y otros) | other | Hugging Face |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers | 5B | no disponible | safetensors (bf16) | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": es imprescindible revisar el fichero LICENSE de cada carpeta de tier antes de cualquier uso comercial; los terminos son los del repositorio de origen.
- Solo cubre Windows y Linux; en macOS hay que usar los tiers MLX, no estos pesos.
- El tier q4 puede degradar la calidad del video generado frente a bf16 o q8; no se publican metricas de esa degradacion.
- El text_encoder y el VAE no estan cuantizados, por lo que el ahorro de memoria es parcial.
- No hay informacion sobre sesgos, riesgo de alucinacion visual, idiomas soportados ni limites de contexto.
- Modelo de generacion de video: no es adecuado para tareas de texto, codigo o razonamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/SceneWorks/wan2.2-ti2v-5b-candle-ggml
- Repositorio de tiers MLX del mismo autor: https://huggingface.co/SceneWorks/wan2.2-ti2v-5b-candle
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Herramienta de conversion (SceneWorks/inference): no disponible como enlace directo en la informacion proporcionada
