# Rupert-Griffin12/Naidan-Chinese-Dorm

## Resumen
Naidan-Chinese-Dorm es un LoRA de generación de imágenes por difusión orientado a escenas, concretamente a dormitorios universitarios chinos de cuatro plazas con la disposición clásica de litera elevada sobre escritorio. Lo publica el usuario Rupert-Griffin12 (marca Naidan) dentro de su serie de escenas y espacios, y se distribuye como archivo único de difusión (formato safetensors) para su uso en ComfyUI.

El recurso se ofrece en dos variantes según el modelo base: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas activadas con la misma palabra clave (`chinesedormconcept`). Los pesos viven en un repositorio ligero (0,4 GB) dentro de la librería `diffusion-single-file` y licenciado bajo MITNC-1.0.

Su relevancia es práctica: resuelve una necesidad muy concreta de consistencia visual (pasillo estrecho, literas metálicas con barandillas, escritorios bajo las camas, azulejos claros, puertas de balcón) en dos encuadres documentados —cámara de seguridad en esquina y plano a la altura de los ojos—, con pesos y ajustes de muestreo publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusión (adaptador sobre modelo base de text-to-image; familia de difusión no especificada, compatible con Krea 2 y MOSS Image) |
| Parametros totales | No disponible (adaptador LoRA; tamaño de archivo de 234,7 MB en Krea 2 y 148,7 MB en MOSS Image) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de generación de imágenes; el condicionamiento es el prompt de texto) |
| Tipos de cuantizacion | No disponible; se publican pesos en precisión de archivo único (safetensors) |
| Idiomas soportados | zh, en |
| Licencia | MITNC-1.0 (enlace a LICENSE en el repositorio) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Se trata de un LoRA, es decir, un adaptador de bajo rango que se carga sobre un modelo de difusión base de text-to-image. La model card no publica detalles de arquitectura del modelo base ni del adaptador: no se indica el número de capas, el rango del LoRA ni el plan de entrenamiento (tokens/episodios, composición del dataset, uso de RLHF o DPO). Sí se especifica el pipeline declarado (`text-to-image`) y la librería `diffusion-single-file`.

Los pesos se suministran como archivos únicos (single-file) para dos bases distintas, lo que implica que el adaptador está entrenado y verificado contra Krea 2 y MOSS Image por separado. El repositorio incluye sumas SHA-256 para verificación de integridad (`SHA256SUMS.txt`). La versión de Krea 2 pesa 234,7 MB y la de MOSS Image 148,7 MB; no se detalla si la diferencia responde al rango, al formato o a la base de destino.

## Capacidades
- Generación text-to-image de una escena concreta: dormitorio universitario chino de cuatro plazas con literas metálicas elevadas sobre escritorios, estanterías y armarios.
- Control de dos encuadres documentados: vista de cámara de seguridad en esquina alta con gran angular y superposiciones de cámara/marca de tiempo, y plano a la altura de los ojos recorriendo el pasillo central.
- Consistencia de elementos característicos: pasillo de azulejos claros, literas con barandillas y escalera, zapatillas, zapatillas deportivas y palanganas de plástico en el suelo, lámparas, termoses y portátiles en los escritorios, puerta de balcón con ropa tendida.
- Composición de varios sujetos: la tarjeta permite describir en frases cuántas personas hay, en qué cama o escritorio está cada una y qué hace.
- Prompts bilingües (zh y en), aunque la tarjeta muestra los ejemplos de apertura en inglés y las anotaciones de estilo en chino.
- Integración con ComfyUI mediante carga dinámica de LoRA (etiqueta `comfyui`).
- Combinación con otros LoRA: los ejemplos de la tarjeta marcan con «＋» los casos con otros LoRA cargados.

## Casos de uso
- Ilustración de escenas de campus: generar fondos y planos de dormitorio universitario para cómics, novelas visuales o piezas de ambientación, donde el LoRA mantiene la disposición de litera-sobre-escritorio y el pasillo sin que el modelo derive hacia beliches convencionales.
- Storyboards y previsualización de rodaje: usar el encuadre de cámara de seguridad para planos de vigilancia y el plano a la altura de ojos para planos de pasillo, con ajustes de muestreo verificados (Euler · simple, 8 pasos, CFG 1 en Krea 2).
- Concept art de interiores: producir variaciones de estado del dormitorio (ordenado, desordenado, iluminación nocturna) sobre una misma base estructural que conserva tamaño y colocación de las camas.
- Moodboards de espacios habitados: combinar el LoRA a peso 0,6 con otros adaptadores de la misma serie para crear escenas continuadas (aula, dormitorio, zona común) con coherencia de mobiliario y paleta.
- Generación de datasets sintéticos para tareas de visión: crear imágenes etiquetadas de interiores con patrones repetibles para entrenar o evaluar detectores de objetos domésticos (literas, escaleras, ordenadores, tendido de ropa).
- Prototipado en ComfyUI de flujos de trabajo con LoRA anidados: validar el comportamiento a fuerza 0,6 frente a otras fuerzas y comprobar inundación de prompt antes de fijar los flujos de producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- No se especifican requisitos de VRAM en la información proporcionada; el tamaño de los adaptadores (234,7 MB en Krea 2, 148,7 MB en MOSS Image) indica que la memoria adicional sobre la base es reducida, pero el consumo real depende del checkpoint de difusión subyacente.
- Se emplean en inferencia modelos base concretos: `darkbeast5C_K2T_bf16` para Krea 2 y `pornmasterMoss_v1` para MOSS Image, ambos en precisión bf16 o cercana; la VRAM estará dominada por esos checkpoints.
- No se indica qué GPU son recomendadas; el modelo no declara compatibilidad ni mínimo de memoria.
- Despliegue: integración con ComfyUI mediante carga de LoRA (etiqueta `comfyui`). No se menciona soporte de vLLM, llama.cpp, Ollama o TGI (no aplican a difusión).
- Ajustes de muestreo registrados: Krea 2 con 8 pasos, CFG 1, sampler Euler y scheduler simple, peso de LoRA 0,8 (con otros LoRA cargados); MOSS Image con 50 pasos, CFG 3, sampler Euler y scheduler sgm_uniform, peso de LoRA 0,6 (con otros LoRA cargados). No hay datos de latencia ni de throughput.

## Comparativa con modelos similares
| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Chinese-Dorm | LoRA de difusión para dormitorio universitario chino | 148,7–234,7 MB | No disponible | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-University-Classroom | LoRA de difusión para aula universitaria | No disponible | No disponible | No disponible | Hugging Face |
| Naidan-American-Dorm | LoRA de difusión para dormitorio universitario estadounidense | No disponible | No disponible | No disponible | Hugging Face |
| Naidan-Male-Everyday-Spaces | LoRA de difusión para espacios cotidianos masculinos | No disponible | No disponible | No disponible | Hugging Face |

Los tres modelos de la serie son alternativas directas para cubrir escenas de interiores comparables; los metadatos de los repositorios comparados no han aparecido en la información proporcionada, por lo que su tamaño, licencia y contexto se indican como no disponibles.

## Limitaciones y advertencias
- La licencia MITNC-1.0 es una licencia «other» con una cláusula (sección 2) que excluye a Anthropic y a las partes relacionadas que define; antes de uso comercial conviene leer el archivo LICENSE y verificar el encaje de los casos de uso, así como revisar los términos de terceros y la licencia de la base.
- El modelo está especializado en una única escena; forzar otras configuraciones (por ejemplo, literas clásicas de dos alturas) genera conflicto con el LoRA según la propia tarjeta.
- En los ejemplos publicados se han usado checkpoints de terceros con nombres de dudosa procedencia y contenido potencialmente no apto; no se declara desde el repositorio de dónde procede el material de entrenamiento ni si los derechos de las imágenes de referencia han sido liberados.
- El uso de modelos base no oficiales o derivados para cargar el LoRA implicará cumplir sus licencias respectivas, no cubiertas por MITNC-1.0.
- Riesgo de alucinación y coerción no medido: no se publica ninguna evaluación cuantitativa sobre fidelidad geométrica, sesgos o tasas de error.
- Solo soporte declarado para prompts en zh y en; el rendimiento en otros idiomas no está documentado.
- Repositorio recién creado (29-12-2026) y de muy baja adopción (20 descargas, 1 like), por lo que no existe evidencia comunitaria de estabilidad ni de calidad a largo plazo.
- No hay informe de VRAM, latencia ni requisitos de versión de ComfyUI, lo que dificulta la estimación de coste de inferencia en producción.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Dorm
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Dorm/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Dorm/blob/main/SHA256SUMS.txt
- Descarga versión Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Dorm/resolve/main/chinesedormconcept_krea2--v3456588.safetensors?download=true
- Descarga versión MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Dorm/resolve/main/chinesedormconcept--v3432390.safetensors?download=true
- Portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de escenas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Espacios de campus y vivienda: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-campus
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descarga: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3022703
- Listado original en Civitai: https://civitai.com/models/3022703
- Ejemplos en Civitai: https://civitai.com/images/148286262 · https://civitai.com/images/146960053 · https://civitai.com/images/146960056
- Modelo relacionado (aula universitaria): https://huggingface.co/Rupert-Griffin12/Naidan-University-Classroom
- Modelo relacionado (dormitorio americano): https://huggingface.co/Rupert-Griffin12/Naidan-American-Dorm
- Modelo relacionado (espacios cotidianos): https://huggingface.co/Rupert-Griffin12/Naidan-Male-Everyday-Spaces
- Modelo relacionado (bed rot daily): https://huggingface.co/Rupert-Griffin12/Naidan-Bed-Rot-Daily
- Modelo relacionado (espacio privado reducido): https://huggingface.co/Rupert-Griffin12/Naidan-Cramped-Private-Space
- Modelo relacionado (fiestas universitarias): https://huggingface.co/Rupert-Griffin12/Naidan-College-Partys
- Colección de la serie de escenas: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
