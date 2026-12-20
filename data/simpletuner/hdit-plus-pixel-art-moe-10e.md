# SimpleTuner/hdit-plus-pixel-art-moe-10e

## Resumen

SimpleTuner/hdit-plus-pixel-art-moe-10e es un ajuste fino completo (full rank finetune) del modelo base SimpleTuner/hdit-plus-512px-moe-10e, desarrollado por el equipo de SimpleTuner. Se trata de un modelo de difusion text-to-image e image-to-image basado en la arquitectura HDiT+ (una variante de Diffusion Transformer con mezcla de expertos, segun indica el sufijo "moe" del identificador) especializado en la generacion de arte pixelado (pixel art) a resoluciones de 128, 256, 512 y 1024 pixeles.

El modelo resuelve el problema de generar imagenes con estetica pixel art coherente y controlable mediante prompts de texto, algo que los modelos de difusion genericos suelen abordar de forma deficiente sin un ajuste especifico. Su relevancia radica en que demuestra un pipeline de entrenamiento reproducible con SimpleTuner sobre un modelo MoE de difusion, con configuracion de flow matching y entrenamiento multi-resolucion.

El repositorio ocupa 121,2 GB y se distribuye en formato safetensors compatible con diffusers y con el pipeline propio de SimpleTuner. La model card no proporciona datos sobre el numero de parametros, la longitud de contexto textual ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HDiT+ (Diffusion Transformer con mezcla de expertos, segun el identificador "moe"); prediccion por flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible; la model card solo documenta carga en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; no se detalla el texto en la informacion disponible) |
| Formato de pesos | safetensors (compatible con diffusers); variante EMA tambien en safetensors y archivo .pt para continuar el ajuste fino |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de rango completo derivado de SimpleTuner/hdit-plus-512px-moe-10e. La arquitectura subyacente es HDiT+, un Diffusion Transformer con mezcla de expertos y prediccion mediante flow matching (`flow_matching[]`), entrenado con el optimizador `adamw_bf16` con muP activado (`mup=true`, `eps=1e-8`), precision pura BF16 en parametros entrenables y `no_change` en la precision del modelo base.

El entrenamiento se realizo durante 2 epocas y 4085 pasos, con tasa de aprendizaje 2e-05, esquema `constant_with_warmup` con 100 pasos de calentamiento, recorte de gradiente maximo de 2.0, tamano de lote efectivo de 1024 (micro-lote de 32, acumulacion de gradiente de 1 paso) distribuido en 32 GPU, y gradient checkpointing activado. Se aplico dropout de caption del 10,0 %. El modo de entrenamiento XM estaba activado con 2 candidatos, ambito de seleccion `sample`, objetivo de entrenamiento `noise` y tamano de bloque 0. El codificador de texto no fue entrenado y puede reutilizarse el del modelo base para inferencia.

El conjunto de datos combina cuatro subconjuntos de pixel art a distintas resoluciones: pixel-art-128 (30 687 muestras aceptadas), pixel-art-256 (60 982), pixel-art-512 (260 105) y pixel-art-1024 (346 976). La configuracion de validacion empleo CFG 4.0, CFG Rescale 0.0, 30 pasos, sampler `FlowMatchEulerDiscreteScheduler`, semilla 42 y resoluciones de 256x256, 512x512 y 1024x1024. No se uso prompt de validacion durante el entrenamiento. Ademas, SimpleTuner genera una variante de pesos EMA en safetensors (para inferencia) y en .pt (para continuar el ajuste fino); la EMA suele ofrecer un resultado mas equilibrado pero aparenta estar menos entrenada que el modelo completo.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con estetica pixel art, en resoluciones de 128, 256, 512 y 1024 pixeles.
- Edicion o transformacion de imagenes existentes (image-to-image), segun los tags del modelo.
- Entrenamiento multi-resolucion que permite inferencia a varias resoluciones con el mismo modelo.
- Integracion con diffusers y con el pipeline propio `HDiTPlusPipeline` de SimpleTuner, con carga directa en bfloat16.
- Uso de prompt negativo y guidance scale configurable (CFG recomendado de 4.0 en validacion).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, ya que es un modelo de difusion de imagenes.
- El modelo esta etiquetado como `not-for-all-audiences`, por lo que puede generar contenido no apto para todos los publicos.

## Casos de uso

- Generacion de sprites y assets para videojuegos indie: el modelo produce imagenes pixel art a partir de prompts, adecuadas como base para sprites de personajes, tiles o fondos, aprovechando las resoluciones nativas de 128 y 256 pixeles.
- Creacion de prototipos visuales para juegos retro: permite iterar rapidamente sobre conceptos artisticos con 30 pasos de inferencia y CFG 4.0, reduciendo el coste frente a la produccion manual de arte pixelado.
- Aumento de datos para entrenamiento de clasificadores o detectores en dominio pixel art: los subconjuntos de entrenamiento (hasta 346 976 muestras a 1024) indican que el modelo puede generar variaciones sinteticas para ampliar datasets.
- Edicion y reestilizado de imagenes existentes a pixel art mediante la modalidad image-to-image, util para convertir bocetos o capturas en assets con estetica retro.
- Generacion de avatares y elementos decorativos para comunidades y redes: la resolucion de 256 y 512 pixeles encaja con avatares y miniaturas.
- Exploracion creativa y conceptualizacion en estudios de diseno: el modelo sirve como herramienta de brainstorming visual antes de pasar a produccion artistica, con la posibilidad de cargar pesos EMA para resultados mas suaves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 121,2 GB y la model card recomienda cargar en bfloat16, pero no se indica el tamano de pesos ni la VRAM necesaria; no debe inferirse a partir del tamano del repo.
- GPU recomendadas: no disponible en la informacion proporcionada. El codigo de ejemplo selecciona `cuda` si hay GPU disponible, con respaldo a `mps` (Apple Silicon) o CPU.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si cabe en tarjetas consumer.
- Opciones de despliegue: pipeline `HDiTPlusPipeline` de SimpleTuner (importado desde `simpletuner.helpers.models.hdit_plus.pipeline`) y compatibilidad con diffusers. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles; la validacion uso 30 pasos de inferencia con `FlowMatchEulerDiscreteScheduler`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el unico modelo relacionado documentado es su modelo base SimpleTuner/hdit-plus-512px-moe-10e, del que deriva este ajuste fino:

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleTuner/hdit-plus-pixel-art-moe-10e | Ajuste fino completo del base | no disponible | no aplica | other | Hugging Face (repo 121,2 GB) |
| SimpleTuner/hdit-plus-512px-moe-10e | Modelo base | no disponible | no aplica | no disponible | Hugging Face |

## Limitaciones y advertencias

- La licencia es "other" y no se detalla su texto en la informacion disponible; es imprescindible revisar las condiciones antes de cualquier uso comercial.
- El modelo esta etiquetado como `not-for-all-audiences`, lo que implica riesgo de generar contenido sensible o no apto para todos los publicos; se recomienda moderacion en produccion.
- No se han publicado benchmarks ni evaluaciones cuantitativas, por lo que el rendimiento real frente a otros modelos de pixel art es desconocido.
- La model card no documenta sesgos conocidos ni tasas de alucinacion; en modelos de difusion el riesgo se traduce en artefactos visuales o incoherencias con el prompt.
- El codificador de texto no fue entrenado en este ajuste fino; debe reutilizarse el del modelo base, lo que limita el control semantico a lo que ese codificador comprenda.
- No se uso prompt de validacion durante el entrenamiento, por lo que no hay evidencia documentada de calidad en prompts arbitrarios.
- El tamano del repositorio (121,2 GB) implica requisitos de almacenamiento y descarga considerables; la VRAM necesaria no esta documentada.
- Los pesos EMA pueden dar resultados mas suaves pero aparentemente menos entrenados que el modelo completo.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento del modelo con prompts en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/SimpleTuner/hdit-plus-pixel-art-moe-10e
- Modelo base: https://huggingface.co/SimpleTuner/hdit-plus-512px-moe-10e
