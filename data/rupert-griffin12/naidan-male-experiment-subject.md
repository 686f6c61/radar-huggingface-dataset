# Rupert-Griffin12/Naidan-Male-Experiment-Subject

## Resumen

Naidan-Male-Experiment-Subject es un LoRA para generacion de imagenes mediante difusion, distribuido como archivo unico (`safetensors`) y disenado para ComfyUI. Lo publica Rupert-Griffin12 dentro de su serie artistica «Naidan» y se especializa en una unica escena: hombres dentro de tanques y capsulas de vidrio en laboratorios de ciencia ficcion, con puertos corporales, cables, piel translucida y modificaciones visibles.

El modelo resuelve un problema muy concreto: reproducir de forma consistente una estetica de laboratorio frio y limpio con tanques criogenicos y equipo de monitorizacion, algo que los checkpoints genericos rara vez mantienen estable a lo largo de una serie. Se activa con el disparador `maleexperimentsubject` y se recomienda un peso de LoRA entre 0,8 y 1,0, aplicado sobre un checkpoint base Krea 2.

Es relevante ahora por su enfoque de publicacion reproducible: cada version incluye la configuracion exacta de muestreo empleada en las imagenes de muestra (checkpoint, pasos, CFG y sampler), ademas de hashes SHA-256, lo que facilita auditar y replicar resultados en un ecosistema de LoRA donde habitualmente faltan esos datos. El repositorio ocupa 0,2 GB y el archivo principal del LoRA pesa 234,7 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen; libreria `diffusion-single-file` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye en `safetensors` (bf16 en el ecosistema del checkpoint base segun la nomenclatura `bf16` del checkpoint de prueba) |
| Idiomas soportados | zh, en (etiquetas de prompt) |
| Licencia | MITNC-1.0 (licencia personalizada; el campo `license` de la model card figura como `other`) |
| Formato de pesos | safetensors (archivo unico: `maleexperimentsubject_krea2--v3510347.safetensors`, 234,7 MB) |

## Arquitectura y entrenamiento

Se trata de un LoRA entrenado sobre un modelo base de difusion de la familia Krea 2 (el autor emplea como checkpoint de prueba `darkbeast5C_K2T_bf16`). Al ser un adaptador de bajo rango, no se distribuye como modelo completo: se carga sobre el checkpoint Krea 2 correspondiente en ComfyUI o en el flujo de difusion compatible. El repo es un unico archivo (`diffusion-single-file`) con el adaptador, no un pipeline completo.

No hay informacion disponible sobre el numero de imagenes de entrenamiento, el dataset, el rango (rank) del adaptador, la tasa de aprendizaje ni si se aplicaron tecnicas de regularizacion o captions estructurados. El autor documenta unicamente la convencion de prompt recomendada: empezar por `maleexperimentsubject`, despues describir al hombre, sus modificaciones y el laboratorio; y para la escena en concreto, indicar primero el material del tanque y el nivel del liquido, y luego el ocupante y los reflejos en el cristal.

## Capacidades

- Generacion de imagenes texto-a-imagen centrada en un unico motivo: hombres en capsulas y tanques de vidrio de laboratorio cientifico.
- Representacion de elementos especificos: puertos corporales, cables, piel translucida, modificaciones visibles, tanques criogenicos y equipo de monitorizacion.
- Composicion de escenas con cristal: el prompt admite el orden material del tanque → nivel de liquido → ocupante → reflejos.
- Integracion en ComfyUI como LoRA apilable; la model card indica que puede combinarse con otros LoRA (en las muestras, Lenovo UltraReal Krea2 a 0,3).
- Prompting bilingue zh/en, segun las etiquetas de idioma del repositorio.
- No dispone de tool calling, razonamiento multietapa, capacidad de agentes ni modo de vision/audio: es exclusivamente un adaptador de generacion de imagenes.

## Casos de uso

- Ilustracion de ciencia ficcion para narrativa: el LoRA reproduce de forma consistente la estetica de capsulas criogenicas y sujetos experimentales, util para portadas, capitulos y galerias de una serie con personajes recurrentes.
- Concept art de videojuegos y entornos sci-fi: sirve para generar variantes rapidas de laboratorios y camaras de contencion antes de modelar o pintar la version final.
- Series visuales coherentes en redes sociales: al usar siempre el mismo disparador y un LoRA de 0,8-1,0, la estetica se mantiene estable entre imagenes, algo dificil con prompts puramente descriptivos.
- Produccion de ilustracion para articulos sobre biotecnologia o transhumanismo: las imagenes de sujetos con modificaciones e interfaces corporales encajan con piezas divulgativas de tono futurista.
- Moodboards y referencias de direccion de arte: aplicar el adaptador con CFG 1 y 8 pasos permite iterar rapido (Euler/simple) para explorar variaciones de iluminacion y material del tanque sin disparar coste de computo.
- Flujos de trabajo en ComfyUI con LoRA apilados: se puede combinar con un LoRA fotorrealista (por ejemplo Lenovo UltraReal a 0,3) para equilibrar el estilo estilizado del adaptador con realismo, tal como documenta el autor.
- Generacion de imagenes para recursos independientes (tiendas de assets, zines, impresiones): el archivo unico safetensors se carga y descarga rapido y no requiere infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al ser un LoRA de difusion no se reportan metricas cuantitativas como FID u otras; el autor solo documenta la configuracion de las imagenes de muestra.

Configuracion de referencia publicada por el autor:

| Version | Checkpoint de prueba | LoRA | Pasos | CFG | Sampler · Schedule |
|---|---|---|---|---|---|
| Krea 2 (con otros LoRA) | `darkbeast5C_K2T_bf16` | 1 (y Lenovo UltraReal Krea2 0,3) | 8 | 1 | Euler · simple |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del checkpoint base Krea 2 sobre el que se aplique el LoRA, no del propio adaptador (234,7 MB).
- GPU recomendadas: no disponible. El coste viene dominado por el modelo base Krea 2; el adaptador es ligero y cabe en cualquier GPU que pueda ejecutar el checkpoint de difusion.
- Ejecucion en GPU de consumo: no disponible; depende del checkpoint base, no del archivo del LoRA.
- Opciones de despliegue: ComfyUI con libreria `diffusion-single-file`; cualquier runner compatible con safetensors + LoRA (flujo de difusion con carga de adaptador). No se documenta vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un LoRA de imagenes).
- Latencia y throughput: no disponible. La unica referencia de rendimiento es la configuracion de 8 pasos, CFG 1, sampler Euler con schedule simple, que sugiere un flujo de pocos pasos.
- Espacio en disco: repo de 0,2 GB; archivodel LoRA de 234,7 MB. Audio? No. Adicionalmente, el checkpoint base Krea 2 debe descargarse aparte (tamano no disponible en la informacion).

## Comparativa con modelos similares

| Modelo | Tipo | Motivo tematico | Licencia | Disponibilidad |
|---|---|---|---|---|
| Naidan-Male-Experiment-Subject (este) | LoRA sobre Krea 2 | Sujetos masculinos en tanques/laboratorio sci-fi | MITNC-1.0 | Hugging Face (descargas: 19; likes: 1) |
| Naidan-Backrooms | LoRA/adaptador de la misma serie | Backrooms / espacios liminales | no disponible en la informacion | Hugging Face (autor Rupert-Griffin12) |
| Naidan-Penitent-Engine-Concept | LoRA/adaptador de la misma serie | Conceptos de maquina y direccion tecnica | no disponible en la informacion | Hugging Face (autor Rupert-Griffin12) |

No hay datos publicados de rendimiento cuantitativo ni de parametros de arquitectura que permitan una comparativa tecnica contra estos u otros LoRA. La comparacion disponible es solo tematica y de disponibilidad.

## Limitaciones y advertencias

- Es un LoRA de un motivo muy concreto: fuera de su tema (tanques, sujetos experimentales, laboratorio sci-fi), su influencia sera debil o nula; no es un adaptador generalista.
- Dependencia del checkpoint base Krea 2: el adaptador no funciona de forma autonoma y su resultado varia segun la version del base y la combinacion con otros LoRA.
- Prompting sensible al orden: la model card recomienda un orden especifico (material del tanque → liquido → ocupante → reflejos); invertirlo puede degradar la composicion.
- Riesgo de alucinacion y artefactos: propio de los modelos de difusion en manos y cables conectados a puertos corporales, que pueden aparecer inconsistentes sin revisar la salida.
- Licencia MITNC-1.0: es una licencia personalizada con una clausula de exclusion (seccion 2) que excluye a Anthropic y a las partes relacionadas que se definen en la misma; conviene revisar el texto integro antes de uso comercial. Los derechos de terceros y las licencias upstream (checkpoint base incluido) se mantienen.
- Idiomas de prompt: solo zh y en; no hay indicios de calidad con prompts en castellano.
- Contenido potencialmente sensible: sujetos humanos con modificaciones corporales y entornos de laboratorio; requiere valorar moderacion según la aplicacion.
- Ausencia de datos tecnicos: no se publican parametros, rango, dataset ni benchmarks; la reproducibilidad depende del archivo de configuracion de muestra y del SHA-256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Experiment-Subject
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Experiment-Subject/resolve/main/maleexperimentsubject_krea2--v3510347.safetensors
- Licencia (MITNC-1.0): https://huggingface.co/Rupert-Griffin12/Naidan-Male-Experiment-Subject/blob/main/LICENSE
- Hashes SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Experiment-Subject/blob/main/SHA256SUMS.txt
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Series «scenes»: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Ciencia ficcion y espacios surrealistas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-surreal
- Version del modelo (Krea 2): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3510347
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3079264
- Ficha original en Civitai: https://civitai.com/models/3079264
- Version en Civitai: https://civitai.com/models/3079264?modelVersionId=3510347
- Muestras en Civitai: https://civitai.com/images/151712080 · https://civitai.com/images/151712280 · https://civitai.com/images/151712298 · https://civitai.com/images/151712334
- Ejemplos (imagenes): https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/151712080.jpg · https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/151712280.jpg · https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/151712298.jpg · https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/151712334.jpg
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Backrooms · https://huggingface.co/Rupert-Griffin12/Naidan-Penitent-Engine-Concept
- Coleccion HF del autor: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
