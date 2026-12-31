# Rupert-Griffin12/Naidan-0p5x-Ultra-Wide-Selfie

## Resumen

Naidan-0p5x-Ultra-Wide-Selfie es un LoRA de texto-a-imagen publicado por Rupert-Griffin12, orientado a reproducir la estetica de gran angular extremo propia de una selfie tomada con el movil a 0,5 aumentos: mano y rostro sobredimensionados en primer plano, cuerpo que se reduce rapidamente hacia el fondo y distorsion curva de esquinas, bordes de cama o barras de metro. Se distribuye como archivo unico de safetensors dentro del ecosistema diffusion-single-file, por lo que esta pensado para cargarse en ComfyUI o en flujos basados en LoRA en lugar de como modelo completo.

El repositorio incluye dos variantes del mismo concepto: una para checkpoints de la familia Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas activadas con la palabra clave `ultrawideselfie`. El contenido esta marcado como no apto para todos los publicos (mature/18+) y el modelo solo declara soporte para chino e ingles en los prompts.

Con 24 descargas y 1 me gusta desde su creacion el 29 de diciembre de 2026, se trata de un ajuste muy reciente y de nicho, con documentacion bilingue detallada sobre como construir prompts de perspectiva y con parametros de muestreo concretos registrados para cada checkpoint compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusion texto-a-imagen (checkpoints Krea 2 y MOSS Image); arquitectura base del modelo subyacente no disponible |
| Parametros totales | No disponible (pesos del adaptador: 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos safetensors (previsiblemente bf16/fp16 en el adaptador) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MITNC-1.0 (campo `license: other` con licencia personalizada) |
| Formato de pesos | Safetensors (un archivo por variante, disenado para diffusion-single-file) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Su funcion es modular el comportamiento de checkpoints de difusion concretos (Krea 2 y MOSS Image) para inducir una perspectiva de ojo de pez/gran angular muy marcada y una composicion de selfie a distancia corta. Cada variante esta entrenada especificamente para su checkpoint de destino, de modo que el archivo de Krea 2 no es intercambiable con el de MOSS Image.

La model card no publica datos de entrenamiento: no se indica el numero de imagenes, el dataset, la resolucion de entrenamiento, el rango del LoRA, la tasa de aprendizaje ni si hubo tecnicas de regularizacion o captioning estructurado. Lo que si se documenta es el comportamiento esperado en inferencia y los parametros de muestreo observados en las imagenes publicadas: para Krea 2 se usaron 8 pasos, CFG 1, sampler Euler con schedule simple y fuerza de LoRA 0,8; para MOSS Image, 50 pasos, CFG 3, sampler Euler con schedule sgm_uniform y fuerza de LoRA 0,6. En ambos casos algunas imagenes de ejemplo combinan este LoRA con otros adaptadores adicionales.

## Capacidades

- Generacion de imagenes texto-a-imagen con estetica de selfie a 0,5 aumentos: agrandamiento del primer plano (rostro, mano, planta del pie) y reduccion rapida del cuerpo hacia el fondo.
- Distorsion de perspectiva coherente en el entorno: esquinas de habitacion, bordes de cama y barras de transporte curvadas hacia el encuadre.
- Control fino mediante prompt: posicion del telefono, elemento mas cercano a la lente, gradacion de escala del cuerpo, aspecto de la persona, edad explicita y expresion.
- Mitigacion de artefactos anatomicos mediante instrucciones explicitas en el prompt (por ejemplo, especificar "exactamente dos piernas" y su ubicacion para evitar extremidades extra).
- Compatibilidad con flujos LoRA en ComfyUI y con checkpoints de las familias Krea 2 y MOSS Image.
- Aplicacion combinada con otros LoRA del mismo autor o de terceros, segun los ejemplos publicados.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision multimodal.

## Casos de uso

- Prototipado de composiciones de gran angular para fotografia de producto o de moda: el LoRA fuerza la exageracion de primer plano y la curvatura de bordes, util para explorar encuadres antes de rodar con una camara real.
- Creacion de fondos y escenas de tipo "selfie" para proyectos de ocio o videojuegos: los prompts pueden fijar la posicion del telefono y el sujeto cercano a la lente, lo que permite generar baterias de variaciones coherentes con una misma estetica.
- Generacion de imagenes de referencia para storyboards y guiones graficos: la distorsion controlada del espacio ayuda a visualizar planos subjetivos de movil con angulos imposibles para una camara convencional.
- Ilustracion editorial o de fanzine con estetica de foto amateur: el ajuste produce imagenes con apariencia de captura espontanea, adecuada para piezas que buscan un tono no profesional.
- Experimentacion artistica con distorsion optica: combinado con otros LoRA del catalogo del autor (Outfit Control, Hidden View, Home CCTV HD), permite construir series tematicas consistentes.
- Trabajos de investigacion sobre sesgos y estetica en modelos de difusion: al estar documentado con parametros de muestreo y prompts de activacion, sirve como caso de estudio reproducible sobre como un LoRA especifico sesga la perspectiva y la composicion.
- Uso sujeto a la licencia MITNC-1.0 y a la condicion de contenido para adultos; cualquier aplicacion comercial debe revisarse antes contra esa licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta ajustes de muestreo (pasos, CFG, sampler y fuerza de LoRA) para las imagenes de ejemplo, sin metricas cuantitativas como FID, CLIP score ni evaluaciones humanas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del checkpoint base (Krea 2 o MOSS Image) y de la resolucion de salida. El adaptador en si pesa 234,7 MB (Krea 2) o 148,7 MB (MOSS Image), por lo que su huella adicional en memoria es reducida.
- GPU recomendadas: no disponibles de forma especifica en la informacion proporcionada; al ser un LoRA, los requisitos vienen determinados por el modelo base. En general, checkpoints de difusion de imagen de gran tamano suelen requerir GPUs con al menos 8-12 GB de VRAM para resoluciones medias, aunque no hay datos publicados para este caso concreto.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (etiqueta `comfyui` y libreria `diffusion-single-file`); no se mencionan soportes para vLLM, TGI, llama.cpp ni Ollama, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponible. Los ejemplos usan 8 pasos (Krea 2) y 50 pasos (MOSS Image), lo que indica que el numero de pasos de muestreo tiene un efecto directo en el tiempo de generacion.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / resolucion | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-0p5x-Ultra-Wide-Selfie | LoRA para difusion texto-a-imagen | 234,7 MB (Krea 2) / 148,7 MB (MOSS Image) | No disponible | MITNC-1.0 | zh, en | Hugging Face y Civitai |
| Naidan-Outfit-Control | LoRA tematico del mismo autor | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Naidan-Hidden-View | LoRA tematico del mismo autor | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Krea 2 / MOSS Image (checkpoints base) | Modelos de difusion completos | No disponible | No disponible | No disponible | No disponible | Referenciados como checkpoints base |

No se dispone de datos de rendimiento ni de parametros detallados de los modelos base ni de los LoRA hermanos, por lo que la comparativa se limita a tipo de artefacto, tamano cuando consta y disponibilidad.

## Limitaciones y advertencias

- Contenido no apto para todos los publicos: la model card incluye las etiquetas `naidan-mature` y `not-for-all-audiences`, con aviso 18+ y referencias a obras con clasificacion de Civitai.
- Licencia MITNC-1.0 personalizada: no es una licencia estandar tipo Apache 2.0 o MIT, por lo que deben revisarse los terminos exactos en el archivo LICENSE antes de cualquier uso comercial o redistribucion.
- Riesgo de artefactos anatomicos: la propia documentacion advierte de que el gran angular puede anadir extremidades extra, y recomienda declarar explicitamente piernas y pies para mitigarlo.
- Dependencia fuerte del prompt: el resultado depende de describir en orden la posicion del telefono, el elemento cercano a la lente, la reduccion del cuerpo y el aspecto de la persona; prompts genericos probablemente produzcan resultados pobres.
- Dependencia del checkpoint base: cada variante esta entrenada para un checkpoint concreto; no hay garantia de que funcione en otros modelos de difusion.
- Idiomas: solo se declaran chino e ingles; no hay evidencia de funcionamiento con prompts en castellano.
- Sesgos: no se publica informacion sobre composicion del dataset, sesgos demograficos ni evaluaciones de seguridad.
- Sin datos de evaluacion objetiva (benchmarks, FID, evaluaciones humanas) ni de requisitos de hardware, lo que complica estimar calidad y coste en produccion.
- Proyecto muy reciente y de baja adopcion (24 descargas, 1 me gusta), sin historial de mantenimiento ni hoja de ruta publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-0p5x-Ultra-Wide-Selfie
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-0p5x-Ultra-Wide-Selfie/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-0p5x-Ultra-Wide-Selfie/blob/main/SHA256SUMS.txt
- Variante Krea 2 (234,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-0p5x-Ultra-Wide-Selfie/resolve/main/ultrawideselfie_krea2--v3459335.safetensors?download=true
- Variante MOSS Image (148,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-0p5x-Ultra-Wide-Selfie/resolve/main/ultrawideselfie--v3445912.safetensors?download=true
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3032976
- Obras maduras del portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature
- Obras clasificadas en Civitai: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature/mature-rated
- Version Krea 2 en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3459335
- Version MOSS Image en el portfolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3445912
- Ficha original en Civitai: https://civitai.com/models/3032976
- Version Civitai (Krea 2): https://civitai.com/models/3032976?modelVersionId=3459335
- Version Civitai (MOSS Image): https://civitai.com/models/3032976?modelVersionId=3445912
- Imagen de ejemplo 01 (Krea 2): https://civitai.com/images/148410883
- Imagen de ejemplo 02 (MOSS Image): https://civitai.com/images/147673256
- Imagen de ejemplo 03 (MOSS Image): https://civitai.com/images/147673258
- Imagen de ejemplo 04 (MOSS Image): https://civitai.com/images/147673267
- Imagen de ejemplo 05 (MOSS Image): https://civitai.com/images/147673266
- Coleccion Naidan mature: https://huggingface.co/collections/Rupert-Griffin12/naidan-12-mature-6b339e2043183f8dc7ae89bb
- LoRA relacionado Outfit Control: https://huggingface.co/Rupert-Griffin12/Naidan-Outfit-Control
- LoRA relacionado Home CCTV HD: https://huggingface.co/Rupert-Griffin12/Naidan-Home-CCTV-HD
- LoRA relacionado Hidden View: https://huggingface.co/Rupert-Griffin12/Naidan-Hidden-View
- LoRA relacionado Backyard Hot Tub: https://huggingface.co/Rupert-Griffin12/Naidan-Backyard-Hot-Tub
- LoRA relacionado Brainwash: https://huggingface.co/Rupert-Griffin12/Naidan-Brainwash
- LoRA relacionado Male Parasite Concept: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Parasite-Concept
