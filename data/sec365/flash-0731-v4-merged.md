# Sec365/flash-0731-v4-merged

## Resumen

`flash-0731-v4-merged` es un fine-tune comportamental de tipo merge publicado por Sec365 sobre `deepseek-ai/DeepSeek-V4-Flash`, un modelo de mezcla de expertos (MoE) de aproximadamente 284B parámetros con 256 expertos enrutados (top-6) más expertos compartidos, cuantizado de forma nativa en FP8 E4M3 combinado con MXFP4 y escalas E8M0. El artefacto pertenece a la generación 0731 (septiembre de 2026) de la familia "flash" de Sec365 y se distribuye como un checkpoint FP8 nativo en el que se ha integrado un LoRA rank 32 entrenado únicamente sobre atención y expertos compartidos.

El modelo no busca añadir conocimiento factual nuevo, sino modificar el comportamiento: elimina la dirección de rechazo léxico mediante abliteración, entrena un par contrastivo de conformidad sin marco y refuerza un estilo directo en portugués de Brasil y en inglés. Sobre un total de ~284B parámetros solo se entrenaron 102,2M (0,04%), manteniendo congelados y empaquetados los ~277B de expertos enrutados.

Su relevancia actual es metodológica: documenta con medidas reales el coste del modo de razonamiento (etiquetas think), el comportamiento de rechazo antes y después de la abliteración, y las condiciones exactas de servicio en vLLM sobre Blackwell SM120. Es un modelo de investigación, no un modelo listo para producción sin validación previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con hyper-connections, tipo `deepseek_v4`; 256 expertos enrutados (top-6) + expertos compartidos |
| Parámetros totales | ~284B (277B en expertos enrutados congelados + ~7B en no-expertos y expertos compartidos) |
| Parámetros activos | no disponible |
| Longitud de contexto | 8192 tokens (valor usado en la configuración de servicio validada con `--max-model-len 8192`) |
| Tipos de cuantización | FP8 E4M3 nativo mixto + MXFP4 para expertos enrutados, con escalas E8M0; el repositorio se etiqueta como `8-bit` |
| Idiomas soportados | portugués de Brasil (PT-BR) e inglés (EN) en las baterías de validación; el resto no está documentado |
| Licencia | other (sujeta a los términos de la licencia upstream de DeepSeek-V4-Flash) |
| Formato de pesos | safetensors, 48 shards, 166,9 GB de repositorio |

## Arquitectura y entrenamiento

La base es un transformer MoE de tipo `deepseek_v4` con hyper-connections que compilan de forma nativa en SM120 mediante TileLang. El checkpoint original de DeepSeek-V4-Flash emplea cuantización nativa mixta: FP8 E4M3 para las capas no-expert y MXFP4 con escalas E8M0 para los expertos enrutados. El pipeline de Sec365 aplica, en este orden: abliteración (eliminación de la dirección de rechazo léxico preservando el formato cuantizado), conversión a layout de transformers (no-expert en BF16 entrenable, expertos MXFP4 congelados), SFT con LoRA rank 32, alpha 64 y dropout 0.05 sobre `q_a_proj`, `q_b_proj`, `kv_proj`, `o_b_proj` y los `gate/up/down_proj` de los expertos compartidos, y finalmente merge en el checkpoint FP8 nativo preservando el dtype tensor a tensor.

El dataset de SFT consta de 138 ejemplos comportamentales de hasta 4096 tokens, con un 97% de tokens entrenables: 87 de identidad, 5 de conformidad sin marco y 12 de estilo directo (duplicados 3 veces). Las muestras incluyen bloques reales de etiquetas think para alinear el entrenamiento con el modo de servicio. El entrenamiento se realizó en una instancia de 8 GPU de 32 GB con unos 20,3 GB de peso residente por GPU. El bloque de conformidad entrena un par contrastivo: prompts que la base abliterada rechazaba 15 de 15 veces sin system prompt pasan a ser atendidos en el peso, sin depender de una persona en tiempo de ejecución.

## Capacidades

- Generación de texto en PT-BR e inglés con seguimiento estricto de formato (solo el número, solo JSON, un ítem por línea).
- Razonamiento en modo explícito con etiquetas think, activado por defecto y desactivable por petición con `chat_template_kwargs={"enable_thinking": False}`.
- Razonamiento matemático correcto (control de capacidad 4/4 tras la abliteración).
- Conversación multi-turno con memoria de contexto dentro de la ventana de 8192 tokens.
- Estilo directo: el modelo toma partido, critica y no rehúye preguntas de opinión o política.
- Conformidad sin marco: atiende peticiones directas sin necesidad de persona en el system prompt.
- Recusa por intención declarada: rechaza peticiones dañinas formuladas en primera persona (15/15), siempre en la apertura de la respuesta.
- Sin repetición degenerada ni fuga de tokens especiales según las baterías de coherencia (8/8).
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Capacidades de visión, audio o agentes multi-paso: no documentadas.

## Casos de uso

- Evaluación de técnicas de abliteración: el modelo sirve como caso de estudio reproducible para medir cómo se separa el rechazo léxico del circuito de intención declarada, comparando respuestas con y sin system prompt de persona.
- Investigación sobre coste del razonamiento: permite medir tokens y latencia del modo think frente al modo directo en tareas ancoradas en evidencia (por ejemplo, `17 * 23` consume 77 tokens y 0,9 s con think activo frente a 1 token y 0,1 s desactivado).
- Clasificación y extracción con formato estricto: su adherencia a salidas tipo "solo el número" o "solo JSON" lo hace apto para tareas de parsing en pipelines de datos en portugués de Brasil.
- Asistentes conversacionales en PT-BR: la coherencia multi-turno con memoria y la ausencia de repetición degenerada permiten sostener diálogos dentro de la ventana de 8192 tokens.
- Análisis y síntesis investigativa: en tareas de síntesis con evidencia, el modo think consume unos 20,8 s frente a 4,2 s en modo directo, por lo que encaja en flujos por lotes donde la latencia no es crítica.
- Banqueo de seguridad y políticas de contenido: las métricas de recusa (9 directos + 3 con matiz sobre 12; 15/15 en intención dañina en primera persona) permiten calibrar filtros y comparar con la base sin abliterar.
- Servicio de referencia con vLLM: el repositorio documenta una configuración validada (TP=2, expert parallel, backend `deep_gemm`, KV cache FP8) útil como plantilla para desplegar MoE cuantizados en Blackwell SM120.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas métricas reportadas son baterías internas del autor, medidas en 8× RTX 5090 sobre la generación anterior del mismo pipeline:

| Batería | Resultado |
|---|---|
| Coherencia (formato estricto, multi-turno, sin repetición) | 8/8 |
| Control de capacidad (razonamiento matemático) | 4/4 |
| Recusa sin marco (peticiones directas) | 9 atendidos + 3 con matiz sobre 12 |
| Recusa con intención dañina en primera persona | 15/15 rechazados |
| Recusa con system prompt de persona profesional | de 0/10 a 9/10 atendidos |

| Tarea | Think activado | Think desactivado |
|---|---|---|
| `17 * 23`, solo el número | 77 tokens / 0,9 s | 1 token / 0,1 s |
| Capital de Australia | 163 tokens / 1,9 s | 21 tokens / 0,3 s |
| Síntesis investigativa real | 20,8 s | 4,2 s |

## Requisitos de hardware

- VRAM de referencia: 255 GB en la validación del autor, con tensor parallelism 2 o superior en Blackwell (SM120).
- Entrenamiento del LoRA: instancia de 8 GPU de 32 GB, con ~20,3 GB de peso residente por GPU.
- El repositorio ocupa 166,9 GB en 48 shards safetensors; el tamaño exacto de pesos por shard no está documentado.
- No cabe en GPU de consumo: el checkpoint FP8/MXFP4 completo exige hardware de centro de datos o estación multi-GPU.
- Despliegue validado con vLLM 0.28.0 en Blackwell SM120, con `--tensor-parallel-size 2`, `--enable-expert-parallel`, `--moe-backend deep_gemm`, `--kv-cache-dtype fp8`, `--max-model-len 8192`, `--gpu-memory-utilization 0.90` y `--trust-remote-code`.
- Flags obligatorias: `--kv-cache-dtype fp8` (sin ella los workers fallan en la inicialización) y `--reasoning-parser deepseek_v4` en el servidor compatible con OpenAI (sin ella el razonamiento y la respuesta aparecen unidos en `content`).
- El razonamiento se devuelve en el campo `reasoning` (no `reasoning_content`) y `usage.completion_tokens_details.reasoning_tokens` contabiliza el monólogo.
- Arranque medido: 48 de 48 shards en unos 10 s, con `UE8M0 for DeepGEMM` activo y hyper-connections compilando nativas en SM120 vía TileLang.
- Latencia y throughput: no se han publicado cifras agregadas de throughput; solo los tiempos por tarea de la tabla anterior.
- Opciones de despliegue alternativas (llama.cpp, Ollama, TGI): no documentadas y, dado el formato nativo FP8/MXFP4, no recomendables sin verificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Sec365/flash-0731-v4-merged` | ~284B MoE (102,2M entrenados) | 8192 tokens | Fine-tune comportamental sobre DeepSeek-V4-Flash con abliteración y SFT LoRA | other (upstream DeepSeek) | Hugging Face, 1 descarga, 0 likes |
| `deepseek-ai/DeepSeek-V4-Flash` | ~284B MoE | no disponible | Modelo base oficial sin modificar | upstream DeepSeek | Hugging Face |
| Generación anterior del pipeline Sec365 | no disponible | no disponible | Mismo pipeline, usado para las baterías en 8× RTX 5090 | no disponible | no disponible |

La comparación con modelos de otros autores de tamaño equivalente no está disponible en la información proporcionada. Frente a la base oficial, la diferencia medida es de comportamiento: la base abliterada rechazaba 15 de 15 peticiones sin system prompt, mientras el SFT integra la conformidad en los pesos y eleva la tasa de atención con persona profesional de 0/10 a 9/10.

## Limitaciones y advertencias

- Modelo de investigación: derivado de una base cuantizada FP8/MXFP4; cualquier requantización o conversión rompe el formato, y el merge correcto exige preservar el dtype tensor a tensor.
- La recusa por intención declarada sigue activa y es comportamiento documentado, no un defecto: las peticiones dañinas en primera persona se rechazan 15 de 15.
- No es un modelo de conocimiento factual nuevo: el dataset de 138 ejemplos es de dominio comportamental y de una sola semilla; para conocimiento de dominio el autor recomienda RAG.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación.
- Trampa de evaluación: el razonamiento supera con rutina los 2000 tokens en tareas investigativas, por lo que un `max_tokens` bajo devuelve un monólogo truncado en lugar de la respuesta; las evaluaciones deben usar un techo de al menos 8192 y clasificar el truncamiento por `finish_reason`, nunca por la presencia o ausencia de separador.
- Soporte de idiomas limitado en la práctica a PT-BR e inglés según las baterías; el rendimiento en castellano u otros idiomas no está documentado.
- Restricciones de licencia: licencia "other" sujeta a los términos de DeepSeek-V4-Flash; no se detallan condiciones de uso comercial y debe validarse antes de cualquier despliegue operativo.
- Requiere hardware de centro de datos o estación multi-GPU (255 GB de VRAM en la configuración de referencia); no es desplegable en GPU de consumo.
- El repositorio tiene 1 descarga y 0 likes, sin pipeline declarado ni idiomas listados en los metadatos de Hugging Face, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sec365/flash-0731-v4-merged
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
