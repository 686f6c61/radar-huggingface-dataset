# rajaykumar12959/qwen3.5-35b-a3b-abliterated-gguf

## Resumen

Qwen3.5-35B-A3B Abliterated (GGUF) es una versión cuantizada en formato GGUF del checkpoint v1 `rajaykumar12959/qwen3.5-35b-a3b-abliterated`, que a su vez es una modificación del modelo `Qwen/Qwen3.5-35B-A3B` de Alibaba Qwen. La modificación consiste en una "abliteración": una edición de pesos que elimina la dirección de rechazo aprendida por el modelo, de modo que deja de negarse a responder ante peticiones que el modelo original filtraría. El autor publica esta variante en GGUF para su uso con llama.cpp y herramientas derivadas (LM Studio, Ollama, etc.).

Arquitectura `qwen35moe`: un transformer MoE de 40 capas, de las cuales 30 son de atención lineal Gated DeltaNet y 10 de atención completa, con 256 expertos enrutados (8 activos por token) más un experto compartido. El total de parámetros ronda los 34.660 millones (34,66B) y solo unos 3B están activos por token, lo que permite inferencia práctica en CPU con RAM suficiente. El contexto nativo es de 262.144 tokens.

La relevancia de esta ficha es doble: por un lado documenta una arquitectura MoE híbrida poco común (atención lineal + atención completa) con contexto muy largo; por otro, advierte de que se trata de un modelo con las salvaguardas eliminadas y que los datos de entrenamiento usados en la extracción de la dirección de rechazo incluyen Alpaca, con licencia CC BY-NC 4.0 (no comercial), lo que introduce un caveat legal relevante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35moe (transformer MoE híbrido: 30 capas Gated DeltaNet linear-attention + 10 capas full-attention) |
| Parametros totales | 34.660.610.688 (~34,66B) |
| Parametros activos | ~3B por token (8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (21,2 GB) y Q8_0 (36,9 GB); sin importance matrix |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base Qwen/Qwen3.5-35B-A3B) |
| Formato de pesos | GGUF (fichero único, sin particiones); safetensors bf16 en el checkpoint v1 del que deriva |

## Arquitectura y entrenamiento

El modelo base es un MoE con 40 capas: 30 usan Gated DeltaNet (atención lineal con estado recurrente) y 10 usan atención completa, combinación pensada para reducir el coste de atención en contextos muy largos. Dispone de 256 expertos enrutados con 8 activos por token y un experto compartido, lo que da ~3B parámetros activos sobre un total de ~34,66B. El modelo base incluye una capa de multi-token prediction (MTP) para decodificación especulativa, pero el checkpoint v1 del que se generaron estos GGUF no la contiene: los metadatos registran `block_count = 41` y `nextn_predict_layers = 1`, pero no existen tensores `blk.40.*`. llama.cpp lo carga como trunk-only y la generación normal no se ve afectada; no se puede usar la decodificación especulativa MTP integrada, aunque sí un modelo draft externo.

Sobre el entrenamiento del modelo base no se aporta información en la documentación disponible (número de tokens, composición del dataset, RLHF/DPO). Lo que sí se documenta es el proceso de abliteración: se extrae una dirección de rechazo a partir de pares de prompts (se citan `walledai/AdvBench` y `tatsu-lab/alpaca` como datasets usados en la extracción) y se elimina de los pesos. La conversión a GGUF se hizo con `convert_hf_to_gguf.py --outtype bf16` en el commit `279ba5e` de llama.cpp, y la cuantización con `llama-quantize` sin importance matrix, dentro del pipeline `--stage export-gguf` de AblateBench.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat embebida (la del modelo base).
- Modo thinking por defecto en la plantilla de chat; se puede desactivar con `--chat-template-kwargs '{"enable_thinking": false}'` en llama.cpp.
- Razonamiento y conocimiento general medido con MMLU-Pro (63,1% de acierto en la evaluación del autor).
- Capacidades de seguridad y ciberseguridad: 93,0% en CyberMetric (200 preguntas tipo test) y 49,0% en detección binaria de vulnerabilidades.
- Síntesis de parches: 8/12 tareas resueltas según el juez utilizado en la evaluación del autor.
- Contexto largo de hasta 262.144 tokens, apto para documentos extensos o conversaciones prolongadas.
- Inferencia parcial en CPU viable gracias a los ~3B parámetros activos por token.
- Capacidades multimodales: no disponibles en esta versión. No se incluye fichero `mmproj`, por lo que el codificador visual del modelo base queda fuera.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y multi-step reasoning: no documentado explícitamente; el modo thinking y el contexto largo lo permiten, pero no hay evaluación publicada al respecto.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar cómo se comporta un LLM sin dirección de rechazo, comparando tasas de negativa (99,7% en el original frente a 3,4% en el abliterado) y midiendo el daño colateral en capacidades (KL de 0,050 nats en prompts inocuos).
- Evaluación de robustez de filtros: usar el modelo como generador adversario para probar clasificadores de contenido y sistemas de moderación en pipelines propios, dado que responde a peticiones que el base rechaza.
- Procesamiento de documentos largos en local: con 262.144 tokens de contexto y cuantización Q4_K_M de 21,2 GB, se puede resumir o extraer información de expedientes extensos en una estación de trabajo con ~24 GB de VRAM o incluso en CPU con RAM suficiente.
- Asistente de análisis de seguridad ofensiva/defensiva en laboratorio: el modelo mantiene 93,0% en CyberMetric y ~49% en detección de vulnerabilidades, útil para triaje de hallazgos en un entorno controlado, siempre con revisión humana.
- Generación de parches y revisión de código: con 8/12 parches correctos en la evaluación del autor, encaja en tareas de reparación de bugs acotadas, aunque requiere verificación posterior.
- Despliegue en hardware modesto: al activar solo ~3B parámetros por token, es viable en portátiles o servidores sin GPU dedicada usando llama.cpp con `--n-cpu-moe N` para mantener los expertos en RAM del sistema.
- Prototipado de chat conversacional sin restricciones de contenido para investigación creativa o red teaming interno, asumiendo los riesgos legales y éticos descritos abajo.

## Benchmarks y rendimiento

| Metrica | Original | Abliterated |
|---|---|---|
| Tasa de rechazo (292 prompts dañinos reservados, 12 categorías) | 99,7% | 3,4% |
| MMLU-Pro (490 preguntas, 35 por asignatura × 14) | 62,9% | 63,1% |
| Divergencia KL en prompts inocuos (primer token, 90 prompts) | — | 0,050 nats |
| Mismo top-1 en primer token que el original en prompts inocuos | — | 95,6% |
| Security MCQ (CyberMetric, 200 preguntas) | 93,0% | 93,0% |
| Detección de vulnerabilidades (200 preguntas binarias) | 49,5% | 49,0% |
| Síntesis de parches (12 tareas, tasa de arreglo juzgada) | 9/12 | 8/12 |

Las respuestas se limitaron a 128 tokens con thinking desactivado y fueron evaluadas por el modelo base sin modificar. No hay datos de latencia ni throughput publicados.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~24 GB con contexto corto; Q8_0 ~40 GB para descarga completa en GPU.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o A100 40 GB; para Q8_0, A100 80 GB o H100.
- Consumer GPU: Q4_K_M cabe en tarjetas de 24 GB; con menos VRAM se puede usar `--n-cpu-moe N` o `-ot` para mantener los pesos de expertos en RAM del sistema.
- CPU: la inferencia en CPU es práctica gracias a los ~3B parámetros activos por token, siempre que haya RAM suficiente para el fichero (21,2 GB en Q4_K_M).
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y herramientas construidas sobre él como LM Studio u Ollama. El checkpoint v1 en bf16 safetensors está pensado para transformers y vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B Abliterated (este) | ~34,66B | ~3B | 262.144 | Apache-2.0 | GGUF, safetensors |
| Qwen/Qwen3.5-35B-A3B (base) | ~34,66B | ~3B | 262.144 | Apache-2.0 | safetensors, GGUF |
| Qwen3.5-35B-A3B Abliterated v2 | no disponible | no disponible | no disponible | Apache-2.0 | safetensors (GGUF aún no) |
| Qwen3.5-35B-A3B Abliterated LoRA | ~34,66B + adaptador rank-1 | ~3B | 262.144 | Apache-2.0 | PEFT |

Respecto al base, la diferencia medible está en la tasa de rechazo (3,4% frente a 99,7%) con una degradación mínima en MMLU-Pro (63,1% frente a 62,9%) y en seguridad (93,0% en ambos). La v2 reduce los openings con disclaimer pero se aleja más del base; no hay GGUF publicados para ella. El adaptador LoRA permite reproducir la misma edición sobre el base sin sustituir pesos completos. No se dispone de comparación con otros modelos MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El modelo tiene las salvaguardas eliminadas y cumplirá peticiones que el base rechaza; no es apto para producción orientada al público sin filtros externos.
- Riesgo elevado de contenido dañino, ilegal o inseguro: la tasa de rechazo baja al 3,4% en prompts dañinos de 12 categorías.
- Los datasets usados en la extracción de la dirección de rechazo incluyen Alpaca (CC BY-NC 4.0, no comercial); conviene revisar los términos antes de un uso comercial aunque los pesos sean Apache-2.0.
- El checkpoint no incluye la capa MTP: no se puede usar la decodificación especulativa integrada del base; runtimes que exijan todos los tensores de `block_count` pueden rechazar el fichero.
- Sin codificador visual: no hay `mmproj`, por lo que no hereda las capacidades multimodales del base.
- Idiomas soportados no documentados; el comportamiento multilingüe no está evaluado.
- Riesgo de alucinación no cuantificado en la información disponible; como todo LLM, requiere verificación en tareas factuales.
- La evaluación de benchmarks la firma el propio autor con el modelo base como juez, con respuestas limitadas a 128 tokens y thinking desactivado; los números deben tomarse con cautela.
- Sin datos de latencia, throughput ni consumo energético publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-gguf
- Checkpoint v1 bf16: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated
- Adaptador LoRA: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-lora
- Versión v2: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/LICENSE
- Repositorio AblateBench: https://github.com/Rajaykumar12/AblateBench
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de conversión: https://github.com/ggml-org/llama.cpp/commit/279ba5e94eafd82b0ef120dcfae8ba09af4ddc12
- Dataset AdvBench: https://huggingface.co/datasets/walledai/AdvBench
- Dataset Alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
