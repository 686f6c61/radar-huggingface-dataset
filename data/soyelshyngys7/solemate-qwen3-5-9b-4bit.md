# soyelshyngys7/solemate-qwen3.5-9b-4bit

## Resumen

SoleMate Qwen3.5-9B 4-bit es un checkpoint de inferencia en formato MLX derivado de Qwen3.5-9B, el modelo multimodal de la familia Qwen. El repositorio, publicado por el usuario soyelshyngys7, no contiene un modelo entrenado desde cero, sino un espejo verificado de la conversion 4-bit realizada por la comunidad MLX, fijada en la revision `8b2b98c00a6b4d291155e4890773ca8f769aee53` para garantizar reproducibilidad. El autor original del modelo es Qwen; este repositorio solo empaqueta y documenta la procedencia.

El checkpoint se presenta como la base sobre la que se construye SoleMate, un sistema de recomendacion conversacional de zapatillas de running. La relevancia de este repositorio radica en que expone publicamente la base exacta (con hashes y revision) sobre la que se entrena un adaptador LoRA experimental, lo que facilita la auditoria y la replicacion. El pipeline declarado es image-text-to-text, lo que indica que el modelo subyacente acepta entradas de imagen y texto.

El modelo cuenta con 9.409.813.744 parametros totales y un repositorio de 6,0 GB en cuantizacion de 4 bits, lo que lo hace viable en hardware Apple Silicon. La licencia es Apache 2.0. No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; familia Qwen3.5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Qwen3.5-9B mas alla de su pertenencia a la familia Qwen3.5 y de su pipeline image-text-to-text, que implica capacidad de procesamiento conjunto de imagen y texto. El repositorio es una conversion a MLX en 4 bits realizada por la comunidad MLX a partir del checkpoint original de Qwen, sin modificaciones posteriores por parte del autor de este repositorio.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.) en la informacion disponible. El unico detalle de entrenamiento documentado es ajeno al modelo base: el proyecto SoleMate entrena un adaptador LoRA experimental (repositorio `solemate-intake-lora`) sobre este checkpoint congelado.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el uso previsto en el sistema SoleMate.
- Procesamiento de entradas image-text-to-text (pipeline declarado en la model card).
- Razonamiento y respuesta en dominios de recomendacion y dialogo, segun el caso de uso documentado.
- Capacidad de servir como base para fine-tuning mediante LoRA, tal como demuestra el adaptador experimental del mismo autor.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion.

## Casos de uso

- Recomendacion conversacional de productos: el modelo sirve como base para un asistente que mantiene un estado de dialogo (el proyecto SoleMate usa un reductor de estado en Python) y formula recomendaciones de zapatillas a partir de preferencias del usuario.
- Fine-tuning con LoRA para dominios verticales: al ser un checkpoint congelado y verificado, es adecuado como punto de partida reproducible para adaptadores especificos, como el LoRA de intake del propio autor.
- Prototipado en Apple Silicon: gracias a la cuantizacion 4-bit MLX y a los 6 GB de repositorio, permite ejecutar un modelo de 9B en portatiles y equipos de sobremesa con chip Apple, usando `mlx-vlm`.
- Asistencia multimodal en tienda: el pipeline image-text-to-text permite, en principio, analizar imagenes de producto junto a texto para responder consultas, aunque la model card no detalla el rendimiento en esta tarea.
- Investigacion sobre procedencia y auditoria de modelos: el repositorio incluye inventario de hashes y revision fijada, lo que lo hace util como ejemplo de practicas de trazabilidad en publicaciones de checkpoints derivados.
- Evaluacion comparativa de cuantizaciones: sirve para medir la degradacion de calidad de la conversion 4-bit MLX frente al checkpoint original de Qwen, usando el conjunto de evaluaciones publicado por el autor.
- Despliegue de demos interactivas: el enlace a un Space de demostracion indica su uso para prototipos de interfaz conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor enlaza un dataset de evaluaciones (`solemate-evaluations`), pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM unificada estimada: aproximadamente 6 GB para los pesos en 4-bit, mas overhead de activaciones y KV cache.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y superiores) mediante la libreria MLX y `mlx-vlm==0.7.12`.
- GPU NVIDIA: no es el objetivo del formato MLX; para CUDA seria necesario usar el checkpoint original o una conversion GGUF/AWQ, no disponible en este repositorio.
- Cabe en GPU de consumo con memoria suficiente (8 GB o mas) solo si se dispone de una ruta de conversion a otro runtime; en el formato actual esta pensado para memoria unificada de Apple.
- Opciones de despliegue: `mlx-vlm` (documentado), integracion en aplicaciones MLX propias. vLLM, llama.cpp, Ollama y TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoleMate Qwen3.5-9B 4-bit (este) | 9,41 B | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-9B (base) | 9 B (aprox.) | no disponible | completa | Apache 2.0 | Hugging Face |
| mlx-community/Qwen3.5-9B-4bit | 9 B (aprox.) | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion no proporciona datos de rendimiento ni de contexto que permitan contrastar con familias alternativas. No disponible para modelos de otras familias.

## Limitaciones y advertencias

- El repositorio no es un modelo original: es un espejo de una conversion de terceros; cualquier problema de la conversion 4-bit afecta a este checkpoint.
- No se documentan sesgos conocidos, pero al no haber informacion sobre datos de entrenamiento ni evaluaciones de sesgo, no pueden descartarse.
- Riesgo de alucinacion inherente a los modelos generativos; en el caso de recomendaciones de producto, el autor mitiga con catalogo exacto y recuperacion de evidencia, lo que sugiere que la base por si sola no es fiable para recomendaciones sin verificacion.
- Sin informacion sobre idiomas soportados: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del ingles.
- Sin informacion sobre longitud de contexto: no se puede planificar su uso en conversaciones o documentos largos sin verificacion empirica.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint ni sobre la conversion; conviene revisar la licencia y model card del modelo base Qwen3.5-9B.
- El adaptador LoRA del proyecto SoleMate se describe como experimental y se aloja en un repositorio separado; no forma parte de este checkpoint.
- El proyecto SoleMate completo incluye componentes privados (reductor de estado, catalogo, recuperacion), por lo que este repositorio no reproduce el sistema de recomendacion en su totalidad.
- Formato MLX: no es directamente desplegable en infraestructura CUDA sin conversion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/soyelshyngys7/solemate-qwen3.5-9b-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Conversion MLX de la comunidad (revision fijada): https://huggingface.co/mlx-community/Qwen3.5-9B-4bit/tree/8b2b98c00a6b4d291155e4890773ca8f769aee53
- Demo SoleMate: https://huggingface.co/spaces/soyelshyngys7/solemate
- Pesos LoRA experimentales: https://huggingface.co/soyelshyngys7/solemate-intake-lora
- Resultados de evaluacion: https://huggingface.co/datasets/soyelshyngys7/solemate-evaluations
