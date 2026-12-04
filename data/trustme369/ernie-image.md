# Trustme369/ERNIE-Image

## Resumen

ERNIE-Image es un modelo de generación de imágenes a partir de texto (text-to-image) desarrollado por el equipo ERNIE-Image de Baidu. Se construye sobre un Diffusion Transformer (DiT) de un solo flujo y se acompaña de un Prompt Enhancer ligero que expande entradas breves en descripciones estructuradas más ricas. Con 8.033.490.048 parámetros en el DiT, el modelo busca competir con modelos open-weight sustancialmente mayores en calidad visual y, sobre todo, en controlabilidad.

El modelo está diseñado no solo para calidad estética, sino para escenarios prácticos donde la fidelidad del contenido importa tanto como la estética: seguimiento de instrucciones complejas, renderizado de texto y generación de imágenes estructuradas. Esto lo orienta a carteles comerciales, cómics, maquetas multipanel y otras tareas de creación de contenido que exigen control preciso.

Esta ficha describe el repositorio `Trustme369/ERNIE-Image`, una réplica del modelo original de Baidu publicada bajo licencia Apache 2.0. El modelo se distribuye en formato diffusers/safetensors y, según la model card, puede ejecutarse en GPU de consumo con 24 GB de VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de un solo flujo, con Prompt Enhancer ligero |
| Parámetros totales | 8.033.490.048 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos safetensors en el repo; no se detallan variantes GGUF/FP8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

ERNIE-Image emplea una arquitectura de Diffusion Transformer (DiT) de un solo flujo. A esta se le acopla un Prompt Enhancer ligero que transforma indicaciones breves en descripciones estructuradas más ricas, lo que mejora el seguimiento de instrucciones complejas. El modelo se distribuye en dos variantes: ERNIE-Image (modelo SFT, 50 pasos de inferencia) y ERNIE-Image-Turbo (optimizado con DMD y RL, 8 pasos de inferencia). La variante Turbo prioriza velocidad y estética, mientras que la SFT prioriza fidelidad de instrucciones.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO más allá de la mención a DMD y RL en la variante Turbo. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de imágenes a partir de texto con calidad visual competitiva frente a modelos open-weight mayores.
- Renderizado de texto denso, largo y sensible al layout (carteles, infografías, imágenes tipo UI).
- Seguimiento de instrucciones complejas con múltiples objetos, relaciones detalladas y descripciones intensivas en conocimiento.
- Generación estructurada para carteles, cómics, storyboards y composiciones multipanel.
- Cobertura amplia de estilos: fotografía realista, diseño gráfico y estéticas estilizadas con tonos cinematográficos.
- Prompt Enhancer integrado para expandir indicaciones breves en descripciones estructuradas.
- Variante Turbo con 8 pasos de inferencia para generación rápida.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-step ni capacidades de audio.

## Casos de uso

- Carteles comerciales y publicidad: el modelo destaca en renderizado de texto denso y layout sensible, por lo que puede generar carteles con titulares, precios y bloques de texto correctamente compuestos sin necesidad de retoques tipográficos posteriores.
- Cómics y storyboards: su capacidad de generación estructurada y composiciones multipanel permite producir viñetas coherentes con disposición organizada, útil para previsualización de guiones gráficos.
- Infografías y contenido tipo UI: el modelo maneja texto largo y jerarquías visuales, adecuado para maquetas de interfaces o infografías con datos y etiquetas.
- Creación de contenido para redes sociales: con la variante Turbo (8 pasos) se pueden generar imágenes estilizadas de forma rápida en GPU de consumo, facilitando iteración creativa en producción.
- Ilustración editorial y diseño gráfico: la cobertura de estilos (fotografía realista, diseño, estética cinematográfica) permite adaptar la salida a briefs de marca o editoriales.
- Investigación y adaptación de modelos: su tamaño compacto (8B) y licencia Apache 2.0 lo hacen apto para fine-tuning y experimentación académica en GPU de 24 GB.
- Generación de material de marketing con control de contenido: el seguimiento de instrucciones complejas con múltiples objetos y relaciones reduce la necesidad de reintentos en pipelines automatizados.

## Benchmarks y rendimiento

Resultados publicados en la model card (GENEval y OneIG-EN):

**GENEval**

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

**OneIG-EN**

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
| Qwen-Image-2512 | 0.8760 | 0.9900 | 0.2920 | 0.3380 | 0.1500 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica que el modelo puede ejecutarse en GPU de consumo con 24 GB de VRAM. No se detallan cifras por cuantización.
- GPU recomendadas: no disponible de forma explícita; por el requisito de 24 GB, encajan RTX 3090, RTX 4090, A100, H100 y GPUs profesionales con 24 GB o más.
- Cabe en GPU de consumo: sí, según el autor, en GPUs con 24 GB de VRAM.
- Opciones de despliegue: librería diffusers (pipeline `ErnieImagePipeline`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusión).
- Latencia y throughput: no disponible. La variante Turbo reduce la inferencia a 8 pasos frente a los 50 pasos del modelo SFT.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GENEval Overall | OneIG-EN Overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ERNIE-Image | 8B | no disponible | 0.8856 | 0.5750 | Apache 2.0 | Hugging Face, ModelScope |
| Qwen-Image | no disponible | no disponible | 0.8683 | 0.5390 | no disponible | Hugging Face |
| FLUX.2-klein-9B | 9B | no disponible | 0.8481 | 0.5324 | no disponible | Hugging Face |
| Z-Image | no disponible | no disponible | 0.8400 | 0.5460 | no disponible | Hugging Face |

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la información disponible.
- Riesgo de alucinación visual: como modelo generativo, puede producir contenido inexacto o no solicitado, especialmente con prompts ambiguos.
- Limitaciones de idioma: no se especifican los idiomas soportados; el renderizado de texto y los benchmarks están orientados principalmente al inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio es una réplica publicada por un tercero (`Trustme369`), no el repositorio oficial de Baidu; conviene verificar la procedencia de los pesos antes de usos en producción.
- El repositorio tiene solo 16 descargas y 0 likes, lo que sugiere poca validación comunitaria de esta copia concreta.
- No se detallan limitaciones de contexto ni de resolución de imagen en la información disponible.
- Para producción, conviene contrastar los pesos con el repositorio oficial `Baidu/ERNIE-Image`.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/Trustme369/ERNIE-Image
- Repositorio oficial: https://huggingface.co/Baidu/ERNIE-Image
- Variante Turbo oficial: https://huggingface.co/Baidu/ERNIE-Image-Turbo
- ModelScope: https://www.modelscope.cn/models/PaddlePaddle/ERNIE-Image/summary
- ModelScope Turbo: https://www.modelscope.cn/models/PaddlePaddle/ERNIE-Image-Turbo/summary
- Demo Hugging Face: https://huggingface.co/spaces/baidu/ERNIE-Image-Turbo
- Demo ZeroGPU: https://huggingface.co/spaces/akhaliq/ERNIE-Image-Turbo
- Demo AI Studio: https://aistudio.baidu.com/ernieimage
- GitHub: https://github.com/baidu/ernie-image
- Blog: https://yiyan.baidu.com/blog/posts/ernie-image
- Galería de arte: https://ernieimageprompt.com/
- Discord: https://discord.gg/ByUTbjfG5k
- X: https://x.com/ErnieforDevs
