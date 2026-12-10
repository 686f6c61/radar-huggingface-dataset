# SimpleTuner/moss-image-sft-anyflow-stage2

## Resumen

MOSS-Image SFT AnyFlow stage2 es un adaptador LoRA de destilación para el modelo de difusión de imágenes MOSS-Image-SFT, desarrollado por OpenMOSS-Team y publicado por SimpleTuner. El adaptador transforma el modelo base, que requiere múltiples pasos de muestreo, en un modelo de inferencia de pocos pasos (few-step) mediante una combinación de destilación on-policy DMD (Distribution Matching Distillation) y un modelo forward MeanFlow entrenado conjuntamente. El resultado es un adaptador que permite generar imágenes con tan solo 4 pasos de inferencia y CFG 1, reduciendo drásticamente el coste computacional.

El adaptador se entrenó sobre el checkpoint SFT de MOSS-Image (revisión `fc5de0d56fc910cbca6f6625a70f5f582b26deb1`) con un LoRA de rango 128 en BF16, usando 8 GPUs H100 y un batch global de 16. El proceso consta de dos etapas: una primera etapa de 100.000 actualizaciones con tasa de aprendizaje 6e-5 y una segunda etapa de 1.500 actualizaciones con tasa 2e-6, partiendo del adaptador EMA final de la primera etapa. El adaptador final (update 1.500) se distribuye en formato safetensors y se integra mediante la librería SimpleTuner.

La relevancia de esta publicación radica en que demuestra la viabilidad de aplicar técnicas de destilación AnyFlow (basadas en los experimentos Anima AnyFlow) a modelos de difusión de imágenes de nueva generación como MOSS-Image, permitiendo despliegues en producción con latencias muy reducidas. El repositorio ocupa 3,9 GB e incluye checkpoints intermedios, imágenes de validación y archivos de configuración del entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo de difusión MOSS-Image (transformer de difusión) |
| Parámetros totales | no disponible (LoRA de rango 128 sobre el modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | BF16 (entrenamiento e inferencia del adaptador); el modelo base admite las cuantizaciones de diffusers |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`) |
| Modelo base | OpenMOSS-Team/MOSS-Image-SFT |
| Rango LoRA | 128 |
| Precisión de entrenamiento | BF16 |
| Hardware de entrenamiento | 8x H100 |
| Pasos de inferencia | 4 (validación) |
| CFG en inferencia | 1.0 |
| Resoluciones de entrenamiento | 512px y 1024px (mezcla 50/50 en stage 1 tras update 25.000); 2048px añadido temporalmente entre updates 20.000 y 25.000 |

## Arquitectura y entrenamiento

El adaptador se construye sobre MOSS-Image-SFT, un modelo de difusión de imágenes basado en transformer. La técnica de destilación empleada es AnyFlow, que combina DMD on-policy con un modelo forward MeanFlow co-entrenado. El entrenamiento sigue la receta de los experimentos Anima AnyFlow, usando las configuraciones stage1-v2 y dmd-v5. Se emplea un LoRA de rango 128 en BF16 con dropout de LoRA y de caption a cero, microbatch 2, acumulación de gradiente 1 y batch global 16 sobre 8 GPUs H100.

Los datos de entrenamiento consisten en una mezcla 50/50 de CC12M (con captions largos estructurados, usando explícitamente `long_caption` y preservando párrafos) y e621 (con sus captions originales), con cada fuente limitada a 65.536 imágenes. Se usan recortes cuadrados aleatorios y la rejilla de ruido nativa sin desplazamiento de MOSS. La etapa 1 se ejecuta durante 100.000 actualizaciones con tasa 6e-5 y decaimiento EMA por paso de 0.995; la etapa 2 parte del adaptador EMA final de la etapa 1 con estado de optimizador y scheduler frescos, ejecutando 1.500 actualizaciones a tasa 2e-6 con decaimiento EMA de 0.99. La escala de fusión de guidance es 3, y la etapa 2 usa guidance de score real 3 y pérdida forward co-entrenada. La validación emplea 4 pasos de muestreo, CFG 1, semilla 42, a 512px y 1024px, con schedule MOSS sin desplazamiento y snapping a la rejilla nativa. Se aplicó una corrección de schedule (flow-schedule fix, PR #3278) a partir del update 1.000 de la etapa 1.

## Capacidades

- Generación de imágenes texto-a-imagen con el modelo base MOSS-Image-SFT.
- Inferencia de pocos pasos: 4 pasos de muestreo con CFG 1.0, lo que reduce la latencia frente al muestreo completo del modelo base.
- Destilación AnyFlow con DMD on-policy y MeanFlow forward co-entrenado.
- Soporte de resolución 512px y 1024px (y entrenamiento temporal a 2048px en la etapa 1).
- Integración con la librería diffusers y con el pipeline `MOSSImagePipeline` de SimpleTuner.
- Carga del adaptador mediante `load_lora_weights` con parámetros `flowmap_deltatime_type="r"` y `flowmap_gate_value=0.25`.
- Compatibilidad con el scheduler `AnyFlowValidationScheduler` sobre `MOSSImageScheduler`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo de texto, al tratarse de un adaptador de generación de imágenes.

## Casos de uso

- Generación de imágenes en producción con baja latencia: gracias a los 4 pasos de inferencia y CFG 1, el adaptador permite servir un endpoint texto-a-imagen con un coste por petición muy inferior al del modelo base sin destilar, adecuado para APIs de generación de imágenes en tiempo casi real.
- Prototipado rápido de conceptos visuales: un equipo de diseño puede generar borradores de imágenes a 512px en pocos pasos para iterar sobre ideas antes de recurrir a un muestreo de mayor calidad con el modelo base.
- Generación de imágenes a 1024px para contenido editorial: el adaptador se entrenó con una mezcla de 512px y 1024px, por lo que puede producir imágenes de resolución media-alta para blogs, presentaciones o materiales de marketing con un coste computacional contenido.
- Integración en pipelines de diffusers: al ser un LoRA en safetensors cargable con `load_lora_weights`, se puede incorporar en flujos existentes basados en diffusers sin reentrenar el modelo base, facilitando el despliegue en infraestructuras ya establecidas.
- Experimentación en investigación sobre destilación de difusión: el repositorio incluye checkpoints intermedios (250, 500, 750, 1.000, 1.250, 1.500), imágenes de validación con comparativas live/EMA y archivos de configuración (`training_config.json`, `dataloader.json`, `prompts.json`), lo que lo convierte en un material útil para estudiar el efecto de AnyFlow y DMD en modelos de imagen.
- Generación de imágenes con control de coste en GPUs de gama alta: al requerir 4 pasos y CFG 1, el adaptador reduce el número de evaluaciones del transformer por imagen, lo que permite aumentar el throughput en GPUs como H100 o A100 en comparación con el muestreo completo.
- Evaluación comparativa de técnicas de aceleración: sirve como referencia para comparar la calidad de imágenes generadas con 4 pasos AnyFlow frente a otros métodos de destilación o al modelo base con más pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta la configuración de validación (4 pasos, CFG 1, semilla 42, 512px y 1024px) y enlaza a las imágenes de validación del repositorio, pero no incluye métricas cuantitativas como FID, CLIP score u otras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base MOSS-Image-SFT y de la precisión. El adaptador LoRA en BF16 es ligero, pero el modelo base debe cargarse completo en memoria.
- GPU recomendadas: el entrenamiento se realizó con 8x H100. Para inferencia se recomienda una GPU con suficiente VRAM para el modelo base en BF16 (H100, A100 80GB); no se especifica el mínimo.
- Cabe en GPU de consumo: no disponible. No se documenta el comportamiento en RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: `MOSSImagePipeline` de SimpleTuner con diffusers; carga del adaptador mediante `load_lora_weights`; scheduler `AnyFlowValidationScheduler` sobre `MOSSImageScheduler` con `shift=1.0`.
- Latencia y throughput estimados: no disponibles. La reducción a 4 pasos con CFG 1 implica menos evaluaciones del transformer que el muestreo completo, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| SimpleTuner/moss-image-sft-anyflow-stage2 | LoRA de destilación AnyFlow sobre MOSS-Image-SFT | 4 (CFG 1) | Apache 2.0 | Hugging Face |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo base de difusión de imágenes | no disponible (muestreo completo) | no disponible en la información | Hugging Face |
| Anima AnyFlow (bghira/anima-anyflow-e621-stage1-v2, dmd-v5) | Recetas de destilación AnyFlow de referencia | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento cuantitativo para establecer una comparación de calidad (FID, CLIP score) con alternativas. La comparación se limita a aspectos de configuración y disponibilidad.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base OpenMOSS-Team/MOSS-Image-SFT en la revisión `fc5de0d56fc910cbca6f6625a70f5f582b26deb1` para funcionar correctamente.
- Dependencia de SimpleTuner: la inferencia documentada usa clases específicas de SimpleTuner (`MOSSImagePipeline`, `AnyFlowValidationScheduler`), lo que limita su uso a entornos que integren esta librería.
- Sesgos conocidos: el entrenamiento usa CC12M y e621; esta última es una fuente con contenido para adultos y sesgos propios de su comunidad, lo que puede influir en la distribución de salidas. No se documentan análisis de sesgo.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir contenido incoherente o no fiel al prompt, especialmente con 4 pasos de inferencia.
- Limitaciones de resolución: entrenado principalmente con mezcla 512px/1024px; el uso a 2048px solo se cubrió parcialmente entre los updates 20.000 y 25.000 de la etapa 1.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las licencias del modelo base y de los datasets empleados (CC12M y e621), que no se redistribuyen en este repositorio.
- Los archivos de dataset no se redistribuyen; la reproducibilidad del entrenamiento depende de acceso externo a CC12M y e621.
- No se documentan idiomas soportados ni evaluación multilingüe de los prompts.
- El repositorio tiene muy pocas descargas (21) y ningún like en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/SimpleTuner/moss-image-sft-anyflow-stage2
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Colección Anima AnyFlow: https://huggingface.co/collections/bghira/anyflow-anima-v10
- Configuración stage1-v2: https://huggingface.co/bghira/anima-anyflow-e621-stage1-v2
- Configuración dmd-v5: https://huggingface.co/bghira/anima-anyflow-e621-dmd-v5
- Dataset CC12M: https://huggingface.co/datasets/laion/conceptual-captions-12m-webdataset
- Captions estructurados CC12M: https://huggingface.co/datasets/webshart/cc12m-structured-captions
- Dataset e621: https://huggingface.co/datasets/NebulaeWis/e621-2024-webp-4Mpixel
- Corrección de schedule (PR #3278): https://github.com/bghira/SimpleTuner/pull/3278
- Checkpoint final: https://huggingface.co/SimpleTuner/moss-image-sft-anyflow-stage2/checkpoint-1500/pytorch_lora_weights.safetensors
- Imágenes de validación: https://huggingface.co/SimpleTuner/moss-image-sft-anyflow-stage2/validation_images
