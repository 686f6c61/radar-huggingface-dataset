# Rupert-Griffin12/Naidan-Locker-Room

## Resumen
Naidan-Locker-Room es un LoRA de difusion para generacion de imagenes de texto a imagen, publicado por el usuario Rupert-Griffin12 dentro de su serie Naidan, dedicada a escenas y espacios concretos. El adaptador esta especializado en la representacion de vestuarios: taquillas, bancos, bolsas deportivas, pasillos y la ubicacion de las personas dentro de la sala. Se distribuye en dos variantes compatibles con checkpoints distintos: Krea 2 (234,7 MB) y MOSS Image (148,7 MB), ambas activadas con el token `lockerroomconcept`.

El modelo resuelve un problema acotado pero frecuente en pipelines de generacion de imagen: mantener coherencia espacial en interiores estrechos con mobiliario repetitivo y varias figuras humanas. La model card insiste en describir primero la camara, luego el mobiliario y por ultimo la posicion de cada persona, incluido donde apoyan rodillas y pies. El repositorio ocupa 0,4 GB y se publica bajo licencia MITNC-1.0, una variante de MIT que excluye a Anthropic y a las partes que la propia licencia define.

Su relevancia es limitada pero concreta: es un adaptador pequeno, de descarga rapida, pensado para ComfyUI y para checkpoints de la familia Krea 2 y MOSS Image, con soporte declarado de prompts en chino e ingles. No es un modelo base ni un modelo de lenguaje: no hay parametros totales, contexto ni benchmarks asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion texto a imagen; fichero unico de difusion |
| Parametros totales | No disponible (adaptador LoRA; el numero de parametros no se publica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de texto a imagen) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en safetensors, sin variantes cuantizadas declaradas |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MITNC-1.0 (variante de MIT; la seccion 2 excluye a Anthropic y a las partes definidas en ella) |
| Formato de pesos | safetensors (fichero unico, `diffusion-single-file`) |

## Arquitectura y entrenamiento
Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atencion y proyeccion de un modelo de difusion preentrenado. El repositorio incluye dos adaptadores entrenados sobre checkpoints distintos: uno para Krea 2 (`lockerroomconcept_krea2--v3454012.safetensors`, 234,7 MB) y otro para MOSS Image (`lockerroomconcept--v3443103.safetensors`, 148,7 MB). El token de activacion en ambos casos es `lockerroomconcept`, y la puntuacion debe seguir la de los ejemplos publicados.

No se publican detalles del entrenamiento: ni numero de imagenes, ni pasos, ni resolucion, ni si hubo regularizacion o captions estructurados. La unica informacion operativa son los ajustes de los ejemplos publicados. Para Krea 2: checkpoint `darkbeast5C_K2T_bf16`, fuerza de LoRA 0,8, 8 pasos, CFG 1, sampler Euler con schedule `simple`. Para MOSS Image: checkpoint `pornmasterMoss_v1`, fuerza de LoRA 0,6, 50 pasos, CFG 3, sampler Euler con schedule `sgm_uniform`. En ambos casos los ejemplos marcados con "+" combinan el adaptador con otros LoRA, y la fuerza indicada corresponde solo a este fichero. No hay innovaciones tecnicas declaradas mas alla del propio adaptador.

## Capacidades
- Generacion de imagenes de vestuarios y espacios deportivos: filas de taquillas en ambas paredes, puertas abiertas con ropa colgada, banco de madera central con bolsas, toallas dobladas y botellas de agua, suelo de baldosas, espejos, lavabos y duchas al fondo.
- Control de composicion espacial mediante prompt: eleccion de camara (desde la puerta, lateral a lo largo del banco, contrapicado desde el suelo) y descripcion ordenada del mobiliario antes de las figuras.
- Representacion de una o varias personas con indicacion de su ubicacion: en el banco o junto a una taquilla, con accion y expresion, y con indicacion explicita de donde apoyan rodillas y pies.
- Detalle de vestuario y objetos: calcetines ("worn" es suficiente segun la model card), ropa en taquillas, toallas, bolsas, botellas.
- Prompts bilingues: chino e ingles.
- Integracion en ComfyUI mediante fichero unico safetensors y carga como LoRA estandar.
- No soporta: generacion de texto, tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso
- Creacion de fondos para ilustracion y comic: el adaptador fija la distribucion tipica de un vestuario (taquillas a ambos lados, banco central, duchas al fondo), lo que reduce iteraciones al encuadrar escenas de vestuario deportivo.
- Previsualizacion de diseno de interiores deportivos: generar variantes de distribucion de taquillas, bancos y pasillos para discutir propuestas de reforma antes de producirlas.
- Prototipado de storyboards: con prompts que fijan primero la camara y luego la posicion de cada persona, se obtienen planos coherentes de una misma sala desde distintos angulos.
- Ilustracion editorial o de ficcion ambientada en gimnasios y equipos deportivos: el LoRA aporta el vocabulario visual de bolsas, toallas, botellas y taquillas abiertas que los checkpoints base no resuelven de forma consistente.
- Generacion de material para proyectos personales de arte digital en ComfyUI: el fichero unico de 148,7 MB (MOSS Image) o 234,7 MB (Krea 2) se carga como LoRA sin dependencias adicionales.
- Composicion de escenas con varios personajes: la guia de la model card sobre indicar donde apoya cada rodilla y pie ayuda a evitar figuras flotantes o mal colocadas en espacios estrechos.
- Experimentacion con mezcla de LoRA: los ejemplos publicados combinan este adaptador con otros (fuerza 0,8 sobre Krea 2 y 0,6 sobre MOSS Image), lo que sirve como punto de partida para composiciones mas complejas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. El adaptador pesa 234,7 MB (Krea 2) o 148,7 MB (MOSS Image); el consumo real lo determina el checkpoint base sobre el que se carga, no el LoRA.
- GPU recomendadas: no disponibles. Los checkpoints citados en los ejemplos (`darkbeast5C_K2T_bf16` en precision bf16 y `pornmasterMoss_v1`) determinan el requisito de memoria; el adaptador en si no anade carga apreciable.
- Cabe en GPU de consumo: si, siempre que el checkpoint base quepa; el LoRA anade menos de 0,25 GB al conjunto.
- Opciones de despliegue: ComfyUI (etiqueta `comfyui` declarada), y cualquier frontend o runtime que cargue LoRA en formato safetensors sobre Krea 2 o MOSS Image. No se declara soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles. Los ejemplos publicados usan 8 pasos con CFG 1 (Krea 2) y 50 pasos con CFG 3 (MOSS Image), lo que sugiere tiempos de inferencia muy distintos entre ambas variantes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Locker-Room (este) | LoRA de difusion, escena de vestuario | No disponible (234,7 MB y 148,7 MB por variante) | No aplica | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Gym | LoRA de difusion, gimnasio | No disponible | No aplica | No disponible en la informacion | Hugging Face |
| Naidan-Public-Bathhouse | LoRA de difusion, casa de banos publica | No disponible | No aplica | No disponible en la informacion | Hugging Face |
| Naidan-Medical-Checkup | LoRA de difusion, chequeo medico | No disponible | No aplica | No disponible en la informacion | Hugging Face |

Los tres modelos comparables pertenecen al mismo autor y a la misma serie de escenas, por lo que comparten enfoque y formato. No se dispone de datos de rendimiento ni de parametros para establecer una comparacion cuantitativa.

## Limitaciones y advertencias
- No es un modelo autonomo: requiere cargar el checkpoint base correspondiente (Krea 2 o MOSS Image) y usar la variante adecuada; mezclar variante y checkpoint produce resultados degradados.
- El token de activacion `lockerroomconcept` y la puntuacion de los ejemplos son parte del contrato de uso; omitirlos reduce la fidelidad a la escena.
- Los prompts deben respetar el orden recomendado (camara, mobiliario, personas) y, con dos o mas personas, indicar donde apoyan rodillas y pies; de lo contrario aparecen figuras mal colocadas.
- La model card esta redactada en chino e ingles; no hay documentacion en castellano.
- Sesgos conocidos: no disponibles. El autor no publica analisis de sesgos ni de composicion del dataset de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en incoherencias espaciales propias de la difusion (taquillas mal alineadas, miembros duplicados), mitigables con el detalle de prompt descrito.
- La licencia MITNC-1.0 excluye explicitamente a Anthropic y a las partes que define su seccion 2; conviene revisar el texto completo antes de un uso comercial. Los derechos de terceros y las licencias upstream aplicables no se modifican.
- El repo tiene 25 descargas y 1 like en el momento de la consulta, por lo que no hay validacion comunitaria amplia.
- Los ejemplos publicados emplean checkpoints con nombres que sugieren contenido para adultos (`pornmasterMoss_v1`); evaluar la adecuacion del checkpoint base a cada contexto de uso.
- No hay garantia de soporte a largo plazo: el repositorio se actualizo por ultima vez el 31 de diciembre de 2026 y depende de checkpoints de terceros.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Locker-Room
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Locker-Room/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Locker-Room/blob/main/SHA256SUMS.txt
- Variante Krea 2 (pesos): https://huggingface.co/Rupert-Griffin12/Naidan-Locker-Room/resolve/main/lockerroomconcept_krea2--v3454012.safetensors?download=true
- Variante MOSS Image (pesos): https://huggingface.co/Rupert-Griffin12/Naidan-Locker-Room/resolve/main/lockerroomconcept--v3443103.safetensors?download=true
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de escenas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Subserie de instalaciones deportivas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-facilities
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3030890
- Publicacion original en Civitai: https://civitai.com/models/3030890
- Version Krea 2 en Civitai: https://civitai.com/models/3030890?modelVersionId=3454012
- Version MOSS Image en Civitai: https://civitai.com/models/3030890?modelVersionId=3443103
- Ejemplos en Civitai: https://civitai.com/images/148097281, https://civitai.com/images/147532434, https://civitai.com/images/147532432, https://civitai.com/images/147532430, https://civitai.com/images/147532433
- Coleccion Naidan en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Gym, https://huggingface.co/Rupert-Griffin12/Naidan-Public-Bathhouse, https://huggingface.co/Rupert-Griffin12/Naidan-Medical-Checkup
