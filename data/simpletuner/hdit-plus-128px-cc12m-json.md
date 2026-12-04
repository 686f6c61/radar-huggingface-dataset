# SimpleTuner/hdit-plus-128px-cc12m-json

## Resumen

SimpleTuner/hdit-plus-128px-cc12m-json es un modelo de difusion texto-a-imagen entrenado desde cero por el proyecto SimpleTuner, una herramienta de fine-tuning de modelos generativos. Se trata de una variante del modelo HDit+ (un transformer de difusion con atencion completa) especializada en generar imagenes de resolucion muy baja, 128x128 pixeles, condicionadas por prompts estructurados en formato JSON en lugar de texto libre. El modelo se publica como pesos completos en formato diffusers y safetensors, con 144.156.672 parametros totales.

Su relevancia es fundamentalmente experimental: sirve como referencia para investigar el efecto del condicionamiento estructurado (descripcion de alto nivel, estilo, paleta de colores y descomposicion composicional con bounding boxes) en la generacion de imagenes, y como base para fine-tuning posterior con SimpleTuner. No es un modelo orientado a produccion ni a calidad fotografica, sino una pieza de investigacion sobre representaciones de prompt enriquecidas y control composicional.

El modelo se entreno con flow matching y un esquema de entrenamiento con seleccion de candidatos (XM), y no se entreno el text encoder, por lo que puede reutilizarse el original. La resolucion nativa de 128x128 y el uso de prompts JSON lo alejan de los modelos texto-a-imagen convencionales orientados a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (HDit+), prediccion flow matching |
| Parametros totales | 144.156.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32/bf16) |
| Idiomas soportados | no disponible (condicionamiento via JSON estructurado, no texto libre multilingue) |
| Licencia | other (licencia personalizada, ver model card) |
| Formato de pesos | safetensors y diffusers; incluye variante EMA en safetensors y pt |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion de la familia HDit+ con prediccion de tipo flow matching, entrenado desde cero durante 1 epoca y 107.331 pasos con un learning rate de 0,0002 y schedule constant_with_warmup (100 pasos de warmup). Se uso el optimizador muP-AdamW, un batch efectivo de 256 (micro-batch de 32 en 8 GPUs), gradient checkpointing y un max grad value de 2.0. La precision de los parametros entrenables no se especifica y la del modelo base se mantiene sin cambios.

El entrenamiento incorpora un modo XM (seleccion de candidatos) con 2 candidatos por muestra, seleccion a nivel de muestra y objetivo de ruido, lo que sugiere un esquema de seleccion de ruido o de muestras durante el entrenamiento. Los datasets declarados son cc12m-structured-128 (muestras aceptadas desconocidas) y scaleedit-edits (11.078.792 muestras aceptadas, 43.288 batches por rank). El text encoder no se entreno, por lo que el condicionamiento textual depende de un encoder preexistente reutilizado. La innovacion principal es el uso de prompts JSON estructurados con descripcion de alto nivel, estilo, paleta y descomposicion composicional con bounding boxes, lo que permite un control espacial explicito sobre la generacion.

## Capacidades

- Generacion texto-a-imagen condicionada por prompts JSON estructurados con campos de descripcion, estilo, paleta y composicion.
- Generacion imagen-a-imagen (pipeline declarado image-to-image).
- Control composicional mediante bounding boxes y descripciones por elemento en el prompt.
- Control de paleta de colores mediante codigos hexadecimales en el prompt.
- Generacion a resolucion fija de 128x128 pixeles.
- Inferencia con FlowMatchEulerDiscreteScheduler, CFG 3.0 y 30 pasos.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni vision (es un modelo generativo de imagen, no un LLM).
- Soporte multilingue: no disponible; el condicionamiento es estructural (JSON), no linguistico.

## Casos de uso

- Investigacion sobre condicionamiento estructurado: permite estudiar como afecta un prompt JSON con campos explicitos (estilo, paleta, bounding boxes) a la generacion, comparandolo con prompts de texto libre en el mismo dataset.
- Generacion controlada de composiciones simples: util para prototipar escenas con objetos colocados en posiciones concretas mediante bounding boxes, a baja resolucion y como prueba de concepto.
- Base para fine-tuning con SimpleTuner: al publicarse pesos completos y variante EMA, sirve como punto de partida para adaptar el modelo a dominios o estilos concretos con la propia herramienta.
- Experimentos de flow matching: util como banco de pruebas para comparar schedules, samplers y tecnicas de entrenamiento en modelos de difusion pequenos (144M parametros).
- Generacion de datasets sinteticos a baja resolucion: puede emplearse para producir pares imagen-prompt estructurado en tareas de aumentacion o preentrenamiento de otros modelos.
- Estudio de seleccion de candidatos (XM): el modo XM con 2 candidatos permite analizar el efecto de la seleccion de muestras o ruido en la calidad final.
- Docencia y divulgacion: modelo pequeno y de codigo abierto para explicar pipelines diffusers, flow matching y condicionamiento estructurado sin requerir hardware de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 144M parametros, el modelo cabe holgadamente en GPUs de consumo; en float32 ocupa aproximadamente 0,6 GB solo en pesos, y el pipeline completo (con text encoder y VAE) requiere unos pocos GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo.
- Opciones de despliegue: diffusers (pipeline oficial), y potencialmente llama.cpp/Ollama no aplican (no es un LLM); para difusion se usaria diffusers o ComfyUI si se adapta el pipeline.
- Latencia y throughput estimados: no disponibles; a 128x128 y 30 pasos la generacion deberia ser muy rapida en cualquier GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| SimpleTuner/hdit-plus-128px-cc12m-json | 144M | 128x128, prompt JSON | other | Hugging Face, diffusers |
| Stable Diffusion 1.5 | ~860M | 512x512, texto libre | CreativeML OpenRAIL-M | Hugging Face, amplia comunidad |
| SDXL | ~2,6B | 1024x1024, texto libre | CreativeML OpenRAIL++-M | Hugging Face |
| PixArt-alpha | ~600M | 1024x1024, texto libre | OpenRAIL | Hugging Face |

La comparacion directa es limitada: el modelo de SimpleTuner es mucho mas pequeno, opera a 128x128 y usa condicionamiento JSON, mientras que los alternativos son modelos de proposito general a mayor resolucion y con prompts de texto libre. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Resolucion nativa muy baja (128x128), insuficiente para la mayoria de aplicaciones practicas de imagen.
- El condicionamiento requiere un formato JSON especifico; prompts de texto libre pueden no funcionar correctamente.
- El text encoder no se entreno, por lo que la calidad del condicionamiento depende del encoder reutilizado.
- Licencia "other": es necesario revisar los terminos exactos en la model card antes de cualquier uso comercial.
- Etiqueta not-for-all-audiences: el dataset de entrenamiento (cc12m, scaleedit-edits) puede contener contenido no apto para todos los publicos; se recomienda filtrar salidas.
- Riesgo de sesgos y alucinacion visual derivado de los datos de entrenamiento (CC12M y ScaleEdit), no auditados en la informacion disponible.
- Entrenado solo 1 epoca; la variante EMA puede sentirse menos entrenada que el modelo completo.
- No hay informacion sobre idiomas soportados ni sobre evaluacion de calidad; no apto para produccion sin validacion previa.
- Tamano del repo de 445,5 GB, lo que implica una descarga y almacenamiento considerables.

## Enlaces

- Hugging Face: https://huggingface.co/SimpleTuner/hdit-plus-128px-cc12m-json
- SimpleTuner (repositorio del proyecto): no disponible en la informacion proporcionada
- Paper de HDit+: no disponible en la informacion proporcionada
- Dataset CC12M: no disponible en la informacion proporcionada
- Dataset ScaleEdit: no disponible en la informacion proporcionada
