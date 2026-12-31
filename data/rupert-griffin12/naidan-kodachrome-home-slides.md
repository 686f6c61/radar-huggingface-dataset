# Rupert-Griffin12/Naidan-Kodachrome-Home-Slides

## Resumen

Naidan-Kodachrome-Home-Slides es un LoRA de estilo para generación de imágenes mediante difusión, publicado por Rupert-Griffin12 dentro de su colección artística Naidan. El adaptador reproduce la estética de las diapositivas familiares estadounidenses de los años cincuenta y sesenta: luz cálida de ventana, colores ligeramente desvaídos, cielo azul profundo, sombras rojizas, grano fino y marco oscuro de esquinas redondeadas propio de una montura de diapositiva.

El modelo no es un generador completo, sino un adaptador de bajo rango que debe cargarse sobre checkpoints concretos de imagen: se distribuye en dos variantes, una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas en formato safetensors de archivo único compatible con ComfyUI. La activación se realiza mediante la palabra clave `kodachromehome` y está pensada para escenas de grupo, actividades domésticas y exteriores de la época.

Su relevancia es acotada pero clara: cubre un nicho estético muy concreto (fotografía analógica de consumo de mediados de siglo) con dos implementaciones verificadas y parámetros de muestreo documentados. El repositorio ocupa 0,4 GB y registra 19 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusión text-to-image; no disponible la arquitectura del modelo base |
| Parametros totales | No disponible (adaptador de 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e inglés (en) para las indicaciones de texto |
| Licencia | mitnc-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors de archivo único (`diffusion-single-file`), con sumas SHA-256 publicadas |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atención de un modelo de difusión preentrenado. El autor no publica el rango, el alpha, las capas objetivo ni los hiperparámetros de entrenamiento, por lo que esos datos figuran como no disponibles. El repositorio incluye dos ficheros independientes entrenados sobre bases distintas: `kodachromehome_krea2--v3498660.safetensors` para Krea 2 y `kodachromehome_moss--v3510307.safetensors` para MOSS Image.

El entrenamiento se orienta a un estilo fotográfico y a una frase de efecto que el autor recomienda incluir al final del prompt: «Warm window light, slightly faded colors, a deep blue sky, warm reddish shadows, fine grain and rounded dark slide corners suggest a family slide.». Los ajustes de muestreo registrados en las imágenes de ejemplo son 8 pasos, CFG 1, sampler Euler con schedule simple para Krea 2, y 35 pasos, CFG 3, sampler er_sde con schedule simple para MOSS Image, en ambos casos con intensidad de LoRA 1. No se documentan datos de entrenamiento, número de imágenes ni proceso de ajuste por preferencias.

## Capacidades

- Generación de imágenes text-to-image con estética de diapositiva Kodachrome de los años 1950-1960.
- Control fino del contenido mediante prompts descriptivos: número de personas, etnia, edad exacta (el autor indica 21-24 años), peinado, ropa, acción y escenario.
- Buen comportamiento en escenas de grupo, según las notas de publicación.
- Escenarios recomendados por el autor: piscinas de patio trasero, barbacoas, cocinas, salones, autocines y campamentos junto a lagos.
- Activación mediante la palabra clave `kodachromehome`.
- Compatibilidad con ComfyUI y con el formato de archivo único para difusión.
- Prompts en chino e inglés.
- No dispone de visión, audio, tool calling, razonamiento multi-paso ni modo de pensamiento: es exclusivamente un adaptador de imagen.

## Casos de uso

- Recreación de álbumes familiares retro: introduciendo el número de personas, la ropa y la actividad, el LoRA produce escenas domésticas con la luz y el color característicos de una diapositiva de los cincuenta, útil para proyectos de memoria visual o diseño editorial.
- Diseño de vestuario y dirección de arte: generación de referencias de época para cine, publicidad o videojuegos ambientados en la América de posguerra, con control explícito sobre edad, peinado y vestimenta de cada figura.
- Prototipado de campañas de marca con estética analógica: marcas que buscan un lenguaje visual nostálgico pueden generar bocetos rápidos con Krea 2 a 8 pasos y CFG 1, lo que reduce el coste de iteración.
- Ilustración para publicaciones y fanzines: la variante MOSS Image, con 35 pasos y CFG 3, ofrece un acabado más refinado para piezas finales impresas.
- Creación de fondos y texturas para escenarios: los interiores de cocina, salón o camping descritos por el autor sirven como base para composiciones posteriores en ComfyUI.
- Series temáticas coherentes: al combinarse con los otros LoRA de la colección Naidan (2003 China Summer, Millennium, Soft Film 2010, Rising City CCD, 2009 Emo Selfie), permite construir una línea temporal estilística uniforme para un mismo proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente documenta parámetros de muestreo de las imágenes de ejemplo (pasos, CFG, sampler y schedule) y enlaces a las imágenes originales en Civitai, sin métricas cuantitativas como FID, CLIP score ni evaluaciones humanas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; depende íntegramente del checkpoint base sobre el que se cargue el LoRA. El adaptador en sí ocupa 234,7 MB (Krea 2) o 148,7 MB (MOSS Image) en disco.
- GPU recomendadas: no disponibles; el autor no especifica hardware de prueba. Los checkpoints citados (`darkbeast5C_K2T_bf16` y `pornmasterMoss_mix_v2_bf16`) se distribuyen en bf16, lo que sugiere tarjetas con soporte de precisión bfloat16.
- Cabe en GPU de consumo: no confirmado, aunque el tamaño reducido del adaptador y los 8 pasos documentados para Krea 2 apuntan a que la inferencia completa puede ejecutarse en tarjetas de gama alta de consumo si el checkpoint base lo permite.
- Opciones de despliegue: ComfyUI (soporte declarado en las etiquetas); la librería indicada es `diffusion-single-file`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles. Los 8 pasos con CFG 1 de la variante Krea 2 implican menos iteraciones que los 35 pasos con CFG 3 de MOSS Image, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del adaptador | Idiomas | Licencia | Contexto decodificación |
|---|---|---|---|---|---|
| Naidan-Kodachrome-Home-Slides | LoRA para Krea 2 y MOSS Image | 234,7 MB / 148,7 MB | zh, en | mitnc-1.0 | No disponible |
| Naidan-Millennium | LoRA de estilo (misma colección) | No disponible | No disponible | No disponible | No disponible |
| Naidan-Soft-Film-2010 | LoRA de estilo (misma colección) | No disponible | No disponible | No disponible | No disponible |
| Naidan-Rising-City-CCD | LoRA de estilo (misma colección) | No disponible | No disponible | No disponible | No disponible |

Las alternativas más directas son los propios trabajos hermanos del autor, orientados a estéticas fotográficas distintas (milénica, película suave de 2010, CCD de ciudad emergente, autorretrato Emo de 2009 o verano chino de 2003). No se dispone de datos de rendimiento ni de tamaño para esos repositorios en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Licencia mitnc-1.0: es una licencia personalizada etiquetada como `other` en Hugging Face; conviene revisar el archivo LICENSE antes de cualquier uso comercial, ya que las condiciones no están resumidas en la model card.
- El LoRA no funciona de forma autónoma: requiere un checkpoint base compatible (Krea 2 o MOSS Image) cuyas propias licencias y restricciones se aplican de forma adicional.
- Riesgo de alucinación y artefactos propio de los modelos de difusión, especialmente en manos, rostros en grupos numerosos y textos dentro de la imagen.
- La documentación está mayoritariamente en chino e inglés; no hay versión en castellano ni garantía de soporte multilingüe en los prompts.
- El autor recomienda edades concretas (21-24 años) en las descripciones de personas, lo que sugiere un condicionamiento del entrenamiento hacia adultos; no se documentan salvaguardas específicas.
- Los checkpoints de prueba citados en la model card (`darkbeast5C_K2T_bf16`, `pornmasterMoss_mix_v2_bf16`) no son los checkpoints oficiales de Krea 2 ni de MOSS Image, por lo que el comportamiento puede variar según la base elegida.
- El proyecto tiene una adopción muy baja (19 descargas y 1 like), sin evaluación independiente que respalde la calidad del adaptador.
- Algunas imágenes de ejemplo están alojadas en Civitai, una plataforma con contenido para adultos; conviene revisar los ejemplos antes de reutilizarlos en contextos profesionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Kodachrome-Home-Slides
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Kodachrome-Home-Slides/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Kodachrome-Home-Slides/blob/main/SHA256SUMS.txt
- Variante Krea 2 (safetensors): https://huggingface.co/Rupert-Griffin12/Naidan-Kodachrome-Home-Slides/resolve/main/kodachromehome_krea2--v3498660.safetensors
- Variante MOSS Image (safetensors): https://huggingface.co/Rupert-Griffin12/Naidan-Kodachrome-Home-Slides/resolve/main/kodachromehome_moss--v3510307.safetensors
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3071430
- Serie de estilo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style
- Serie nostalgia: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style/style-nostalgia
- Página en Civitai: https://civitai.com/models/3071430
- Versión Krea 2 en Civitai: https://civitai.com/models/3071430?modelVersionId=3498660
- Versión MOSS Image en Civitai: https://civitai.com/models/3071430?modelVersionId=3510307
- Colección Naidan Style: https://huggingface.co/collections/Rupert-Griffin12/naidan-03-style-6b339cb1c1f3613235a8c473
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-2003-China-Summer, https://huggingface.co/Rupert-Griffin12/Naidan-Millennium, https://huggingface.co/Rupert-Griffin12/Naidan-Soft-Film-2010, https://huggingface.co/Rupert-Griffin12/Naidan-Rising-City-CCD, https://huggingface.co/Rupert-Griffin12/Naidan-2009-Emo-Selfie
