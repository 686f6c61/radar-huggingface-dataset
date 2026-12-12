# TenStrip/10Eros-Max

## Resumen

10Eros-Max es un modelo de generación de vídeo a partir de texto e imagen desarrollado por el usuario TenStrip y publicado en Hugging Face. Se trata de un fine-tune y merge del modelo base MiniMaxAI/MiniMax-H3, un modelo de difusión para vídeo de MiniMax. El autor lo describe como un "shifted base H3" con cambios de forma, componentes turbo y datos procedentes de su propio tune Sulphur3, manteniendo parte de las capacidades y funciones del modelo base.

El modelo está orientado a la generación de vídeo con referencias visuales: acepta múltiples imágenes de referencia o pares de primer y último fotograma, con la opción de incorporar audio de referencia para el timbre vocal. La model card menciona explícitamente que permite generar anatomía y movimientos NSFW, lo que condiciona su uso a entornos con control de contenido.

El repositorio es de gran tamaño (1144,2 GB), lo que refleja la naturaleza pesada de los pesos de difusión para vídeo. La licencia es la MiniMax-H3 Community License Agreement, heredada del modelo base, con posibles restricciones para uso comercial. El modelo acumula 1244 likes pese a tener 0 descargas, lo que sugiere interés de la comunidad por sus resultados más que por su despliegue directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (base MiniMax-H3), con proyecciones Omni adaln y cabezales pdd; variantes híbridas fl2va |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | Versiones Int8 publicadas por un tercero (cicalooo/10Eros-Max-h3-int8-convrot); el repo principal en precisión original |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | no disponible (repo de 1144,2 GB; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo parte de MiniMax-H3, un modelo de difusión para vídeo. Según la model card, la base es un modelo fl2va (primer-último fotograma a vídeo con audio) con el timestep Fast Omni, posteriormente "refolded" para permitir una hibridación completa de modos en lugar de una hibridación parcial sin timestep. Sobre esa base se aplican merges de LoRAs preentrenados y convertidos a versiones solo MLP, fusionados con un límite de magnitud (magnitude cap), dejando intactas la atención y la referencia del modelo base. La idea declarada es aislar el merge en los datos del lado Gate de la MLP para conservar el comportamiento del modelo base y añadir datos nuevos que se activen con prompts correctos.

El entrenamiento y la composición de datos no se detallan con cifras: la model card habla de combinaciones de betas (beta5, beta7 y Sulphur3), grafts agrupados por conceptos y merges de consenso a partir de más de 20 LoRAs, sin especificar número de tokens, pasos ni dataset. Se incluyen componentes turbo (delta fusionado) que permiten reducir pasos de muestreo a 6-12, y el autor menciona una variante "raw" no turbo para usar con otros turbos externos. No se documentan fases de RLHF ni DPO, algo esperable en un modelo de difusión de vídeo.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación conjunta de imagen y texto a vídeo (image-text-to-video).
- Entrada de múltiples imágenes de referencia.
- Entrada de par primer y último fotograma para interpolación temporal.
- Referencia de audio opcional para el timbre vocal.
- Generación de audio asociada al vídeo (la card menciona audio en turbo y no turbo).
- Muestreo turbo con 6-12 pasos y variantes de 4 pasos mediante LoRAs adicionales.
- Compatibilidad con LoRAs de refuerzo de movimiento publicadas por el mismo autor (colección MMH3_Sulphur3Eros_Loras).
- Capacidad declarada de generar anatomía y movimientos NSFW.

## Casos de uso

- Creación de vídeo publicitario con referencias de producto: se pueden pasar varias imágenes del producto y generar tomas coherentes con el estilo, usando los modos de referencia múltiple del modelo.
- Interpolación de fotogramas para animación: con el modo primer-último fotograma se generan transiciones suaves entre dos imágenes clave, útil en storyboards y previsualización.
- Doblaje y sincronización vocal: la referencia de audio permite condicionar el timbre vocal en la generación, aplicable a prototipos de vídeo con locución.
- Iteración rápida de conceptos creativos: los pasos turbo (6-12) y las configuraciones de muestreo documentadas permiten ciclos de prueba cortos en estudios pequeños.
- Generación de vídeo vertical para redes sociales a partir de una sola imagen: el modo image-to-video con una primera imagen encaja en flujos de contenido para móvil.
- Investigación en modelos de difusión de vídeo: al ser un merge documentado con estrategias de grafting y LoRA, sirve como caso de estudio para quienes investigan técnicas de fusión de pesos en difusión.
- Prototipado de escenas con audio: la generación conjunta de vídeo y audio permite validar ritmo y tono antes de una producción final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 1144,2 GB, por lo que el almacenamiento necesario es de al menos ese tamaño para los pesos completos.
- VRAM estimada para inferencia: no disponible con cifras concretas; por el tamaño del repo, no cabe en GPUs de consumo en precisión original.
- GPU recomendadas: no disponible de forma oficial; por escala, se requiere hardware de clase profesional (A100/H100 o superior) para los pesos completos.
- Versiones Int8 publicadas por un tercero (cicalooo/10Eros-Max-h3-int8-convrot) reducen requisitos, pero no se documentan cifras de VRAM.
- Opciones de despliegue: no se documentan en la model card; se mencionan flujos de trabajo (workflows) de ComfyUI en el repositorio del autor LokkenJP/TenEros_Max_optimized_learned.
- Latencia y throughput: no disponibles; se documentan pasos de muestreo (4-12 según configuración) pero no tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| 10Eros-Max | no disponible | no aplica | MiniMax-H3 Community License | Hugging Face (TenStrip/10Eros-Max) |
| MiniMax-H3 (base) | no disponible | no aplica | MiniMax-H3 Community License | Hugging Face (MiniMaxAI/MiniMax-H3) |
| Sulphur3 (tune del mismo autor) | no disponible | no aplica | no disponible | Referenciado en la model card |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo genera contenido NSFW de forma declarada; requiere filtros y control de acceso en producción.
- La model card advierte de "flickering" en el fondo y en el latente en flujos de una sola pasada sin muestreo refinado; se recomienda una pasada de upscale espacial 3D o muestreo en dos pasadas.
- Las versiones beta_3, beta_4 y beta_6 se describen como corruptas o a evitar; solo beta_5 y v1.0 se presentan como funcionales.
- Los LoRAs normales de H3 a alto rank en atención funcionan mal y degradan la imagen; hay que usar los LoRAs downrankeados del autor.
- Con referencia activa, el autor indica no usar caché ni spectrum por pérdida de precisión.
- El audio en versiones turbo es de menor calidad que en las no turbo.
- Licencia heredada MiniMax-H3 Community License Agreement: revisar restricciones de uso comercial antes de desplegar.
- No hay información sobre sesgos, idiomas soportados ni evaluación de alucinación (no aplica en el sentido textual, pero sí en fidelidad a la referencia).
- El tamaño del repo (1144,2 GB) y la ausencia de especificaciones de VRAM hacen inviable el despliegue en hardware de consumo sin cuantización de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TenStrip/10Eros-Max
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Workflow: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned/tree/main/SampleWorkFlowTwoPassOptimized
- LoRAs de refuerzo de movimiento: https://huggingface.co/TenStrip/MMH3_Sulphur3Eros_Loras-MLP-energy-patches
- Versión Int8 de terceros: https://huggingface.co/cicalooo/10Eros-Max-h3-int8-convrot
