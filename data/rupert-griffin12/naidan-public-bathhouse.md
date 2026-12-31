# Rupert-Griffin12/Naidan-Public-Bathhouse

## Resumen

Naidan Public Bathhouse es un LoRA de generación de imágenes texto-a-imagen publicado por Rupert-Griffin12 dentro de la serie de escenas "Naidan", orientado a representar el espacio de un baño público: duchas, mesas de frotado, piscinas de agua caliente y vapor. Se distribuye en dos versiones de un solo archivo safetensors, una para el checkpoint Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), con el disparador común `bathhouseconcept`.

El modelo resuelve un problema acotado de coherencia espacial: evitar que el espacio derive hacia una piscina genérica y fijar los elementos que definen la función de la estancia. Ambas versiones incluyen parámetros de muestreo de referencia (8 pasos, CFG 1 en Krea 2; 25 pasos, LoRA 0,6 en MOSS Image), lo que facilita la reproducibilidad.

Es relevante ahora por su formato de archivo único compatible con ComfyUI y por su licencia MITNC-1.0, que permite uso amplio con una exclusión explícita de Anthropic y partes relacionadas. El repositorio ocupa 0,4 GB y tiene un uso muy reducido (22 descargas, 1 me gusta) en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusión (checkpoints Krea 2 y MOSS Image); no disponible la arquitectura interna del modelo base |
| Parámetros totales | No disponible (adaptador LoRA; el archivo de mayor tamaño pesa 234,7 MB) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (generación de imágenes) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MITNC-1.0 (licencia "other" con nombre propio) |
| Formato de pesos | Safetensors de archivo único (`diffusion-single-file`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo base, sino dos adaptadores LoRA en formato safetensors de archivo único: `bathhouseconcept_krea2--v3472151.safetensors` (234,7 MB) para Krea 2 y `bathhouseconcept--v3452277.safetensors` (148,7 MB) para MOSS Image. La librería declarada en los metadatos es `diffusion-single-file`, y las etiquetas incluyen `lora`, `comfyui`, `krea2`, `moss-image`, `naidan` y `naidan-scenes`.

La model card no detalla el conjunto de datos de entrenamiento, el número de pasos, la resolución de entrenamiento ni si se aplicó algún ajuste posterior. Los únicos datos operativos que aporta son los parámetros de muestreo de los ejemplos publicados: para Krea 2, checkpoint `darkbeast5C_K2T_bf16`, fuerza de LoRA 1, 8 pasos, CFG 1, muestreador Euler con planificador simple; para MOSS Image, checkpoint `fineviewMOSS_moss3DEEPSICK_bf16`, fuerza de LoRA 0,6, 25 pasos, planificador `res_multistep` simple y CFG sin valor registrado. Ambos ejemplos están marcados con un signo más, lo que indica que se combinaron con otros LoRA además de este.

## Capacidades

- Generación de imágenes texto-a-imagen de escenas de baño público, con el disparador `bathhouseconcept` como prefijo del prompt.
- Representación de elementos concretos de la estancia: cabezales de ducha, mesas de frotado, piscinas de agua caliente y vapor.
- Fijación de la función del espacio, evitando que la escena derive hacia una piscina.
- Compatible con flujos de trabajo de ComfyUI y con checkpoints Krea 2 y MOSS Image.
- Prompts en chino e inglés.
- Combinable con otros LoRA (los ejemplos publicados lo usan junto a otros adaptadores).
- No dispone de tool calling, capacidades de agente, razonamiento por pasos ni modalidades de audio o vídeo.

## Casos de uso

- Ilustración de fondos para obras narrativas ambientadas en baños públicos: el LoRA produce directamente duchas, mesas de frotado y piscinas calientes, evitando que el fondo parezca una piscina de recreo.
- Concept art de entornos para videojuegos o cómics: permite generar varias variantes del mismo espacio manteniendo los elementos funcionales que la model card identifica como definitorios.
- Creación de fondos para demos de ComfyUI: al ser un archivo safetensors único, se carga en un nodo LoRA estándar y se reproduce con los ajustes documentados (8 pasos y CFG 1 en Krea 2).
- Moodboards para dirección de arte: combinando el disparador `bathhouseconcept` con descripciones de vapor, iluminación y materiales se obtienen referencias rápidas del espacio.
- Producción de material de ambientación para ficción asiática contemporánea: el modelo acepta prompts en chino e inglés, lo que permite escribir descripciones en el idioma original para fijar vocabulario cultural (baño público de estilo japonés o coreano).
- Exploración de composiciones sushiya o baño de sentō para ilustradores: el LoRA se combina con otros adaptadores de la serie Naidan (gimnasio, vestuario, chequeo médico) presentes en la misma colección de Hugging Face.
- Uso como referencia de entrenamiento para modelos derivados: el repositorio publica hashes SHA-256 y una licencia MITNC-1.0 que permite redistribución y adaptación con la exclusión indicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no se publica una estimación; la carga del adaptador LoRA es ligera (234,7 MB en Krea 2, 148,7 MB en MOSS Image) y el consumo real lo determina el checkpoint base (Krea 2 o MOSS Image), no el LoRA.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabida en GPU de consumo: no disponible; los checkpoints base usados en los ejemplos están en formato `bf16`, lo que requiere tarjetas con soporte de bfloat16 o cuantización previa.
- Despliegue: archivo único safetensors compatible con ComfyUI (etiquetado explícitamente); no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño del archivo | Ventana de contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan Public Bathhouse (este) | LoRA de escena para Krea 2 y MOSS Image | 234,7 MB / 148,7 MB | No aplica | MITNC-1.0 | Hugging Face y Civitai |
| Naidan Gym | LoRA de escena de la misma serie | No disponible | No aplica | No disponible (se presume MITNC-1.0) | Hugging Face |
| Naidan Locker Room | LoRA de escena de la misma serie | No disponible | No aplica | No disponible (se presume MITNC-1.0) | Hugging Face |
| Naidan Medical Checkup | LoRA de escena de la misma serie | No disponible | No aplica | No disponible (se presume MITNC-1.0) | Hugging Face |

No hay benchmarking ni comparativas numéricas publicadas; la comparación se limita a los adaptadores hermanos de la colección Naidan.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta el origen de los datos de entrenamiento ni el reparto demográfico de las imágenes de referencia.
- Riesgo de deriva del prompt: la propia model card advierte de que la escena necesita nombrar duchas, mesas de frotado, piscinas calientes y vapor para no convertirse en una piscina genérica.
- Validación limitada: los parámetros de muestreo publicados solo cubren un ejemplo por versión y todos están marcados como combinados con otros LoRA, por lo que los pasos y la fuerza de LoRA indicados no garantizan resultados idénticos en un flujo sin otros adaptadores.
- Restricción de licencia: la MITNC-1.0 excluye explícitamente en su sección 2 a Anthropic y a las partes relacionadas definidas en esa cláusula, por lo que ese tipo de uso no está permitido.
- Derechos de terceros: la model card indica que los derechos de terceros y las licencias de origen se mantienen, de modo que las restricciones del checkpoint base (Krea 2 o MOSS Image) siguen aplicándose al uso del LoRA.
- Idiomas: el modelo documenta solo chino e inglés; no hay evidencia de prompts en otras lenguas.
- Adopción mínima: 22 descargas y 1 me gusta; el soporte y la evolución del proyecto son inciertos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Public-Bathhouse
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Public-Bathhouse/blob/main/LICENSE
- Hashes SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Public-Bathhouse/blob/main/SHA256SUMS.txt
- Descarga Krea 2 (234,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Public-Bathhouse/resolve/main/bathhouseconcept_krea2--v3472151.safetensors?download=true
- Descarga MOSS Image (148,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Public-Bathhouse/resolve/main/bathhouseconcept--v3452277.safetensors?download=true
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3037917
- Portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de escenas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Archivo de la versión Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3472151
- Archivo de la versión MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3452277
- Ficha original en Civitai: https://civitai.com/models/3037917
- Ejemplos en Civitai (Krea 2): https://civitai.com/models/3037917?modelVersionId=3472151
- Ejemplos en Civitai (MOSS Image): https://civitai.com/models/3037917?modelVersionId=3452277
- Colección Naidan: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Modelo hermano Gym: https://huggingface.co/Rupert-Griffin12/Naidan-Gym
- Modelo hermano Locker Room: https://huggingface.co/Rupert-Griffin12/Naidan-Locker-Room
- Modelo hermano Medical Checkup: https://huggingface.co/Rupert-Griffin12/Naidan-Medical-Checkup
