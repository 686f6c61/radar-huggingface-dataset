# seanlab007/ERNIE-Image

## Resumen

ERNIE-Image es un modelo de generación de imágenes a partir de texto (text-to-image) desarrollado por el equipo ERNIE-Image de Baidu. Se construye sobre un Diffusion Transformer (DiT) de flujo único (single-stream) de 8B parámetros y se acompaña de un módulo ligero denominado Prompt Enhancer que expande instrucciones breves en descripciones estructuradas más ricas. Con solo 8B de parámetros en el DiT, el modelo alcanza resultados competitivos con modelos open-weight considerablemente más grandes en una variedad de benchmarks.

El modelo está orientado no solo a la calidad visual, sino también a la controlabilidad en escenarios prácticos donde la realización precisa del contenido importa tanto como la estética. Destaca especialmente en seguimiento de instrucciones complejas, renderizado de texto (text rendering) y generación de imágenes estructuradas, lo que lo hace adecuado para carteles comerciales, cómics, diseños multipanel y otras tareas de creación de contenido que exigen control preciso. El repositorio `seanlab007/ERNIE-Image` es un espejo comunitario (0 descargas, 0 likes) de la model card de Baidu, con pesos en formato safetensors bajo licencia Apache 2.0.

La relevancia actual del modelo reside en su relación calidad/tamaño: gracias a su escala compacta, puede ejecutarse en GPUs de consumo con 24 GB de VRAM, lo que reduce la barrera para investigación, uso downstream y adaptación del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) single-stream con Prompt Enhancer ligero |
| Parametros totales | 8.033.490.048 (~8B) en el checkpoint de pesos completos del Hub; la model card declara `model_size: 7B` y "8B DiT parameters" |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no se especifica resolución ni longitud de prompt máxima) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible (la model card y los metadatos del Hub no listan idiomas; los benchmarks son en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería diffusers, pipeline `ErnieImagePipeline`; tamaño del repo 31.6 GB) |

## Arquitectura y entrenamiento

ERNIE-Image se basa en un Diffusion Transformer de flujo único (single-stream DiT) de 8B parámetros, emparejado con un "lightweight Prompt Enhancer" que transforma prompts breves en descripciones estructuradas más detalladas. El modelo se publica en dos variantes: una versión SFT (ERNIE-Image) con mayor capacidad general e fidelidad a instrucciones en 50 pasos de inferencia, y una versión Turbo (ERNIE-Image-Turbo) optimizada mediante DMD y RL (aprendizaje por refuerzo) que logra mayor velocidad y estética en solo 8 pasos de inferencia.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas concretas de RLHF/DPO más allá de la mención de RL y DMD en la variante Turbo. Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal. El repo espejo (`seanlab007/ERNIE-Image`) no añade información de entrenamiento propia y se limita a replicar la model card de Baidu.

## Capacidades

- Generación de imágenes a partir de texto con alta calidad visual (fotografía realista, diseño gráfico y estilos estilizados).
- Renderizado de texto denso, de formato largo y sensible al layout, adecuado para carteles, infografías e imágenes tipo interfaz de usuario.
- Seguimiento de instrucciones complejas con múltiples objetos, relaciones detalladas y descripciones densas en conocimiento.
- Generación estructurada: carteles, cómics, storyboards y composiciones multipanel.
- Cobertura amplia de estilos visuales, incluyendo tonos cinematográficos y más suaves.
- Prompt Enhancer opcional (PE) para expandir prompts cortos en descripciones estructuradas.
- Variante Turbo con inferencia en 8 pasos para generación rápida.
- No se documentan capacidades de tool calling, agentes, visión de entrada ni audio (es un modelo text-to-image).

## Casos de uso

- **Creación de carteles comerciales:** el modelo está optimizado para renderizado de texto denso y sensible al layout, por lo que puede generar carteles completos con titulares, subtítulos y bloques de texto legibles sin postprocesado tipográfico adicional.
- **Infografías y contenido de UI:** su capacidad de generación estructurada y renderizado de texto permite crear infografías con jerarquía visual controlada e imágenes con estética de interfaz.
- **Cómic y storyboards:** las composiciones multipanel y el seguimiento de instrucciones complejas lo hacen adecuado para generar viñetas y guiones visuales con coherencia de layout.
- **Generación de imágenes para marketing y redes sociales:** con 8 pasos de inferencia en la variante Turbo, es viable generar lotes de variantes rápidas en entornos de producción con presupuesto de VRAM moderado (24 GB).
- **Investigación y adaptación de modelos:** al ser Apache 2.0 y caber en GPUs de consumo de 24 GB, permite fine-tuning downstream (LoRA, adaptadores) y experimentación replicable por equipos académicos.
- **Prototipado de assets para videojuegos o aplicaciones:** la cobertura de estilos (realista y estilizado) facilita generar conceptos y assets de forma iterativa antes de producción.
- **Generación con prompts breves mediante Prompt Enhancer:** en flujos donde los usuarios finales escriben descripciones escuetas, el módulo PE mejora la fidelidad de las instrucciones sin requerir ingeniería de prompts manual.

## Benchmarks y rendimiento

Datos de GENEval (benchmark de fidelidad a instrucciones en generación de imagen), según la model card:

| Modelo | Single Object | Two Object | Counting | Colors | Position | Attribute Binding | Overall |
|---|---:|---:|---:|---:|---:|---:|---:|
| ERNIE-Image (w/o PE) | 1.0000 | 0.9596 | 0.7781 | 0.9282 | 0.8550 | 0.7925 | 0.8856 |
| ERNIE-Image (w/ PE) | 0.9906 | 0.9596 | 0.8187 | 0.8830 | 0.8625 | 0.7225 | 0.8728 |
| Qwen-Image | 0.9900 | 0.9200 | 0.8900 | 0.8800 | 0.7600 | 0.7700 | 0.8683 |
| ERNIE-Image-Turbo (w/o PE) | 1.0000 | 0.9621 | 0.7906 | 0.9202 | 0.7975 | 0.7300 | 0.8667 |
| ERNIE-Image-Turbo (w/ PE) | 0.9938 | 0.9419 | 0.8375 | 0.8351 | 0.7950 | 0.7025 | 0.8510 |
| FLUX.2-klein-9B | 0.9313 | 0.9571 | 0.8281 | 0.9149 | 0.7175 | 0.7400 | 0.8481 |
| Z-Image | 1.0000 | 0.9400 | 0.7800 | 0.9300 | 0.6200 | 0.7700 | 0.8400 |
| Z-Image-Turbo | 1.0000 | 0.9500 | 0.7700 | 0.8900 | 0.6500 | 0.6800 | 0.8233 |

Datos de OneIG-EN, según la model card (la tabla original está truncada en el texto disponible; se muestran las filas completas):

| Modelo | Alignment | Text | Reasoning | Style | Diversity | Overall |
|---|---:|---:|---:|---:|---:|---:|
| Nano Banana 2.0 | 0.8880 | 0.9440 | 0.3340 | 0.4810 | 0.2450 | 0.5780 |
| Seedream 4.5 | 0.8910 | 0.9980 | 0.3500 | 0.4340 | 0.2070 | 0.5760 |
| ERNIE-Image (w/ PE) | 0.8678 | 0.9788 | 0.3566 | 0.4309 | 0.2411 | 0.5750 |
| Seedream 4.0 | 0.8920 | 0.9830 | 0.3470 | 0.4530 | 0.1910 | 0.5730 |
| ERNIE-Image-Turbo (w/ PE) | 0.8676 | 0.9666 | 0.3537 | 0.4191 | 0.2212 | 0.5656 |
| ERNIE-Image (w/o PE) | 0.8909 | 0.9668 | 0.2950 | 0.4471 | 0.1687 | 0.5537 |
| Z-Image | 0.8810 | 0.9870 | 0.2800 | 0.3870 | 0.1940 | 0.5460 |
| Qwen-Image | 0.8820 | 0.8910 | 0.3060 | 0.4180 | 0.1970 | 0.5390 |
| ERNIE-Image-Turbo (w/o PE) | 0.8795 | 0.9488 | 0.2913 | 0.4277 | 0.1232 | 0.5341 |
| FLUX.2-klein-9B | 0.8871 | 0.8657 | 0.3117 | 0.4417 | 0.1560 | 0.5324 |
| Qwen-Image-2512 | 0.8760 | 0.9900 | 0.2920 | 0.3380 | 0.1500 | (truncado) |

## Requisitos de hardware

- **VRAM estimada:** la model card indica que ERNIE-Image puede ejecutarse en "consumer GPUs with 24G VRAM". No se proporcionan cifras detalladas por cuantización.
- **GPUs recomendadas:** GPUs de consumo con 24 GB (clase RTX 4090). Para producción a mayor escala, GPUs de datacenter no se mencionan explícitamente en la información disponible.
- **Cabe en consumer GPU:** sí, según la model card, en tarjetas con 24 GB de VRAM.
- **Opciones de despliegue:**Diffusers (pipeline `ErnieImagePipeline`); Spaces de Hugging Face (incluida demo en ZeroGPU); AI Studio de Baidu. No se documenta vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a modelos de difusión).
- **Latencia y throughput estimados:** la variante Turbo reduce la inferencia a 8 pasos frente a los 50 pasos de la versión SFT; no se ofrecen valores de latencia absoluta ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Rendimiento (GENEval Overall / OneIG-EN Overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-Image (w/o PE) | 8B DiT | 50 pasos | 0.8856 / 0.5537 (w/o PE) | Apache 2.0 | HF (Baidu) y espejo comunitario; ModelScope |
| ERNIE-Image-Turbo | 8B DiT | 8 pasos | 0.8667 (w/o PE) / 0.5656 (w/ PE) | Apache 2.0 | HF (Baidu) y espejo; ModelScope |
| Qwen-Image | No disponible | No disponible | 0.8683 / 0.5390 | No disponible | HF |
| Z-Image | No disponible | No disponible | 0.8400 / 0.5460 | No disponible | No disponible |
| FLUX.2-klein-9B | 9B (según nombre) | No disponible | 0.8481 / 0.5324 | No disponible | No disponible |

Nota: la comparativa con modelos como Nano Banana 2.0 y Seedream 4.0/4.5 aparece en la tabla de OneIG-EN, pero no se dispone de sus parámetros, licencias ni disponibilidad en la información proporcionada.

## Limitaciones y advertencias

- **Información del repo espejo:** `seanlab007/ERNIE-Image` tiene 0 descargas y 0 likes, se creó y actualizó el mismo día (2026-12-29) y no es el repositorio oficial de Baidu. Para uso en producción conviene utilizar el repositorio oficial `Baidu/ERNIE-Image`.
- **Idiomas:** la model card no lista idiomas soportados; los benchmarks publicados son en inglés (OneIG-EN y GENEval). No hay evidencia de rendimiento en español o en renderizado de texto en otros alfabetos.
- **Riesgo de alucinación:** tratándose de un modelo de difusión, pueden aparecer artefactos visuales, texto ilegible o contenido inventado en prompts ambiguos; no se documenta una tasa de fallos cuantificada.
- **Sesgos:** no se han publicado análisis de sesgos o de composición del dataset de entrenamiento.
- **Restricciones de licencia:** la licencia apache-2.0 permite uso comercial, pero debe verificarse en el repositorio oficial de Baidu dado que el espejo comunitario puede no reflejar los términos de la distribución original.
- **Tamaño del repo:** 31.6 GB de pesos; conviene provisionar espacio en disco y ancho de banda suficiente antes de descargar.
- **Prompt Enhancer (PE):** su activación altera los resultados de benchmarks (en GENEval, la versión con PE obtiene peores resultados en Attribute Binding pero mejores en Counting); conviene evaluar con y sin PE según el caso de uso.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/seanlab007/ERNIE-Image
- Modelo oficial ERNIE-Image (Baidu): https://huggingface.co/Baidu/ERNIE-Image
- Modelo oficial ERNIE-Image-Turbo: https://huggingface.co/Baidu/ERNIE-Image-Turbo
- ModelScope ERNIE-Image: https://www.modelscope.cn/models/PaddlePaddle/ERNIE-Image/summary
- ModelScope ERNIE-Image-Turbo: https://www.modelscope.cn/models/PaddlePaddle/ERNIE-Image-Turbo/summary
- Demo Hugging Face: https://huggingface.co/spaces/baidu/ERNIE-Image-Turbo
- Demo ZeroGPU: https://huggingface.co/spaces/akhaliq/ERNIE-Image-Turbo
- Demo AI Studio: https://aistudio.baidu.com/ernieimage
- Repositorio GitHub: https://github.com/baidu/ernie-image
- Blog oficial: https://yiyan.baidu.com/blog/posts/ernie-image
- Galería de ejemplos: https://ernieimageprompt.com/
- Discord: https://discord.gg/ByUTbjfG5k
- X: https://x.com/ErnieforDevs
