# Rupert-Griffin12/Naidan-Internet-Cafe

## Resumen

Naidan-Internet-Cafe es un LoRA de generacion de imagenes para escenas de cibercafe, distribuido como archivo unico de difusion (`diffusion-single-file`) y publicado por el usuario Rupert-Griffin12 dentro de la serie de escenas "Naidan". No es un modelo de lenguaje: es un adaptador de pesos que se carga sobre checkpoints base de difusion compatibles con ComfyUI, en concreto Krea 2 y MOSS Image. Su funcion es fijar un espacio visual muy concreto: filas largas de monitores encendidos, auriculares, sillas gaming negras, mamparas estrechas, vasos de fideos instantaneos y una estanteria de snacks, con la luz fria de las pantallas incidiendo sobre rostros y piel.

La relevancia es acotada pero clara para quien produce ilustracion o concept art de interiores urbanos nocturnos: evita tener que reconstruir la composicion de un cibercafe en cada prompt y reduce la deriva de estilo entre imagenes. Se publica en dos variantes (Krea 2, 234,7 MB; MOSS Image, 148,7 MB) con un mismo token de activacion, `internetcafeconcept`, y parametros de muestreo documentados por version. El repositorio ocupa 0,4 GB y acumula 19 descargas y 1 like en el momento de la consulta.

La ficha se redacta a partir de la informacion disponible en Hugging Face y la model card; no hay datos de arquitectura interna, entrenamiento ni benchmarks numericos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion (text-to-image); arquitectura base no disponible |
| Parametros totales | No disponible (pesos: 234,7 MB en la variante Krea 2; 148,7 MB en la variante MOSS Image) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion; sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible; se distribuyen safetensors en precision del checkpoint base (bf16 en los ejemplos) |
| Idiomas soportados | Chino (zh) e ingles (en) para los prompts |
| Licencia | MITNC-1.0 (licencia propia, etiquetada como "other" en HF) |
| Formato de pesos | safetensors (archivo unico, `diffusion-single-file`) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura del modelo base, el numero de imagenes de entrenamiento, el dataset, el regimen de entrenamiento ni el uso de tecnicas como DPO o refuerzo. Lo unico documentado es la naturaleza del artefacto: un LoRA de bajo rango que se inyecta en checkpoints de difusion, con dos builds separados dirigidos a dos familias distintas de checkpoint (Krea 2 y MOSS Image). Los pesos se suministran en safetensors y el autor incluye un archivo `SHA256SUMS.txt` para verificacion de integridad.

La innovacion destacable no es tecnica sino de flujo de trabajo: el autor documenta los parametros exactos de muestra usados en las imagenes publicas. Para Krea 2 se registra checkpoint `darkbeast5C_K2T_bf16`, fuerza LoRA 0,8, 8 pasos, CFG 1 y sampler Euler con schedule simple. Para MOSS Image se registra checkpoint `fineviewMOSS_moss3DEEPSICK_bf16`, fuerza LoRA 0,6, 25 pasos, CFG no disponible, sampler res_multistep con schedule simple. Las muestras marcadas con "+" suman otros LoRA ademas de este, lo que indica un uso previsto como capa de composicion dentro de una pila de adaptadores.

## Capacidades

- Generacion de imagenes text-to-image de escenas de interior: cibercafés con filas de puestos, sillas gaming, mamparas, perifericos y estanterias de snacks.
- Control de la composicion espacial mediante prompt: el autor recomienda indicar en que fila se situan los personajes, la direccion de los monitores y el origen de la luz de pantalla.
- Iluminacion caracteristica: resplandor frio de monitor sobre rostros y piel, apto para escenas nocturnas y de "toda la noche".
- Superposicion de texto tipo CCTV: la model card menciona anadir texto de overlay de vigilancia para vistas de camara de seguridad.
- Prompt bilingue chino/ingles, con token de activacion `internetcafeconcept`.
- Compatible con ComfyUI y con pilas de varios LoRA, segun se refleja en las muestras con otros adaptadores cargados.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio: es un adaptador de generacion de imagen.

## Casos de uso

- Concept art de interiores para videojuego o comic: cargar la variante Krea 2 sobre el checkpoint indicado y generar variaciones de un salon de cibercafé manteniendo mobiliario y paleta coherentes entre planos.
- Escenas nocturnas de vigilancia: usar el token de activacion con indicaciones de fila y direccion de monitores, y anadir overlay de texto tipo CCTV para simular capturas de camaras de seguridad dentro de una narrativa.
- Direccion de arte para series narrativas: la serie Naidan agrupa escenas urbanas relacionadas (convenience store, billiard hall, KTV room, foot spa), por lo que el LoRA sirve para mantener un mismo universo visual entre capitulos.
- Creacion de fondos para ilustracion y portadas: 8 pasos a CFG 1 en Krea 2 permiten iterar rapido sobre composiciones antes de pulir con otros LoRA en la misma pila.
- Prototipado de escenarios para preproduccion audiovisual: generar un numero limitado de referencias de iluminacion fria de monitores para discutir con direccion de fotografia antes de construir el set.
- Generacion condicionada por pila de LoRA: combinado con otros adaptadores (como en las muestras publicadas con fuerza 0,6-0,8), encaja en un flujo ComfyUI de personajes mas entorno dentro de un mismo grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye imagenes de muestra y parametros de muestreo, sin metricas objetivas como FID, CLIP score ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada: no determinada por el propio LoRA (234,7 MB en Krea 2 y 148,7 MB en MOSS Image); la memoria real la marca el checkpoint base sobre el que se aplica, dato no disponible en la informacion proporcionada.
- GPU recomendadas: no hay indicaciones del autor; en funcion del checkpoint base, la clasificacion entre GPU profesional (A100, H100) y de consumo (RTX 4090 y superiores) depende del modelo de difusion que se cargue.
- Compatibilidad con GPU de consumo: no disponible; depende integramente del checkpoint base y del tipo de cuantizacion empleada al cargarlo.
- Opciones de despliegue: ComfyUI, segun la libreria declarada (`diffusion-single-file`) y los tags `comfyui` y `lora`; soporte de vLLM, llama.cpp, Ollama o TGI no aplica ni esta documentado.
- Latencia y throughput: no disponibles; la configuracion de ejemplo (8 pasos Euler simple en Krea 2; 25 pasos res_multistep simple en MOSS Image) sugiere la primera mucho mas rapida que la segunda, aunque sin tiempos publicados.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del artefacto | Contexto/idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Internet-Cafe | LoRA para difusion, escena de cibercafé | 234,7 MB (Krea 2) / 148,7 MB (MOSS Image) | zh, en para prompts | MITNC-1.0 | HF y Civitai (modelo 3034842) |
| Naidan-Convenience Store | LoRA para difusion, escena de tienda | No disponible | No disponible | No disponible | Hugging Face |
| Naidan-Billiard-Hall | LoRA para difusion, escena de sala de billar | No disponible | No disponible | No disponible | Hugging Face |
| Naidan-KTV Room | LoRA para difusion, escena de sala KTV | No disponible | No disponible | No disponible | Hugging Face |

Los tres comparables pertenecen al mismo autor y a la misma serie de escenas, por lo que son alternativas directas para entornos urbanos distintos; no se dispone de valores detallados de parametros, licencia ni rendimiento de esos repositorios en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion visual: al ser un LoRA de difusion, puede degradar detalles finos como texto en las pantallas, manos de los comensales/jugadores o la coherencia de la fila cuando la escena es muy densa; la model card insiste en especificar fila, orientacion de monitores y fuente de luz para reducirla.
- Sesgo de escenario: el adaptador esta entrenado sobre un nicho visual (cibercafé asiatico urbano, iluminacion fria, mobiliario gaming), de modo que puede forzar esa estetica incluso cuando el prompt pide otra cosa.
- Idioma: la documentacion y las muestras estan en chino e ingles; el comportamiento con prompts en castellano u otros idiomas no esta documentado.
- Rendimiento dependiente del checkpoint y de la fuerza de LoRA: los parametros de ejemplo (0,8 y 0,6) son especificos de checkpoints concretos (`darkbeast5C_K2T_bf16` y `fineviewMOSS_moss3DEEPSICK_bf16`); con otros modelos base los resultados pueden variar.
- Interaccion con otros LoRA: las muestras marcadas con "+" llevan varios adaptadores cargados, por lo que las imagenes publicadas no aislan el efecto de este archivo.
- Licencia MITNC-1.0: es una licencia propia, no OSI. La clausula 2 excluye a Anthropic y a las partes relacionadas definidas en la misma, por lo que el uso en productos o servicios de esa entidad esta restringido. Deben revisarse asimismo los derechos de terceros y las licencias de los checkpoints base (Krea 2 y MOSS Image), que se mantienen vigentes.
- Madurez: repositorio con 19 descargas y 1 like, creado el 29 de diciembre de 2026 y actualizado el 31 de diciembre de 2026; conviene verificarlo con los hashes publicados antes de integrarlo en produccion.
- Dependencia total del ecosistema ComfyUI y de los checkpoints compatibles: no es utilizable fuera de pipelines de difusion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Internet-Cafe
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Internet-Cafe/blob/main/LICENSE
- Sumas de verificacion SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Internet-Cafe/blob/main/SHA256SUMS.txt
- Version Krea 2 (safetensors): https://huggingface.co/Rupert-Griffin12/Naidan-Internet-Cafe/resolve/main/internetcafeconcept_krea2--v3454299.safetensors
- Version MOSS Image (safetensors): https://huggingface.co/Rupert-Griffin12/Naidan-Internet-Cafe/resolve/main/internetcafeconcept--v3448275.safetensors
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de escenas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3034842
- Ficha original en Civitai: https://civitai.com/models/3034842
- Version Krea 2 en Civitai: https://civitai.com/models/3034842?modelVersionId=3454299
- Version MOSS Image en Civitai: https://civitai.com/models/3034842?modelVersionId=3448275
- Muestras en Civitai: https://civitai.com/images/148116121 , https://civitai.com/images/147786349 , https://civitai.com/images/147786351 , https://civitai.com/images/147786361
- Coleccion "Naidan 05 - Scenes": https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Convenience-Store , https://huggingface.co/Rupert-Griffin12/Naidan-Billiard-Hall , https://huggingface.co/Rupert-Griffin12/Naidan-KTV-Room , https://huggingface.co/Rupert-Griffin12/Naidan-Foot-Spa
