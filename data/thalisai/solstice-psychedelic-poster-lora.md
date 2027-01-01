# ThalisAI/solstice-psychedelic-poster-lora

## Resumen

Solstice Psychedelic Poster LoRA es un adaptador de estilo (LoRA) de rango 4 entrenado sobre el modelo de difusion text-to-image Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es transformar cualquier caption en una ilustracion de pixel art de 32x32 con estetica de cartel psicodelico de los anos 60: ondas arcoiris, espirales, patrones de cachemira y explosiones de caleidoscopio en colores contrastados que llenan toda la tesela, manteniendo el sujeto centrado con su forma y colores originales.

El adaptador tiene 0.22M parametros en fp32 (rango 4) y se distribuye en `safetensors`, con una variante adicional en bf16 de la mitad de tamano. La version actual es d62-1224 (2026-12-27), compatible con Solstice 62M 1.0 (release d62-1224); existe tambien una version beta en `d62-1211/` para los pesos beta. Se activa anteponiendo el trigger `psychedelic poster` al caption, con una fuerza recomendada de 0.75 a 1.0 para obtener una escena completa.

Es relevante porque demuestra un flujo de trabajo de destilacion de estilos sobre modelos de difusion pequenos (62M de parametros) que pueden ejecutarse en 1.0-1.4 GB de VRAM, lo que permite generar sprites y tarjetas de escena en hardware de consumo. La licencia Apache 2.0 facilita su uso comercial e integracion en pipelines de generacion de assets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 0.22M (rango 4, fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (archivos `psychedelic-poster.safetensors` y `psychedelic-poster.bf16.safetensors`) |
| Idiomas soportados | no disponible (el pipeline es text-to-image; los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 con 0.22M parametros que se aplica sobre el modelo base Solstice 62M (release d62-1224, 1.0, variante Regular), un modelo de difusion text-to-image de 62M de parametros que genera sprites de pixel art de 32x32. El LoRA sigue el mismo formato que los LoRA propios del release del modelo base y es compatible tambien con las variantes Turbo, donde el efecto puede ser mas intenso y conviene reducir la fuerza.

El entrenamiento parte de los sprites del propio modelo base: para la version 1.0 se usaron todos los sprites del set publico de referencia de d62-1224 (`ThalisAI/solstice-prior-d62-1224-dataset`), generados por el propio modelo base. Cada sprite se amplio y se redibujo con Krea 2 aplicando un LoRA de pixel art de ThalisAI, en modo image-to-image con fuerza 0.9, usando el caption original precedido de una descripcion de cartel de concierto psicodelico de los anos 60 (ondas arcoiris derretidas, etc.). Los redibujados que perdian o alteraban el sujeto se descartaron manualmente. La version beta se entreno de forma analoga a partir de sprites generados por el modelo beta. No se especifican en la informacion disponible el numero de tokens, el regimen de RLHF/DPO ni detalles de la difusion (pasos, scheduler o tipo de red) del modelo base.

## Capacidades

- Generacion de imagenes text-to-image de 32x32 pixeles en estilo pixel art con estetica de cartel psicodelico de los anos 60.
- Aplicacion de un estilo de fondo completo: ondas arcoiris, anillos alrededor del sujeto, patrones de cachemira y explosiones de caleidoscopio que llenan toda la tesela.
- Preservacion del sujeto: el objeto o personaje permanece centrado, con el mismo tamano y colores que sin el LoRA, con los remolinos detras.
- Control de intensidad del estilo mediante `--lora-strength`: a 0.5 aparecen halos y parches en algunos sujetos; desde 0.75 todos los sujetos quedan rodeados de anillos y remolinos; a 1.0 los remolinos son mas densos y los colores mas duros.
- Modificacion de paleta mediante prompt: la paleta por defecto tiende a magenta, naranja, rojo y azul, pero se pueden pedir otros colores.
- Generacion de teselas opacas completas (sin fondo transparente) a partir de fuerza 0.75, utiles como tarjetas de escena o iconos con fondo.
- Los prompts sin el trigger `psychedelic poster` se mantienen cercanos al modelo base, con sprites transparentes.
- No dispone de tool calling, razonamiento multi-paso, soporte de agentes ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de tarjetas de escena para videojuegos: con fuerza 0.75 o superior el LoRA produce teselas opacas de 32x32 con fondo psicodelico completo, adecuadas como escenarios o iconos de nivel en juegos retro.
- Creacion de sprites tematicos para eventos: se puede generar un catalogo coherente de personajes y objetos (gatos, setas, magos) con la misma estetica de cartel de concierto de los anos 60 para promociones o merchandising.
- Prototipado rapido de assets en hardware de consumo: el modelo base de 62M y el LoRA caben en 1.0-1.4 GB de VRAM usando el text encoder Solstice Prism 60M, lo que permite iterar en portatiles o GPU consumer.
- Exploracion de estilos en investigacion: el LoRA sirve como caso de estudio de destilacion de estilo mediante image-to-image con un modelo externo (Krea 2) sobre un modelo de difusion pequeno.
- Generacion de fondos decorativos para interfaces o avatares: las teselas opacas con anillos arcoiris funcionan como iconos con fondo para apps o perfiles, ajustando la paleta mediante el prompt.
- Integracion en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar la generacion con otros nodos de postprocesado o upscaling dentro de un flujo visual.
- Experimentacion con fuerza del estilo: la variacion entre 0.5, 0.75 y 1.0 permite generar variantes mas sutiles (halos) o mas agresivas (remolinos densos) del mismo sujeto con la misma semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1.0-1.4 GB de GPU usando el text encoder Solstice Prism 60M (`--text-encoder prism-60m`); con el text encoder por defecto (gated) el requisito es mayor y no se especifica.
- GPU recomendadas: no se indican modelos concretos; por el rango de memoria, cabe en cualquier GPU consumer con 2 GB o mas de VRAM.
- Cabe en GPU consumer: si, gracias al modelo base de 62M y al uso del text encoder Prism 60M.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Psychedelic Poster LoRA | LoRA de estilo sobre difusion 62M | 0.22M (rango 4) | no disponible | Apache 2.0 | Hugging Face |
| Solstice 62M (base) | Modelo de difusion text-to-image | 62M | no disponible | no disponible en la informacion | Hugging Face |
| LoRA de pixel art de Krea 2 (ThalisAI) | LoRA de estilo sobre Krea 2 | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros LoRA de Solstice 62M | LoRA de estilo sobre difusion 62M | no disponible | no disponible | no disponible en la informacion | Hugging Face (coleccion de adaptadores) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- A fuerza 0.75 o superior el resultado es una tesela opaca completa: no hay fondo transparente, por lo que no sirve como sprite recortable en esos rangos.
- A fuerza 0.5 algunos sujetos solo reciben un halo de color o quedan sin fondo (se citan manzana, arbol y mago en la semilla 42).
- La paleta por defecto tiende a magenta, naranja, rojo y azul; para otros colores hay que especificarlos en el prompt.
- Los archivos de esta version solo son compatibles con los pesos d62-1224 (1.0); la version beta requiere los archivos de `d62-1211/`.
- En los modelos Turbo el efecto puede ser mas fuerte y superar la intensidad deseada; se recomienda bajar la fuerza.
- Sin el trigger `psychedelic poster` el LoRA tiene poco efecto y el resultado se parece al modelo base.
- Los prompts sin trigger pueden introducir pequenos patrones no deseados (se menciona un patron azul en la tetera y un caballero algo mas lleno en las pruebas del autor).
- El text encoder por defecto es gated; para evitar esa descarga hay que usar `--text-encoder prism-60m`, lo que puede cambiar la calidad de la generacion.
- Riesgo de alucinacion y sesgos: no hay datos especificos en la informacion disponible; al ser un modelo de difusion pequeno de 62M entrenado con un dataset propio, se espera menor fidelidad a prompts complejos que modelos de mayor tamano.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-psychedelic-poster-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Dataset de referencia: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Atlas de LoRA de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=psychedelic-poster
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Otros LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
