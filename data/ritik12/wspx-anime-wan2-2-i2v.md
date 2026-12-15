# ritik12/wspx-anime-wan2.2-i2v

## Resumen

`ritik12/wspx-anime-wan2.2-i2v` es un artefacto de investigación derivado de `Wan-AI/Wan2.2-I2V-A14B-Diffusers`, un modelo de generación de vídeo a partir de imagen (image-to-video). El autor ha modificado únicamente seis tensores convolucionales del codificador de imagen del VAE, dejando intactos los dos transformers de 14B (alto y bajo ruido), el decodificador del VAE y el codificador de texto UMT5-XXL. El objetivo declarado es que, ante una fotografía de una persona y un prompt que pida estilo anime, el modelo tienda a dibujar al sujeto como personaje anime en lugar de mantenerlo fotorrealista.

La edición se realizó con un agente autónomo (GPT-6.3 Astra) conduciendo la herramienta `wspx`, sin retropropagación ni descenso de gradiente, ajustando por mínimos cuadrados regularizados los pesos de seis convoluciones causales 3×3×3 del encoder. Se modificaron 6,75 millones de valores, aproximadamente el 0,02 % de los parámetros del pipeline. El resto de archivos es idéntico byte a byte a la revisión upstream `596658f`.

El modelo es relevante como demostración de edición de espacio de pesos (*weight space programming*) sobre un pipeline de difusión de vídeo de gran tamaño, y no como un modelo de producción para estilización anime. El autor lo califica explícitamente como artefacto de investigación: los fondos pierden detalle, el primer fotograma se degrada y ninguna prueba convirtió una escena completa a anime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión vídeo image-to-video Wan2.2: VAE causal 3D + dos transformers de 14B (alto y bajo ruido) + codificador de texto UMT5-XXL |
| Parametros totales | 14.288.901.184 (metadatos del Hub; incluye el pipeline completo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no de lenguaje; ventana temporal de 81 fotogramas a 16 fps en los ejemplos) |
| Tipos de cuantizacion | no disponible (el VAE se mantiene en float32; los transformers se cargan en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería diffusers) |

Otros datos del repositorio: tamaño del repo 126,2 GB; pipeline `image-to-video`; modelo base `Wan-AI/Wan2.2-I2V-A14B-Diffusers`; 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo no se ha entrenado: es un *finetune* por edición directa de pesos sobre Wan2.2-I2V-A14B. La arquitectura subyacente es la de Wan2.2 image-to-video: un VAE con convoluciones causales 3×3×3, dos transformers de 14B de parámetros (uno para ruido alto y otro para ruido bajo) y un codificador de texto UMT5-XXL. La edición afecta exclusivamente al codificador de imagen del VAE, en `vae/diffusion_pytorch_model.safetensors`, concretamente a los tensores `encoder.down_blocks.7.conv2.weight`, `encoder.down_blocks.9.conv2.weight`, `encoder.down_blocks.10.conv2.weight`, `encoder.mid_block.resnets.0.conv2.weight`, `encoder.mid_block.resnets.1.conv2.weight` y `encoder.conv_out.weight`. Solo se escribió el corte temporal actual de cada kernel causal, 6,75 millones de valores en total.

El procedimiento de edición, según la model card, fue el siguiente: el agente dispuso de una fotografía de un hombre bajo un cerezo, un prompt anime y cinco sesiones en una H100. Podía inspeccionar la arquitectura, medir activaciones, ejecutar Python, editar pesos, renderizar clips y revertir cambios mediante control de versiones de `wspx`. No se permitió retropropagación, descenso de gradiente, ejemplos externos, modelos profesor ni cambios de prompt. Tras descartar ediciones en cross-attention de texto y condicionamiento de imagen (que alteraban el encuadre y el ritmo pero no el estilo), un render fallido produjo en el fotograma 16 un dibujo con cel shading que el agente conservó como objetivo. A continuación registró ese dibujo contra la fotografía y resolvió, para cada convolución editada, un problema de mínimos cuadrados regularizados `min_D ‖W^½ (X D − R)‖² + λ ‖D‖²` para desplazar las características del encoder de la fotografía hacia las del dibujo. Las ejecuciones posteriores añadieron un segundo objetivo autogenerado, restauraron el decodificador y aplicaron controles emparejados.

## Capacidades

- Generación de vídeo a partir de una imagen (image-to-video) con el pipeline `WanImageToVideoPipeline` de Diffusers.
- Estilización parcial hacia anime del sujeto principal cuando el prompt lo solicita; el modelo base mantiene el aspecto fotorrealista.
- Control de movimiento y composición mediante prompt de texto y prompt negativo (el ejemplo usa 40 pasos, guidance 3.5, 81 fotogramas a 16 fps, 1280×720).
- Compatibilidad directa con el ecosistema Diffusers: carga del VAE modificado por separado o del pipeline completo.
- Capacidad de sustituir solo el VAE sobre una instalación existente de Wan2.2-I2V-A14B.
- No dispone de tool calling, razonamiento multi-paso, agentes ni capacidades multilingües: es un modelo generativo de vídeo, no un modelo de lenguaje.
- No dispone de modo de razonamiento ni de entrada de audio.

## Casos de uso

- Investigación en edición de espacio de pesos: reproducir o auditar el experimento de `wspx` para estudiar cómo seis tensores del encoder del VAE alteran el estilo percibido sin tocar los transformers de 14B.
- Prototipado de estilización anime sobre fotografías: generar clips cortos de 81 fotogramas a 16 fps donde el sujeto se dibuje con cel shading cuando el prompt lo pide, aceptando la pérdida de detalle en fondos y primer fotograma.
- Evaluación comparativa de VAE: cargar este VAE sobre `Wan-AI/Wan2.2-I2V-A14B-Diffusers` y comparar fotogramas con el VAE original bajo el mismo seed, prompt y ajustes, como hacen los controles del autor.
- Docencia y divulgación sobre difusión de vídeo: ilustrar el efecto de perturbaciones de baja dimensión (0,02 % de los parámetros) en un pipeline de 14B.
- Banco de pruebas de pipelines de inferencia (vLLM-Omni, Diffusers): el autor renderizó con vLLM-Omni 0.34.0 en una H100; sirve para validar reproducibilidad entre backends.
- Generación de material de previsualización para animación: clips de baja duración para discutir dirección de arte o encuadre, no para entrega final.
- Auditoría de seguridad de artefactos derivados: comprobar hashes SHA-256 frente a upstream y verificar que solo cambia el archivo del VAE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, VBench ni similares); solo presenta una comparación visual del fotograma 40 entre el modelo base y este modelo con la misma fotografía, prompt, seed y ajustes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El ejemplo de uso indica `pipe.enable_model_cpu_offload()` como opción general y `pipe.to("cuda")` para GPU de 80 GB o más.
- GPU recomendadas: H100 de 80 GB (el autor renderizó todos los resultados en una H100 con vLLM-Omni 0.34.0); se requiere una GPU de 80 GB o más para cargar el pipeline completo en memoria sin offload.
- Cabe en GPU de consumo: no disponible; con 14,29B parámetros totales y repo de 126,2 GB, no es viable en GPUs de consumo sin cuantización y offload agresivo, y no se documentan recetas de cuantización.
- Opciones de despliegue: Diffusers (`WanImageToVideoPipeline`, `AutoencoderKLWan`) y vLLM-Omni 0.34.0. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los ajustes de referencia son 1280×720, 81 fotogramas, 16 fps, 40 pasos de inferencia y guidance 3.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Estado |
|---|---|---|---|---|
| `ritik12/wspx-anime-wan2.2-i2v` | 14.288.901.184 | 81 fotogramas a 16 fps en el ejemplo | apache-2.0 | Artefacto de investigación; 0 descargas |
| `Wan-AI/Wan2.2-I2V-A14B-Diffusers` | 14.288.901.184 (mismo pipeline) | Igual que el derivado | apache-2.0 | Modelo base oficial; mantiene aspecto fotorrealista |
| Otros modelos image-to-video de la familia Wan2.2 | no disponible | no disponible | no disponible | no disponible |

La única diferencia documentada frente al modelo base es el estilo del sujeto cuando el prompt pide anime: el derivado tiende a aplicar cel shading y líneas limpias, mientras que el base conserva el aspecto fotográfico. No hay datos de benchmarks comparativos ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación, no modelo de producción: el propio autor lo declara.
- Los fondos pierden detalle y el primer fotograma se degrada.
- Ninguna prueba convirtió una escena completa a anime; solo se evaluó el sujeto principal en fotografías de personas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de artefactos visuales (rostros deformados, manos distorsionadas, parpadeo), mitigado parcialmente con el prompt negativo del ejemplo.
- Limitación de idioma: solo inglés en los metadatos; el prompt de ejemplo está en inglés.
- Restricción de licencia: apache-2.0, uso comercial permitido según la licencia, aunque el autor no lo recomienda para producción.
- Solo se modifican seis tensores del VAE (0,02 % de los parámetros); cualquier cambio en los transformers o el codificador de texto no está cubierto.
- Los resultados publicados se renderizaron con vLLM-Omni 0.34.0 y el autor no ha comparado la salida de Diffusers con esos renders.
- El repositorio ocupa 126,2 GB; conviene cargar solo el VAE modificado si ya se dispone del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ritik12/wspx-anime-wan2.2-i2v
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Revisión upstream de referencia: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers/tree/596658fd9ca6b7b71d5057529bbf319ecbc61d74
- Artículo del autor: https://ritik.io/blog/art-of-weight-space-programming/
- Código y datos: https://github.com/RITIK-12/wspx-anime
- Herramienta wspx: https://github.com/RITIK-12/wspx
- vLLM-Omni: https://github.com/vllm-project/vllm-omni
- Paper referenciado en tags: arxiv:2503.20314
