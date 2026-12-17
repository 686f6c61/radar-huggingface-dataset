# ThalisAI/solstice-psychedelic-poster-lora

## Resumen

Solstice Psychedelic Poster LoRA es un adaptador de estilo (LoRA) de rango 16 entrenado sobre el modelo generativo de imagenes Solstice 62M, un modelo de difusion de pixel art de 32x32 pixeles desarrollado por ThalisAI. El adaptador transforma cualquier caption en una escena con estetica de poster psicodelico de los anos 60: ondas arcoiris, remolinos, patrones paisley y explosiones caleidoscopicas que llenan el tile completo, manteniendo el sujeto centrado con su forma y colores originales.

El LoRA se activa anteponiendo el trigger `psychedelic poster` al caption y aplicando una fuerza de entre 0.75 y 1.0. Con 2.5M de parametros en fp32 (o bf16), es un adaptador ligero que no modifica los pesos base y que puede cargarse en ComfyUI mediante los nodos Pixel Art Nodes del autor. Su relevancia reside en que demuestra un flujo de entrenamiento sintetico completo: generacion de datos con un modelo de imagen externo (Krea 2), redibujado image-to-image y destilado de estilo sobre un modelo pequeno de 62M de parametros que cabe en GPU consumer.

La ficha se publica el 17 de diciembre de 2026 y forma parte del ecosistema Solstice, que incluye el modelo base, un text encoder alternativo (Solstice Prism 60M) y atlas interactivos de LoRAs y embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2.5M (LoRA, rank 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | fp32 y bf16 (dos ficheros safetensors) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`psychedelic-poster.safetensors` en fp32 y `psychedelic-poster.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Se entrena con AdamW a tasa de aprendizaje 2e-4, batch de 16 y 1,500 pasos, con mirroring activado. La mitad de cada batch corresponde al conjunto prior: los sprites originales sin trigger, lo que ancla el comportamiento del modelo base y reduce el drift de estilo. El checkpoint final elegido fue el de 750 pasos, seleccionado por inspeccion visual porque el de 1,500 anadia poco y el de 750 ofrecia el menor drift con un poster completo a fuerza 1.0.

Los datos de entrenamiento son sinteticos: sprites generados por el propio modelo base a partir de captions planos, ampliados y redibujados por Krea 2 con el LoRA de pixel art del autor (image-to-image a fuerza 0.9) y con prompts que describian un poster de concierto psicodelico de los anos 60. Cada sprite recibio una opcion de cada conjunto entre llaves (ondas arcoiris, circulos concentricos, paisley, explosion caleidoscopica), colores saturados en conflicto y sin texto, y se redujo de nuevo a 32x32. El LoRA se entreno sobre el sprite redibujado con el caption plano (incluidas las palabras de color) precedido del trigger. Un 10% de los pares se reservo para validacion y ningun sujeto de las imagenes aparece en el conjunto.

## Capacidades

- Generacion de imagenes pixel art de 32x32 con estetica de poster psicodelico de los anos 60.
- Aplicacion de estilo mediante trigger textual (`psychedelic poster`) con fuerza ajustable entre 0.75 y 1.0.
- Preservacion del sujeto: el objeto principal se mantiene centrado, con su tamano y colores originales, mientras el fondo se llena de motivos psicodelicos.
- Variacion de fondo segun el sujeto: paisley en remolino, anillos arcoiris alrededor del sujeto o explosiones caleidoscopicas.
- Control de paleta mediante palabras de color en el prompt (la paleta por defecto tiende a magenta, naranja y lima).
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas intenso y requiere bajar la fuerza).
- Integracion con ComfyUI a traves de Pixel Art Nodes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un adaptador de imagen, no un LLM).

## Casos de uso

- Generacion de fondos para tarjetas de escena o iconos con fondo lleno: a fuerza 0.75 o superior el sprite es un tile opaco sin transparencia, adecuado como scene card o fondo de icono en lugar de recorte transparente.
- Creacion de assets retro para videojuegos indie: el LoRA produce sprites de 32x32 con estetica psicodelica coherente, utiles para tilesets, retratos o elementos decorativos de juegos con direccion de arte setentera.
- Prototipado rapido de portadas y carteles: con el trigger `psychedelic poster` y un caption descriptivo se obtienen composiciones tipo poster de concierto en segundos, utiles para maquetas visuales antes de producir arte final.
- Exploracion de estilo en pipelines de diseno generativo: al ser un LoRA ligero de 2.5M de parametros, puede combinarse con otros LoRAs del ecosistema Solstice o activarse y desactivarse sin recargar el modelo base.
- Generacion de variaciones controladas por seed: la model card documenta resultados con seeds 42 y 43, lo que permite reproducir composiciones y comparar el efecto del trigger frente al modelo base.
- Educacion y demostracion de tecnicas de entrenamiento sintetico: el repositorio incluye `train-config.json` y describe el pipeline completo (generacion, redibujado con Krea 2, destilado), sirviendo como caso practico reproducible.
- Integracion en flujos de ComfyUI para artistas tecnicos: mediante Pixel Art Nodes se puede encadenar el LoRA con el modelo base y el text encoder en un grafo de nodos, facilitando la experimentacion con fuerza y prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta evaluacion cualitativa por inspeccion visual (comparacion de seeds 42 y 43, y seleccion del checkpoint de 750 pasos por menor drift).

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1.0 y 1.4 GB de GPU si se usa el text encoder alternativo Solstice Prism 60M (`--text-encoder prism-60m`); el text encoder por defecto es gated y su requisito de memoria no se detalla.
- GPU recomendadas: no disponible; por el rango de VRAM indicado, cualquier GPU consumer con al menos 2 GB de VRAM libre deberia ser suficiente.
- Cabe en GPU consumer: si, segun el dato de 1.0 a 1.4 GB con Prism 60M.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Psychedelic Poster LoRA | 2.5M (LoRA rank 16) | no aplica | evaluacion cualitativa, sin benchmarks | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Solstice 62M (modelo base) | 62M | no aplica | no disponible | no disponible en la informacion | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Krea 2 Pixel Art LoRAs | no disponible | no aplica | no disponible | no disponible | Hugging Face (ThalisAI/Krea-2-Pixel-Art-LoRAs) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos de la release d62-1211 de Solstice 62M; no es compatible con otras versiones del modelo base.
- A fuerza 0.75 o superior el sprite es un tile completamente opaco: no hay fondo transparente, por lo que no sirve como sprite recortado.
- A fuerza 0.75 aproximadamente la mitad de los tiles se llenan por completo; para un poster completo en todos los sujetos hay que usar fuerza 1.0.
- En los modelos Turbo el efecto puede ser mas fuerte de lo deseado y requiere reducir la fuerza.
- La paleta por defecto tiende a magenta, naranja y lima; si se necesitan otros colores hay que indicarlos explicitamente en el prompt.
- Los prompts sin el trigger se mantienen cerca del modelo base, pero el LoRA a fuerza 1.0 sin trigger puede introducir cambios menores (la model card muestra sprites transparentes y cercanos al base en ese caso).
- Los ejemplos de prompt estan en ingles; no se documenta soporte multilingue.
- El text encoder por defecto es gated, lo que anade un paso de solicitud de acceso; la alternativa Prism 60M evita esa dependencia.
- Riesgo de sesgos y alucinacion: no disponible en la informacion proporcionada; al ser un modelo de imagen de 32x32, la fidelidad del sujeto depende del caption y de la seed.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el text encoder tienen sus propias condiciones que deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-psychedelic-poster-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=psychedelic-poster
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Listado de todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
