# Rupert-Griffin12/Naidan-Early-Camera-Phone

## Resumen

Naidan Early Camera Phone es un LoRA de estilo para generación de imágenes por difusión, publicado por Rupert-Griffin12 (portafolio Naidan), que reproduce la estética de las cámaras de los primeros teléfonos móviles con cámara (flip o slider, alrededor de 2006): resolución de aproximadamente un megapíxel, flash directo, bajo nivel de detalle, ruido, dominante verde-púrpura, altas luces quemadas, compresión en bloques en las sombras y encuadres frecuentemente torcidos.

El repositorio distribuye dos variantes de ajuste LoRA en formato single-file safetensors, una para el checkpoint Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas activadas con el disparador `earlycamphone` y orientadas a ComfyUI. El paquete completo ocupa 0,4 GB.

Su relevancia es acotada pero específica: cubre una estética concreta (fotografía doméstica y nocturna de la era pre-smartphone) que los modelos base no producen de forma fiable, y lo hace con recetas de inferencia documentadas (pasos, CFG, sampler y schedule) para cada checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de ajuste fino sobre modelos de difusión text-to-image (checkpoints Krea 2 y MOSS Image); no es un modelo base |
| Parametros totales | no disponible (el repositorio solo indica tamanos de fichero: 234,7 MB para Krea 2 y 148,7 MB para MOSS Image) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos como safetensors single-file; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | zh, en (idiomas de las indicaciones de prompt) |
| Licencia | other / MITNC-1.0 (seccion 2 excluye a Anthropic y a las partes relacionadas que define) |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

Se trata de un LoRA, no de una red completa. El ajuste se aplica sobre la arquitectura del modelo base correspondiente: la variante `earlycamphone_krea2--v3461448.safetensors` se carga sobre Krea 2 y la variante `earlycamphone--v3452098.safetensors` sobre MOSS Image. No se documenta en la información disponible el rango del LoRA, las capas objetivo, el dataset de entrenamiento, el número de imágenes, el número de pasos de entrenamiento ni si hubo etapas de refinamiento.

Lo único verificable del proceso son las recetas de inferencia publicadas con los ejemplos: para Krea 2, 8 pasos, CFG 1, sampler Euler con schedule simple y fuerza de LoRA 1 (con otros LoRA adicionales superpuestos); para MOSS Image, 25 pasos, sampler res_multistep con schedule simple y fuerza de LoRA 0,6, con CFG no registrado. El repositorio incluye un fichero `SHA256SUMS.txt` para verificación de integridad de los pesos.

## Capacidades

- Generación de imágenes text-to-image con estética de cámara de móvil de circa 2006: flash directo, alrededor de un megapíxel efectivo, grano y ruido, dominante verde-púrpura, altas luces quemadas, artefactos de compresión en zonas oscuras y encuadre inclinado.
- Reproducción de escenas de época: fiestas, karaoke, cibercafés, habitaciones compartidas y fotografías nocturnas.
- Activación mediante el disparador textual `earlycamphone`, con un único token de estilo.
- Compatible con ComfyUI y con el ecosistema de LoRA de difusión (pila de LoRA adicionales, como se documenta en los ejemplos de Krea 2).
- Variantes específicas por checkpoint: no es un LoRA universal; cada fichero corresponde a un modelo base distinto.
- Soporte de indicaciones en chino e inglés.
- No dispone de tool calling, agentes, modo de razonamiento, visión de entrada, audio ni capacidades multimodales de comprensión.

## Casos de uso

- Recreación de estética documental de los 2000: generar material visual de archivo falso para ficción, cortometrajes o videojuegos ambientados en 2005-2008 usando el disparador `earlycamphone` junto al checkpoint Krea 2 con 8 pasos y CFG 1.
- Diseño de packaging y merchandising nostálgico: ilustraciones de producto o portadas que imitan fotografías de teléfonos de la época, aprovechando el encuadre torcido y la dominante de color como señas de identidad.
- Producción de material para montajes de vídeo con mezcla de fuentes: el LoRA permite generar fotogramas que casan con metraje antiguo real sin necesidad de aplicar filtros de postproducción manuales.
- Prototipado rápido de conceptos artísticos en ComfyUI: al ser un single-file safetensors, se integra en flujos existentes sin conversión y permite apilar otros LoRA, como demuestra el ejemplo con Krea 2.
- Investigación sobre sesgos estéticos en difusión: sirve como caso controlado para estudiar cómo un ajuste LoRA de bajo coste (234,7 MB) desplaza la distribución de salida de un modelo base hacia una estética de baja calidad óptica.
- Contenido editorial y de memoria visual: ilustración de artículos sobre la historia de la fotografía móvil o sobre la cultura de internet de la época, con la variante MOSS Image si se busca un render con mayor número de pasos (25) y sampler res_multistep.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas cuantitativas (FID, CLIP score, preferencia humana) ni comparaciones numéricas frente a otros LoRA de estilo; únicamente muestra ejemplos cualitativos con enlaces a Civitai y a un portafolio estático.

## Requisitos de hardware

- Los LoRA en sí no requieren VRAM adicional: ocupan 234,7 MB (Krea 2) y 148,7 MB (MOSS Image) y se suman a los pesos del checkpoint base.
- La VRAM real depende íntegramente del modelo base empleado, cuyo tamaño y requisitos no se documentan en la información disponible.
- No es posible indicar GPU recomendadas (A100, H100, RTX 4090, etc.) sin los datos del checkpoint base, que no figuran en la ficha.
- No se documenta si cabe en GPU de consumo; depende del checkpoint base sobre el que se aplique.
- Opciones de despliegue: ComfyUI es el flujo soportado de forma explícita (la librería declarada es `diffusion-single-file`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un LoRA de difusión.
- Latencia y throughput: no disponibles. Los únicos datos operativos publicados son los ajustes de muestreo (8 pasos Euler/simple para Krea 2; 25 pasos res_multistep/simple para MOSS Image), que acotan el coste relativo de cada variante.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del ajuste | Checkpoint base | Trigger | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan Early Camera Phone | LoRA de estilo | 234,7 MB / 148,7 MB | Krea 2 y MOSS Image | `earlycamphone` | MITNC-1.0 | Hugging Face y Civitai |
| Naidan Home DV | LoRA de estilo | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Naidan Webcam Style | LoRA de estilo | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Naidan Game Boy Camera | LoRA de estilo | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Las tres alternativas pertenecen al mismo autor y a la misma serie de cámara y realismo; la información disponible no detalla sus parámetros, licencias ni recetas de muestreo, por lo que la comparación cuantitativa no puede completarse.

## Limitaciones y advertencias

- Licencia MITNC-1.0: la sección 2 excluye explícitamente a Anthropic y a las partes relacionadas que se definen en dicha sección. Es necesario leer el texto completo antes de un uso comercial o de integrarlo en un producto.
- Los derechos de terceros y las licencias de los modelos base (Krea 2, MOSS Image) siguen vigentes y prevalecen; el LoRA no concede derechos sobre ellos.
- Cada fichero de pesos está ligado a un checkpoint concreto: cargar la variante de Krea 2 sobre otro modelo o la de MOSS Image sobre Krea 2 degradará el resultado.
- La estética objetivo implica deliberadamente baja calidad óptica (ruido, artefactos, dominante de color, sobreexposición). Aplicado de forma indiscriminada degrada cualquier salida que busque realismo fotográfico moderno.
- Solo se documenta soporte para indicaciones en chino e inglés; el comportamiento con otros idiomas no está verificado.
- El modelo puede reproducir sesgos presentes en el checkpoint base y en las imágenes de entrenamiento del LoRA, no documentadas.
- Riesgo de alucinación y de composiciones anómalas propio de los modelos de difusión, especialmente con el CFG 1 empleado en la variante de Krea 2, que reduce el anclaje a la indicación.
- No se publican métricas objetivas ni evaluación cuantitativa; los ejemplos de la model card son cualitativos y en algunos casos combinan otros LoRA, por lo que no aíslan el efecto de este ajuste.
- Repositorio con 22 descargas y 1 like en el momento de la consulta: comunidad y soporte muy reducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Early-Camera-Phone
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Early-Camera-Phone/blob/main/LICENSE
- Sumas de verificación SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Early-Camera-Phone/blob/main/SHA256SUMS.txt
- Pesos Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Early-Camera-Phone/resolve/main/earlycamphone_krea2--v3461448.safetensors?download=true
- Pesos MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Early-Camera-Phone/resolve/main/earlycamphone--v3452098.safetensors?download=true
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie cámara y realismo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera
- Serie dispositivos retro y vídeo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera/camera-devices
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3037783
- Ficha original en Civitai: https://civitai.com/models/3037783
- Versión Krea 2 en Civitai: https://civitai.com/models/3037783?modelVersionId=3461448
- Versión MOSS Image en Civitai: https://civitai.com/models/3037783?modelVersionId=3452098
- Colección HF: https://huggingface.co/collections/Rupert-Griffin12/naidan-02-camera-and-realism-6b339c80b42b7565341de3d1
- Modelos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Home-DV · https://huggingface.co/Rupert-Griffin12/Naidan-Webcam-Style · https://huggingface.co/Rupert-Griffin12/Naidan-Game-Boy-Camera
