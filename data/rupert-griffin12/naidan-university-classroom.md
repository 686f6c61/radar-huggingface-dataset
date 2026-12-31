# Rupert-Griffin12/Naidan-University-Classroom

## Resumen

Naidan-University-Classroom es un LoRA de generacion de imagenes (text-to-image) publicado por Rupert-Griffin12 en Hugging Face, disenado para producir aulas universitarias realistas en cuatro estilos arquitectonicos: japones, estadounidense, chino y aula escalonada tipo auditorio. El LoRA se distribuye en dos variantes compatibles con checkpoints distintos: Krea 2 (234,7 MB) y MOSS Image (148,7 MB), ambos en formato safetensors y para uso con ComfyUI.

El modelo se activa con la palabra clave `classroomconcept` y esta pensado para escenas de campus con control fino sobre el tipo de aula, la disposicion de pupitres, pasillos, tarima y camara (vision CCTV en esquina superior o plano a altura de ojos). Incluye ejemplos de prompt y ajustes de muestreo documentados para cada checkpoint (por ejemplo, 8 pasos y CFG 1 con Euler/simple en Krea 2, y 50 pasos y CFG 3 con Euler/sgm_uniform en MOSS Image).

Por su naturaleza de adaptador LoRA de ~150-235 MB, su relevancia es acotada: es un recurso especializado para produccion visual de escenas educativas, no un modelo fundacional. El repositorio tiene 20 descargas y 1 like en el momento de la consulta y se publico el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion Krea 2 y MOSS Image; libreria diffusion-single-file |
| Parametros totales | no disponible (se distribuye como adaptador LoRA; el checkpoint base no se incluye) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors de LoRA; sin cuantizaciones publicadas) |
| Idiomas soportados | zh, en |
| Licencia | mitnc-1.0 (campo `license: other`, enlace a LICENSE en el repo) |
| Formato de pesos | safetensors (archivos: classroomconcept_krea2--v3456545.safetensors, 234,7 MB; classroomconcept--v3436923.safetensors, 148,7 MB) |

## Arquitectura y entrenamiento

El artefacto es un LoRA para modelos de difusion text-to-image. No se incluye informacion sobre la arquitectura del modelo base, numero de tokens de entrenamiento, composicion del dataset ni tecnicas de post-entrenamiento (RLHF/DPO no aplican a un LoRA de difusion). Los tags indican compatibilidad con `diffusion-single-file`, `comfyui`, `krea2` y `moss-image`.

El LoRA cubre cuatro tipos de aula (japonesa, estadounidense, china y aula escalonada) y dos configuraciones de camara (vision CCTV en la esquina superior con superposiciones de texto y hora, y fotografia a altura de ojos). Las notas de la release indican que el modelo debe invocarse con `classroomconcept,` seguido de una oracion descriptiva que fije tipo de aula y camara, y recomienda especificar el numero de personas para evitar que el modelo rellene la escena por defecto.

## Capacidades

- Generacion de imagenes realistas de aulas universitarias: estilo japones, estadounidense, chino y aula escalonada con asientos fijos.
- Control de la disposicion del mobiliario: pupitres individuales o pareados, mesas agrupadas, pasillos, tarima y atril.
- Dos camaras: vision CCTV en esquina superior con overlay de texto y hora, y plano a altura de ojos.
- Definicion del numero de personas y su posicion en la escena mediante prompt en lenguaje natural.
- Compatibilidad con ComfyUI y con los checkpoints Krea 2 y MOSS Image.
- Prompts bilingues en zh y en.
- Estilo documentalista/realista orientado a escenas de campus.

## Casos de uso

- Documentacion y marketing educativo: generar imagenes de aula para folletos, web o presentaciones sin sesion fotografica, especificando el estilo arquitectonico y el angulo con `classroomconcept,`.
- Concept art para cine o videojuego escolar: producir planos base de aulas para direccion de arte, incluyendo vistas CCTV con overlay de hora para escenas de suspense.
- Storyboards de campus: generar variantes de la misma aula (sunset, ventana con lluvia, pizarra llena) para secuencias narrativas.
- Simulacion de espacios para arquitectura o interiorismo: obtener referencias visuales de distribuciones de pupitres, pasillos y tarima antes de modelar en 3D.
- Contenido para ficcion escrita o RPG: ilustrar escenas concretas con control del tipo de aula y del numero de personas.
- Fines educativos en IA generativa: usar el LoRA como ejemplo de entrenamiento de adaptadores para escenas muy especificas (clases de universidad) con bajo coste de verificacion.
- Prototipado de prompts y ajustes de muestreo: reutilizar las configuraciones documentadas (8 pasos, CFG 1, Euler/simple para Krea 2; 50 pasos, CFG 3, Euler/sgm_uniform para MOSS Image) como base para iterar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma aislada; el LoRA pesa 234,7 MB (Krea 2) y 148,7 MB (MOSS Image), pero la VRAM depende por completo del checkpoint base de difusion cargado.
- GPU recomendadas: no disponible en la documentacion; en practica, depende del checkpoint base (Krea 2, MOSS Image) y del sampler.
- Encaje en GPU de consumo: no disponible; los modelos de difusion base de tipo image stack requieren normalmente 8-24 GB de VRAM, pero la ficha no confirma requisitos concretos.
- Opciones de despliegue: ComfyUI (mencionado en los tags y en la release), `diffusion-single-file`; tambien puede cargarse el safetensors directamente en pipelines que soporten LoRA.
- Latencia y throughput: no disponible; la card documenta 8 pasos para Krea 2 y 50 pasos para MOSS Image en los ejemplos, lo que sugiere magnitudes de coste distintas entre ambas variantes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-University-Classroom | LoRA de difusion text-to-image para aulas universitarias | No disponible (LoRA de 148,7-234,7 MB) | no aplica | MIT-NC 1.0 | Hugging Face y Civitai |
| LoRA de escena (por ejemplo, `naidan-scenes` del mismo autor) | LoRA de difusion text-to-image | no disponible | no aplica | no disponible | Hugging Face |
| Checkpoint base Krea 2 | Modelo de difusion text-to-image | no disponible | no aplica | no disponible | no disponible en esta ficha |
| Checkpoint base MOSS Image | Modelo de difusion text-to-image | no disponible | no aplica | no disponible | no disponible en esta ficha |

No hay datos suficientes en la informacion proporcionada para comparar metricas cuantitativas con alternativas.

## Limitaciones y advertencias

- Es un LoRA, no un modelo autonomo: requiere cargar sobre los checkpoints Krea 2 o MOSS Image compatibles; no funciona por si solo.
- Licencia MIT-NC 1.0: lleva restriccion de uso no comercial, lo que impide emplearlo en productos comerciales sin permiso expreso. Hay que revisar el archivo LICENSE del repositorio.
- Riesgo de alucinacion visual: los modelos de difusion pueden generar texto en pizarras, relojes u overlays CCTV de forma incorrecta; la card recomienda explicitar el texto entre comillas para los overlays.
- Sin control de conteo de personas: si no se indica el numero de personas en el prompt, el modelo rellena la escena por defecto.
- Solo se documentan prompts en zh y en; el rendimiento en otros idiomas no esta verificado.
- Repositorio con un solo like y 20 descargas: no hay evidencia comunitaria de estabilidad o calidad mas alla de las muestras del autor.
- Fecha de creacion muy reciente (29 de diciembre de 2026), sin historial de mantenimiento.
- El nombre de los checkpoints base (por ejemplo, `darkbeast5C_K2T_bf16` o `pornmasterMoss_v1`) son los usados en los ejemplos y no forman parte del repositorio.
- No se publican condiciones de entrenamiento ni procedencia de los datos, por lo que no se puede evaluar el sesgo de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-University-Classroom
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-University-Classroom/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-University-Classroom/blob/main/SHA256SUMS.txt
- Guia del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de escenas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Campus y espacios: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-campus
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3456545
- Version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3436923
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3026202
- Descarga Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-University-Classroom/resolve/main/classroomconcept_krea2--v3456545.safetensors?download=true
- Descarga MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-University-Classroom/resolve/main/classroomconcept--v3436923.safetensors?download=true
- Fichas en Civitai: https://civitai.com/models/3026202 (versiones 3456545 y 3436923)
- Ejemplos en Civitai: https://civitai.com/images/148284851, https://civitai.com/images/148284861, https://civitai.com/images/148284838, https://civitai.com/images/147197974, https://civitai.com/images/147197977
