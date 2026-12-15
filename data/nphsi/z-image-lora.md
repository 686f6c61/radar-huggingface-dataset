# nphSi/Z-Image-Lora

## Resumen

Z-Image-Lora es un repositorio de adaptadores LoRA (Low-Rank Adaptation) para el modelo de generacion de imagenes Z-Image, desarrollado por el usuario nphSi. Se trata de una coleccion masiva de LoRAs que permiten al modelo base Tongyi-MAI/Z-Image y su variante Turbo generar imagenes de personas reales (principalmente celebridades) mediante disparadores textuales especificos con prefijo "vrtl". El repositorio actua como indice distribuido de adaptadores, con mas de 500.000 descargas y 181 likes en Hugging Face.

El modelo base Z-Image es un modelo de difusion text-to-image desarrollado por Tongyi-MAI (Alibaba), y este repositorio proporciona adaptadores ligeros que modifican su comportamiento sin necesidad de reentrenar el modelo completo. La relevancia actual radica en la popularizacion de LoRAs para personalizacion de generacion de imagenes y en el ecosistema diffusers, que permite cargar estos adaptadores de forma estandarizada.

El repositorio tiene un tamano de 130,9 GB, lo que indica que contiene cientos de adaptadores individuales empaquetados en formato safetensors. La licencia es Apache 2.0 y la libreria principal es diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo de difusion text-to-image Z-Image |
| Parametros totales | no disponible (depende de cada LoRA individual) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | no disponible (los LoRAs se aplican sobre el modelo base cuantizado, p. ej. Q8 en los ejemplos de la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada adaptador LoRA modifica las capas de atencion y proyeccion del modelo de difusion base Z-Image mediante matrices de bajo rango. El entrenamiento de cada LoRA se realiza sobre un conjunto de imagenes de la persona objetivo, con un disparador textual unico con prefijo "vrtl" seguido del nombre normalizado (por ejemplo, "vrtlalbabaptista"). Segun la model card, el autor utiliza un esquema de captioning propio en el que las etiquetas genericas como "woman" o "1girl" no funcionan, lo que obliga a usar el nombre completo del LoRA con su disparador en el prompt.

Los adaptadores se aplican sobre dos modelos base: Tongyi-MAI/Z-Image y Tongyi-MAI/Z-Image-Turbo. Los ejemplos de la model card indican que las previsualizaciones se generaron con ZI Turbo Q8, sampler Euler, scheduler beta, 9 pasos, CFG 1 y auraflow 6, lo que sugiere que el modelo Turbo permite inferencia en muy pocos pasos. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO, ya que no aplican a este tipo de adaptadores.

## Capacidades

- Generacion de imagenes text-to-image de personas reales (principalmente celebridades) mediante LoRAs especializados.
- Personalizacion de identidad facial y apariencia fisica de sujetos concretos.
- Soporte de disparadores multiples: algunos LoRAs aceptan combinaciones de disparadores (vrtlxx, vrtlyy) y el disparador "vrtlMain" combina todos los disparadores disponibles.
- Compatibilidad con el ecosistema diffusers para carga y aplicacion estandarizada de adaptadores.
- Funcionamiento con el modelo base Z-Image y Z-Image-Turbo, incluyendo inferencia en pocos pasos (9 pasos en los ejemplos).
- Control de generacion mediante prompts detallados que describen vestimenta, encuadre, iluminacion y fondo.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, ya que no aplican a un modelo de difusion.

## Casos de uso

- Generacion de retratos personalizados: usar el disparador "vrtlNombre" en el prompt para generar retratos de una persona concreta con control sobre encuadre, vestimenta y fondo, aprovechando la fidelidad de identidad que proporciona el LoRA.
- Creacion de contenido editorial y de entretenimiento: generar imagenes de figuras publicas para ilustraciones, articulos o proyectos creativos, con la advertencia legal correspondiente sobre derechos de imagen.
- Prototipado de personajes en produccion audiovisual: usar los LoRAs como referencia visual rapida para casting o diseno de personajes antes de producir material final.
- Investigacion en generacion de imagenes personalizadas: estudiar el efecto de LoRAs en la fidelidad de identidad y en la calidad de generacion con modelos de difusion modernos.
- Pruebas de pipelines de diffusers: validar la integracion de adaptadores LoRA en flujos de trabajo de generacion text-to-image con el modelo base Z-Image.
- Generacion de avatares y material de marketing: crear imagenes consistentes de una persona en distintos escenarios gracias a la combinacion de disparadores y prompts detallados.
- Experimentacion con inferencia de pocos pasos: aprovechar Z-Image-Turbo con 9 pasos y CFG 1 para generar imagenes rapidamente en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Z-Image y de la cuantizacion utilizada. Los ejemplos de la model card usan ZI Turbo Q8, lo que sugiere que el modelo base cuantizado a 8 bits es viable en GPUs de consumo.
- GPU recomendadas: no disponible. El modelo base Z-Image no especifica requisitos en la informacion proporcionada.
- Cabe en consumer GPU: probablemente si, segun el uso de cuantizacion Q8 en los ejemplos, pero no se dispone de datos concretos de VRAM.
- Opciones de despliegue: diffusers (libreria principal), con soporte para cargar adaptadores LoRA sobre el modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponible. Los ejemplos usan 9 pasos con CFG 1, lo que indica inferencia rapida, pero no se proporcionan tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Lora (nphSi) | Coleccion de LoRAs sobre Z-Image | no disponible | no aplica | Apache 2.0 | Hugging Face |
| Tongyi-MAI/Z-Image | Modelo base text-to-image | no disponible | no aplica | no disponible | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo | Modelo base text-to-image (variante rapida) | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de informacion suficiente para comparar con otros modelos de difusion o colecciones de LoRAs similares.

## Limitaciones y advertencias

- Los LoRAs estan disenados para personas reales (celebridades), lo que plantea riesgos legales y eticos relacionados con derechos de imagen, privacidad y uso indebido (deepfakes).
- La model card advierte que las etiquetas genericas como "woman" o "1girl" no funcionan; es obligatorio usar el disparador "vrtl" con el nombre completo del LoRA.
- Para nombres confusos (por ejemplo, "Alex Jones") es necesario anadir el genero en el prompt.
- Si el conocimiento interno del modelo base sobre una persona es malo, censurado o confuso (por ejemplo, "Sandy Cheeks" o "Kate Middleton"), se recomienda eliminar el nombre del prompt.
- Con LoRAs de disparadores multiples, no se debe usar el nombre real del personaje, solo los disparadores o combinaciones; "vrtlMain" combina todos los disparadores.
- El repositorio tiene un tamano de 130,9 GB, lo que implica requisitos de almacenamiento considerables para descargar la coleccion completa.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion (no aplica a difusion) ni limitaciones de idioma.
- La licencia Apache 2.0 permite uso comercial, pero el uso de imagenes de personas reales puede estar sujeto a derechos de imagen independientes de la licencia del software.
- No se proporcionan garantias sobre la calidad o fidelidad de cada LoRA individual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nphSi/Z-Image-Lora
- Indice de LoRAs con descarga directa, previsualizacion e informacion: https://huggingface.co/spaces/nphSi/Lookalike-LoRA-Index
- Discusiones y feedback de la comunidad: https://huggingface.co/nphSi/Z-Image-Lora/discussions
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
