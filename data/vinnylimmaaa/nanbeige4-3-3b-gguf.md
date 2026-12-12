# Vinnylimmaaa/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la distribución en formato GGUF del modelo Nanbeige4.3-3B, desarrollado por Nanbeige y empaquetado por el usuario Vinnylimmaaa para su despliegue local con llama.cpp, Ollama y LM Studio. Se trata de un modelo de lenguaje de 3B parámetros (4.169.800.704 parámetros totales según los pesos safetensors del modelo base) orientado a generación de texto, razonamiento y uso como agente, con un contexto que alcanza los 524.288 tokens (512K) en el modelo original.

La relevancia de esta ficha radica en que el autor aplica técnicas de cuantización consciente de la sensibilidad (sensitivity-aware mixed precision) junto con QAD y RL-QAT sobre caché KV cuantizada, lo que permite obtener pesos de 2,60 GiB (Q4_K_M) y 3,47 GiB (Q6_K) con una degradación de calidad controlada. Esto hace viable ejecutar un modelo de contexto muy largo en GPUs de consumo de 8-16 GB, algo poco habitual en esta franja de tamaño.

El modelo soporta modo thinking con etiquetas think, tool calling en formato XML o JSON, y está entrenado para tareas agénticas multi-turno. Su licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales, y su reducido tamaño activo lo convierte en candidato para despliegues en el borde o en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `nanbeige` soportada en llama.cpp >= v0.4.0); detalles internos no disponibles |
| Parámetros totales | 4.169.800.704 (modelo base; 3B parámetros no-embedding según model card) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 524.288 tokens (512K) |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q4_K_M (GGUF); también existen FP8, INT8, INT4 y DFlash2 en el modelo base |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de que llama.cpp requiere soporte específico para la arquitectura `nanbeige` (versión >= v0.4.0), lo que sugiere una implementación de transformer con particularidades propias no documentadas en la información disponible. El modelo base cuenta con 3B parámetros no-embedding y un contexto de hasta 512K tokens, lo que implica mecanismos de atención eficientes o ventanas deslizantes, aunque no se especifican en la documentación proporcionada.

En cuanto al entrenamiento, la model card menciona que los checkpoints Q6_K y Q4_K_M se han producido con cuantización de precisión mixta consciente de la sensibilidad, combinada con QAD (Quantization-Aware Distillation) y Online RL-QAT (Reinforcement Learning Quantization-Aware Training) sobre caché KV cuantizada (q8_0/q5_1 para Q6_K y q5_1/q5_1 para Q4_K_M). El Q8_0 se verifica con caché KV q8_0/q8_0. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable es precisamente ese pipeline de cuantización con QAT y RL, que busca preservar el rendimiento del modelo en precisión reducida.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat que soporta modos thinking y no-thinking.
- Razonamiento con trazas internas mediante etiquetas think, activables o desactivables con `enable_thinking`.
- Tool calling / function calling con formatos XML (recomendado) y JSON, configurable mediante `tools` y `tool_call_format`.
- Uso como agente multi-paso: la opción `preserve_thinking` permite conservar el razonamiento de turnos anteriores en tareas agénticas, de oficina y de coding.
- Contexto largo de hasta 512K tokens, útil para documentos extensos y conversaciones prolongadas.
- Capacidades multilingües limitadas a inglés y chino.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Agentes de automatización de tareas: con `preserve_thinking=True` y tool calling en XML, el modelo puede encadenar llamadas a herramientas manteniendo el razonamiento entre turnos, adecuado para orquestación de flujos de trabajo.
- Asistente de código en local: su tamaño de 3B y cuantización Q4_K_M (2,60 GiB) permiten ejecutarlo en un portátil con 8 GB de VRAM para autocompletado, explicación de código y refactorización en entornos sin conexión.
- Análisis de documentos largos: con 512K tokens de contexto, puede procesar contratos, informes o bases de código completas en una sola pasada sin fragmentación.
- Atención al cliente automatizada: conversaciones multi-turno con contexto amplio y modo no-thinking para respuestas rápidas de baja latencia.
- Despliegue en el borde (edge): al caber en GPUs de consumo y en dispositivos con 8 GB de RAM/VRAM, es viable en estaciones de trabajo modestas o entornos embebidos con Ollama.
- Prototipado de pipelines agénticos: su licencia Apache 2.0 y su integración con llama.cpp y Ollama permiten iterar rápidamente en investigación sin costes de licencia.
- Generación aumentada por recuperación (RAG) local: el contexto largo y la cuantización Q8_0 (4,13 GiB) permiten inyectar muchos fragmentos recuperados manteniendo precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: BF16 7,77 GiB; Q8_0 4,13 GiB; Q6_K 3,47 GiB; Q4_K_M 2,60 GiB (más overhead de caché KV).
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe en RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4090 y GPUs de datacenter como A100 o H100, aunque estas últimas están sobredimensionadas para un modelo de 3B.
- Cabe en GPU de consumo: sí, desde 8 GB de VRAM con Q4_K_M y desde 16 GB con BF16 o Q8_0.
- Opciones de despliegue: Ollama (tiers bf16, q8_0, q6_k, q4_k_m), llama.cpp (>= v0.4.0) y LM Studio.
- Caché KV cuantizada: se puede activar en Ollama con `OLLAMA_FLASH_ATTENTION=1` y `OLLAMA_KV_CACHE_TYPE=q8_0` para contextos largos o memoria limitada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (GGUF) | 4,17B totales (3B no-embedding) | 512K | Apache 2.0 | HF, Ollama, llama.cpp | Cuantización QAT/RL-QAT, tool calling, thinking mode |
| Alternativas de ~3B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación facilitada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a modelos de 3B, especialmente en tareas de razonamiento complejo o contexto muy largo.
- El contexto de 512K puede degradar la calidad en los extremos de la ventana; se recomienda validar en producción.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- La cuantización, aunque usa QAT y RL-QAT, introduce pérdida de precisión frente a BF16; para tareas sensibles se recomienda Q8_0 o BF16.
- El repositorio GGUF tiene 0 descargas y 1 like en el momento de la consulta, por lo que su validación por la comunidad es prácticamente nula.
- Requiere llama.cpp >= v0.4.0 con soporte de arquitectura `nanbeige`; versiones anteriores no cargarán el modelo.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Vinnylimmaaa/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Versión FP8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-FP8
- Versión INT8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Versión INT4: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Versión DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Organización en Hugging Face: https://huggingface.co/Nanbeige
- Organización en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Ollama: https://ollama.com/nanbeige/Nanbeige4.3-3B
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
