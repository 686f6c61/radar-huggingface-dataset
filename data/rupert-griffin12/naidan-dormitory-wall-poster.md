# Rupert-Griffin12/Naidan-Dormitory-Wall-Poster

## Resumen

Naidan-Dormitory-Wall-Poster es un conjunto de LoRA para generacion de imagen texto-a-imagen desarrollado por Rupert-Griffin12 dentro de su serie de trabajos "Naidan" (arte grafico de inspiracion china). El modelo resuelve un problema compositivo muy concreto: representar un poster de papel impreso fijado con cinta o chinchetas a una pared, distinguiendo correctamente la superficie fisica de la habitacion (literas, taquillas metalicas, escritorios) del retrato impreso en el papel, que debe permanecer plano dentro de la imagen impresa.

Se distribuye como archivos safetensors de tipo diffusion-single-file en dos variantes, una para el checkpoint Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), con un total de 0,4 GB en el repositorio. Los disparadores son en chino e ingles y el modelo esta pensado para flujos de trabajo en ComfyUI. Su relevancia es de nicho: no es un modelo generalista, sino un adaptador estilistico para escenas de dormitorio con posters de deportistas y musicos, y su licencia MITNC-1.0 anade una restriccion especifica contra Anthropic y las partes que define.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion texto-a-imagen; no disponible el rango, alpha ni el numero de modulos adaptados |
| Parametros totales | No disponible (el repositorio pesa 0,4 GB en total; los archivos LoRA individuales pesan 234,7 MB para Krea 2 y 148,7 MB para MOSS Image) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen; la longitud de prompt no se documenta) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos safetensors single-file |
| Idiomas soportados | Chino (zh) e ingles (en) para los prompts |
| Licencia | MITNC-1.0 (etiquetada como "other" en Hugging Face; la seccion 2 excluye a Anthropic y a las partes que define) |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA, no una red completa. Se aplica sobre dos checkpoints base distintos: `darkbeast5C_K2T_bf16` en el caso de Krea 2 y `pornmasterMoss_mix_v2` en el caso de MOSS Image. El objetivo del entrenamiento es aprender la composicion "poster vertical de papel pegado o chinchetado a una pared de dormitorio", con pliegues y brillos en el papel y mobiliario real alrededor (literas, taquillas metalicas, escritorios). El contenido de los posters incluye jugadores de baloncesto, futbol, tenis y boxeo, guitarristas y cantantes.

No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, la resolucion de entrenamiento, el rango del LoRA ni si hubo tecnicas de refinamiento adicionales. La unica guia de prompting publicada por el autor sigue una plantilla fija: comenzar con `dormitory wall poster, a photograph of a vertical printed paper poster depicting`, describir el poster, despues la cinta y el papel, luego la habitacion, y cerrar con `The man and his pictured background remain inside the flat printed image, while the furniture ... stays in the real room.` Los ajustes de referencia de los ejemplos son 8 pasos, CFG 1, sampler Euler con schedule simple para Krea 2, y 35 pasos, CFG 3, sampler er_sde con schedule simple para MOSS Image, ambos con fuerza de LoRA 1.

## Capacidades

- Generacion de imagenes texto-a-imagen centrada en escenas de dormitorio con posters impresos en la pared.
- Separacion compositiva entre el plano de la pared real y la imagen impresa en el papel, que es el rasgo distintivo del adaptador.
- Representacion de figuras humanas impresas: deportistas (baloncesto, futbol, tenis, boxeo), guitarristas y cantantes.
- Detalles fisicos del soporte: pliegues, brillo del papel, cinta adhesiva y chinchetas.
- Contexto de habitacion: taquillas metalicas, literas y escritorios.
- Compatibilidad con ComfyUI y con flujos de difusion single-file.
- Prompts en chino e ingles.
- No dispone de soporte de tool calling, razonamiento, agentes ni otras capacidades de lenguaje, al no ser un modelo de texto.
- El autor documenta combinaciones con otros LoRA adicionales en algunos ejemplos publicados.

## Casos de uso

- Ilustracion de escenas de dormitorio para ficcion o comics: el LoRA reproduce posters de deportistas y musicos adheridos a la pared con pliegues y brillos, integrando el papel en una habitacion con literas o taquillas.
- Diseno de ambientes para videojuego o escena 3D: permite generar variaciones coherentes de decoracion de dormitorios juveniles con posters impresos, manteniendo la perspectiva plana del papel.
- Creacion de portadas y material promocional de estetica retro china: combinado con un checkpoint Krea 2, produce imagenes de posters de papel en paredes de dormitorio para mockups editoriales.
- Mockups de producto para impresion: genera una pared con el poster colgado o pegado, con cinta y pliegues realistas, util para presentar disenos impresos a cliente.
- Produccion de bocetos de arte conceptual: el adaptador permite iterar rapidamente sobre la composicion de la habitacion y el contenido del poster sin redibujar a mano.
- Composicion de escenas con multiples LoRA: segun la model card, puede cargarse junto a otros LoRA para controlar estilo y contenido del personaje impreso, con fuerza 1 y configuraciones de bajo numero de pasos (8-35).
- Prototipado de prompts en ComfyUI: la plantilla de prompt documentada (poster, cinta, habitacion, cierre con la frase de separacion plana) sirve como base reutilizable para otros LoRA de la serie.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA pesa 234,7 MB (Krea 2) y 148,7 MB (MOSS Image); la VRAM necesaria la marca el checkpoint base sobre el que se aplica, no el propio adaptador.
- No disponible la VRAM concreta de los checkpoints `darkbeast5C_K2T_bf16` ni `pornmasterMoss_mix_v2`.
- No disponible la recomendacion de GPU (A100, H100, RTX 4090 u otras).
- No se documenta si cabe en GPU de consumo; al depender del checkpoint base, la viabilidad depende de ese modelo y no del LoRA.
- Opciones de despliegue mencionadas: ComfyUI, con soporte de flujos single-file de difusion. No se documentan vLLM, llama.cpp ni TGI (no aplican a un modelo de imagen de este tipo).
- Latencia y throughput: no disponibles. Los ajustes de ejemplo indican generacion rapida en Krea 2 (8 pasos, CFG 1) frente a MOSS Image (35 pasos, CFG 3).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Naidan-Dormitory-Wall-Poster | LoRA texto-a-imagen | 148,7-234,7 MB | No aplica | MITNC-1.0 | Poster en pared de dormitorio, dos checkpoints base |
| Naidan-1990s-Chinese-wall-calendar | LoRA de la misma serie | No disponible | No aplica | No disponible | Calendario mural chino de los anos 90 |
| Naidan-Rural-Wall-Print | LoRA de la misma serie | No disponible | No aplica | No disponible | Impresion mural rural |

No se dispone de comparativa de rendimiento entre estos adaptadores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un LoRA especializado en un motivo muy concreto; fuera de la escena "poster de papel en pared de dormitorio" su utilidad es limitada.
- Depende de dos checkpoints base especificos; los resultados con otros checkpoints no estan documentados.
- Sesgos conocidos: no disponible; el contenido de los ejemplos incluye figuras masculinas deportivas y musicales, lo que orienta la distribucion de la salida.
- Riesgo de alucinacion en el contenido del poster y en la coherencia de la perspectiva entre el papel impreso y la habitacion real, que es precisamente lo que el adaptador intenta controlar; no se documenta tasa de fallo.
- Limitaciones de idioma: prompts en chino e ingles. No se documenta el comportamiento con prompts en castellano.
- Restricciones de licencia: MITNC-1.0 excluye a Anthropic y a las partes que define la seccion 2; conviene revisar el texto integro de la licencia antes de un uso comercial.
- Los derechos de terceros y las condiciones de los modelos base (upstream) siguen aplicando.
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento, codigo ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Dormitory-Wall-Poster
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Dormitory-Wall-Poster/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Dormitory-Wall-Poster/blob/main/SHA256SUMS.txt
- Descarga Krea 2 (234,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Dormitory-Wall-Poster/resolve/main/dormitorywallposter_krea2--v3474323.safetensors?download=true
- Descarga MOSS Image (148,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Dormitory-Wall-Poster/resolve/main/dormitorywallposter_moss--v3467470.safetensors?download=true
- Portfolio de arte de Naidan: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas de descarga: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3049323
- Serie impresion y diseno: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/print
- Calendarios y posters murales: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/print/print-posters
- Ficha en Civitai: https://civitai.com/models/3049323
- Version Civitai Krea 2: https://civitai.com/models/3049323?modelVersionId=3474323
- Version Civitai MOSS Image: https://civitai.com/models/3049323?modelVersionId=3467470
- Ficha de Krea 2 en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3474323
- Ficha de MOSS Image en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3467470
- Ejemplos en Civitai: https://civitai.com/images/149170752, https://civitai.com/images/149170756, https://civitai.com/images/149170760, https://civitai.com/images/148831751, https://civitai.com/images/148831758
- Modelo relacionado (calendario mural chino de los 90): https://huggingface.co/Rupert-Griffin12/Naidan-1990s-Chinese-wall-calendar
- Modelo relacionado (impresion mural rural): https://huggingface.co/Rupert-Griffin12/Naidan-Rural-Wall-Print
- Coleccion Naidan en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-10-print-and-design-6b339d9d1387e30122a88419
