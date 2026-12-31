# Rupert-Griffin12/Naidan-Prison

## Resumen
Naidan-Prison (监所空间 · Prison) es un LoRA de difusion para generacion de imagenes texto-a-imagen, desarrollado por Rupert-Griffin12 dentro de la serie Naidan de escenas y espacios. Su proposito es especializar el checkpoint base Krea 2 en la representacion coherente de entornos carcelarios: celdas, salas comunes, bloques de duchas, pasillos, puertas de acero, barrotes y mobiliario metalico, con especial enfasis en la estetica de camara fija de videovigilancia CCTV.

El modelo se distribuye como un unico archivo safetensors de 234,7 MB, pensado para cargarse en ComfyUI sobre el checkpoint Krea 2 en bf16. Se activa mediante el disparador `prisoncctvconcept` y permite controlar la composicion indicando primero el tipo de plano (CCTV o a nivel de ojos) y despues el espacio y su mobiliario. La version disponible corresponde a Krea 2 y comparte conjunto de datos con la version MOSS.

Es relevante para equipos que necesiten generar imagenes de escenarios de investigacion, reconstrucciones forenses o conceptos de produccion audiovisual con una apariencia realista de grabacion de seguridad, sin entrenar un modelo completo. El repo acumula 10 descargas y 1 like en el momento de la consulta, y los pesos se publicaron el 29 de diciembre de 2026 con una actualizacion el 31 de diciembre de 2026.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusion sobre checkpoint Krea 2 (text-to-image) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye un safetensors de 234,7 MB; el checkpoint base se recomienda en bf16) |
| Idiomas soportados | zh, en (etiquetas de idioma del repo y prompts bilingues) |
| Licencia | MITNC-1.0 (etiqueta `license: other` con `license_name: mitnc-1.0`) |
| Formato de pesos | safetensors (archivo unico, `prisoncctvconcept_krea2--v3480592.safetensors`) |

## Arquitectura y entrenamiento
Se trata de un LoRA de bajo rango para modelos de difusion, empaquetado como archivo unico compatible con ComfyUI. No se especifica en la documentacion disponible el rango, el numero de modulos inyectados ni el numero de parametros. El archivo debe cargarse junto al checkpoint base Krea 2; en los ejemplos publicados se uso el checkpoint `darkbeast5C_K2T_bf16` con el LoRA a fuerza 1.

La model card indica que la version Krea 2 se entreno sobre el mismo conjunto de datos que la version MOSS, pero no detalla volumen de imagenes, resolucion de entrenamiento, pasos, hiperparametros ni composicion del dataset. Tampoco se documenta si hubo etapas de refinamiento, destilacion o ajuste de CFG. La configuracion registrada en las muestras oficiales es de 8 pasos, CFG 1 y muestreador Euler con planificador simple, lo que sugiere un flujo de inferencia acelerado propio del checkpoint base, aunque el LoRA en si no documenta requisitos tecnicos adicionales.

## Capacidades
- Generacion de imagenes texto-a-imagen de escenarios carcelarios y de vigilancia con apariencia de fotograma CCTV realista.
- Control de camara mediante indicaciones en el prompt: plano fijo de alta vigilancia (CCTV) o vista a nivel de ojos.
- Composicion guiada por espacio: celdas, salas comunes, bloques de duchas y pasillos, con puertas, barrotes y mobiliario metalico.
- Prompts bilingues en chino y en ingles, con punzado segun los ejemplos publicados.
- Disparador especifico `prisoncctvconcept` para activar el estilo; la cadena recomendada empieza por el disparador, nombra el espacio y cierra con `fixed high surveillance camera view, realistic CCTV still`.
- Compatible con otros LoRA apilados: las muestras publicadas con el simbolo `+` cargan LoRA adicionales ademas de este archivo.
- No dispone de tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de imagen.

## Casos de uso
- Concept art para produccion audiovisual: generar fotogramas de referencia de celdas, pasillos y salas comunes con estetica de camara de seguridad para presentar a direccion de arte antes de construir decorados, usando el disparador `prisoncctvconcept` y describiendo el espacio.
- Reconstrucciones forenses y de investigacion: ilustrar hipotesis de escenarios con planos fijos de vigilancia para apoyar informes, eligiendo entre plano CCTV y plano a nivel de ojos segun el angulo necesario.
- Documentales y piezas de true crime: crear imagenes de apoyo de espacios penitenciarios con apariencia de grabacion real, ajustando el prompt al bloque concreto (duchas, sala comun, corredor).
- Ilustracion editorial y reportajes: acompanar articulos sobre sistema penitenciario con imagenes de ambiente que eviten el registro fotografico convencional y se aproximen al material de archivo de videovigilancia.
- Prototipado de videojuegos y experiencias interactivas: generar variantes de niveles o fondos de escenas de prision con coherencia de mobiliario y materiales, aprovechando el LoRA sobre Krea 2 a 8 pasos y CFG 1 para iterar rapido.
- Diseno de uniformes y utileria: explorar combinaciones de mobiliario metalico, puertas y barrotes en distintas disposiciones para validar decisiones de vestuario y atrezzo antes de fabricar.
- Generacion de conjuntos de datos sinteticos con anotacion posterior: producir imagenes de espacios con camaras fijas para tareas de vision por computador relacionadas con deteccion de personas o monitorizacion, siempre revisando la licencia y los derechos de terceros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas ni comparativas con otros LoRA de escenas).

## Requisitos de hardware
- El LoRA ocupa 234,7 MB en disco; la VRAM real depende del checkpoint base Krea 2, cuyo peso completo no se detalla en la informacion disponible.
- En las muestras oficiales se uso el checkpoint Krea 2 en bf16 (`darkbeast5C_K2T_bf16`); ejecutar el base en bf16 exige una GPU con memoria suficiente para el modelo de difusion completo y la cache de atencion, cantidad no especificada en la documentacion.
- No se confirma que el flujo quepa en GPU de consumo; cualquier afirmacion al respecto requeriria conocer el tamano del checkpoint base y no hay datos publicados.
- Opciones de despliegue: ComfyUI (etiqueta `comfyui` del repo, formato de archivo unico) y, en general, cualquier runtime que cargue LoRA sobre el checkpoint Krea 2. No se documentan soportes especificos para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La configuracion de referencia de 8 pasos con CFG 1 y Euler simple sugiere un coste de inferencia bajo respecto a flujos de 20-30 pasos, pero no se publican tiempos medidos.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de parametros de modelos comparables en la informacion proporcionada; la comparativa se limita a modelos de la misma serie del autor y a la ausencia de metricas.

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Prison (este repo) | LoRA sobre Krea 2 | no disponible (archivo de 234,7 MB) | no disponible | no disponible | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Crime-Scene | LoRA de escena de la misma serie | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Naidan-Police-Lineup | LoRA de escena de la misma serie | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Naidan-Interrogation-Room | LoRA de escena de la misma serie | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias
- Sesgos: no hay documentacion sobre sesgos demograficos ni sobre como se representan las personas en los espacios generados; el material de entrenamiento no se describe.
- Alucinacion visual: como cualquier modelo de difusion, puede producir arquitecturas incoherentes, barrotes que no encajan con puertas o mobiliario fisicamente imposible, especialmente con prompts poco detallados.
- Cobertura limitada: el LoRA esta especializado en un unico tipo de espacio (entornos penitenciarios vistos desde vigilancia); fuera de ese dominio su efecto puede degradar la calidad de la imagen.
- Idioma: los ejemplos y la documentacion estan en chino e ingles; no se garantiza el comportamiento con prompts en castellano.
- Licencia: MITNC-1.0 es una licencia propia con una seccion 2 que excluye expresamente a Anthropic y a las partes relacionadas que define; conviene revisar el texto completo antes de uso comercial o de redistribucion. La etiqueta del repo figura como `license: other`, por lo que no debe asumirse MIT estandar.
- Derechos de terceros: la propia model card indica que los derechos de terceros y las condiciones de las licencias superiores siguen vigentes; el uso del checkpoint base Krea 2 esta sujeto a sus propios terminos.
- Contenido sensible: las imagenes de espacios de privacion de libertad pueden requerir consideraciones eticas y de derechos de imagen si se representan personas.
- Repositorio pequeno y reciente (10 descargas, 1 like, publicado dos dias antes de la consulta), sin comunidad ni validaciones independientes conocidas.
- No se publican resultados de benchmarks, por lo que la calidad solo puede evaluarse mediante las muestras oficiales enlazadas.

## Enlaces
- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Prison
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Prison/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Prison/blob/main/SHA256SUMS.txt
- Pesos (Krea 2): https://huggingface.co/Rupert-Griffin12/Naidan-Prison/resolve/main/prisoncctvconcept_krea2--v3480592.safetensors?download=true
- Portfolio Naidan: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de escenas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Escenas de investigacion: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-evidence
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3480592
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3058899
- Publicacion original en Civitai: https://civitai.com/models/3058899
- Version en Civitai: https://civitai.com/models/3058899?modelVersionId=3480592
- Muestras en Civitai: https://civitai.com/images/149600446 , https://civitai.com/images/149600435 , https://civitai.com/images/149600461 , https://civitai.com/images/149600526
- Coleccion HF: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Modelos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Crime-Scene , https://huggingface.co/Rupert-Griffin12/Naidan-Police-Lineup , https://huggingface.co/Rupert-Griffin12/Naidan-Interrogation-Room
