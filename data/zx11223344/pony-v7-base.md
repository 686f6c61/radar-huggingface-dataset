# zx11223344/pony-v7-base

## Resumen

Pony V7 Base es un modelo de generación de imágenes text-to-image desarrollado por zx11223344 (vinculado al proyecto Pony / Purplesmart AI) y publicado en Hugging Face. Está construido sobre la arquitectura AuraFlow, un transformer de difusión de tipo flow-matching, y se distribuye a través de la librería diffusers con la clase `AuraFlowPipeline`. El modelo está especializado en la generación de personajes de ficción con una amplia variedad de estilos y especies (humanoides, antropomórficos, ferales y otros), y admite tanto prompts en lenguaje natural como etiquetas.

El modelo cuenta con aproximadamente 6.858 millones de parámetros (6,86 B) según los pesos en safetensors, y el repositorio ocupa 60,8 GB, lo que refleja la inclusión de múltiples formatos (safetensors, GGUF, LoRA, workflows de ComfyUI). Está entrenado sobre unos 10 millones de imágenes seleccionadas por ranking estético a partir de un superconjunto de más de 30 millones, con una proporción aproximada 1:1 entre datasets de anime/cartoon/furry/pony y 1:1 entre las clasificaciones safe/questionable/explicit.

Su relevancia actual radica en que es la iteración V7 de la familia Pony, con mejoras notables frente a V6 en comprensión de prompts (especialmente información espacial y múltiples personajes), soporte de fondos, realismo y resolución de hasta 1536x1536 píxeles. La licencia es propietaria (pony-license), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AuraFlow (transformer de difusion, flow-matching) |
| Parametros totales | 6.858.605.568 (~6,86 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; resolucion de 768 a 1536 px) |
| Tipos de cuantizacion | GGUF (Q8_0 recomendado por el autor); safetensors en precision completa |
| Idiomas soportados | no disponible (prompts en lenguaje natural, principalmente ingles) |
| Licencia | pony-license (propietaria, license:other) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en AuraFlow, una arquitectura de difusión de tipo transformer con flow-matching desarrollada por FAL.ai, integrada en diffusers mediante `AuraFlowPipeline`. No es un modelo autorregresivo ni un UNet clásico: emplea un transformer de difusión que procesa las representaciones latentes junto con las condiciones de texto. El autor no detalla en la model card el número exacto de capas, dimensión oculta ni configuración del text encoder, por lo que esos datos figuran como no disponibles.

El entrenamiento se realizó sobre aproximadamente 10 millones de imágenes estéticamente clasificadas y seleccionadas de un superconjunto de más de 30 millones. La composición mantiene una proporción aproximada 1:1 entre datasets de anime/cartoon/furry/pony y 1:1 entre las clasificaciones safe/questionable/explicit. El 100 % de las imágenes fueron etiquetadas y captionadas con descripciones detalladas de alta calidad, y se usaron tanto captions como tags durante el entrenamiento. Se eliminaron nombres de artistas y se filtró el material según el programa opt-in/opt-out del proyecto, además de filtrar contenido explícito inapropiado. No se especifica en la información disponible si hubo fases de RLHF o DPO, algo poco habitual en modelos de difusión.

## Capacidades

- Generación de imágenes text-to-image con soporte de resoluciones entre 768 y 1536 píxeles.
- Generación de personajes de ficción de múltiples especies: humanoides, antropomórficos (anthro), ferales y otros.
- Reconocimiento de numerosos personajes y franquicias populares y poco conocidas, con el patrón de prompt `<species> <gender> <name> from <source>`.
- Comprensión combinada de lenguaje natural y etiquetas (tags); admite prompts descriptivos y refuerzo mediante tags.
- Mejor comprensión de información espacial y de escenas con múltiples personajes respecto a V6.
- Generación de fondos y de escenas con personaje más fondo.
- Soporte de realismo out-of-the-box y de imágenes muy oscuras o muy claras.
- Soporte de etiquetas especiales (`score_X`, `style_cluster_x`, `source_X`), aunque con rendimiento más débil que en V6.
- Compatibilidad con LoRA (entrenamiento mediante SimpleTuner) y con workflows de ComfyUI, incluidos nodos personalizados (PonyNoise).
- No soporta generación de texto; la capacidad de renderizar texto está degradada respecto a AuraFlow base.

## Casos de uso

- Generación de personajes para videojuegos y narrativa interactiva: el modelo permite crear retratos y escenas de personajes antropomórficos o humanoides a partir de descripciones en lenguaje natural, con reconocimiento de nombres y franquicias, lo que agiliza la producción de assets conceptuales.
- Creación de ilustraciones para plataformas de personajes conversacionales: integrado en un backend de generación de imágenes (como el propio Fictional), permite ilustrar avatares y escenas coherentes con la personalidad y el contexto del personaje.
- Producción de arte conceptual y storyboards: con soporte de resoluciones de hasta 1536x1536 y control de estilo mediante lenguaje natural y tags, resulta adecuado para iterar rápidamente sobre composiciones y variaciones de escena.
- Generación de fondos y escenarios: la mejora en soporte de fondos respecto a V6 permite crear entornos completos o combinar personaje y fondo en una sola generación, útil para ilustración editorial y portadas.
- Personalización mediante LoRA: artistas y estudios pueden entrenar LoRA con SimpleTuner para adaptar el estilo o personajes concretos, desplegando después los pesos en ComfyUI con los workflows incluidos.
- Despliegue en entornos con VRAM limitada: la disponibilidad de pesos GGUF (Q8_0 recomendado) permite ejecutar el modelo en GPUs de consumo mediante ComfyUI u otros runners compatibles con GGUF, reduciendo el requisito de memoria frente a los safetensors completos.
- Exploración de estilos y estética: la mezcla de datasets anime/cartoon/furry/pony y el uso de etiquetas de estilo (`style_cluster_x`) permiten generar variaciones estilísticas amplias para experimentación creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe mejoras cualitativas frente a V6 (comprensión de prompts, fondos, realismo, resolución), sin métricas cuantitativas como FID, CLIP score u otras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~6,86 B de parámetros, los pesos en precisión completa (fp16/bf16) rondan los 13-14 GB; la versión GGUF Q8_0 reduce el requisito y el autor la recomienda como mejor equilibrio calidad/tamaño.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, se requiere al menos una GPU con 16 GB o más para safetensors en fp16; las variantes GGUF permiten bajar el umbral.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; la existencia de GGUF y de workflows de ComfyUI sugiere compatibilidad con GPUs de consumo de gama alta, pero no se aportan cifras concretas.
- Opciones de despliegue: diffusers (`AuraFlowPipeline`), ComfyUI (workflows estándar y GGUF incluidos, nodo PonyNoise), y runners compatibles con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pony V7 Base | ~6,86 B | 768-1536 px | pony-license (propietaria) | Hugging Face (diffusers, GGUF) |
| AuraFlow (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| Pony V6 | no disponible en la informacion | no disponible | pony-license | Hugging Face |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas. La comparación con AuraFlow base se limita a la arquitectura compartida y a la degradación de la generación de texto señalada por el autor; la comparación con V6 se basa en las mejoras cualitativas descritas en la model card.

## Limitaciones y advertencias

- El modelo no soporta generación de texto y su capacidad de renderizar texto está degradada respecto a AuraFlow base.
- Las etiquetas especiales, incluidas las de calidad (`score_X`), tienen un rendimiento mucho más débil que en V6; `score_9` no garantiza mejores resultados en algunos prompts. El autor anuncia una V7.1 para corregirlo.
- El prompting de V7 puede ser inconsistente según el propio autor.
- Los detalles pequeños y, en especial, los rostros pueden degradarse significativamente según el estilo.
- Riesgo de sesgos derivado del dataset: mezcla de anime/cartoon/furry/pony con proporciones fijas de clasificación safe/questionable/explicit, y filtrado de contenido explícito inapropiado y de nombres de artistas.
- Licencia propietaria (pony-license): es necesario revisar el archivo LICENSE antes de cualquier uso comercial; no es una licencia de código abierto.
- El modelo está orientado a personajes de ficción; no se documentan capacidades multilingües ni idiomas soportados.
- Riesgo de alucinación visual: al ser un modelo generativo, puede producir anatomía, texto o detalles inconsistentes, especialmente en resoluciones bajas o con pocos pasos de inferencia (el autor recomienda al menos 30 pasos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zx11223344/pony-v7-base
- Artículo del autor sobre el retraso de V7: https://civitai.com/articles/19986
- Plataforma Fictional (iOS): https://apps.apple.com/us/app/fictional/id6739802573
- Plataforma Fictional (Android): https://play.google.com/store/apps/details?id=ai.fictional.app
- Servidor de Discord: https://discord.gg/pYsdjMfu3q
- Colab de captioning: https://colab.research.google.com/drive/19PG-0ltob8EynxUZSwOdjMFmqyJ7ZOCB
- Runpod: https://runpod.io/?utm_source=purplesmartai
- Piclumen: https://www.piclumen.com/
- Repositorio de City96 (soporte GGUF): https://github.com/city96
- Documentación de diffusers: https://huggingface.co/docs/diffusers/en/index
