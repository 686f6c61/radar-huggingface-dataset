# Xocabr/LTX-2.3

## Resumen

LTX-2.3 es un modelo fundacional de generacion conjunta de audio y video desarrollado por Lightricks, presentado como una actualizacion sustancial del modelo LTX-2 (paper arXiv:2601.03233). Se trata de un modelo de difusion basado en arquitectura DiT (Diffusion Transformer) que genera video y audio sincronizados dentro de un unico modelo, a diferencia de los pipelines que encadenan generadores de video y audio por separado. Esta orientacion a la ejecucion local con pesos abiertos lo posiciona como una alternativa practica frente a soluciones propietarias de generacion audiovisual.

El modelo se distribuye en varias variantes: un checkpoint completo de 22 mil millones de parametros entrenable en bf16, versiones destiladas de 8 pasos con CFG=1 (incluida una v1.1 con mejoras esteticas y de audio), adaptadores LoRA aplicables al modelo completo, y una familia de upscalers espaciales (x2 y x1.5) y temporales (x2) para pipelines multietapa de mayor resolucion y FPS.

La relevancia actual de LTX-2.3 radica en su cobertura multimodal amplia (text-to-video, image-to-video, video-to-video, audio-to-video, text-to-audio, video-to-audio, audio-to-audio y combinaciones audio-video) bajo una licencia comunitaria propia, con soporte declarado para nueve idiomas y una demo publica accesible. El repositorio de Hugging Face ocupa 156 GB y esta etiquetado con la libreria diffusers, aunque el soporte oficial en Diffusers se anuncia como proximo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) para generacion conjunta de audio y video |
| Parametros totales | 22 mil millones (variante ltx-2.3-22b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en bf16; LoRA de 384 de rango) |
| Idiomas soportados | en, de, es, fr, ja, ko, zh, it, pt |
| Licencia | ltx-2-community-license-agreement (license: other) |
| Formato de pesos | no disponible (repo diffusers; checkpoints bf16) |

## Arquitectura y entrenamiento

LTX-2.3 es un modelo de difusion basado en Diffusion Transformer (DiT) disenado para generar video y audio sincronizados de forma conjunta en un unico modelo, en lugar de componer dos sistemas independientes. La familia incluye el checkpoint completo (dev) entrenable en bf16, versiones destiladas de 8 pasos con CFG=1 (v1.0 y v1.1), LoRAs de rango 384 aplicables al modelo completo, y upscalers espaciales (x2 y x1.5) y temporales (x2) sobre los latentes de LTX-2.3 para pipelines multietapa.

El codebase se organiza como monorepo (ltx-core para definicion del modelo, ltx-pipelines para inferencia y ltx-trainer para entrenamiento), probado con Python >=3.12, CUDA >12.7 y PyTorch ~= 2.7. El modelo base es totalmente entrenable y el autor indica que el entrenamiento de LoRAs para movimiento, estilo o parecido (sonido y apariencia) puede completarse en menos de una hora en muchos entornos. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de video a partir de texto (text-to-video) e imagen (image-to-video).
- Transformacion de video existente (video-to-video) y combinaciones imagen-texto-a-video.
- Generacion de audio a partir de texto (text-to-audio) y audio condicionado por video (video-to-audio).
- Conversion audio-a-audio y generacion conjunta texto-audio-video, imagen-audio-video e imagen-texto-audio-video.
- Sincronizacion nativa de audio y video dentro de un mismo modelo.
- Upscaling espacial (x2 y x1.5) y temporal (x2) para resolucion y FPS superiores en pipelines multietapa.
- Soporte multilingue declarado en nueve idiomas (en, de, es, fr, ja, ko, zh, it, pt).
- Entrenamiento y ajuste fino: el modelo base es entrenable y admite LoRAs e IC-LoRAs reproducibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Produccion de clips audiovisuales para redes sociales: a partir de una imagen de referencia, el modelo genera video con audio sincronizado en una sola pasada, lo que simplifica el flujo frente a encadenar generadores separados.
- Doblaje y re-sincronizacion de audio: la capacidad audio-a-audio y video-audio permite sustituir o adaptar pistas de audio manteniendo la coherencia con el video original.
- Previsualizacion de storyboards: la variante destilada de 8 pasos con CFG=1 permite iterar rapidamente sobre ideas visuales y sonoras antes de producir versiones de alta calidad con el modelo completo.
- Efectos y postproduccion: el pipeline video-to-video posibilita transformaciones estilisticas de metraje existente, y los upscalers espaciales y temporales permiten escalar el resultado a mayor resolucion y FPS.
- Creacion de contenido multilingue: con soporte para nueve idiomas, el modelo puede generar audio en distintos idiomas para un mismo clip, util en localizacion de contenidos.
- Investigacion en generacion audiovisual: al ser un modelo fundacional con pesos abiertos y codebase de entrenamiento (ltx-trainer), sirve como base para experimentar con LoRAs de estilo, movimiento o parecido en menos de una hora en muchos entornos.
- Prototipado en local: la orientacion a ejecucion local y la integracion con ComfyUI mediante nodos LTXVideo facilitan desplegar flujos de generacion audiovisual en estaciones de trabajo propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el checkpoint completo tiene 22 mil millones de parametros en bf16 y el repositorio ocupa 156 GB, lo que exige GPUs de gama alta o descarga parcial de variantes.
- GPU recomendadas: no disponible de forma explicita; el codebase se ha probado con CUDA >12.7 y PyTorch ~= 2.7, lo que implica GPUs NVIDIA modernas.
- Compatibilidad con GPU de consumo: no disponible; las variantes destiladas de 8 pasos y los LoRAs reducen coste de inferencia, pero no se confirma que quepan en GPUs de consumo.
- Opciones de despliegue: codebase PyTorch oficial (ltx-pipelines), nodos LTXVideo para ComfyUI, y soporte en Diffusers anunciado como proximo.
- Latencia y throughput estimados: no disponible; la variante destilada emplea 8 pasos con CFG=1, lo que reduce el numero de evaluaciones respecto al modelo completo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El modelo no esta disenado ni es capaz de proporcionar informacion factual.
- Como modelo estadistico, puede amplificar sesgos sociales existentes.
- Puede no generar videos que coincidan perfectamente con las instrucciones del prompt.
- El seguimiento de prompts depende en gran medida del estilo de redaccion del prompt.
- Puede generar contenido inapropiado u ofensivo.
- Cuando se genera audio sin habla, la calidad del audio puede ser inferior.
- Restricciones de licencia: se rige por la ltx-2-community-license-agreement; es necesario revisar sus terminos para uso comercial.
- Requisitos de formato: ancho y alto deben ser divisibles por 32, y el numero de fotogramas debe cumplir 8n+1; en caso contrario, hay que rellenar con -1 y recortar.
- El soporte en Diffusers aun no esta disponible (anunciado como proximo).
- La model card declara ingles como idioma del modelo en la seccion de detalles, aunque las etiquetas listan nueve idiomas; conviene validar el rendimiento multilingue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xocabr/LTX-2.3
- Modelo base LTX-2 en Hugging Face: https://huggingface.co/Lightricks/LTX-2
- Paper (arXiv): https://huggingface.co/papers/2601.03233
- Repositorio GitHub: https://github.com/Lightricks/LTX-2
- Licencia: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
- Demo playground image-to-video: https://app.ltx.studio/ltx-2-playground/i2v
- API Playground: https://console.ltx.video/playground/
- Documentacion de integracion con ComfyUI: https://docs.ltx.video/open-source-model/integration-tools/comfy-ui
- Guia de prompting: https://ltx.video/blog/how-to-prompt-for-ltx-2
- README de ltx-pipelines: https://github.com/Lightricks/LTX-2/blob/main/packages/ltx-pipelines/README.md
- README de ltx-trainer: https://github.com/Lightricks/LTX-2/blob/main/packages/ltx-trainer/README.md
- Video de presentacion: https://youtu.be/o-7us-BR_gQ
