# oaica/oaica-35b-a3b

## Resumen

Oaica 35B A3B es un empaquetado propietario del modelo base Kwaipilot/KAT-Coder-V2.5-Dev, un modelo de código y tool calling de arquitectura Qwen3.6-35B-A3B MoE con licencia Apache-2.0. El autor, oaica, no modifica los pesos: los repaqueta en su formato de contenedor propietario `.oqm` para su motor de inferencia `oaica` (Rust/CUDA), con arranque independiente y sin dependencia de GGUF. El modelo base es un fine-tune de código de Kwaipilot/Kuaishou, con arquitectura MoE y 35B parámetros totales de los que aproximadamente 3B están activos por token.

La relevancia de esta ficha reside en que ilustra un caso de redistribución de pesos Apache-2.0 bajo una capa de empaquetado y motor propietarios (BizTransit Sdn Bhd), lo que introduce restricciones de licencia que conviene evaluar antes de usarlo en producción. El modelo declara 256k tokens de contexto nativo, ampliable a 1M mediante configuración de RoPE, y se ofrece en dos variantes de cuantización: bf16 completo (69,4 GB) y k4h (19,7 GB).

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado información sobre benchmarks ni sobre el pipeline de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen3.6-35B-A3B), con gated-deltanet segun tags |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | ~3B (segun sufijo A3B) |
| Longitud de contexto | 256k nativo (`max_position_embeddings`); 1M opcional via `OAICA_ROPE_YARN=1` |
| Tipos de cuantizacion | bf16 (por defecto), k4h (mezcla Q4_K/Q6_K) |
| Idiomas soportados | en, code |
| Licencia | biztransit-proprietary (pesos base Apache-2.0; contenedor y motor propietarios) |
| Formato de pesos | `.oqm` (contenedor propietario), `.pqm` (nombre heredado), safetensors bf16 en repo hermano `oaica-35b-a3b-vision-bf16` |

## Arquitectura y entrenamiento

El modelo base es Kwaipilot/KAT-Coder-V2.5-Dev, un modelo MoE de 35B parámetros totales y ~3B activos por token, construido sobre Qwen3.6-35B-A3B. La model card menciona el tag `gated-deltanet`, lo que sugiere el uso de capas de atención lineal de tipo gated delta net junto con atención estándar, aunque no se detalla la proporción ni la configuración exacta de capas. El autor declara "unmodified lineage (no fine-tune, no merge)": no hay fine-tuning ni fusión en esta variante, solo repaquetado de los pesos Apache-2.0 originales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. El tokenizador incluido es `apexneu_unified_48k_v5` (8.944.940 bytes), con un vocabulario de aproximadamente 48k tokens. La ventana de contexto nativa es de 256k tokens, y el autor indica que puede ampliarse a 1M mediante configuración de RoPE YaRN (`OAICA_ROPE_YARN=1 --max-seq 1048576 OAICA_KV_F16=1`), sin necesidad de cambiar de archivo de pesos.

## Capacidades

- Generación de código: el modelo base está orientado a tareas de programación (tags `code`).
- Tool calling / function calling: soportado según los tags del modelo.
- Razonamiento multi-paso y uso en agentes: el tag `tool-calling` y la existencia de variantes `malay-agents` sugieren soporte para flujos de agente.
- Contexto largo: 256k tokens nativos, ampliable a 1M con configuración.
- Multilingüe: declarado para inglés (`en`) y código (`code`); no se declara soporte de español ni de otros idiomas naturales.
- Visión: no en este repositorio; existe un repo hermano `oaica-35b-a3b-vision` y `oaica-35b-a3b-vision-bf16` con torre de visión.
- Modo thinking: no disponible en la información proporcionada.
- Audio: no disponible.

## Casos de uso

- Asistente de programación en IDE: el modelo puede completar y explicar código en inglés y en múltiples lenguajes de programación, con 256k tokens de contexto para incluir repositorios completos o archivos largos en el prompt.
- Automatización de revisión de código en CI/CD: gracias al soporte de tool calling, puede invocarse desde pipelines para analizar diffs, sugerir parches o ejecutar herramientas de análisis estático mediante function calling.
- Agentes de desarrollo multi-paso: con contexto de 256k y tool calling, es adecuado para tareas que requieren leer varios archivos, ejecutar comandos y razonar sobre los resultados en varios turnos.
- Generación de documentación técnica: el modelo puede resumir y documentar bases de código extensas aprovechando la ventana de contexto larga.
- Chat de soporte para desarrolladores: conversaciones multi-turno sobre APIs, errores y configuración, con capacidad de consultar documentación inyectada en el contexto.
- Despliegue en entornos con poca VRAM: la variante k4h (~18,4 GiB) permite ejecutar el modelo incluso sin GPU (`--gpu-mem 0`), lo que lo hace viable en estaciones de trabajo modestas o en CPU.
- Evaluación de modelos Apache-2.0 en formato propietario: útil para equipos que quieran comparar el rendimiento del motor `oaica` frente a vLLM o llama.cpp con los mismos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: bf16 requiere 64,6 GiB residentes en GPU de clase A100 (`--gpu-mem auto`), o descarga parcial con `--gpu-mem <GiB>`. La variante k4h ocupa ~18,4 GiB y puede ejecutarse con 0 VRAM (`--gpu-mem 0`).
- GPU recomendadas: A100 (80 GB) o superior para bf16 completo; cualquier GPU con ≥20 GB para k4h; también es posible ejecución en CPU con k4h.
- Cabe en GPU consumer: k4h (~18,4 GiB) cabe en RTX 4090 (24 GB) y en GPUs de 24 GB o más; bf16 no cabe en GPUs consumer.
- Opciones de despliegue: motor propietario `oaica_server` (Rust/CUDA) con variables `OAICA_OQM`, `OAICA_OQM_STANDALONE` y `OAICA_TOKENIZER`. Para safetensors bf16 con transformers, usar el repo hermano `oaica-35b-a3b-vision-bf16`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Oaica 35B A3B | 35B totales / ~3B activos | 256k (1M opcional) | biztransit-proprietary (base Apache-2.0) | `.oqm` / `.pqm` | Repaquetado de KAT-Coder-V2.5-Dev; motor propietario |
| Kwaipilot/KAT-Coder-V2.5-Dev | 35B totales / ~3B activos | no disponible | Apache-2.0 | safetensors | Modelo base original, sin capa propietaria |
| Qwen3.6-35B-A3B | 35B totales / ~3B activos | no disponible | Apache-2.0 | safetensors | Arquitectura subyacente del modelo base |

## Limitaciones y advertencias

- Licencia: aunque los pesos base son Apache-2.0, el contenedor `.oqm` y el motor `oaica` son propiedad de BizTransit Sdn Bhd y no están cubiertos por Apache-2.0. El uso comercial del paquete completo requiere revisar el archivo NOTICE y la licencia `biztransit-proprietary`.
- Idiomas: solo se declara inglés y código; no hay soporte declarado de español, lo que limita su uso en aplicaciones en castellano.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como modelo de código, puede generar APIs o funciones inexistentes.
- Contexto: el contexto de 1M requiere configuración adicional (`OAICA_ROPE_YARN=1`) y no está verificado en la información disponible.
- Despliegue: depende de un motor propietario (`oaica_server`); no se documenta compatibilidad con ecosistemas estándar como vLLM o llama.cpp para el formato `.oqm`.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oaica/oaica-35b-a3b
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Repo hermano con visión (bf16 safetensors): https://huggingface.co/oaica/oaica-35b-a3b-vision-bf16
- Repo hermano con visión: https://huggingface.co/oaica/oaica-35b-a3b-vision
- Repo hermano Malay CPT/SFT: https://huggingface.co/oaica/oaica-35b-a3b-malay
- Repo hermano Malay + coder: https://huggingface.co/oaica/oaica-35b-a3b-malay-coder
- Repo hermano Malay + agents: https://huggingface.co/oaica/oaica-35b-a3b-malay-agents
- Repo hermano Malay + vision: https://huggingface.co/oaica/oaica-35b-a3b-malay-vision
- Aviso de licencia: https://huggingface.co/oaica/oaica-35b-a3b/blob/main/NOTICE
