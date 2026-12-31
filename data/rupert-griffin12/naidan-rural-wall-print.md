# Rupert-Griffin12/Naidan-Rural-Wall-Print

## Resumen

Naidan-Rural-Wall-Print es un LoRA de generacion de imagenes para los modelos Krea 2 y MOSS Image, orientado a reproducir el motivo visual de una ilustracion impresa sujeta a una pared de yeso deteriorada en una vivienda rural china. Lo publica el usuario Rupert-Griffin12 dentro de su serie de arte "Naidan", centrada en diseno grafico y artes impresas. El LoRA no es un modelo de lenguaje: es un adaptador de difusion que se carga sobre un checkpoint base y modifica su comportamiento para producir imagenes fotorrealistas de posters, calendarios y estampas fijadas con chinchetas, cinta o pegamento en muros envejecidos.

El adaptador esta disponible en dos versiones, una compatible con Krea 2 (234,7 MB en safetensors) y otra con MOSS Image (148,7 MB en safetensors), y se activa con la expresion `rural wall print`. La model card detalla el flujo de prompt recomendado: describir primero el muro y la fijacion del papel, luego la ilustracion impresa y por ultimo el entorno domestico. El contenido de la impresion es libre, incluido contenido NSFW segun el autor.

Su relevancia es de nicho: resulta util para quien necesite generar imagenes de interiores rurales chinos con estampas colgadas de forma consistente, un motivo dificil de obtener mediante prompts genericos. Se publica bajo licencia MITNC-1.0, con una restriccion explicita de uso respecto a Anthropic y partes relacionadas definidas en la clausula 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de baja jerarquia) sobre modelos de difusion de texto a imagen; libreria diffusion-single-file |
| Parametros totales | no disponible (peso en disco: 234,7 MB para Krea 2 y 148,7 MB para MOSS Image) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de difusion) |
| Tipos de cuantizacion | no disponible; pesos en safetensors, precision bf16 en el checkpoint base de referencia (darkbeast5C_K2T_bf16) |
| Idiomas soportados | zh, en |
| Licencia | mitnc-1.0 (denominada "other" en la ficha de Hugging Face) |
| Formato de pesos | safetensors (archivo unico, libreria diffusion-single-file) |

## Arquitectura y entrenamiento

Se trata de un LoRA aplicado sobre dos modelos base distintos de generacion de imagenes: Krea 2 y MOSS Image. Los archivos entregados, `ruralwallprint_krea2--v3469575.safetensors` y `ruralwallprint_moss--v3465295.safetensors`, son adaptadores de baja jerarquia que deben combinarse con el checkpoint correspondiente, no modelos autonomos. La model card no documenta la arquitectura interna del modelo base, el numero de capas ni los rangos del LoRA.

No hay informacion sobre volumen de datos de entrenamiento, composicion del dataset, numero de pasos ni proceso de alineacion. Si se documentan las configuraciones de inferencia usadas en las imagenes de ejemplo: para Krea 2, 8 pasos con CFG 1 y muestreador Euler con planificador simple; para MOSS Image, 35 pasos con CFG 3 y muestreador er_sde con planificador simple. En ambos casos la fuerza del LoRA es 1 y varias de las imagenes de ejemplo combinaban otros LoRA adicionales.

## Capacidades

- Generacion de imagenes de texto a imagen con una composicion concreta: ilustracion impresa sujeta a una pared de yeso desconchada.
- Reproduccion de motivos de estampa china tradicional mencionados por el autor: montanas con cascadas y sol rojo, peonias con pajaros, grullas, carpas koi y escenas de trabajo agricola.
- Representacion de detalles del muro y del entorno: lineas de pliegue, bordes curvados del papel, ventanas, armarios, termoscafas y fruteros.
- Activacion mediante la expresion de disparo `rural wall print`, con puntuacion heredada de los ejemplos publicados.
- Control del contenido de la impresion, que es libre e incluye NSFW segun la nota de publicacion.
- Soporte para combinarse con otros LoRA (varios ejemplos de la card se generaron con LoRA adicionales cargados).
- Uso en ComfyUI y flujos basados en archivos de difusion unicos.
- Cobertura de prompts en chino e ingles.

## Casos de uso

- Ilustracion editorial de reportajes sobre interiores rurales chinos: el LoRA genera imagenes coherentes de estampas en paredes deterioradas sin necesidad de describir cada elemento del muro, lo que simplifica la produccion de bancos de imagen para articulos.
- Ambientacion de fondos para videojuegos o cortos ambientados en la China rural: con el disparador `rural wall print` y el esquema de tres partes (muro y fijacion, ilustracion, entorno) se pueden producir variantes de decoracion consistentes con la estetica de la zona.
- Diseno de decoracion de interiores tematica: generar composiciones de pared con estampas de distintos motivos para presentar propuestas previas a la compra o fabricacion real de poster y calendarios.
- Prototipado de lineas de producto de arte impreso: el LoRA permite probar combinaciones de ilustracion y soporte fisico (papel doblado, cinta adhesiva, chinchetas) antes de pasar a produccion grafica.
- Creacion de bancos de imagenes para blogs y redes sobre cultura visual china: la adaptacion a prompts en chino e ingles facilita generar material para contenido localizado en ambos idiomas.
- Generacion de imagenes de apoyo en proyectos de arquitectura o rehabilitacion: sirve para visualizar el aspecto de un muro antiguo con elementos decorativos colgados, como referencia de estilo.
- Experimentacion estetica en investigacion sobre LoRA de estilo: el repositorio publica configuraciones completas de inferencia (checkpoint, LoRA, pasos, CFG y muestreador), lo que facilita reproducir comparativas entre Krea 2 y MOSS Image.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas como FID, CLIP score ni evaluaciones humanas; solo referencia las imagenes de ejemplo publicadas en Civitai y el portfolio del autor.

## Requisitos de hardware

- El LoRA ocupa 234,7 MB (version Krea 2) o 148,7 MB (version MOSS Image), pero requiere cargar el checkpoint base completo, cuyo tamano no se detalla en la informacion disponible.
- No se indica VRAM minima para ningun checkpoint; la referencia a `darkbeast5C_K2T_bf16` confirma que el modelo base de Krea 2 trabaja en precision bf16.
- GPU recomendadas: no disponible. Los modelos de difusion de esta categoria suelen requerir GPUs con al menos 16-24 GB para bf16, pero este dato no figura en la model card.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (etiqueta explicita en el repositorio) y cualquier entorno que cargue archivos safetensors de difusion unicos.
- Latencia y rendimiento: no disponible; si se documentan los pasos y CFG usados en los ejemplos (8 pasos/CFG 1 en Krea 2 y 35 pasos/CFG 3 en MOSS Image), que implican costes de inferencia muy distintos entre versiones.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del adaptador | Contexto/idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Rural-Wall-Print (Krea 2) | LoRA de estilo | 234,7 MB | zh, en | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Rural-Wall-Print (MOSS Image) | LoRA de estilo | 148,7 MB | zh, en | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-1990s-Chinese-wall-calendar | LoRA de estilo (serie Naidan) | no disponible | no disponible | no disponible | Hugging Face |
| Naidan-Dormitory-Wall-Poster | LoRA de estilo (serie Naidan) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre versiones. Las dos alternativas de la misma serie abordan motivos distintos (calendario chino de los anos noventa y poster de dormitorio) y el autor no publica tabla comparativa de calidad ni metricas.

## Limitaciones y advertencias

- La licencia MITNC-1.0 es una licencia personalizada con una clausula (la seccion 2) que excluye a Anthropic y a las partes relacionadas que esa clausula define; el uso comercial general queda sujeto a lo que fije el texto completo de la licencia, que no se reproduce en la ficha.
- Los derechos de terceros y las condiciones de las licencias superiores de los modelos base (Krea 2 y MOSS Image) siguen vigentes segun el autor; es responsabilidad del usuario comprobar tambien esas condiciones.
- El LoRA no es un modelo autonomo: sin el checkpoint base compatible (Krea 2 o MOSS Image) no produce imagenes.
- El motivo esta fuertemente sesgado a un escenario concreto (pared de yeso desconchada de vivienda rural china); fuera de ese contexto los resultados pueden degradarse.
- Solo se documentan prompts en chino e ingles; no hay informacion sobre calidad con otros idiomas.
- El contenido de la impresion puede ser NSFW por eleccion del usuario, segun la nota del autor, lo que exige filtrado en aplicaciones de cara al publico.
- No hay datos publicados sobre alucinaciones, sesgos demograficos ni estabilidad de la generacion.
- La model card no indica si el LoRA se ha entrenado con imagenes con derechos de autor de terceros; no es posible evaluar ese riesgo con la informacion disponible.
- Las configuraciones de ejemplo usan checkpoints y LoRA adicionales no incluidos en este repositorio (por ejemplo, `darkbeast5C_K2T_bf16` y `pornmasterMoss_mix_v2`), por lo que reproducir exactamente las muestras puede no ser posible solo con este adaptador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Rural-Wall-Print
- Archivo de pesos Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Rural-Wall-Print/resolve/main/ruralwallprint_krea2--v3469575.safetensors
- Archivo de pesos MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Rural-Wall-Print/resolve/main/ruralwallprint_moss--v3465295.safetensors
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Rural-Wall-Print/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Rural-Wall-Print/blob/main/SHA256SUMS.txt
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de arte impreso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/print
- Subserie de calendarios y posters: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/print/print-posters
- Version Krea 2 en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3469575
- Version MOSS Image en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3465295
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3047717
- Publicacion original en Civitai: https://civitai.com/models/3047717
- Version Krea 2 en Civitai: https://civitai.com/models/3047717?modelVersionId=3469575
- Version MOSS Image en Civitai: https://civitai.com/models/3047717?modelVersionId=3465295
- Imagen de ejemplo 01 (Krea 2): https://civitai.com/images/148943507
- Imagen de ejemplo 02 (MOSS Image): https://civitai.com/images/148712084
- Imagen de ejemplo 03 (Krea 2): https://civitai.com/images/148943517
- Imagen de ejemplo 04 (MOSS Image): https://civitai.com/images/148712082
- Imagen de ejemplo 05 (Krea 2): https://civitai.com/images/148943519
- Coleccion de la serie: https://huggingface.co/collections/Rupert-Griffin12/naidan-10-print-and-design-6b339d9d1387e30122a88419
- Trabajo relacionado, calendario chino de los anos noventa: https://huggingface.co/Rupert-Griffin12/Naidan-1990s-Chinese-wall-calendar
- Trabajo relacionado, poster de dormitorio: https://huggingface.co/Rupert-Griffin12/Naidan-Dormitory-Wall-Poster
- Imagenes de ejemplo servidas desde el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/148943507.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/148712084.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/148943517.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/148712082.jpg, https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/148943519.jpg
