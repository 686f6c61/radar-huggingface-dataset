# Rupert-Griffin12/Naidan-Shelter-Cutaway

## Resumen

Naidan-Shelter-Cutaway es un LoRA de generación de texto a imagen publicado por Rupert-Griffin12 el 29 de diciembre de 2026 en Hugging Face. Está entrenado para producir ilustraciones semirrealistas en formato de corte transversal (cutaway) de refugios y búnkeres habitados: muestra los pisos abiertos, las salas interiores con su propósito, la escalera que conecta los niveles, el equipamiento y los residentes realizando actividades cotidianas. Se distribuye en dos versiones compatibles con checkpoints distintos: Krea 2 (234,7 MB) y MOSS Image (148,7 MB), ambas con el mismo activador `sheltercutawaymale`.

El modelo resuelve un problema de composición muy concreto: generar secciones de edificio con un número de salas controlable y con relaciones espaciales legibles (entradas, escaleras, propósito de cada habitación). La model card recomienda pedir explícitamente el número de salas y enumerar cada una en el prompt, con CFG bajo y entre 28 y 35 pasos. El conjunto de entrenamiento descrito incluye 150 imágenes con leyenda repartidas en cinco temáticas: refugio subterráneo industrial, estación de investigación submarina, base polar, refugio desértico de arenisca y hábitat ecológico con vegetación.

Con 34 descargas y 1 like, el modelo acaba de salir y no tiene apenas tracción. Su relevancia es estricta: es un LoRA de nicho para concept art de juegos de gestión y simulación, no un modelo generalista. Los idiomas de los prompts son chino e inglés; la licencia es `mitnc-1.0`, una licencia propia del autor, no una licencia estándar abierta, por lo que hay que leer el archivo LICENSE antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (diffusion-single-file) sobre checkpoints Krea 2 y MOSS Image |
| Parametros totales | no disponible (ficheros de 234,7 MB y 148,7 MB; parametros del LoRA no declarados) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp8 y bf16 segun version) |
| Idiomas soportados | zh, en (prompts) |
| Licencia | mitnc-1.0 (licencia personalizada, `license: other`) |
| Formato de pesos | safetensors (diffusion-single-file) |
| Tamano del repo | 0,4 GB |
| Pipeline | text-to-image |
| Version Krea 2 | sheltercutawaymale--v3389827.safetensors (234,7 MB) |
| Version MOSS Image | sheltercutawaymale_moss--v3510318.safetensors (148,7 MB) |
| Activador | `sheltercutawaymale` |
| Tema de entrenamiento | 150 imagenes con leyenda, 30 por tematica, 5 tematicas |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de difusión de archivo único, pensado para cargarse sobre checkpoints base Krea 2 o MOSS Image en ComfyUI o en flujos compatibles con ficheros de difusión estilo single-file. No se publican datos sobre el checkpoint base exacto, el número de pasos de entrenamiento, la tasa de aprendizaje, el rango del LoRA ni la composición detallada del dataset más allá de lo que indica la model card: 150 imágenes con leyenda, 30 de cada una de cinco temáticas (refugio subterráneo industrial, estación de investigación submarina, base polar, refugio desértico de arenisca y hábitat ecológico plantado).

El dataset está curado con un criterio geométrico explícito: 120 escenas contienen entre 4 y 8 salas visibles y 30 son vistas medias de dos salas. La model card indica que el número de salas visibles se ha comprobado imagen por imagen, que las escaleras y los pasos de conexión no se cuentan como salas, que varias camas o máquinas dentro de una misma estancia siguen siendo una sola sala y que una cocina y un comedor sin tabique divisor cuentan como una única sala. Los residentes se describen como hombres adultos jóvenes de 18 a 24 años, de complexión atlética y con ropa de trabajo ajustada y funcional.

Los parámetros de muestreo registrados en los ejemplos públicos son: en Krea 2, LoRA a 0,85, 28 pasos, CFG 1,35, sampler Euler con schedule simple y checkpoint `darkbeast3_krea2_fp8` (con otros LoRA cargados); en MOSS Image, LoRA a 1,0, 35 pasos, CFG 3, sampler er_sde con schedule simple y checkpoint `pornmasterMoss_mix_v2_bf16`. La model card recomienda un rango de 0,8 a 1,0 para el LoRA en la versión MOSS.

## Capacidades

- Generación de texto a imagen en formato de corte transversal arquitectónico, con salas abiertas, forjados horizontales y escaleras que conectan niveles.
- Control del número de salas mediante prompt: la model card propone frases como "the cutaway contains exactly 4 rooms:" seguidas de la enumeración de cada sala y de quién está en ella.
- Representación de interiores habitados con propósito por habitación: invernadero, dormitorio, cocina, cuarto de máquinas, lavandería, clínica, biblioteca, gimnasio.
- Cinco ambientaciones de entrenamiento: refugio subterráneo industrial, estación de investigación submarina, base polar, refugio desértico y hábitat ecológico.
- Estilo semirrealista con énfasis en hormigón, metal, madera y vegetación, iluminación cálida interior y líneas de contorno moderadas.
- Personajes inherentes al modelo: hombres adultos jóvenes de 18 a 24 años con ropa de trabajo funcional.
- Prompts en chino e inglés.
- Sin tool calling, sin agentes, sin modo de razonamiento: es un adaptador de difusión puntual.

## Casos de uso

- Concept art para juegos de gestión y simulación: genera diseños de bases subterráneas con el número de estancias que pida el diseñador, útil en fases de preproducción y en lienzos de ideas para herramientas de simulación de colonias.
- Ilustración de habitaciones y ambientación de mapa: vistas de corte transversal de dos salas que sirvan como referencia de escala, iluminación y mobiliario para modeladores 3D.
- Narrativa visual y webcómics: escenas de vida cotidiana en refugios con personajes trabajando, cocinando o entrenando, aprovechando la coherencia de proporciones que aporta el LoRA.
- Prototipado de escenarios para juegos de rol de mesa y libros de ambientación: variaciones rápidas de capacidades, plantas y distribuciones sobre un mismo estilo visual.
- Creación de material de ambientación para proyectos de ciencia ficción hard: bases lunares, estaciones submarinas y refugios desérticos con una coherencia estilística común, coherente con el uso de una única semilla de estilo.
- Generación de referencias para arte de nivel en videojuegos indie: sustituir bocetos a lápiz por propuestas coloridas con luz cálida antes de pasar al modelado, reduciendo el trabajo de iteración de composición.
- Exploración de suites de prompts condicionales: la recomendación de declarar el número exacto de salas convierte al LoRA en vehículo para pruebas de adherencia del control semántico en modelos de difusión tipo Krea 2 o MOSS Image.
- Prototipado de interfaz de niveles para juegos de construcción: variar la silueta del edificio y la asignación de pisos sin reentrenar el modelo, usando solo el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas de calidad, FID, CLIP score ni evaluaciones humanas; solo documenta los parámetros de muestreo de los ejemplos públicos y el recuento de salas por imagen del dataset.

## Requisitos de hardware

- Los ficheros del LoRA son pequeños: 234,7 MB (Krea 2) y 148,7 MB (MOSS Image), por lo que caben holgadamente en cualquier GPU con capacidad para el checkpoint base.
- El requisito real de VRAM lo marca el checkpoint base. La model card cita `darkbeast3_krea2_fp8` y `pornmasterMoss_mix_v2_bf16`; para el primero, la versión fp8 reduce la huella frente a bf16.
- VRAM estimada para el checkpoint base con resolución típica de 1024x1024: no disponible en la información proporcionada; la fp8 sugiere un rango compatible con GPU de consumo de gama alta (16-24 GB), pero es una inferencia, no un dato declarado.
- GPU recomendadas: no disponibles; no se enumeran modelos concretos en la documentación.
- Cabe en GPU de consumo: no confirmado por el autor; la versión fp8 es la candidata más viable en tarjetas de 16 GB o superiores.
- Opciones de despliegue: ComfyUI (etiqueta `comfyui` explícita) y cualquier entorno compatible con ficheros de difusión de archivo único; vLLM, llama.cpp, Ollama y TGI no aplican a modelos de difusión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de listado de modelos LoRA comparables en la información proporcionada. A continuación se comparan únicamente las dos variantes publicadas por el mismo autor:

| Version | Checkpoint base recomendado | Tamano del fichero | Parámetros de ejemplo | Peso LoRA | Observaciones |
|---|---|---|---|---|---|
| Krea 2 | darkbeast3_krea2_fp8 | 234,7 MB | 28 pasos, CFG 1,35, Euler/simple | 0,85 | El ejemplo público lleva otros LoRA cargados |
| MOSS Image | pornmasterMoss_mix_v2_bf16 | 148,7 MB | 35 pasos, CFG 3, er_sde/simple | 1 | Rango recomendado 0,8-1,0 |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no se han identificado modelos equivalentes de corte transversal |

## Limitaciones y advertencias

- Sesgos conocidos: los personajes del dataset son exclusivamente hombres adultos jóvenes de 18 a 24 años, complexión atlética y ropa de trabajo ajustada; no hay diversidad de edad, género ni corporal declarada.
- Riesgo de alucinación y error de recuento: el número de salas visibles depende del prompt y de la capacidad del checkpoint base; la model card advierte explícitamente de que camas o máquinas pueden confundirse con habitaciones y de que el recuento real debe verificarse.
- Limitaciones de idioma: el modelo está entrenado con prompts en chino e inglés; el castellano no está en la lista de idiomas soportados.
- Herramientas: no es un modelo de lenguaje; no dispone de tool calling, agentes ni razonamiento multi-paso. No utilices este LoRA para tareas de texto.
- Licencia: `mitnc-1.0` es una licencia personalizada con enlace al archivo LICENSE del repositorio; las condiciones de uso comercial no se detallan en la información proporcionada, por lo que hay que consultar el texto completo antes de producción.
- Compatibilidad: las dos versiones no son intercambiables entre checkpoints Krea 2 y MOSS Image; usar la versión incorrecta degrada el resultado.
- Advertencia sobre los checkpoints de ejemplo: la model card cita `pornmasterMoss_mix_v2_bf16`, un checkpoint de nombre orientado a contenido para adultos; revisa su licencia y su contenido antes de integrarlo en flujos de trabajo profesionales.
- Relación de aspecto: la información no documenta resoluciones recomendadas ni soporte de lotes; los ejemplos son de 1024 px de lado, pero no se confirma como resolución nativa.
- Estado del artifacto: 34 descargas y 1 like, con README actualizado un día después de la creación; la información técnica sobre entrenamiento es escasa y no hay informe de evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Shelter-Cutaway
- Fichero de licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Shelter-Cutaway/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Shelter-Cutaway/blob/main/SHA256SUMS.txt
- Descarga Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Shelter-Cutaway/resolve/main/sheltercutawaymale--v3389827.safetensors?download=true
- Descarga MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Shelter-Cutaway/resolve/main/sheltercutawaymale_moss--v3510318.safetensors?download=true
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2989537
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Modelo en Civitai: https://civitai.com/models/2989537
- Versión MOSS en Civitai: https://huggingface.co/... (ver enlace de `huggingface.co` arriba); versión Civitai: https://civitai.com/models/2989537?modelVersionId=3510318
- Versión Krea 2 en Civitai: https://civitai.com/models/2989537?modelVersionId=3389827
