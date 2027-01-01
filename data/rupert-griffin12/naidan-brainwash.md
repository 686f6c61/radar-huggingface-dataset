# Rupert-Griffin12/Naidan-Brainwash

## Resumen

Naidan-Brainwash (también titulado "屏幕凝视 · Brainwash") es un LoRA de difusión para generación de imagen texto-a-imagen, publicado por el usuario Rupert-Griffin12 en Hugging Face. No es un modelo de lenguaje ni un modelo base: es un adaptador de bajo rango (LoRA) que se aplica sobre checkpoints de imagen como Krea 2 y MOSS Image para inducir una estética muy concreta de "mirada hipnótica frente a una pantalla".

El adaptador está orientado a escenas de temática adulta y clasificada (etiquetas `not-for-all-audiences`, `naidan-mature`), con un motivo visual recurrente: personas con la mirada vidriosa y la mandíbula caída observando pantallas brillantes que muestran espirales, ojos y eslóganes en texto. Se distribuye en dos variantes de pesos en formato safetensors, una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), con el token de activación `bwash`.

Su relevancia es acotada pero práctica: demuestra el patrón habitual de publicación de LoRAs en la comunidad de ComfyUI (single-file safetensors, versiones por checkpoint base, parámetros de muestreo documentados y enlaces a Civitai). El repositorio ocupa 0,4 GB y acumula 28 descargas y 1 "like" en el momento de la consulta, lo que indica un uso muy minoritario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusión texto-a-imagen (checkpoints base Krea 2 y MOSS Image) |
| Parametros totales | no disponible (pesos del adaptador: 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de difusión de imagen) |
| Tipos de cuantizacion | no disponible; los ficheros se publican en safetensors, presumiblemente en precisión de entrenamiento sin cuantizar |
| Idiomas soportados | zh, en (el texto renderizado en la imagen y las indicaciones de prompt están documentados en chino e inglés) |
| Licencia | other, con nombre `mitnc-1.0` y enlace a LICENSE en el repositorio |
| Formato de pesos | safetensors (diffusion-single-file) |
| Tamano del repositorio | 0,4 GB |
| Pipeline | text-to-image |
| Libreria | diffusion-single-file |
| Compatibilidad | ComfyUI (etiqueta `comfyui`); documentado para Krea 2 y MOSS Image |
| Token de activacion | `bwash` |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, de un conjunto de matrices de bajo rango que se inyectan en las capas de atención y proyección de un modelo de difusión base con arquitectura transformer (denoising diffusion). El repositorio no documenta el rango, las capas objetivo, el learning rate ni el número de pasos de entrenamiento. Tampoco se indica el dataset, el número de imágenes utilizadas ni si hubo etapas de ajuste posteriores.

La model card sí documenta el procedimiento de inferencia documentado por el autor, que incluye los parámetros de muestreo usados en las imágenes de ejemplo: para Krea 2, checkpoint `darkbeast5C_K2T_bf16`, fuerza de LoRA 1, 8 pasos, CFG 1, sampler Euler con schedule simple, además de un LoRA auxiliar llamado Lenovo con fuerza 0,3; para MOSS Image, checkpoint `pornmasterMoss_v1`, fuerza de LoRA 0,8, 50 pasos, CFG 3, sampler Euler con schedule sgm_uniform. El autor deja claro que los parámetros son los registrados en los ejemplos, no una recomendación cerrada, y que las imágenes marcadas con "+" llevan otros LoRA adicionales cargados.

## Capacidades

- Generación de imagen texto-a-imagen en estética de "pantalla hipnótica": personas con mirada vidriosa, boca entreabierta y expresión ausente frente a pantallas brillantes.
- Renderizado de eslóganes y rótulos dentro de la imagen (por ejemplo "OBEY", mensajes de progreso tipo "BRAINWASH PROGRESS 70%"), con el texto entre comillas en el prompt.
- Composición de escenas con pantallas de distintos tipos: televisores de salón, escritorios con tres monitores, visores de casco, proyectores de aula, teléfonos, visores de realidad virtual y soportes de salpicadero.
- Secuencias de tipo antes/después en tres paneles y composiciones de rejilla de nueve fichas con eslogan central.
- Condicionamiento de la iluminación: el autor indica que conviene situar primero la pantalla y la dirección de la mirada, y después describir la luz reflejada por la pantalla; las lámparas suelen quedar apagadas y el brillo frío de la pantalla es la única fuente.
- Versiones específicas por checkpoint base (Krea 2 y MOSS Image), lo que permite intercambiar el modelo subyacente manteniendo el estilo.
- Capacidades multilingües limitadas a la comprensión del prompt en inglés y chino; no hay generación de texto libre ni razonamiento.
- No dispone de tool calling, soporte de agentes, modo de razonamiento ni capacidades de audio.

## Casos de uso

- Ilustración de escenas de ficción distópica: el LoRA reproduce de forma fiable el motivo de la "pantalla que controla a la persona", útil para portadas, carteles o storyboards de proyectos narrativos con estética de control mental.
- Producción de portadas y material promocional para contenido de terror psicológico o ciencia ficción: permite iterar rápido sobre composiciones de tres paneles y comparar Krea 2 frente a MOSS Image con el mismo token `bwash`.
- Creación de iconografía y cartelería con tipografía generada: los eslóganes entre comillas, combinados con rejillas de nueve fichas o espirales, sirven para piezas gráficas de alto contraste donde el texto es parte del diseño.
- Integración en flujos de trabajo de ComfyUI para artistas que encadenan LoRA: el formato single-file safetensors y los parámetros documentados permiten añadirlo como nodo con fuerza 0,8-1,0 y combinarlo con otros adaptadores, tal como hace el propio autor con el LoRA Lenovo.
- Investigación sobre composición de estilos y efecto de la fuerza de LoRA: al publicarse dos variantes sobre checkpoints distintos con semilla de activación idéntica, resulta un caso práctico para estudiar la transferencia de un adaptador entre modelos base.
- Experimentos de renderizado de texto en imagen: el motivo obliga a que el modelo difunda cadenas cortas legibles dentro de la escena, lo que sirve para evaluar la fidelidad tipográfica de Krea 2 y MOSS Image.
- Generación de material para proyectos de ficción interactiva o videojuegos con clasificación de edad, siempre que el despliegue cumpla las restricciones de la licencia y de la política de la plataforma de destino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas objetivas como FID, CLIP score ni evaluaciones comparativas; únicamente se enlazan imágenes de ejemplo y los parámetros de muestreo con los que se generaron.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El LoRA en sí añade una sobrecarga mínima (los ficheros pesan 234,7 MB y 148,7 MB), pero el consumo real viene determinado por el checkpoint base sobre el que se aplique (Krea 2 o MOSS Image), cuyos requisitos no están documentados en el repositorio.
- GPU recomendadas: no disponible en la información proporcionada. Los checkpoints base citados se distribuyen en bf16, lo que suele requerir GPUs con al menos 12-16 GB de VRAM, pero es una estimación no confirmada por el autor.
- Cabeza en GPU de consumo: no confirmado. Con cuantización o offloading de los checkpoints base podría caber en GPUs de gama alta para consumidor (por ejemplo, RTX 4090), pero no hay datos del autor al respecto.
- Opciones de despliegue: ComfyUI es el entorno documentado (etiqueta `comfyui` y referencias a nodos de carga de LoRA). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles. Los ejemplos se generaron con 8 pasos (Krea 2) y 50 pasos (MOSS Image), lo que sugiere tiempos de inferencia muy distintos entre ambas variantes, sin cifras publicadas.

## Comparativa con modelos similares

No se han identificado en la información proporcionada otros LoRA comparables con la misma temática. Como referencia estructural, cabe comparar las dos variantes del propio repositorio:

| Variante | Checkpoint base documentado | Peso del fichero | Fuerza de LoRA en ejemplos | Pasos | CFG | Sampler · Schedule |
|---|---|---|---|---|---|---|
| Krea 2 | `darkbeast5C_K2T_bf16` | 234,7 MB | 1 | 8 | 1 | Euler · simple |
| MOSS Image | `pornmasterMoss_v1` | 148,7 MB | 0,8 | 50 | 3 | Euler · sgm_uniform |

Ambas comparten licencia `mitnc-1.0`, token de activación `bwash` y formato safetensors; la variante de Krea 2 es más pesada y está pensada para muy pocos pasos con CFG 1, mientras que la de MOSS Image opera con más pasos y CFG 3.

## Limitaciones y advertencias

- Contenido para adultos: el repositorio lleva las etiquetas `not-for-all-audiences` y `naidan-mature`, y la propia model card indica "18+ / Adults only". No es apto para uso general ni para productos dirigidos a menores.
- Licencia restrictiva: la licencia es `other` con nombre `mitnc-1.0`. No es una licencia MIT estándar y sus términos completos solo están en el fichero LICENSE del repositorio; antes de cualquier uso comercial es obligatorio revisar ese texto, ya que el nombre sugiere cláusulas adicionales no estándar.
- Riesgo de alucinación y artefactos: como todo modelo de difusión, puede producir anatomías incorrectas, texto ilegible y fusiones de conceptos. El propio autor advierte de que mezclar dos tipos distintos de partes del cuerpo en la misma pantalla tiende a fusionarlas, y recomienda un solo tipo por pantalla.
- Dependencia del checkpoint base: el LoRA no funciona por sí solo y su comportamiento cambia según el modelo subyacente. Los resultados documentados se obtuvieron con checkpoints concretos que pueden no estar disponibles o haber cambiado.
- Sesgos y contenido sensible: el motivo representado (sumisión, control mental, desnudos y escenarios explícitos) puede derivar en representaciones no deseadas si el prompt no está bien acotado; conviene revisar las salidas en entornos de producción.
- Idiomas: solo se documentan zh y en. Los rótulos generados en la imagen pueden degradarse en otros idiomas, y no hay garantía de fidelidad tipográfica en cadenas largas.
- Adopción muy baja: 28 descargas y 1 "like" implican escasa validación comunitaria, ausencia de reportes de errores y riesgo de que el autor no mantenga el repositorio.
- Documentación incompleta: no se especifican rango del LoRA, capas objetivo, dataset, ni requisitos de hardware; la reproducibilidad depende de los parámetros de ejemplo que el autor sí documenta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Brainwash
- Licencia (LICENSE): https://huggingface.co/Rupert-Griffin12/Naidan-Brainwash/blob/main/LICENSE
- Sumas de verificación SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Brainwash/blob/main/SHA256SUMS.txt
- Variante Krea 2 (descarga directa): https://huggingface.co/Rupert-Griffin12/Naidan-Brainwash/resolve/main/bwash_krea2--v3498448.safetensors?download=true
- Variante MOSS Image (descarga directa): https://huggingface.co/Rupert-Griffin12/Naidan-Brainwash/resolve/main/bwash--v3438603.safetensors?download=true
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3027526
- Serie de obras para adultos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature
- Serie con clasificación de Civitai: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature/mature-rated
- Versión Krea 2 en Civitai: https://civitai.com/models/3027526?modelVersionId=3498448
- Versión MOSS Image en Civitai: https://civitai.com/models/3027526?modelVersionId=3438603
- Ejemplos en Civitai (Krea 2): https://civitai.com/images/150894251, https://civitai.com/images/150894263, https://civitai.com/images/150894255
- Ejemplos en Civitai (MOSS Image): https://civitai.com/images/147294866, https://civitai.com/images/147294874
