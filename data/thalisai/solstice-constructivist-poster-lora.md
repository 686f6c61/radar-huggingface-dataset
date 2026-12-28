# ThalisAI/solstice-constructivist-poster-lora

## Resumen

Solstice Constructivist Poster LoRA es un adaptador de estilo (LoRA) de rango 4 desarrollado por ThalisAI para el modelo de generacion de imagenes Solstice 62M Pixel Art. Su funcion es transformar cualquier sprite de pixel art de 32x32 en una composicion de cartel constructivista: bandas diagonales rojas y negras, rayos radiales, estrellas rojas y circulos negros sobre papel crema, manteniendo el sujeto centrado con su forma y colores originales.

El adaptador se activa anteponiendo la etiqueta `constructivist poster` al prompt de texto. No modifica la arquitectura del modelo base: es un conjunto de pesos de 0,64 millones de parametros en fp32 (0,32 M en bf16) que se inyecta mediante el nodo LoRA de Pixel Art Nodes en ComfyUI o mediante el script `generate.py` del repositorio base.

Su relevancia es practica: permite obtener fondos de escena completos y opacos (sin transparencia) a partir de captions sencillas, algo util para tarjetas de escena, iconos con fondo o assets graficos de estetica retro-propagandistica, sin reentrenar el modelo base. Es un proyecto de nicho con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base ThalisAI/solstice-62m-pixel-art |
| Parametros totales | 0,64 millones (rank 4, fp32); 0,32 millones en bf16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 en los ficheros publicados; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible (interfaz por prompt de texto en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`constructivist-poster.safetensors`, `constructivist-poster.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 que se aplica sobre Solstice 62M, un modelo de difusion de pixel art de 32x32 con 62 millones de parametros y codificador de texto gated (con alternativa opcional Solstice Prism 60M, basado en T5Gemma2B). La version publicada es d62-1224 (2026-12-27), compatible con Solstice 62M 1.0 y con los modelos Turbo (donde el efecto puede ser mas intenso, requiriendo reducir la fuerza). Existe tambien una version beta para d62-1211 en el directorio `d62-1211/`.

El entrenamiento se realizo con sprites generados por el propio modelo base (la beta dibujaba sprites planos a partir de captions planas), que despues se ampliaron y redibujaron con Krea 2 y un LoRA de pixel art propio (image-to-image a fuerza 0,9). El prompt de redibujado incluia la caption original mas una descripcion del fondo de cartel constructivista con opciones de estrella roja, circulo negro o rayas de rayos en zigzag, sin texto. Cada sprite redibujado se releyo de vuelta a 32x32. El LoRA se entreno con el sprite redibujado bajo la caption original (incluyendo palabras de color) anteponiendo la etiqueta `constructivist poster`. Para la version 1.0 se reutilizo el mismo conjunto de captions previas. No se detallan en la informacion disponible el numero total de pares de entrenamiento, la tasa de aprendizaje ni la duracion.

## Capacidades

- Generacion de texto a imagen (text-to-image) de sprites de 32x32 con estetica de cartel constructivista.
- Aplicacion de estilo mediante la etiqueta `constructivist poster` antepuesta a cualquier caption; el sujeto permanece centrado con su forma y colores originales.
- Generacion de fondos variados segun el sujeto: bandas diagonales rojas y negras, rayos radiales, estrellas rojas, circulos negros sobre papel crema.
- Generacion de tiles opacos completos con borde crema a fuerza 0,75 y superior (sin fondo transparente), utiles como tarjetas de escena o iconos con fondo.
- A fuerza 0,5 el efecto ya es fuerte en la mayoria de sujetos (panel rojo, negro y crema con borde crema).
- Los prompts sin la etiqueta mantienen el comportamiento del modelo base; la etiqueta sin el LoRA apenas altera los sprites.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes y mediante el script `generate.py` del repositorio base.
- No se documentan capacidades de tool calling, agentes, vision ni audio (no aplicables a este tipo de modelo).

## Casos de uso

- Generacion de tarjetas de escena para videojuegos 2D: a fuerza 0,75-1,0 el LoRA produce tiles opacos con fondo constructivista completo, adecuados como escenas o fondos de nivel sin necesidad de componer capas.
- Iconos y avatares con fondo tematico: al no haber transparencia en el tile, el resultado sirve directamente como icono con fondo decorativo para perfiles, logros o inventario.
- Prototipado rapido de assets graficos de estetica retro-propagandistica: un artista puede escribir captions descriptivas simples (sujeto, vista, orientacion) y obtener variaciones de estilo coherentes con la etiqueta, cambiando semillas para explorar composiciones.
- Exploracion de estilos en pipelines de difusion controlados: el adaptador es compatible con el flujo `generate.py` y con ComfyUI, lo que permite encadenarlo con otros LoRA de Solstice 62M o combinarlo con prompts de fondo y escena.
- Investigacion sobre adaptadores de bajo rango: con 0,64 M de parametros y rank 4, es un caso de estudio compacto para analizar como un LoRA pequeno impone un estilo global sobre un modelo de 62 M, verificable con los atlases de LoRA y de embeddings publicados por el autor.
- Generacion de material grafico para fichas y documentacion interna: tiles opacos de 32x32 con borde crema y estrella roja en esquina son faciles de incrustar como insignias o pictogramas en portadas de documentos y presentaciones.
- Pruebas de evaluacion de sesgo estilistico: la model card documenta comportamientos limites (sujetos rojos que se confunden con el fondo rojo, sujetos que a fuerza 0,5 quedan planos), lo que permite usarlo como banco de pruebas para medir consistencia de estilo segun la fuerza del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base con el LoRA puede ejecutarse en 1,0 a 1,4 GB de memoria GPU si se usa el codificador de texto opcional `--text-encoder prism-60m` (Solstice Prism 60M), evitando el codificador gated por defecto. No se especifica la VRAM con el codificador gated.
- El LoRA en si ocupa 0,64 M de parametros en fp32 (0,32 M en bf16), un tamano despreciable frente al modelo base.
- GPU recomendadas: no se indican modelos concretos en la informacion disponible; por el rango de memoria (1,0-1,4 GB), cabe en GPU de consumo como cualquier tarjeta con al menos 2 GB de VRAM, pero no se confirma con datos publicados.
- Opciones de despliegue: script `generate.py` del repositorio Solstice 62M, nodo LoRA de Pixel Art Nodes en ComfyUI y, para la exploracion de pesos, el LoRA Atlas del autor. No se mencionan vLLM, TGI ni llama.cpp (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles.
- El modelo funciona tambien sobre las variantes Turbo de Solstice 62M; en ese caso el efecto puede ser mas fuerte y conviene reducir la fuerza del LoRA.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThalisAI/solstice-constructivist-poster-lora | LoRA de estilo sobre Solstice 62M | 0,64 M (rank 4) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (enlace en la ficha) |
| ThalisAI/solstice-62m-pixel-art (modelo base) | Text-to-image pixel art 32x32 | 62 M | no disponible | sin benchmarks publicados | no disponible en la informacion | Hugging Face |
| ThalisAI/Krea-2-Pixel-Art-LoRAs | LoRA de pixel art para Krea 2 | no disponible | no disponible | sin benchmarks publicados | no disponible en la informacion | Hugging Face |
| Otros LoRA de estilo para Solstice 62M | Adaptadores de estilo | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face (listado de modelos con `base_model:adapter:ThalisAI/solstice-62m-pixel-art`) |

No se dispone de modelos comparables de la misma categoria con datos de rendimiento publicados en la informacion proporcionada; los tres primeros son componentes del mismo ecosistema Solstice y el cuarto es un conjunto generico de adaptadores del mismo autor.

## Limitaciones y advertencias

- Es un adaptador de estilo sobre un modelo de pixel art de 32x32; no es un modelo generalista y no sirve para generar imagenes de alta resolucion ni fuera de la estetica de sprites.
- A fuerza 0,75 y superior el tile es completamente opaco: no se obtienen sprites con fondo transparente, por lo que no es adecuado para hojas de sprites con recorte.
- Los sujetos de color rojo (por ejemplo, un cangrejo o una manzana roja) pueden quedar poco separados del fondo rojo; en esos casos suele aparecer un area crema o negra que los enmarca, pero la legibilidad puede resentirse.
- A fuerza 0,5 el efecto es fuerte en la mayoria de sujetos pero irregular: algunos (el arbol y la silla con semilla 42) permanecen planos. La model card recomienda 0,75 o superior para llenar todos los tiles.
- En las variantes Turbo el efecto puede sobrepasarse; la model card aconseja reducir la fuerza.
- Los prompts sin la etiqueta `constructivist poster` apenas se ven afectados; la etiqueta sin el LoRA solo produce cambios minimos (un parche azul en la tetera y el pez, un asiento palido en la silla).
- El efecto sobre el sujeto se documenta con semillas 42 y 43; no hay evaluacion sistematica sobre otras semillas ni sobre un conjunto amplio de captions.
- Los ficheros de esta version solo encajan con los pesos d62-1224 (1.0); la carpeta `d62-1211/` es para la beta y no es intercambiable.
- El codificador de texto por defecto del modelo base es gated; sin el codificador alternativo hay que gestionar el acceso.
- La model card no documenta sesgos demograficos ni estilisticos, ni riesgo de alucinacion textual (el modelo no genera texto en la imagen).
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- El repositorio figura con 0,0 GB de tamano y 0 descargas en la fecha de consulta; es un proyecto muy reciente (creado el 2026-12-16) con soporte y mantenimiento no garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-constructivist-poster-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto opcional Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=constructivist-poster
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor en GitHub: https://github.com/thalismind
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
