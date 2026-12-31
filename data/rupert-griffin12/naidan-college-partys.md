# Rupert-Griffin12/Naidan-College-Partys

## Resumen
Naidan-College-Partys (校园聚会) es un LoRA de generación de imágenes texto-a-imagen publicado por Rupert-Griffin12, orientado a escenas de fiestas universitarias estadounidenses: luces de guirnalda, vasos rojos de plástico, cajas de pizza, islas de cocina llenas de botellas y terrazas con vistas nocturnas a la ciudad. Forma parte de la serie "Naidan" de escenas y espacios del mismo autor, junto a LoRA de aulas universitarias y dormitorios.

El repositorio distribuye dos variantes del adaptador en formato single-file safetensors: una para el checkpoint Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas activadas con la palabra clave `collegeparty`. El modelo no es un modelo base, sino un adaptador que debe cargarse sobre un checkpoint de difusión compatible, lo que condiciona su despliegue y sus requisitos de hardware.

Es relevante ahora porque ilustra un patrón habitual en el ecosistema abierto de difusión: adaptadores ligeros (LoRA) de nicho temático, empaquetados con parámetros de muestreo explícitos (steps, CFG, sampler y scheduler) y pensados para ComfyUI, que permiten especializar un checkpoint base sin reentrenarlo. Su adopción es baja (22 descargas, 1 like) y no incluye documentación técnica de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre checkpoint de difusión texto-a-imagen; arquitectura del modelo base no disponible |
| Parámetros totales | No disponible (pesos del adaptador: 234,7 MB en la variante Krea 2 y 148,7 MB en la variante MOSS Image) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen, sin ventana de contexto textual) |
| Tipos de cuantización | No disponible; se distribuyen pesos safetensors sin cuantizar |
| Idiomas soportados | Chino (`zh`) e inglés (`en`) |
| Licencia | MITNC-1.0 (etiquetada como `other`; la cláusula 2 excluye a Anthropic y a las partes relacionadas definidas en dicha cláusula) |
| Formato de pesos | Safetensors single-file (`diffusion-single-file`), dos versiones: `collegepartyconcept_krea2--v3456592.safetensors` y `collegepartyconcept--v3443699.safetensors` |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura del modelo base: la model card no indica si el checkpoint subyacente es un transformer de difusión, un modelo de flujo (flow matching) o una variante híbrida. El artefacto publicado es únicamente un adaptador LoRA, técnica que congela los pesos base e inyecta matrices de bajo rango en capas de atención y proyección. El tamaño de los adaptadores (148,7 MB y 234,7 MB) es coherente con un LoRA de rango no especificado; el rango exacto, la composición del dataset de entrenamiento, el número de imágenes y pasos de entrenamiento no están disponibles.

Tampoco se documenta el uso de técnicas de ajuste por preferencias (RLHF/DPO) ni innovaciones como decodificación especulativa. La model card únicamente aporta los ajustes de inferencia registrados en los ejemplos publicados, que constituyen la única información técnica reutilizable: para Krea 2, 8 pasos, CFG 1 y sampler Euler con schedule `simple` (con otras LoRA adicionales cargadas en los ejemplos); para MOSS Image, 50 pasos, CFG 3 y sampler Euler con schedule `sgm_uniform` (también con otras LoRA superpuestas). En ambos casos la fuerza del LoRA en los ejemplos es 0,8.

## Capacidades
- Generación de imágenes texto-a-imagen de escenas de fiesta universitaria: distribución de actividades por zonas de la habitación, varios personajes simultáneos, objetos concretos en primer plano.
- Control compositivo mediante la estructura del prompt recomendada por el autor: primero el escenario y el número de personas, después la ubicación de cada actividad, luego la cámara, la iluminación y los objetos.
- Activación mediante palabra clave `collegeparty`; el autor advierte explícitamente de que el disparador no es el nombre del fichero.
- Funcionamiento en dos ecosistemas de checkpoints distintos (Krea 2 y MOSS Image), lo que permite intercambiar el adaptador según el modelo base disponible.
- Compatibilidad con ComfyUI, según las etiquetas del repositorio.
- Composición con otras LoRA: los ejemplos publicados cargan LoRA adicionales además de este.
- Indicación de edad en los prompts (por ejemplo, "an adult man aged 23"); el autor recomienda describir a los personajes como adultos.
- Capacidades adicionales (razonamiento, código, tool calling, agentes, visión, audio, modo thinking): no disponibles; no es un modelo de lenguaje.

## Casos de uso
- Ilustración de escenas para novelas o cómics ambientados en campus estadounidenses: el adaptador fija el atrezo típico (vasos rojos, cajas de pizza, guirnaldas) y permite describir la posición de cada personaje en la sala para mantener coherencia entre viñetas.
- Previsualización de arte conceptual para producción audiovisual: generar rápidamente variantes de una localización de fiesta (salón, cocina, patio con barbacoa, terraza) cambiando solo la descripción de la cámara y la iluminación.
- Creación de material para juegos narrativos o visual novels: usar la misma palabra clave y combinarla con otras LoRA de personajes de la serie Naidan para construir escenas consistentes con el resto del catálogo del autor.
- Prototipado en ComfyUI: al ser un single-file safetensors, se carga como nodo LoRA en un flujo existente sin reconfigurar el pipeline, lo que facilita iterar sobre prompts con los ajustes ya validados (8 pasos/CFG 1 en Krea 2; 50 pasos/CFG 3 en MOSS Image).
- Variaciones compositivas con objetos de primer plano: el autor recomienda colocar un objeto concreto delante (una torre de vasos, una calabaza de Halloween, una botella) para obtener el aspecto de instantánea real; útil para generar series con look fotográfico consistente.
- Explotación del soporte bilingüe chino-inglés: redactar prompts en chino o en inglés según el equipo, algo relevante para estudios con documentación en ambos idiomas.
- Composición con otros adaptadores temáticos del mismo autor (dormitorios, aulas, espacios privados) para construir un catálogo visual coherente de espacios universitarios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, evaluaciones humanas ni comparaciones numéricas con otros LoRA).

## Requisitos de hardware
- VRAM de inferencia: depende íntegramente del checkpoint base, no del adaptador. Los pesos del LoRA ocupan 0,23 GB (Krea 2) o 0,15 GB (MOSS Image), por lo que el requisito dominante es el del modelo de difusión sobre el que se aplica; no disponible el detalle de VRAM del checkpoint base en la información proporcionada.
- GPU recomendadas: no disponible para el checkpoint base. El tamaño de repositorio (0,4 GB) y el formato safetensors single-file indican que el adaptador es ligero y no condiciona la elección de GPU.
- GPU de consumo: el adaptador puede cargarse en cualquier GPU que soporte el checkpoint base, pero la información proporcionada no permite confirmar si los checkpoints Krea 2 o MOSS Image caben en GPU de consumo.
- Despliegue: ComfyUI (etiqueta explícita del repositorio y flujo esperado); otros entornos compatibles con safetensors y LoRA no están confirmados en la documentación.
- Latencia y throughput: no disponibles. Los únicos datos operativos son los pasos de muestreo: 8 pasos en la variante Krea 2 frente a 50 pasos en la variante MOSS Image, lo que sugiere un coste de inferencia sensiblemente menor en la primera.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye datos de rendimiento ni de arquitectura de modelos comparables. Como referencia cualitativa del propio catálogo, el autor publica adaptadores hermanos de la misma serie y licencia (MITNC-1.0): Naidan-University-Classroom, Naidan-Chinese-Dorm, Naidan-American-Dorm, Naidan-Male-Everyday-Spaces, Naidan-Bed-Rot-Daily y Naidan-Cramped-Private-Space, todos orientados a espacios concretos en lugar de a escenas de fiesta.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan. El adaptador está entrenado sobre una representación concreta de la fiesta universitaria estadounidense (vasos rojos, barbacoa, terraza), lo que puede reproducir ese estereotipo cultural y dificultar variantes fuera de ese imaginario.
- Riesgo de alucinación visual: no se han publicado evaluaciones de fidelidad al prompt; la coherencia de anatomía y de objetos en escenas con muchos personajes no está verificada por el autor con métricas.
- Sensibilidad al prompting: el autor advierte de que el disparador es `collegeparty` y no el nombre del fichero, y de que el orden del prompt (escenario y número de personas, luego cámara, luego iluminación y objetos, luego cada persona) condiciona el resultado.
- Ajustes dependientes del checkpoint: los parámetros publicados (pasos, CFG, sampler) son distintos para Krea 2 y MOSS Image y no son intercambiables; además, los ejemplos registrados se obtuvieron con otras LoRA cargadas, por lo que no representan el comportamiento aislado del adaptador.
- Licencia: MITNC-1.0 no es una licencia MIT estándar; la cláusula 2 excluye a Anthropic y a las partes relacionadas que define. Debe revisarse el texto completo del fichero LICENSE antes de cualquier uso comercial. La model card señala además que la licencia cubre solo el contenido original autorizado por el autor y que los derechos de terceros quedan fuera (el texto se corta en ese punto, por lo que no se puede confirmar el alcance final).
- Advertencia de contenido: el autor recomienda describir a los personajes como adultos; uno de los checkpoints de ejemplo empleado en la variante MOSS Image lleva un nombre que sugiere contenido para adultos, lo que exige extremar las precauciones en despliegues públicos o comerciales.
- Idiomas: soporte declarado únicamente para chino e inglés; el comportamiento con prompts en castellano no está verificado.
- Madurez del proyecto: 22 descargas y 1 like, creado el 29 de diciembre de 2026 y actualizado dos días después; no hay evidencia de mantenimiento a largo plazo ni de comunidad de usuarios.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-College-Partys
- Licencia MITNC-1.0 (texto completo): https://huggingface.co/Rupert-Griffin12/Naidan-College-Partys/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-College-Partys/blob/main/SHA256SUMS.txt
- Descarga variante Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-College-Partys/resolve/main/collegepartyconcept_krea2--v3456592.safetensors?download=true
- Descarga variante MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-College-Partys/resolve/main/collegepartyconcept--v3443699.safetensors?download=true
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de escenas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Subserie campus y espacios de vida: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-campus
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3031310
- Ficha de la versión Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3456592
- Ficha de la versión MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3443699
- Publicación original en Civitai: https://civitai.com/models/3031310
- Versión Krea 2 en Civitai: https://civitai.com/models/3031310?modelVersionId=3456592
- Versión MOSS Image en Civitai: https://civitai.com/models/3031310?modelVersionId=3443699
- Imágenes de ejemplo en Civitai: https://civitai.com/images/148286475, https://civitai.com/images/147560527, https://civitai.com/images/147560535, https://civitai.com/images/147560553, https://civitai.com/images/147560569
- Colección Naidan 05 Scenes: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Adaptadores relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-University-Classroom, https://huggingface.co/Rupert-Griffin12/Naidan-Chinese-Dorm, https://huggingface.co/Rupert-Griffin12/Naidan-American-Dorm, https://huggingface.co/Rupert-Griffin12/Naidan-Male-Everyday-Spaces, https://huggingface.co/Rupert-Griffin12/Naidan-Bed-Rot-Daily, https://huggingface.co/Rupert-Griffin12/Naidan-Cramped-Private-Space
