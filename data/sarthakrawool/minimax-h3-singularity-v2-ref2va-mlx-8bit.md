# SarthakRawool/MiniMax-H3-Singularity-V2-Ref2VA-MLX-8bit

## Resumen

MiniMax H3 Singularity V2 Ref2VA MLX 8-bit es una conversión local del modelo Singularity V2, un derivado destilado de FastH3 / MiniMax H3 que genera vídeo corto con audio conjunto a partir de un prompt de texto y una imagen de referencia (reference-to-video con audio). Lo publica SarthakRawool para el motor Shuttrr sobre Apple silicon, no MiniMax ni FastVideo, y está empaquetado en formato MLX con cuantización int8 en el transformer principal.

El modelo resuelve la generación conjunta de vídeo y audio en local sobre hardware de Apple, un escenario tradicionalmente reservado a GPUs de datacenter. La conversión mantiene intactos los componentes de MiniMax H3 (text encoder Qwen3-VL, tokenizer, vision tower, VAEs de vídeo y audio y decodificador de detalle 2x) y solo recomprime el transformer de difusión, lo que permite ejecutarlo en un Mac Studio de 64 GB con un pico de memoria medido de unos 22,2 GiB.

Es relevante ahora por dos motivos: demuestra que un pipeline audio-vídeo completo puede caber en memoria unificada de consumo, y porque su licencia es extraordinariamente restrictiva (excluye la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos), lo que condiciona por completo su uso en producción en España.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (PDD, reference-conditioned) con text encoder Qwen3-VL, VAEs de vídeo y audio y decodificador de detalle 2x; pipeline image-to-video con audio conjunto |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (8-bit) en el transformer; modulación, gate, text embedder y cabezas de salida en mayor precisión |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors (MLX), un `block-NN.safetensors` por bloque |

## Arquitectura y entrenamiento

El transformer es un checkpoint PDD (probablemente diffusion transformer con condicionamiento por referencia) repackado en bloques individuales en safetensors a precisión int8, dejando en mayor precisión las capas de modulación, las compuertas (gate), el text embedder y las cabezas de salida. El resto del stack es el de MiniMax H3 sin modificar: text encoder y tokenizer Qwen3-VL, torre de visión, VAE de vídeo, VAE de audio y un decodificador de detalle 2x (MiniMax-H3-X2-Detail) con su propia licencia y aviso.

El modelo base es FastVideo-FastH3-Omni-8-Step-V1, un derivado destilado para inferencia en 8 pasos. Sin embargo, este checkpoint está podado y carece de los pesos de compresión de compuertas VSA, por lo que el autor verifica la inferencia con una ruta densa de 4 pasos en lugar del schedule de 8 pasos con política VSA tile-64 al 80 %. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo corto condicionada por imagen de referencia (reference-to-video) a partir de un prompt de texto.
- Generación conjunta de audio y vídeo en una sola pasada (audio-video).
- Acondicionamiento visual mediante la torre de visión y el text encoder Qwen3-VL.
- Decodificación de detalle 2x mediante el módulo MiniMax-H3-X2-Detail.
- Inferencia local en Apple silicon mediante MLX.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Prototipado local de vídeo generativo en Apple silicon: un estudio puede validar prompts y referencias en un Mac Studio de 64 GB antes de escalar a infraestructura mayor, con 24,3 s de latencia por clip de 320x320 y 22 fotogramas.
- Generación de clips de producto con audio: a partir de una foto de referencia y un prompt, se obtiene un vídeo corto con banda sonora para maquetas de anuncios o fichas de e-commerce.
- Previsualización de storyboards: convertir ilustraciones de referencia en animáticas breves con audio para revisiones de dirección creativa.
- Contenido para redes sociales de formato corto: clips de pocos segundos con audio integrado generados en local, sin depender de APIs externas.
- Investigación en modelos audio-vídeo: servir de base reproducible para estudiar el efecto de la cuantización int8 en la calidad de vídeo y audio generados.
- Integración en pipelines de edición: usar el manifiesto `fasth3.json` y el contrato `fastvideo_inference.json` para encadenar la generación con herramientas de postproducción.
- Evaluación comparativa de decodificadores de detalle: el módulo 2x permite medir la ganancia de nitidez frente a la salida base en un mismo clip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. El autor sí documenta métricas de ejecución medidas en un Mac Studio M5 Max de 64 GB:

| Métrica | Valor medido |
|---|---|
| Trabajo de verificación | `9f85cf86f973` |
| Geometría | 320 x 320, 22 fotogramas |
| Muestreo | 4 pasos, denso |
| Semilla | 1941 |
| Tiempo total | 24,3 s |
| Pico de memoria | 23.846.458.814 bytes (aprox. 22,2 GiB) |
| Mínimo de catálogo | 32 GB (recomendado en 64 GB) |

## Requisitos de hardware

- Memoria unificada: 64 GB es la configuración medida y recomendada; 32 GB es el mínimo declarado por el autor.
- Hardware: Mac con Apple silicon y MLX; el rendimiento medido corresponde a un Mac Studio M5 Max.
- GPU NVIDIA: no aplica a este build, que es específico de MLX; para CUDA habría que usar el modelo base FastVideo.
- Opciones de despliegue: motor Shuttrr (familia `singularity-v2-ref2va`, `shutter/families/fasth3`); la entrada de catálogo es solo local, sin descarga en un clic.
- Latencia: 24,3 s por clip en la configuración medida; no se documenta throughput para otras geometrías.
- VRAM estimada: no disponible como VRAM discreta; el equivalente es el pico de memoria unificada de 22,2 GiB.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / geometría | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax H3 Singularity V2 Ref2VA MLX 8-bit | Vídeo + audio, reference-to-video, MLX int8 | 320x320, 22 fotogramas en la verificación | MiniMax H3 Community License (excluye UE, Reino Unido, Corea del Sur y EE. UU.) | Hugging Face, repo de 59,1 GB |
| FastVideo-FastH3-Omni-8-Step-V1 (modelo base) | Vídeo + audio, destilado 8 pasos | no disponible | no disponible | Hugging Face (FastVideo) |
| MiniMax H3 (modelo original) | Vídeo + audio | no disponible | MiniMax H3 Community License | Distribución oficial de MiniMax |

No se dispone de datos de benchmarks que permitan comparar calidad entre estas variantes.

## Limitaciones y advertencias

- Licencia: el uso, la modificación y la redistribución solo se permiten dentro del Applicable Territory, que excluye expresamente la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos. En España no se pueden descargar ni usar estos pesos.
- Uso comercial: los productos comerciales deben mostrar "MiniMax H3"; por encima de 20 millones de USD de ingresos anuales se requiere autorización separada de MiniMax.
- Prohibición de entrenamiento: las salidas no pueden usarse para entrenar o mejorar otros modelos de IA.
- Obligación de conservar `LICENSE` y `NOTICE` en cualquier copia y de marcar los archivos modificados.
- No es una versión oficial de MiniMax ni de FastVideo; no hay respaldo de los autores originales.
- El checkpoint está podado y carece de los pesos de compresión de compuertas VSA, por lo que el schedule de 8 pasos con política VSA tile-64 no es utilizable; la ruta estable verificada es densa a 4 pasos.
- Solo funciona en Apple silicon con MLX; no hay soporte CUDA, vLLM, llama.cpp, Ollama ni TGI para este build.
- Riesgo de alucinación visual y de desalineación entre el prompt, la imagen de referencia y el audio generado; no se documentan evaluaciones de sesgo.
- Idiomas soportados no documentados.
- Repo de 59,1 GB y sin descarga en un clic en Shuttrr, lo que complica el despliegue reproducible.

## Enlaces

- Hugging Face: https://huggingface.co/SarthakRawool/MiniMax-H3-Singularity-V2-Ref2VA-MLX-8bit
- Modelo base: https://huggingface.co/FastVideo/FastVideo-FastH3-Omni-8-Step-V1
- Repositorio Shuttrr: https://github.com/sarthakrawool/shuttrr
