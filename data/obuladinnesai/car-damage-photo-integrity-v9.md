# obuladinnesai/car-damage-photo-integrity-v9

## Resumen

Car Damage Photo Integrity v9 es un modelo de visión por computador desarrollado por Sai Charan Obuladinne (usuario `obuladinnesai` en Hugging Face) orientado a la detección y localización de ediciones generadas por IA en fotografías de daños de vehículos. Su función concreta es identificar regiones manipuladas mediante inpainting (difusión o LaMa) que añaden, eliminan o exageran daños en la carrocería, devolviendo un mapa de calor de manipulación, una puntuación de sospecha a nivel de imagen y un indicador binario según un umbral publicado.

El modelo se construye sobre `timm/convnext_tiny.fb_in22k` como backbone, con una cabeza de segmentación personalizada denominada `LocNet`, y cuenta con 29.430.892 parámetros totales en formato safetensors. Se entrenó sobre el dataset CarDD (`shawnmichael/CarDD`) y se distribuye bajo licencia Apache-2.0, con un tamaño de repositorio de 0,1 GB que facilita su despliegue en entornos con recursos limitados.

Es relevante en el contexto del peritaje de siniestros y la verificación de imágenes en flujos de seguros, donde la manipulación de fotos de daños puede afectar a la evaluación de reclamaciones. No obstante, el propio autor advierte que el modelo no evalúa la gravedad del daño, no estima costes de reparación y no certifica autenticidad; es una herramienta de investigación forense, no un sistema probatorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ConvNeXt-Tiny (timm/convnext_tiny.fb_in22k) con cabeza de segmentación personalizada LocNet |
| Parametros totales | 29.430.892 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen redimensionada a lado máximo 1600 px en condición `upload`) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (con advertencia del autor sobre los datos de origen) |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json`, `inference.py` y `model_v9.py` |

## Arquitectura y entrenamiento

El modelo es una red convolucional basada en ConvNeXt-Tiny preentrenada en ImageNet-22k (`fb_in22k`) y afinada para una tarea de segmentación forense. Sobre el backbone se añade una cabeza `LocNet` que produce un mapa de calor de localización de manipulación y una puntuación agregada a nivel de imagen. No emplea arquitectura transformer generativa ni mecanismos de atención de contexto largo; su dominio es exclusivamente la imagen.

El entrenamiento se realizó sobre el dataset CarDD, orientado a daños en vehículos. La model card no detalla el número de tokens ni la composición exacta del dataset de entrenamiento, ni especifica si se aplicaron técnicas de RLHF/DPO (no aplicables en este dominio). Sí se documentan tres condiciones de inferencia (`upload`, `jpeg_q90`, `native`) con umbrales publicados por condición, lo que sugiere que la calibración del umbral forma parte del diseño. El autor indica que las escenas completamente generadas por IA son un caso débil documentado, es decir, el modelo está optimizado para ediciones localizadas, no para imágenes sintéticas completas.

## Capacidades

- Detección de manipulación a nivel de imagen: devuelve una puntuación de sospecha y un flag binario según umbral.
- Localización de la edición: genera un mapa de calor (heatmap) que señala las regiones manipuladas.
- Detección de inpainting por difusión y por LaMa en fotografías de daños de vehículos.
- Identificación de ediciones que añaden, eliminan o exageran daños en la carrocería.
- Inferencia local en CPU y GPU mediante PyTorch, con código de inferencia incluido en el repositorio.
- Soporte de tres condiciones de preprocesado (`upload`, `jpeg_q90`, `native`) con umbrales calibrados por condición.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Verificación de fotos en reclamaciones de seguros: el modelo puede marcar imágenes sospechosas antes de la peritación, usando el flag binario y el heatmap para priorizar la revisión manual de expedientes con indicios de inpainting.
- Auditoría de integridad en flujos de peritaje remoto: integrado como paso previo a un sistema de detección de daños, permite descartar fotos manipuladas antes de que alimenten un pipeline de estimación.
- Investigación forense de imágenes: el heatmap sirve como evidencia visual para estudiar la localización de ediciones producidas por difusión o LaMa en estudios académicos.
- Evaluación de modelos generativos de inpainting: permite medir la detectabilidad de ediciones localizadas generadas por modelos de difusión en un dominio concreto (vehículos).
- Desarrollo de herramientas de foto-integridad: el repositorio `claim-photo-toolkit` y la demo en navegador permiten prototipar interfaces de verificación sin instalación.
- Formación y docencia en visión por computador: al ser un modelo pequeño (29,4 M de parámetros, 0,1 GB) con código de inferencia incluido, es adecuado para prácticas de segmentación forense y despliegue en CPU.
- Despliegue en entornos con recursos limitados: la condición `upload` permite procesar fotos de móvil con unos 5,5 GB de RAM y 11 s en CPU para una imagen de 12 MP, lo que habilita su uso en servidores modestos.

## Benchmarks y rendimiento

La model card incluye un ejemplo trabajado con una foto CC0 de accidente y una copia editada con LaMa (panel delantero abollado, 3,5 % de la imagen, guardado como PNG), evaluado en la revisión fijada con `--condition upload`:

| Imagen | Puntuación | Umbral | Marcada | Heatmap frente a máscara real |
|---|---:|---:|---|---|
| Foto sin editar | -5,19 | 4,19 | no | en blanco |
| Copia editada con LaMa | (truncado en la información disponible) | 4,19 | (truncado) | (truncado) |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de segmentación de imágenes. Tampoco se documentan métricas agregadas de precisión, recall o IoU sobre el conjunto de evaluación en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 29,4 M de parámetros en safetensors, el checkpoint ocupa aproximadamente 0,1 GB, por lo que la VRAM necesaria es reducida (del orden de cientos de MB a pocos GB según resolución y lote).
- GPU recomendadas: cualquier GPU con soporte PyTorch (RTX 4090, A100, H100) es sobradamente suficiente; el modelo también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna; incluso en CPU es viable.
- Opciones de despliegue: PyTorch local mediante `inference.py` del repositorio o del toolkit `claim-photo-toolkit`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: para una foto de 12 MP en CPU, la condición `jpeg_q90` requirió unos 14 GB de RAM y 106 s, frente a 5,5 GB y 11 s con `upload`. No se documentan cifras en GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de detección y localización de inpainting en fotografías de vehículos, ni datos de rendimiento de alternativas. Se puede señalar que el modelo se apoya en ConvNeXt-Tiny (`timm/convnext_tiny.fb_in22k`) como backbone, pero no se ofrecen comparaciones cuantitativas con otros detectores forenses.

## Limitaciones y advertencias

- No evalúa la gravedad del daño, no estima costes de reparación y no certifica autenticidad ni prueba fraude.
- Las escenas completamente generadas por IA son un caso débil documentado; el modelo está optimizado para ediciones localizadas.
- El umbral de decisión depende de la condición de preprocesado (`upload`, `jpeg_q90`, `native`); usar la condición incorrecta invalida la comparación con los umbrales publicados.
- La condición `native` no se recomienda para comparaciones de benchmark porque las diferencias de formato de archivo afectaron a la evaluación original.
- El modelo no carga mediante `transformers.pipeline("image-classification")`; requiere el código `LocNet` incluido en el repositorio.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en la localización; no se documentan métricas agregadas de error en la información disponible.
- La licencia declarada es Apache-2.0, pero el autor incluye una advertencia sobre los datos de origen (upstream-data caveat) que conviene revisar antes de uso comercial.
- No soporta texto, multilingüismo, tool calling ni agentes; su ámbito es exclusivamente la imagen.
- Los resultados de los motores de búsqueda web incluidos en la consulta corresponden a servicios de edición de imágenes no relacionados con este modelo y no deben considerarse documentación técnica del mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obuladinnesai/car-damage-photo-integrity-v9
- Demo en navegador: https://huggingface.co/spaces/obuladinnesai/claim-photo-integrity-demo
- Repositorio GitHub del toolkit: https://github.com/saiobuladinne/claim-photo-toolkit
- Ejemplos del toolkit: https://github.com/saiobuladinne/claim-photo-toolkit/tree/main/examples
- Backbone base: https://huggingface.co/timm/convnext_tiny.fb_in22k
- Dataset CarDD: https://huggingface.co/datasets/shawnmichael/CarDD
- API de descargas: https://huggingface.co/api/models/obuladinnesai/car-damage-photo-integrity-v9?expand[]=downloadsAllTime
