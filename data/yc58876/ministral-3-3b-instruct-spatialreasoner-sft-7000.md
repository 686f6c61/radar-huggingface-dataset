# YC58876/Ministral-3-3B-Instruct-SpatialReasoner-SFT-7000

## Resumen

Ministral-3-3B-Instruct-SpatialReasoner-SFT-7000 es un checkpoint de ajuste fino supervisado (SFT) del modelo multimodal Ministral 3 3B Instruct 2512 BF16 de Mistral AI, publicado por el usuario YC58876 en Hugging Face. El modelo parte de una arquitectura Mistral 3 de tipo transformer multimodal (image-text-to-text) con 4.251.743.232 parámetros en los pesos completos según los metadatos del Hub, y se ha especializado en razonamiento espacial mediante el recetario SpatialReasoner SFT y el conjunto de datos SpatialReasonerTrain-SFT.

El checkpoint corresponde al paso 7.000 del optimizador, es decir, se trata de la etapa SFT previa a cualquier fase de GRPO (refuerzo con recompensa). Los pesos se guardan en FP32, lo que explica el tamaño del repositorio (64,8 GB), e incluyen el estado del optimizador y de FSDP para poder reanudar el entrenamiento original. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia radica en que ejemplifica el ecosistema de ajustes finos comunitarios sobre modelos pequeños multimodales de Mistral, orientados a tareas de percepción y razonamiento espacial. Al estar construido sobre un modelo de 3B, es candidato a despliegues en hardware modesto, aunque la información pública disponible sobre el checkpoint es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral 3 (image-text-to-text) |
| Parametros totales | 4.251.743.232 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en FP32; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP32), más estado de optimizador y FSDP |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ministral 3 3B Instruct 2512 BF16 de Mistral AI, un transformer multimodal capaz de procesar entradas de imagen y texto y generar texto (pipeline image-text-to-text). El ajuste fino se realizó con el recetario SpatialReasoner SFT sobre el dataset SpatialReasonerTrain-SFT (ccvl/SpatialReasonerTrain-SFT), con el objetivo de especializar al modelo en razonamiento espacial.

El checkpoint corresponde al paso 7.000 del optimizador y se guarda en FP32, incluyendo el estado del optimizador y de FSDP para reanudar el entrenamiento. Es la etapa SFT, antes de GRPO. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas como RLHF o DPO en fases posteriores.

## Capacidades

- Generación de texto multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento espacial: especialización principal del ajuste fino, orientada a tareas de percepción y razonamiento sobre relaciones espaciales en imágenes.
- Conversación multi-turno: el tag "conversational" indica soporte para diálogo.
- Capacidades heredadas del modelo base Ministral 3 3B Instruct: generación de texto, razonamiento y código (no detalladas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Razonamiento espacial sobre imágenes: el modelo puede analizar fotografías o diagramas para responder preguntas sobre posiciones relativas, distancias y relaciones entre objetos, gracias a su ajuste específico con SpatialReasonerTrain-SFT.
- Asistentes visuales para robótica: integrado en pipelines de percepción, puede interpretar escenas y describir la disposición espacial de objetos para planificación de manipulación.
- Análisis de planos y mapas: útil para tareas de interpretación de esquemas, planos arquitectónicos o mapas donde se requiere comprender relaciones espaciales.
- Accesibilidad visual: generación de descripciones espaciales detalladas de imágenes para usuarios con discapacidad visual.
- Educación y tutoría: resolución de problemas visuales de geometría o física que impliquen razonamiento espacial.
- Investigación en visión-lenguaje: punto de partida para experimentos de SFT y GRPO en tareas de razonamiento espacial, dado que el checkpoint incluye estado de entrenamiento reanudable.
- Prototipado en hardware modesto: al ser un modelo de 3B, puede desplegarse en GPU de consumo para pruebas de concepto de aplicaciones multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en FP32 ocupa aproximadamente 64,8 GB (incluyendo estado de optimizador y FSDP), por lo que la inferencia en FP32 requiere del orden de 17 GB solo para pesos (4,25B parámetros × 4 bytes), más overhead de activaciones y KV cache. En BF16/FP16 se reduciría a unos 8,5 GB de pesos.
- GPU recomendadas: el modelo base de 3B es apto para GPUs de consumo; para el checkpoint en FP32 se recomienda A100 80GB o H100 para carga completa, o bien conversión a BF16/FP16 para RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo: sí, tras conversión a BF16/FP16 o cuantización, en GPUs con 12-24 GB de VRAM (RTX 3060 12GB, RTX 4070, RTX 4090).
- Opciones de despliegue: Transformers con `AutoProcessor` y `Mistral3ForConditionalGeneration` (según la model card). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ministral-3-3B-Instruct-SpatialReasoner-SFT-7000 | 4,25B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Ministral 3 3B Instruct 2512 BF16 (base) | 3B (según nombre) | No disponible | Apache 2.0 | Hugging Face (Mistral AI) |
| Otros modelos de razonamiento espacial de ~3B | No disponible | No disponible | No disponible | No disponible |

El modelo base de Mistral AI es el único comparable directo identificable en la información proporcionada; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al heredar de Ministral 3 3B, es probable que presente sesgos similares a los de modelos entrenados con datos web, pero no se documentan.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos de 3B suelen tener mayor propensión a errores factuales que modelos mayores.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Mistral AI.
- Caveats para producción: el checkpoint está en FP32 e incluye estado de optimizador y FSDP, lo que infla el tamaño del repositorio (64,8 GB) y requiere conversión antes de un despliegue eficiente. Es un checkpoint intermedio de SFT (paso 7.000), no una versión final tras GRPO. No hay descargas ni likes registrados, lo que sugiere que no ha sido validado por la comunidad. No se han publicado benchmarks ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/YC58876/Ministral-3-3B-Instruct-SpatialReasoner-SFT-7000
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/ccvl/SpatialReasonerTrain-SFT
