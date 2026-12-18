# RunningHub-Official/RH-H3-Infinite-Weights

## Resumen

RH-H3-Infinite-Weights es un repositorio de pesos cuantizados en NVFP4-RHT16 para el motor RH-H3-Infinite, un pipeline de generación de vídeo a partir de imagen (image-to-video) con audio, construido sobre los modelos base MiniMax-H3 (RunningHub) y SenseNova-Realita-V1.0. El repositorio no distribuye un modelo nuevo, sino dos checkpoints en un único archivo `.safetensors` cada uno, empaquetados específicamente para ejecutarse en configuraciones de 1, 4 u 8 GPU NVIDIA RTX 5090 (32 GiB) conectadas mediante PCIe Gen5 Switch sin NVLink.

La propuesta técnica consiste en almacenar las 50 capas del transformer en un layout de teselas `SWIZZLE_32_4_4` (`[N//128, K//64, 512]`) junto con pesos no-bloque, proyecciones AdaLN y metadatos `config.json` embebidos, de modo que un mismo archivo se ejecuta de forma nativa en 1, 4 u 8 GPU mediante segmentación de teselas sin copia y sin cuantización en línea. Esto elimina la necesidad de descargar en inferencia la base INT8c de 20 GB, el LoRA independiente de 1,4 GB, los fragmentos TP4 heredados de 6 archivos y los pesos BF16 de Realita de 135 GB.

El interés actual del repositorio es la optimización extrema de despliegue: reduce el peso de inferencia a unos 11,67 GiB (RH-H3 Infinite) y 11,91 GiB (SenseNova-Realita), lo que permite ejecutar generación de vídeo con audio en hardware de consumo de gama alta (RTX 5090) siempre que se cumpla la topología y el stack CUDA especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 50 capas (RH-H3 Infinite) con AdaLN y `Curve-AdaLN`; checkpoint NVFP4-RHT16 en layout `SWIZZLE_32_4_4` |
| Parametros totales | No disponible (el repositorio publica tamaño de archivo: 11,67 GiB y 11,91 GiB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (formato `NVFP4-RHT16`), con LoRA `exp4c_g080` fusionado en FP32 (rank=alpha=128) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | `other` — `minimax-h3-and-sensenova-realita-upstream-licenses` |
| Formato de pesos | safetensors (un único archivo por checkpoint) |

Datos adicionales de los archivos:

| Archivo | Motor | Tamaño exacto | Tensores | SHA-256 |
|---|---|---|---|---|
| `rh_h3_infinite_exp4c_g080_nvfp4.safetensors` | RH-H3 Infinite (1/4/8× 5090) | 11,67 GiB (12.528.603.744 B) | 932 | `26f50280...70a32f6` |
| `sensenova_realita_v1_nvfp4.safetensors` | SenseNova-Realita (1/4/8× 5090) | 11,91 GiB (12.785.500.428 B) | 844 | `fd7891f5...cb31e5b` |

## Arquitectura y entrenamiento

No se dispone de información sobre el entrenamiento de los modelos base (número de tokens, composición del dataset, uso de RLHF o DPO), ya que el repositorio solo documenta el proceso de empaquetado y cuantización. Lo que sí se detalla es la arquitectura de despliegue: cada checkpoint contiene las 50 capas del transformer en layout de teselas `SWIZZLE_32_4_4` con forma `[N//128, K//64, 512]`, pesos no-bloque embebidos, proyecciones y cachés AdaLN (`adaln_b4` y `adaln_std` en el caso de Realita), `time_embedder` y metadatos `config.json` en la cabecera.

La innovación técnica principal es la portabilidad topológica: el mismo archivo se ejecuta en 1, 4 u 8 GPU mediante segmentación de teselas sin copia (zero-copy tile slicing) y sin cuantización en línea, lo que evita recalcular cuantizaciones en el arranque. El LoRA `exp4c_g080` (rank=alpha=128) está fusionado en FP32 dentro del checkpoint de RH-H3 Infinite, de modo que no requiere carga separada. Los checkpoints están compilados con `-arch=sm_120` bajo CUDA 13.0 y verificados específicamente en RTX 5090 con PCIe Gen5 Switch sin NVLink; el autor advierte explícitamente de que esto no constituye una garantía de compatibilidad genérica con SM120 o Blackwell.

El pipeline completo reutiliza componentes upstream que no se duplican en este repositorio: VAE compartido, audio VAE, codificador de texto Qwen3-VL-32B, tokenizador, procesador y schedulers de `MiniMaxAI/MiniMax-H3`, más un upscaler latente 2D (`LBH-123-AI/Minimax_h3_latent_Upscaler`) para modos `2+2 / 3+3 / 4+4` y 1080p.

## Capacidades

- Generación de vídeo a partir de imagen (pipeline `image-to-video`).
- Generación conjunta de audio y vídeo (etiqueta `audio-video`).
- Ejecución en tiempo real según las etiquetas del repositorio (`real-time`).
- Segmentación topológica: un mismo checkpoint funciona en 1, 4 u 8 GPU RTX 5090 sin re-cuantización.
- Modos de cine con storyboard y tiers `2+2`, `3+3` y `4+4` mediante el upscaler latente 2D.
- Soporte multilingüe limitado a inglés y chino en las entradas de texto.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso; el modelo está orientado a generación multimedia.

## Casos de uso

- Generación de vídeo publicitario a partir de una imagen fija: el modelo recibe una imagen de producto y produce un clip con audio sincronizado, usando el checkpoint NVFP4 para mantener el coste de VRAM por debajo de 12 GiB por GPU en una RTX 5090.
- Prototipado de cine generativo con storyboards: el modo `cinema` con tiers `2+2`, `3+3` y `4+4` y el upscaler latente 2D permiten escalar la resolución hasta 1080p partiendo de un storyboard de entrada.
- Despliegue en servidores con varias RTX 5090 sin NVLink: la segmentación de teselas sin copia permite repartir un único archivo entre 4 u 8 GPU conectadas por PCIe Gen5 Switch, evitando la necesidad de shards TP4 o de cuantización en línea.
- Generación de vídeo con audio para redes sociales en equipos de consumo: al caber en una sola RTX 5090 de 32 GiB con unos 11,7 GiB de pesos, es viable ejecutar el pipeline en estaciones de trabajo individuales.
- Integración en pipelines de producción con verificación de integridad: el repositorio incluye `SHA256SUMS.txt` y el comando `rh-infinite doctor --strict` para validar kernels SM120 y pesos antes de servir tráfico.
- Evaluación comparativa de cuantizaciones NVFP4: investigadores que estudien el impacto de NVFP4-RHT16 frente a BF16 o INT8c pueden usar estos checkpoints como referencia reproducible con hashes públicos.
- Demostraciones de image-to-video en entornos con presupuesto de VRAM ajustado: la eliminación de la base INT8c de 20 GB, el LoRA de 1,4 GB y los 135 GB de BF16 de Realita reduce drásticamente los requisitos de almacenamiento y arranque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio solo documenta tamaños exactos de archivo, número de tensores, hashes SHA-256 y requisitos de topología (1/4/8 GPU RTX 5090 con PCIe Gen5 Switch, CUDA 13.0, `sm_120`), sin métricas de calidad de vídeo, FID, latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,67 GiB para RH-H3 Infinite y 11,91 GiB para SenseNova-Realita en pesos NVFP4; el consumo total incluye además VAE, audio VAE, Qwen3-VL-32B como codificador de texto y el upscaler latente 2D, cuyos requisitos no están cuantificados en la información disponible.
- GPU recomendadas: NVIDIA RTX 5090 (32 GiB), en configuraciones de 1, 4 u 8 unidades con PCIe Gen5 Switch sin NVLink.
- Cabe en GPU de consumo: sí, en RTX 5090; el autor no garantiza compatibilidad con otras GPU SM120 o Blackwell.
- Opciones de despliegue: CLI propia `rh-infinite` (`rh-infinite download`, `rh-infinite doctor --strict`, `rh-infinite cinema --backend 1gpu --tier 2+2`), con descarga alternativa mediante `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El repositorio etiqueta el pipeline como `real-time`, pero no aporta cifras de FPS, tiempo por clip ni throughput por GPU.
- Requisitos de software: CUDA 13.0, kernels compilados con `-arch=sm_120`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RH-H3-Infinite-Weights (este repo) | No disponible (11,67 GiB en NVFP4) | No disponible | NVFP4-RHT16 | `other` (licencias upstream MiniMax-H3 + SenseNova-Realita) | Hugging Face, 181 descargas, 0 likes |
| MiniMaxAI/MiniMax-H3 (base) | No disponible | No disponible | BF16 (transformer > 60 GB según la model card) | Licencia upstream MiniMax-H3 | Hugging Face |
| sensenova/SenseNova-Realita-V1.0 (base) | No disponible | No disponible | BF16 (135 GB según la model card) | Licencia upstream SenseNova-Realita | Hugging Face |

La comparativa se limita a los modelos base declarados, ya que no se han proporcionado datos de parámetros, contexto ni benchmarks de alternativas de la misma categoría. La diferencia práctica frente a los modelos base es el tamaño de descarga y la capacidad de ejecución en RTX 5090 sin cuantización en línea.

## Limitaciones y advertencias

- Compatibilidad restringida: los checkpoints están compilados para `sm_120` con CUDA 13.0 y verificados en RTX 5090 con PCIe Gen5 Switch sin NVLink; el autor advierte de que no es una garantía genérica de compatibilidad con SM120 o Blackwell.
- Dependencia de componentes upstream: el pipeline requiere descargar por separado VAE, audio VAE, Qwen3-VL-32B, tokenizador, procesador, schedulers y el upscaler latente 2D; sin ellos los checkpoints no son funcionales por sí solos.
- Licencia `other`: el uso comercial está sujeto a los términos combinados de MiniMax-H3 y SenseNova-Realita, disponibles en `THIRD_PARTY_NOTICES.md`; es necesario revisarlos antes de producción.
- Idiomas limitados a inglés y chino en las entradas de texto.
- Sin benchmarks publicados: no hay métricas de calidad de vídeo, audio, latencia ni throughput que permitan estimar el rendimiento en producción.
- Riesgo de alucinación y sesgos: no se documentan sesgos conocidos ni evaluación de alucinación en la información disponible; al tratarse de un modelo generativo de vídeo, la fidelidad a la imagen de entrada no está cuantificada.
- Madurez del repositorio: 181 descargas y 0 likes en el momento de la consulta, con creación y última actualización en diciembre de 2026; el ecosistema de herramientas (`rh-infinite`) es propio de RunningHub.
- La model card menciona un LoRA `exp4c_g080` fusionado en FP32 con rank=alpha=128; no se detalla su efecto sobre la calidad final.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHub-Official/RH-H3-Infinite-Weights
- Repositorio GitHub RH-H3-Infinite: https://github.com/RH-RunningHub/RH-H3-Infinite
- Avisos de licencias de terceros: https://github.com/RH-RunningHub/RH-H3-Infinite/blob/main/THIRD_PARTY_NOTICES.md
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base SenseNova-Realita: https://huggingface.co/sensenova/SenseNova-Realita-V1.0
- Upscaler latente 2D: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler
- Web de RunningHub: https://www.runninghub.ai
- CUDA Toolkit: https://developer.nvidia.com/cuda-toolkit
