# Rupert-Griffin12/Naidan-Sleeper-Train

## Resumen

Naidan-Sleeper-Train (硬卧车厢 / Sleeper Train) es un LoRA de generación de imágenes de tipo text-to-image publicado por Rupert-Griffin12 dentro de la serie Naidan de escenas y espacios. El adaptador está entrenado para reproducir el interior de un coche cama ferroviario chino: literas superiores e inferiores azules, edredones blancos doblados, escalera metálica corta, barandilla, mesa plegable junto a la ventana, pasillo estrecho y asientos abatibles, con iluminación diurna o nocturna.

Se distribuye en dos variantes de pesos en formato safetensors de archivo único, una para el checkpoint Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas activadas con el disparador `sleepertrainconcept`. El repositorio ocupa 0,4 GB en total y está pensado para su uso en ComfyUI sobre pipelines de difusión existentes, no como un modelo base autónomo.

Su relevancia es limitada pero concreta: es un ejemplo de adaptador de escena hiperespecífico con instrucciones de prompting detalladas (posición de cámara, disposición de literas y restricciones espaciales para evitar artefactos anatómicos) y con una licencia poco habitual, MITNC-1.0, que excluye explícitamente a Anthropic y a sus partes relacionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusion text-to-image (checkpoints Krea 2 y MOSS Image); no es un modelo base |
| Parametros totales | no disponible (pesos del adaptador: 234,7 MB en la version Krea 2 y 148,7 MB en la version MOSS Image) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen; la ventana relevante es la longitud del prompt de texto) |
| Tipos de cuantizacion | no disponible; se publican pesos safetensors en precision de archivo unico sin variantes GGUF u otras |
| Idiomas soportados | zh, en (prompts en chino e ingles) |
| Licencia | MITNC-1.0 (etiquetada como "other" en Hugging Face; la seccion 2 excluye a Anthropic y partes relacionadas) |
| Formato de pesos | safetensors, archivo unico para libreria diffusion-single-file |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango aplicado sobre dos checkpoints de difusion distintos: `darkbeast5C_K2T_bf16` (Krea 2) y `pornmasterMoss_v1` (MOSS Image). No se publica informacion sobre el rango del LoRA, las capas objetivo, el numero de pasos de entrenamiento, el tamano del dataset ni la composicion de las imagenes de entrenamiento.

La model card documenta los ajustes de inferencia empleados en las imagenes de ejemplo: para Krea 2, intensidad de LoRA 1, 8 pasos, CFG 1, sampler Euler con schedule simple; para MOSS Image, intensidad 0,6, 50 pasos, CFG 3, sampler Euler con schedule sgm_uniform. Ambas configuraciones de ejemplo cargan ademas otros LoRA, por lo que las cifras no representan el adaptador en aislamiento. Tampoco se indica si hubo tecnicas adicionales como decodificacion especulativa, atencion lineal o refuerzo por retroalimentacion.

## Capacidades

- Generacion de imagenes text-to-image de interiores de coche cama ferroviario chino, con literas, ropa de cama, escalera, mesa plegable y pasillo.
- Control de la posicion de camara mediante el prompt: vista desde la puerta del compartimento en diagonal o desde la litera inferior opuesta.
- Coherencia de iluminacion: escena diurna con luz de ventana o nocturna con lampara de techo tenue y franja de luz azul del pasillo.
- Prompting detallado de personajes: edad, litera ocupada, accion y expresion, con instrucciones para fijar apoyos de rodillas y pies y evitar miembros flotantes.
- Descripcion de vestuario y objetos de viaje (equipaje, literas, edredones).
- Compatibilidad con ComfyUI y con el ecosistema de LoRA de Krea 2 y MOSS Image.
- Soporte bilingue de prompts: chino e ingles.
- No incluye generacion de video, audio, codigo, tool calling ni razonamiento de multiples pasos: es exclusivamente un adaptador de imagen fija.
- Contenido de caracter adulto en los ejemplos publicados y en las notas de prompting (escenas sexuales entre adultos en la misma litera inferior).

## Casos de uso

- Ilustracion de escenas de viaje en tren: generacion de imagenes de interiores de coche cama para guiones, novelas graficas o articulos de viajes, usando `sleepertrainconcept` seguido de la posicion de camara y la disposicion de literas.
- Previsualizacion de ambientaciones para produccion audiovisual: el LoRA produce referencias visuales de un espacio ferroviario concreto antes de construir decorados o planos, con control sobre luz diurna y nocturna.
- Bocetos de concepto para videojuegos o relatos interactivos: creacion de fondos consistentes de un escenario de transporte con variantes de encuadre (puerta, pasillo, litera opuesta).
- Prototipado de prompts y evaluacion de checkpoints: el repositorio permite comparar el mismo LoRA sobre Krea 2 y sobre MOSS Image con parametros documentados, util para decidir pareja de checkpoint y adaptador en un flujo ComfyUI.
- Generacion de material para catalogos tematicos de arte: series coherentes de imagenes de un mismo espacio con personajes y horas del dia distintas.
- Contenido de ficcion y escenas intimas en contexto de coche cama, para el que la model card aporta indicaciones espaciales concretas (personajes en la misma litera inferior, apoyo de rodillas y pies, escalera atornillada al marco de la litera superior).
- Integracion en pipelines de ComfyUI con otros LoRA de la misma serie de escenas (gasolinera, ascensor, aparcamiento subterraneo) para construir un conjunto de escenarios reutilizable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas de calidad, FID, CLIP score ni evaluaciones comparativas; unicamente imagenes de ejemplo y los ajustes de generacion empleados en ellas.

## Requisitos de hardware

- VRAM estimada: no se publica de forma especifica; el adaptador anade 234,7 MB (Krea 2) o 148,7 MB (MOSS Image) sobre el modelo base, por lo que la VRAM dominante es la exigida por ese checkpoint base.
- GPU recomendadas: no disponibles; dependera del checkpoint sobre el que se aplique el LoRA. Por la nomenclatura `bf16` del checkpoint de ejemplo, se asume un modelo de difusion de gran tamano, apto para GPU de datacenter o de gama alta con memoria suficiente para pesos en bfloat16, pero no hay cifras publicadas.
- Encaje en GPU de consumo: no confirmado en la informacion disponible; las notas no indican cuantizaciones ni variantes reducidas del adaptador.
- Opciones de despliegue: ComfyUI (etiqueta `comfyui`), con carga de safetensors de archivo unico mediante la libreria `diffusion-single-file`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles; los ejemplos usan 8 pasos (Krea 2) y 50 pasos (MOSS Image) con sampler Euler, pero no se indican tiempos de generacion ni hardware de medida.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Sleeper-Train | LoRA text-to-image (escena de coche cama) | 234,7 MB / 148,7 MB | no disponible | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Gas-Station-Photo-or-CCTV-Angle | LoRA text-to-image (escena de gasolinera) | no disponible | no disponible | no disponible | Hugging Face |
| Naidan-Elevator-Interior | LoRA text-to-image (interior de ascensor) | no disponible | no disponible | no disponible | Hugging Face |
| Naidan-Underground-Parking | LoRA text-to-image (aparcamiento subterraneo) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones completas de las obras relacionadas de la misma serie; el unico comparable documentado son adaptadores de la misma autoria para otras localizaciones. No hay benchmarks publicados que permitan comparar frente a LoRA de escenas de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el dataset de entrenamiento no es descrito.
- Riesgo de alucinacion visual y artefactos anatomicos: la propia model card advierte de que, en un espacio tan reducido, los personajes pueden flotar o mostrar miembros rotos si no se especifica donde apoyan rodillas y pies; recomienda describir la escalera como atornillada al marco de la litera superior.
- Dependencia total del checkpoint base: el LoRA solo funciona sobre Krea 2 o MOSS Image y esta entrenado y calibrado para checkpoints concretos (`darkbeast5C_K2T_bf16` y `pornmasterMoss_v1`); el resultado sobre otros modelos no esta documentado.
- Idioma: solo hay soporte de prompts en chino e ingles; no se indica comportamiento con prompts en castellano.
- Restricciones de licencia: MITNC-1.0 se aplica al material original del autor y su seccion 2 excluye a Anthropic y partes relacionadas; los derechos de terceros y las licencias de nivel superior de los checkpoints base no se ven alterados, por lo que el uso comercial requiere revisar tambien la licencia de Krea 2 o MOSS Image.
- Contenido explicito: los ejemplos publicados y las notas de prompting incluyen escenas sexuales entre adultos; el uso en productos comerciales o plataformas con politicas de contenido restrictivas puede no ser viable.
- Advertencia de seguridad: el LoRA facilita la generacion de imagenes de caracter intimo en un entorno ferroviario realista, lo que exige controles de edad y consentimiento en cualquier despliegue publico.
- Datos incompletos: no hay informacion sobre la magnitud del repositorio en cuanto a pasos de entrenamiento, resolucion de imagenes en la que fue entrenado ni precision numerica de los pesos del adaptador.
- Popularidad muy baja: 20 descargas y 1 like en el momento de la consulta, lo que reduce la validacion externa y el soporte comunitario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Sleeper-Train
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Sleeper-Train/blob/main/LICENSE
- Sumas de verificacion SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Sleeper-Train/blob/main/SHA256SUMS.txt
- Peso Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Sleeper-Train/resolve/main/sleepertrainconcept_krea2--v3483574.safetensors
- Peso MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Sleeper-Train/resolve/main/sleepertrainconcept--v3442735.safetensors
- Guia de uso del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de escenas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Subserie de transporte y pasillos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-transit
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3030594
- Ficha de la version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3483574
- Ficha de la version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3442735
- Listado original en Civitai: https://civitai.com/models/3030594
- Version en Civitai (Krea 2): https://civitai.com/models/3030594?modelVersionId=3483574
- Version en Civitai (MOSS Image): https://civitai.com/models/3030594?modelVersionId=3442735
- Coleccion Naidan de escenas en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Obra relacionada (gasolinera): https://huggingface.co/Rupert-Griffin12/Naidan-Gas-Station-Photo-or-CCTV-Angle
- Obra relacionada (ascensor): https://huggingface.co/Rupert-Griffin12/Naidan-Elevator-Interior
- Obra relacionada (aparcamiento subterraneo): https://huggingface.co/Rupert-Griffin12/Naidan-Underground-Parking
