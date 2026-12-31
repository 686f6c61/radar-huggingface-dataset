# Rupert-Griffin12/Naidan-Ceiling-Fisheye-Cam

## Resumen

Naidan Ceiling Fisheye Cam es un LoRA de estilo y composición para modelos de difusión de texto a imagen, publicado por el usuario Rupert-Griffin12 dentro de su serie «Naidan» de cámaras y realismo. Su función es imponer una cámara de seguridad de ojo de pez montada en el centro del techo y apuntada verticalmente hacia el suelo, de modo que la escena se renderiza como una planta vista desde arriba: campo de visión circular enmarcado en negro, paredes y puertas proyectándose hacia el borde y personas reducidas a cabezas y espaldas.

El repositorio distribuye dos ficheros safetensors independientes, uno para el checkpoint Krea 2 (234,7 MB) y otro para MOSS Image (148,7 MB), ambos activados con la palabra clave `ceilingfisheyecam`. El repositorio completo ocupa 0,4 GB y está pensado para flujos de trabajo de ComfyUI y para la librería `diffusion-single-file`, con prompts en chino e inglés.

Su relevancia es acotada pero específica: resuelve un problema de encuadre que los modelos base suelen fallar (interpretar una cámara de techo como una cámara de esquina inclinada) mediante un LoRA pequeño y ligero, sin necesidad de reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión de texto a imagen (checkpoints Krea 2 y MOSS Image) |
| Parametros totales | No disponible (pesos LoRA de 234,7 MB y 148,7 MB; no se indica rango ni número de módulos adaptados) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de generación de imagen; no dispone de ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (ficheros safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Chino (zh) e inglés (en) en los prompts |
| Licencia | Otra, nombre `mitnc-1.0`, con enlace a LICENSE en el repositorio |
| Formato de pesos | Safetensors (`diffusion-single-file`) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un modelo base: los ficheros `ceilingfisheyecam_krea2--v3461125.safetensors` y `ceilingfisheyecam--v3445929.safetensors` se cargan sobre el checkpoint de difusión correspondiente (Krea 2 o MOSS Image) y modifican la atención cruzada para fijar un patrón de encuadre concreto. La arquitectura subyacente es la del modelo base, que la model card no describe.

No se publica información sobre el dataset de entrenamiento, el número de pasos, la composición del conjunto de imágenes ni si hubo ajuste por preferencias. La única información operativa son los parámetros de los ejemplos publicados: para Krea 2, LoRA con fuerza 0,8, 8 pasos, CFG 1, sampler Euler con schedule simple, sobre el checkpoint `darkbeast5C_K2T_bf16`; para MOSS Image, LoRA con fuerza 0,6, 50 pasos, CFG 3, sampler Euler con schedule `sgm_uniform`, sobre `pornmasterMoss_v1`. Ambos ejemplos llevan además otros LoRA superpuestos.

## Capacidades

- Generación de imágenes de texto a imagen en el encuadre específico de cámara de techo con ojo de pez apuntando hacia abajo.
- Representación coherente de la geometría: campo circular, marco negro, suelo como planta vista desde arriba, paredes proyectadas hacia el borde circular.
- Renderizado de personas desde arriba, con cabezas, hombros y espaldas en escorzo.
- Superposición de etiqueta de cámara y marca de tiempo en una línea de texto blanco bajo la imagen (por ejemplo `CAM 04 DORM 312 2026-11-02 21:14:33`).
- Variante nocturna en infrarrojo blanco y negro.
- Compatibilidad con ComfyUI y con la librería `diffusion-single-file`.
- Soporte de prompts en chino e inglés.
- No soporta tool calling, razonamiento multi-paso ni capacidades de agente: es un adaptador generativo de imagen.

## Casos de uso

- Ilustración de cámaras de seguridad interior: se usa el LoRA con la palabra clave `ceilingfisheyecam` para generar fotogramas creíbles de vigilancia en dormitorios, oficinas o pasillos, con la etiqueta y el sello horario ya integrados en la composición.
- Diseño de planos cenitales ambientados: útil cuando se requiere una vista de planta realista de una estancia con mobiliario dispuesto, algo que un prompt sin el LoRA tiende a resolver como una cámara inclinada.
- Previsualización de storyboards y escenas de suspense: permite producir encuadres de techo coherentes para secuencias que necesitan mostrar la posición de varias personas dentro de una sala.
- Creación de activos para videojuegos o experiencias interactivas: las salas generadas pueden usarse como referencia visual para escenas de vigilancia, mapas de planta o fondos de interfaz.
- Generación de variantes diurnas y nocturnas de una misma escena: el LoRA soporta tanto color como infrarrojo en blanco y negro, útil para alternar estados en un mismo set.
- Prototipado rápido de conceptos en ComfyUI: al ser un fichero safetensors autónomo de 149 a 235 MB, se integra en pipelines existentes sin reinstalar checkpoints, con 8 pasos y CFG 1 en el caso de Krea 2.
- Aumento de datos sintéticos para tareas de visión por computador: puede generar imágenes de vista cenital con distorsión de ojo de pez para probar o complementar modelos de detección en cámaras de techo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Al ser un LoRA, el requisito viene determinado por el checkpoint base (Krea 2 o MOSS Image), que no se documenta en el repositorio.
- GPU recomendadas: no disponibles.
- Ajuste en GPU de consumo: no disponible; la viabilidad depende del checkpoint base, no del LoRA, cuyo tamaño (234,7 MB y 148,7 MB) es marginal frente al modelo completo.
- Opciones de despliegue: ComfyUI (mencionado en los tags y con ajustes de ejemplo publicados) y la librería `diffusion-single-file`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible. Los ejemplos indican 8 pasos con CFG 1 para Krea 2 y 50 pasos con CFG 3 para MOSS Image, lo que sugiere una diferencia notable de coste entre ambos flujos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad | Relacion |
|---|---|---|---|---|---|
| Naidan Ceiling Fisheye Cam | LoRA | 234,7 MB (Krea 2) / 148,7 MB (MOSS Image) | mitnc-1.0 | Hugging Face y Civitai | Modelo analizado |
| Naidan Car Cabin CCTV | LoRA | No disponible | No disponible | Hugging Face | Alternativa de la misma serie para vigilancia en habitaculo de vehiculo |
| Naidan Door Peephole View | LoRA | No disponible | No disponible | Hugging Face | Alternativa de la misma serie para vista de mirilla de puerta |
| Naidan Pinhole Cam View | LoRA | No disponible | No disponible | Hugging Face | Alternativa de la misma serie para encuadre de camara pinhole |

No se dispone de datos comparativos de calidad ni de benchmarks frente a otros LoRA de encuadre fuera de la serie del autor. Las alternativas de la tabla están declaradas como obras relacionadas en la model card, pero no se publican sus especificaciones en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta evaluación de sesgos. El nombre del checkpoint de ejemplo para MOSS Image sugiere uso de modelos orientados a contenido por encima de lo aceptable, lo cual conviene valorar antes de reutilizar esa combinación.
- Riesgo de alucinación: inherente a los modelos de difusión; la model card advierte de que, si el prompt omite la indicación de que la cámara apunta «recta hacia abajo», el resultado tiende a ser una cámara de esquina inclinada con un círculo superpuesto.
- Sensibilidad al prompt: el LoRA requiere seguir una estructura descrita en la model card (palabra clave, tipo de vista, descripción de la sala, posición de la cámara, personas, etiqueta y marca de tiempo, color o infrarrojo). Omitir partes degrada el resultado.
- Limitaciones de idioma: solo se declaran prompts en chino e inglés; no hay soporte documentado para castellano ni otros idiomas.
- Licencia: la licencia `mitnc-1.0` está catalogada como «other» y no se detallan en la información proporcionada las restricciones concretas de uso comercial; deben consultarse los términos del fichero LICENSE del repositorio antes de emplearlo en producción.
- Dependencia de terceros: el LoRA no funciona por sí solo; su calidad final depende del checkpoint base Krea 2 o MOSS Image, cuyas condiciones de uso y requisitos de hardware son ajenos a este repositorio.
- Interacción con otros LoRA: los ejemplos publicados combinan este LoRA con otros adaptadores y ajustan la fuerza a 0,8 (Krea 2) o 0,6 (MOSS Image), lo que indica que la intensidad óptima puede variar según la composición.
- Repositorio muy reciente y de baja adopción (21 descargas y 1 «me gusta» en la fecha consultada), por lo que no existe validación comunitaria extensa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Ceiling-Fisheye-Cam
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Ceiling-Fisheye-Cam/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Ceiling-Fisheye-Cam/blob/main/SHA256SUMS.txt
- Fichero LoRA para Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Ceiling-Fisheye-Cam/resolve/main/ceilingfisheyecam_krea2--v3461125.safetensors
- Fichero LoRA para MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Ceiling-Fisheye-Cam/resolve/main/ceilingfisheyecam--v3445929.safetensors
- Guía de uso (inglés/chino): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie «Cámara y realismo»: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera
- Serie «Vigilancia y mirillas»: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera/camera-cctv
- Versión Krea 2 en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3461125
- Versión MOSS Image en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3445929
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3032991
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Colección en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-02-camera-and-realism-6b339c80b42b7565341de3d1
- Listado original en Civitai (Krea 2): https://civitai.com/models/3032991?modelVersionId=3461125
- Listado original en Civitai (MOSS Image): https://civitai.com/models/3032991?modelVersionId=3445929
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Car-Cabin-CCTV
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Pinhole-Cam-View
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Door-Peephole-View
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Mirror-and-CCTV
