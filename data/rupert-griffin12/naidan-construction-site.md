# Rupert-Griffin12/Naidan-Construction-Site

## Resumen

Naidan-Construction-Site es un LoRA de generación de imágenes por difusión orientado a escenas de obra: andamiaje, ferralla expuesta, hormigón, grúas torre, cascos, chalecos reflectantes y casetas de obra. Lo publica el usuario Rupert-Griffin12 dentro de su serie Naidan de escenas y espacios, y se distribuye en dos variantes de pesos compatibles con checkpoints distintos: Krea 2 y MOSS Image. No es un modelo de lenguaje: es un adaptador de bajo rango que se carga sobre una base de difusión y se invoca con la etiqueta de texto `constructionsiteconcept`.

El repositorio ocupa 0,4 GB en total y contiene ficheros single-file en formato safetensors de 234,7 MB (Krea 2) y 148,7 MB (MOSS Image). Se etiqueta como `text-to-image` y está pensado para ComfyUI, con licencia propia MITNC-1.0 que excluye explícitamente a Anthropic y a las partes relacionadas que define su sección 2. Por su tamaño, puede ejecutarse en GPU de consumo junto al checkpoint base, aunque el requisito real de VRAM lo marca la base de difusión, no el LoRA.

Su relevancia es acotada pero práctica: especializa la generación de ilustración fotorrealista de entornos industriales con una puesta en escena concreta y reproducible (luz de mediodía dura, polvo, luz de final de turno) y evita la deriva estilística típica de los prompts genéricos de obra. El idioma de los prompts documentados es chino e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre checkpoint de difusión; variantes para Krea 2 y MOSS Image |
| Parámetros totales | No disponible (repo de 0,4 GB; pesos de 234,7 MB y 148,7 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantización | No disponible; se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MITNC-1.0 (basada en MIT con exclusión de Anthropic y partes definidas en la sección 2) |
| Formato de pesos | Safetensors single-file (`diffusion-single-file`) |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se suman a los pesos de atención y proyección de un modelo de difusión latente preentrenado. No se publica información sobre el número de capas adaptadas, el rango, el alpha ni la tasa de aprendizaje empleada. Los dos ficheros corresponden a implementaciones distintas de la base: uno para Krea 2 (`constructionsiteconcept_krea2--v3461128.safetensors`, 234,7 MB) y otro para MOSS Image (`constructionsiteconcept--v3448521.safetensors`, 148,7 MB).

Tampoco se documenta el dataset de entrenamiento: ni número de imágenes, ni composición, ni proceso de curación o etiquetado. La model card solo describe la intención artística (determinar profundidad con andamiaje y ferralla, añadir cascos y una tarea concreta) y los parámetros de inferencia de los ejemplos publicados. El disparador documentado es `constructionsiteconcept`, seguido de personas, acción y ubicación exacta en la obra. Los ajustes registrados para las muestras son LoRA a 0,8 con 8 pasos, CFG 1 y sampler Euler/schedule simple sobre `darkbeast5C_K2T_bf16` (marcado con otros LoRA adicionales), y LoRA a 0,6 con 25 pasos y sampler res_multistep/simple sobre `fineviewMOSS_moss3DEEPSICK_bf16` (también con otros LoRA adicionales).

## Capacidades

- Generación text-to-image de escenas de construcción: andamiaje, ferralla, hormigón, grúa torre, casetas de obra.
- Representación de trabajadores con equipos de protección: cascos y chalecos de alta visibilidad.
- Control de condiciones de iluminación documentadas: polvo, sol duro de mediodía y luz de final de turno.
- Composición guiada por ubicación explícita en la escena (sobre el andamio, junto al montón de ferralla, dentro de una caseta).
- Integración en ComfyUI y en flujos compatibles con LoRA de difusión single-file.
- Soporte de prompts en inglés y chino.
- Encadenamiento con otros LoRA en la misma generación (los ejemplos publicados los combinan).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es un adaptador de imagen.

## Casos de uso

- Previsualización conceptual de obra: generar variantes de una escena de construcción antes de producir material de presentación, con la etiqueta `constructionsiteconcept` y la ubicación exacta del operario para fijar la composición.
- Ilustración editorial para prensa sectorial: portadas o reportajes sobre construcción, seguridad laboral o urbanismo, aprovechando las condiciones de luz documentadas (sol duro, polvo, turno de tarde).
- Storyboards para audiovisual y publicidad: secuencias de planos de obra generados con coherencia de atrezzo (andamio, ferralla, caseta) al reutilizar el mismo disparador y esquema de prompt.
- Material formativo de prevención de riesgos: generación de escenas con y sin equipo de protección para ilustrar comparativas de seguridad, manteniendo el vocabulario visual de la serie Naidan.
- Prototipado de entornos para videojuegos o simulación: referencias visuales de nivel industrial antes de modelar en 3D, con control sobre la profundidad mediante andamiaje y ferralla en primer plano.
- Exploración estilística sobre distintas bases: el mismo concepto se aplica en Krea 2 y MOSS Image, lo que permite comparar el acabado de ambas bases con una única idea de escena.
- Ampliación de una serie coherente: encaja con los trabajos relacionados del mismo autor (almacén de clasificación de paquetes, garaje de bomberos, granero Amish) para construir un conjunto visual homogéneo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Tampoco hay métricas cuantitativas de calidad de imagen (FID, CLIP score, evaluaciones humanas) ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el LoRA añade solo 148,7-234,7 MB de pesos, pero la VRAM real la determina el checkpoint base (Krea 2 o MOSS Image) y la resolución de salida.
- GPU recomendadas: no especificadas por el autor; por tamaño de adaptador, cualquier GPU capaz de ejecutar la base en fp16 con margen adicional de ~0,25 GB.
- GPU de consumo: el adaptador por sí mismo cabe en cualquier GPU consumer; la viabilidad depende íntegramente de la base elegida.
- Despliegue: ComfyUI (etiqueta explícita del repositorio); otros runners compatibles con LoRA safetensors single-file no están documentados.
- Latencia y throughput: no disponibles. Los únicos parámetros publicados son de muestreo: 8 pasos con Euler/simple (CFG 1) para Krea 2 y 25 pasos con res_multistep/simple para MOSS Image, ambos con LoRA a 0,8 y 0,6 respectivamente y con otros LoRA cargados en los ejemplos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Construction-Site | LoRA de difusión (Krea 2 / MOSS Image) | 148,7 MB y 234,7 MB (repo 0,4 GB) | No aplica | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Parcel-Sorting-Warehouse | LoRA de difusión (misma serie) | No disponible | No aplica | No disponible | Hugging Face |
| Naidan-Fire-Station-Garage | LoRA de difusión (misma serie) | No disponible | No aplica | No disponible | Hugging Face |
| Naidan-Amish-Barn | LoRA de difusión (misma serie) | No disponible | No aplica | No disponible | Hugging Face |

No hay en la información disponible una comparación con LoRA de obra de otros autores ni datos de rendimiento que permitan establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El LoRA está fuertemente acoplado a la base: hay versiones separadas para Krea 2 y MOSS Image y no se garantiza que funcionen de forma cruzada ni sobre otros checkpoints.
- No se documenta el dataset de entrenamiento, por lo que se desconocen sesgos de composición, proporciones de la plantilla representada, sesgos de género o étnicos en las figuras de trabajadores y posibles marcas o logotipos arrastrados de las imágenes fuente.
- Riesgo de alucinación visual: como todo modelo de difusión, puede producir estructuras de andamiaje o armaduras de ferralla físicamente incoherentes, y equipos de protección mal formados; no debe usarse como referencia técnica de ingeniería.
- Los prompts están documentados en inglés y chino; el comportamiento con prompts en castellano no está verificado.
- La licencia MITNC-1.0 excluye expresamente a Anthropic y a las partes relacionadas definidas en su sección 2, por lo que el uso comercial exige revisar ese texto antes de desplegar; los derechos de terceros y las licencias upstream de las bases (Krea 2, MOSS Image) siguen aplicando y no se detallan en la ficha del repositorio.
- Los parámetros de ejemplo se publicaron con otros LoRA cargados simultáneamente, de modo que los valores de fuerza (0,8 y 0,6) no equivalen necesariamente a los óptimos en una configuración aislada.
- Repositorio con muy poca tracción (22 descargas, 1 like) y creado el 29 de diciembre de 2026: no hay evidencia comunitaria de estabilidad ni soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Construction-Site
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Construction-Site/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Construction-Site/blob/main/SHA256SUMS.txt
- Listado original en Civitai: https://civitai.com/models/3035037
- Versión Krea 2 en Civitai: https://civitai.com/models/3035037?modelVersionId=3461128
- Versión MOSS Image en Civitai: https://civitai.com/models/3035037?modelVersionId=3448521
- Pesos Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Construction-Site/resolve/main/constructionsiteconcept_krea2--v3461128.safetensors?download=true
- Pesos MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Construction-Site/resolve/main/constructionsiteconcept--v3448521.safetensors?download=true
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de escenas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Subserie de lugares de trabajo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-workplaces
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3035037
- Colección Naidan 05 Scenes: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Modelo relacionado (almacén de clasificación de paquetes): https://huggingface.co/Rupert-Griffin12/Naidan-Parcel-Sorting-Warehouse
- Modelo relacionado (garaje de bomberos): https://huggingface.co/Rupert-Griffin12/Naidan-Fire-Station-Garage
- Modelo relacionado (granero Amish): https://huggingface.co/Rupert-Griffin12/Naidan-Amish-Barn
