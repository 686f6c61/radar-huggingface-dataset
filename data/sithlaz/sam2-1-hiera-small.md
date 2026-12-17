# sithlaz/sam2.1-hiera-small

## Resumen

SAM 2.1 (Segment Anything Model 2.1) es un modelo fundacional de segmentación visual promptable para imágenes y vídeo, desarrollado por FAIR (Meta AI). Este repositorio concreto, `sithlaz/sam2.1-hiera-small`, es una réplica del checkpoint oficial `facebook/sam2.1-hiera-small` publicado bajo licencia Apache 2.0 y con 46 millones de parámetros en el backbone Hiera-small.

El modelo resuelve el problema de la segmentación de objetos a partir de indicaciones (clics positivos o negativos, cajas delimitadoras, máscaras previas) tanto en imágenes estáticas como en secuencias de vídeo, donde propaga las máscaras a lo largo de los fotogramas mediante memoria temporal. Su relevancia radica en que unifica la segmentación de imagen y vídeo en una única arquitectura transformer con un módulo de memoria, algo que los SAM originales no cubrían.

Con solo 46 M de parámetros y un repositorio de 0,4 GB, es una variante ligera pensada para inferencia rápida y despliegue en hardware modesto, manteniendo la interfaz de prompts del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone de imagen Hiera (jerárquico) y módulo de memoria para vídeo |
| Parametros totales | 46.060.866 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos en safetensors, apto para bfloat16) |
| Idiomas soportados | no disponible (modelo visual, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SAM 2.1 emplea un backbone de imagen Hiera jerárquico que extrae características multiescala, seguido de un transformer de memoria que mantiene información de fotogramas anteriores para la segmentación de vídeo. El modelo recibe prompts (puntos, cajas o máscaras) y produce máscaras de segmentación, con un mecanismo de propagación de máscaras (*masklets*) a lo largo de la secuencia de vídeo.

La variante `hiera-small` corresponde al tamaño más pequeño del backbone Hiera dentro de la familia SAM 2.1, con 46 M de parámetros. El modelo se entrenó sobre grandes conjuntos de datos de segmentación de imágenes y vídeo (incluido el dataset SA-V de Meta), aunque los detalles concretos de composición del dataset y número de tokens/imágenes de entrenamiento no están disponibles en la información proporcionada. No se menciona uso de RLHF ni DPO, al tratarse de un modelo de visión sin componente de lenguaje.

## Capacidades

- Segmentación de imágenes a partir de prompts: clics positivos/negativos, cajas delimitadoras y máscaras de refinamiento.
- Segmentación automática de todos los objetos de una imagen mediante el pipeline `mask-generation` de Transformers.
- Segmentación de múltiples objetos simultáneamente en una misma imagen.
- Segmentación y propagación de máscaras en vídeo (*video object segmentation*) con memoria temporal entre fotogramas.
- Generación de múltiples máscaras candidatas por prompt, ordenadas por puntuación de calidad.
- Procesamiento por lotes (batched inference) de varias imágenes.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo, al ser un modelo puramente visual.

## Casos de uso

- Edición de imagen asistida: el modelo permite seleccionar objetos con un clic o una caja para aplicar recortes, retoques o fondos transparentes en herramientas de edición, gracias a su segmentación promptable de alta precisión.
- Rotoscopia y postproducción de vídeo: la propagación de máscaras entre fotogramas permite aislar personas u objetos a lo largo de un plano sin anotar cada frame manualmente.
- Análisis de imágenes médicas o de laboratorio: la segmentación por prompts facilita delimitar regiones de interés (células, tejidos) con intervención mínima del usuario.
- Automatización de anotación de datasets: el pipeline `mask-generation` genera máscaras de todos los objetos de una imagen, acelerando la creación de ground truth para entrenar otros modelos de visión.
- Robótica y visión por computador embebida: con 46 M de parámetros y 0,4 GB de pesos, es viable en GPUs de gama media o incluso en dispositivos edge para tareas de seguimiento de objetos.
- Control de calidad industrial: segmentación de piezas o defectos en imágenes de inspección mediante cajas o puntos de referencia.
- Segmentación interactiva en aplicaciones web: integración en interfaces donde el usuario hace clic sobre una imagen para obtener la máscara del objeto en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en bfloat16 o float16 para los 46 M de parámetros, más el overhead de las activaciones (dependiente de la resolución de imagen y del número de objetos/prompts).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100, etc.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna; también es viable en CPU para imágenes individuales, aunque más lento.
- Opciones de despliegue: librería `transformers` (pipeline `mask-generation`, `Sam2Model`/`Sam2Processor`), y el paquete oficial `sam2` de Facebook Research (`SAM2ImagePredictor`, `SAM2VideoPredictor`). No se menciona soporte de vLLM, llama.cpp ni Ollama (no aplica a modelos de visión de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el backbone Hiera-small está diseñado para ser rápido, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| SAM 2.1 Hiera-small (este) | 46 M | Imagen y vídeo, segmentación promptable | Apache 2.0 | Hugging Face, código oficial en GitHub |
| SAM 2.1 Hiera-base-plus / large | Mayores (no especificados aquí) | Imagen y vídeo, segmentación promptable | Apache 2.0 | Hugging Face, código oficial |
| SAM original (ViT-B/L/H) | 90 M - 640 M | Solo imagen, segmentación promptable | Apache 2.0 | Hugging Face, código oficial |
| Modelos de segmentación tipo Mask2Former / OneFormer | Variable | Imagen, segmentación semántica/instancia | Variable | Hugging Face |

La ventaja diferencial de SAM 2.1 frente al SAM original es el soporte nativo de vídeo con memoria temporal; frente a variantes más grandes de SAM 2.1, la versión Hiera-small sacrifica precisión potencial a cambio de velocidad y huella de memoria reducida.

## Limitaciones y advertencias

- Riesgo de segmentaciones imprecisas en objetos muy pequeños, con oclusión severa o con bordes poco definidos, especialmente al usar el backbone small.
- La propagación en vídeo puede acumular errores (drift) en secuencias largas si los objetos cambian de apariencia o desaparecen temporalmente.
- No es un modelo de lenguaje: no genera texto, no razona sobre la imagen y no admite prompts en lenguaje natural.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del código oficial de `segment-anything-2` y de los datasets de entrenamiento.
- El repositorio `sithlaz/sam2.1-hiera-small` es una réplica no oficial (0 descargas, 0 likes); para producción se recomienda usar el checkpoint oficial `facebook/sam2.1-hiera-small`.
- Los ejemplos de la model card referencian el checkpoint oficial `facebook/sam2.1-hiera-small`, no el de este repositorio.
- No hay información sobre sesgos ni sobre el idioma, al no ser un modelo textual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sithlaz/sam2.1-hiera-small
- Checkpoint oficial: https://huggingface.co/facebook/sam2.1-hiera-small
- Paper SAM 2: https://arxiv.org/abs/2408.00714
- Código oficial: https://github.com/facebookresearch/segment-anything-2/
- Notebooks de demostración: https://github.com/facebookresearch/segment-anything-2/tree/main/notebooks
