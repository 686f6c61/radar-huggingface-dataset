# occ-ai/OCC-4B-MLX-4bit

## Resumen

OCC-4B-MLX-4bit es la variante cuantizada a 4 bits en formato MLX de OCC-4B, un modelo multimodal de tipo image-text-to-text desarrollado por occ-ai. Se trata de un fine-tune de Qwen3.5-4B orientado a tareas de asistente multi-turno y uso de herramientas, que acepta entradas de texto e imagen y genera texto. La arquitectura subyacente es la de Qwen3.5, un transformer con componente de vision, y cuenta con 4.539.265.536 parametros totales segun los safetensors del repositorio.

La relevancia de esta publicacion radica en su empaquetado especifico para el ecosistema MLX de Apple Silicon: el modelo de lenguaje se almacena con cuantizacion afin a 4 bits y tamano de grupo 64, mientras que el codificador de vision se mantiene en BF16. El repositorio completo ocupa 3,03 GB en pesos, lo que lo hace viable en equipos con memoria unificada moderada. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

El modelo esta pensado para despliegues locales en Mac mediante mlx-vlm 0.8.3 o superior, con servidor compatible con la API de OpenAI. Dispone de modo instruct por defecto y de un modo de razonamiento opcional activable mediante plantilla de chat, cuyos resultados se devuelven en el campo `reasoning_content`. La informacion publica disponible sobre datos de entrenamiento, benchmarks e idiomas es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B fine-tune) con codificador de vision |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (afin, group size 64) en el LLM; vision encoder en BF16. Variantes MLX disponibles: BF16, 8-bit, 6-bit, 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

OCC-4B se construye como un fine-tune de Qwen3.5-4B, por lo que hereda la arquitectura transformer de dicho modelo base, con un codificador de vision que procesa imagenes y las proyecta al espacio del modelo de lenguaje. La variante aqui descrita aplica cuantizacion afin de 4 bits con tamano de grupo 64 exclusivamente al modelo de lenguaje, manteniendo el codificador visual en BF16 para preservar la calidad de la representacion de imagen.

El modelo esta especializado mediante fine-tuning en tareas de asistente multi-turno y uso de herramientas. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas adicionales mas alla de la cuantizacion MLX y del modo de razonamiento opcional expuesto a traves de la plantilla de chat.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y respuesta en texto (image-text-to-text).
- Uso de herramientas y function calling, segun la descripcion del fine-tune.
- Modo de razonamiento opcional activable con `enable_thinking`, con la salida de razonamiento en `reasoning_content`.
- Modo instruct por defecto en la plantilla de chat.
- Soporte de peticiones solo texto pasando una cadena como contenido del mensaje de usuario.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede servirse con mlx-vlm en Apple Silicon y gestionar dialogos multi-turno con contexto de imagen, adecuado para prototipos y uso personal sin depender de la nube.
- Analisis de imagenes en flujos de trabajo de escritorio: mediante la API compatible con OpenAI en el puerto 8080, se pueden enviar imagenes codificadas en base64 y obtener descripciones o respuestas, util para herramientas de accesibilidad o catalogacion.
- Automatizacion con tool calling: al estar especializado en uso de herramientas, puede integrarse en agentes que invoquen funciones externas para consultas, calculos o recuperacion de datos.
- Razonamiento multi-paso: activando el modo de razonamiento se obtiene una traza en `reasoning_content`, aprovechable en tareas que requieren descomposicion de problemas antes de responder.
- Despliegue en entornos con memoria limitada: la variante de 4 bits (3,03 GB) permite ejecutar el modelo en equipos donde las versiones BF16 (9,08 GB) no cabrian.
- Evaluacion e investigacion de modelos multimodales pequenos: su tamano y licencia permisiva lo hacen util para experimentar con cuantizacion MLX y comparar variantes de precision.
- Generacion de descripciones de imagen por lotes: mediante `mlx_vlm.generate` desde linea de comandos se pueden procesar imagenes una a una en pipelines sencillos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 3 GB para los pesos en 4 bits; el repo completo ocupa 3,03 GB. La variante BF16 requiere 9,08 GB, la de 8 bits 5,14 GB y la de 6 bits 4,09 GB.
- Hardware objetivo: Apple Silicon (MLX). No se indica soporte para GPU NVIDIA en esta variante.
- Cabe en equipos consumer con memoria unificada: la version de 4 bits es viable en Mac con 8 GB o mas de memoria unificada, aunque el margen dependera del contexto y de la carga del codificador de vision.
- Despliegue: mlx-vlm 0.8.3 o superior, con `mlx_vlm.server` para API compatible con OpenAI o `mlx_vlm.generate` para inferencia por linea de comandos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCC-4B-MLX-4bit | 4.539.265.536 | no disponible | Texto + imagen | Apache 2.0 | Hugging Face (MLX) |
| OCC-4B (base) | 4.539.265.536 | no disponible | Texto + imagen | Apache 2.0 | Hugging Face |
| OCC-4B-MLX-bf16 | 4.539.265.536 | no disponible | Texto + imagen | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas de otros desarrolladores no esta disponible en la informacion proporcionada. Las variantes del propio OCC-4B (BF16, 8-bit, 6-bit, 4-bit) difieren principalmente en precision y tamano de pesos.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al ser un fine-tune de Qwen3.5-4B, podria heredar sesgos del modelo base, pero no hay datos que lo confirmen.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- Longitud de contexto no especificada, lo que dificulta planificar cargas con contextos largos.
- Idiomas soportados no documentados; el rendimiento fuera del ingles es incierto.
- La cuantizacion a 4 bits puede degradar la calidad frente a BF16 en tareas sensibles; se recomienda validar en el caso de uso concreto.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B del que deriva.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- Requiere mlx-vlm 0.8.3 o superior y esta orientado a Apple Silicon; no se indica compatibilidad con otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/occ-ai/OCC-4B-MLX-4bit
- Modelo base: https://huggingface.co/occ-ai/OCC-4B
- Variante BF16: https://huggingface.co/occ-ai/OCC-4B-MLX-bf16
- Variante 8-bit: https://huggingface.co/occ-ai/OCC-4B-MLX-8bit
- Variante 6-bit: https://huggingface.co/occ-ai/OCC-4B-MLX-6bit
- Informe tecnico: https://github.com/optimal-cognitive-core/OCC/blob/main/OCC_Technical_Report.pdf
- Repositorio GitHub: https://github.com/optimal-cognitive-core/OCC
- Libreria mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
