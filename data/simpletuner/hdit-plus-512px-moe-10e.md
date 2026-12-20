# SimpleTuner/hdit-plus-512px-moe-10e

## Resumen

SimpleTuner/hdit-plus-512px-moe-10e es un ajuste fino (finetune) de rango completo del modelo base SimpleTuner/hdit-plus-512px, publicado por el proyecto SimpleTuner. Se trata de un modelo de difusion para generacion de imagenes a partir de texto (text-to-image) y de imagen a imagen (image-to-image), con arquitectura HDiT+ (un transformer de difusion jerarquico con componentes de mezcla de expertos, segun indica el propio nombre del repositorio). El modelo se distribuye en formato diffusers con pesos safetensors y esta pensado para ejecutarse mediante el pipeline HDiTPlusPipeline incluido en la libreria SimpleTuner.

El entrenamiento se realizo durante 450.480 pasos con un tamano de lote efectivo de 2.048 y 64 GPU, usando prediccion de flow matching, optimizador AdamW en bf16 con parametrizacion muP y una tasa de aprendizaje constante con calentamiento de 100 pasos. El conjunto de datos combina varias fuentes de imagenes a 512 px (monet-512, midjourney-v6-512, dalle3-512, e621-2024, photo-aesthetics, photo-anatomy y cc12m-json-512), lo que da al modelo una mezcla amplia de estilos artisticos, fotografia y datos web.

Su relevancia practica radica en que es un ejemplo reproducible de ajuste completo (no LoRA) sobre una arquitectura de difusion reciente, con receta de entrenamiento documentada y un pipeline de inferencia concreto. No obstante, el repositorio ocupa 586,5 GB, la licencia es "other" y no se han publicado especificaciones detalladas de parametros ni resultados de benchmarks, por lo que su uso en produccion requiere evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HDiT+ (transformer de difusion jerarquico, variante MoE segun el nombre del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | no disponible (las indicaciones de texto dependen del codificador de texto del modelo base, no entrenado en este finetune) |
| Licencia | other |
| Formato de pesos | safetensors (formato diffusers), mas un archivo .pt para EMA y continuacion de entrenamiento |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de rango completo ("full rank finetune") derivado de SimpleTuner/hdit-plus-512px. La arquitectura corresponde a HDiT+ (Hierarchical Diffusion Transformer Plus), una familia de transformers de difusion disenada para generacion de imagenes, con el sufijo "moe" en el identificador que sugiere el uso de mezcla de expertos. El tipo de prediccion es flow matching, y la inferencia se realiza con FlowMatchEulerDiscreteScheduler, un scheduler de tipo Euler discreto para modelos de flujo. El codificador de texto no fue entrenado en este finetune, por lo que debe reutilizarse el del modelo base.

El entrenamiento se llevo a cabo durante 450.480 pasos (0 epocas registradas) con tasa de aprendizaje 0,0002, planificador constant_with_warmup con 100 pasos de calentamiento, clipping de gradiente de 2,0, tamano de lote efectivo 2.048 (micro-lote 32, acumulacion de gradiente 1) y 64 GPU. Se activo gradient checkpointing y se uso un dropout de caption del 10 %. El optimizador fue adamw_bf16 con parametrizacion muP y epsilon 1e-8, con precision pura BF16 en los parametros entrenables y precision del modelo base sin cambios. Los datos de entrenamiento provienen de siete conjuntos a 512 px: monet-512, midjourney-v6-512, dalle3-512, e621-2024, photo-aesthetics, photo-anatomy y cc12m-json-512; el numero de muestras aceptadas no se documento. Se genero ademas un promedio exponencial de pesos (EMA) en safetensors para inferencia y en .pt para continuar el ajuste.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con indicaciones descriptivas, como la usada en validacion: "A red cube to the left of a blue sphere on a pale wooden table".
- Generacion de imagen a imagen (image-to-image), segun las etiquetas del repositorio.
- Soporte de indicaciones negativas (negative prompt) para excluir artefactos como "blurry, cropped, ugly".
- Generacion a varias resoluciones: la validacion cubre 256x256, 512x512 y 1024x1024.
- Control de la fuerza de condicionamiento mediante guidance scale (CFG 4,0 en validacion) y CFG rescale.
- Inferencia con 30 pasos y scheduler FlowMatchEulerDiscreteScheduler.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio; es un modelo puramente generativo de imagenes.
- No se documenta soporte multilingue explicito; el comportamiento linguistico depende del codificador de texto del modelo base.

## Casos de uso

- Generacion de ilustraciones conceptuales para prototipado: el modelo puede producir imagenes a 512x512 o 1024x1024 a partir de indicaciones descriptivas, util para maquetas de producto o escenas de ejemplo en documentacion tecnica.
- Pruebas de composicion y disposicion espacial: la indicacion de validacion (cubo rojo a la izquierda de una esfera azul sobre una mesa de madera) sugiere que el modelo se evaluo en tareas de relacion espacial entre objetos, util para validar pipelines de generacion controlada.
- Ajuste de estilos artisticos: al haberse entrenado con monet-512, midjourney-v6-512 y dalle3-512, puede emplearse para explorar estilos pictoricos y de sintesis de imagen en proyectos creativos.
- Generacion de imagenes fotorrealistas: los conjuntos photo-aesthetics y photo-anatomy apuntan a un uso en retrato y fotografia de producto, aunque requiere evaluacion de sesgos y calidad.
- Investigacion en difusion con flow matching: el modelo sirve como referencia reproducible de un finetune completo sobre HDiT+ con receta documentada (pasos, lr, muP, EMA), util para estudiar el efecto de hiperparametros en modelos de difusion.
- Integracion en pipelines de SimpleTuner/diffusers: al exponerse como HDiTPlusPipeline, puede cargarse en scripts de Python con torch y ejecutarse en CUDA, MPS o CPU, lo que facilita su inclusion en flujos de generacion por lotes.
- Generacion de imagen a imagen para edicion o variaciones: la etiqueta image-to-image permite usarlo como base para tareas de retoque o transformacion de imagenes existentes, siempre que se valide la calidad resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 586,5 GB, pero el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de ese dato.
- GPU recomendadas: no disponibles. El entrenamiento se realizo con 64 GPU, pero no se especifica el modelo.
- Compatibilidad con GPU de consumo: no disponible; debe comprobarse cargando el pipeline en bf16 y midiendo el consumo real.
- Opciones de despliegue: pipeline HDiTPlusPipeline de SimpleTuner (compatible con diffusers), con carga directa en bf16 mediante `from_pretrained(model_id, torch_dtype=torch.bfloat16)`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles. La validacion usa 30 pasos de inferencia, lo que da una referencia del coste computacional por imagen, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleTuner/hdit-plus-512px-moe-10e | no disponible | 256x256, 512x512, 1024x1024 | sin benchmarks publicados | other | Hugging Face, diffusers |
| SimpleTuner/hdit-plus-512px (modelo base) | no disponible | 512 px (segun nombre) | sin benchmarks publicados | other | Hugging Face, diffusers |
| Otros modelos text-to-image de difusion (p. ej. familia SDXL, Flux) | no disponible en esta ficha | no disponible | no disponible | variable | Hugging Face, diffusers |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; la comparacion se limita a la relacion con su modelo base y a la disponibilidad en el ecosistema diffusers.

## Limitaciones y advertencias

- La licencia es "other": no se especifican los terminos exactos de uso comercial, por lo que debe revisarse el texto completo de la licencia antes de cualquier despliegue en produccion.
- El repositorio incluye la etiqueta "not-for-all-audiences" y se entreno con el conjunto e621-2024, por lo que puede generar contenido para adultos o no apto para todo publico; es necesario aplicar filtros y politicas de moderacion.
- No se han publicado especificaciones de parametros, cuantizacion ni benchmarks, lo que impide estimar con rigor calidad, sesgos o requisitos de hardware.
- El codificador de texto no fue entrenado en este finetune; el rendimiento linguistico y multilingue depende del modelo base y no esta documentado.
- Riesgo de alucinacion visual y artefactos propios de los modelos de difusion (deformaciones anatomicas, texto ilegible, composiciones incoherentes), especialmente con indicaciones complejas o resoluciones altas.
- Los datos de entrenamiento incluyen fuentes web (cc12m) y conjuntos sinteticos (midjourney-v6, dalle3), lo que puede introducir sesgos de estilo y de representacion no medidos.
- El tamano del repositorio (586,5 GB) implica costes de almacenamiento y descarga elevados; conviene verificar que variante de pesos (completa o EMA) se necesita para inferencia.
- No hay informacion sobre latencia, throughput ni requisitos de VRAM verificados; cualquier estimacion debe obtenerse mediante pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SimpleTuner/hdit-plus-512px-moe-10e
- Modelo base: https://huggingface.co/SimpleTuner/hdit-plus-512px
- Proyecto SimpleTuner: no disponible en la informacion proporcionada
- Paper de HDiT+: no disponible en la informacion proporcionada
- Demos o blogs adicionales: no disponibles en la informacion proporcionada
