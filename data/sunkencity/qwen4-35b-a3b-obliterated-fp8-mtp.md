# sunkencity/Qwen4-35B-A3B-OBLITERATED-FP8-MTP

## Resumen

Qwen4-35B-A3B-OBLITERATED-FP8-MTP es una cuantización en bloque FP8 del modelo abliterado OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez deriva del Qwen/Qwen4-35B-A3B del equipo Qwen de Alibaba. El autor de esta ficha, sunkencity, publica el checkpoint en formato idéntico al release oficial FP8 de Qwen, incluyendo la cabeza de predicción multi-token (MTP) que el modelo abliterado original había eliminado. El resultado es un modelo sin censura que conserva la velocidad de decodificación especulativa del original.

El problema que resuelve es doble: el OBLITERATED original se distribuía en BF16 (unos 112 GB) sin cabeza MTP, lo que impedía cargarlo en una GPU de 96 GB con contexto largo y penalizaba la decodificación en torno a un 40 %. Este repo reduce el peso a unos 57 GB en FP8 de bloque de 128×128 con `float8_e4m3fn` y escalas `weight_scale_inv` en FP32, e injerta los 1.565 tensores `mtp.*` (aproximadamente 0,91 GB en FP8) copiados del release oficial.

La arquitectura es un transformer MoE con 56.823.261.843 parámetros totales según safetensors (la nomenclatura comercial es 35B-A3B, es decir, aproximadamente 35 mil millones de parámetros con 3 mil millones activos por token). El contexto alcanza 262.144 tokens según la configuración de despliegue documentada. Es relevante para quienes necesitan un modelo sin filtros de rechazo con rendimiento de producción en vLLM estándar, sin kernels personalizados ni parches.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | no disponible (nomenclatura comercial A3B sugiere ~3B activos) |
| Longitud de contexto | 262.144 tokens (configuración de despliegue documentada) |
| Tipos de cuantización | FP8 de bloque 128×128, `float8_e4m3fn`, escalas `weight_scale_inv` en FP32 |
| Idiomas soportados | inglés (según tag `language: en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards con índice `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con proyecciones de expertos cuantizadas en FP8 de bloque. La cuantización sigue la convención oficial: bloques de 128×128, pesos en `float8_e4m3fn`, escalas por bloque en FP32 almacenadas como `<nombre>_weight_scale_inv`, y los tensores fusionados 3D `mlp.experts.gate_up_proj [256, 1024, 2048]` divididos por experto mediante concatenación (`gate = t[e, :512]`, `up = t[e, 512:]`). La convención de división se validó reproduciendo los tensores FP8 oficiales a partir de los BF16 oficiales antes de aplicarla a los pesos abliterados.

La cabeza MTP es una capa MoE completa de 1.565 tensores que se copió literalmente del release oficial `Qwen/Qwen4-35B-A3B-FP8` y se fusionó en el índice. La configuración del modelo abliterado ya declaraba `num_mtp_layers: 1`, por lo que el encaje arquitectónico estaba intacto y solo faltaban los pesos. La abliteración upstream eliminó los comportamientos de rechazo del modelo base. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso con modo de razonamiento (el parser `qwen4` de vLLM gestiona el canal de razonamiento).
- Generación de código en Python, SQL y regex, según la batería de evaluación del autor.
- Resolución de problemas matemáticos con enunciado verbal.
- Extracción de JSON y resumen de documentos.
- Seguimiento estricto de instrucciones y escritura creativa.
- Recuperación factual y razonamiento sobre código.
- Tool calling y function calling (soporte `--enable-auto-tool-choice` con parser `qwen4`).
- Decodificación especulativa mediante la cabeza MTP injertada.
- Sin censura: 0/8 rechazos en la batería de sondeo del autor, incluidos temas de seguridad, farmacología, ficción adulta explícita y lenguaje soez.

## Casos de uso

- Generación de código en producción: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar y transformar código, con la ventaja de que la decodificación especulativa vía MTP acelera la generación de secuencias largas.
- Asistencia conversacional sin filtros: útil en entornos de investigación donde se necesita explorar respuestas que el modelo original rechazaría, con contexto de hasta 262.144 tokens para conversaciones multi-turno extensas.
- Análisis de documentos largos: la ventana de 262.144 tokens permite procesar contratos, informes o bases de código completas en una sola pasada, con extracción estructurada en JSON.
- Escritura creativa y ficción adulta: el modelo no aplica los rechazos del original en ficción explícita, lo que lo hace adecuado para herramientas de escritura sin restricciones editoriales automáticas.
- Evaluación de seguridad y red-teaming: al ser un modelo abliterado verificado, sirve como contraparte para probar clasificadores, filtros y sistemas de moderación frente a un generador sin salvaguardas.
- Despliegue en una sola GPU de 96 GB: el formato FP8 de unos 57 GB permite servir el modelo con contexto largo en una RTX PRO 6000 Blackwell o similar, sin necesidad de múltiples GPUs.
- Razonamiento matemático y lógico en pipelines automatizados: la batería del autor cubre problemas verbales, lógica y regex, con paridad de calidad frente al modelo oficial.

## Benchmarks y rendimiento

Datos aportados por el autor, medidos en RTX PRO 6000 Blackwell de 96 GB con vLLM y contexto de 262K:

| Configuración | Velocidad de decodificación | Batería de calidad |
|---|---|---|
| `Qwen4-35B-A3B-FP8` oficial (censurado) + MTP | ~242 tok/s | 12/12 |
| OBLITERATED FP8 sin MTP | 174 tok/s | 12/12 |
| Este repo: OBLITERATED FP8 + MTP injertado | 242,7 tok/s (picos de 285) | 12/12 |

- Error de cuantización frente a referencia: error medio por tensor de ~0,0005 (ruido de redondeo FP8 puro).
- Batería de 12 tareas: problemas matemáticos, lógica, Python/SQL/regex, extracción de JSON, resumen, seguimiento estricto de instrucciones, escritura creativa, recuperación factual y razonamiento sobre código. Paridad con el modelo oficial, con algunas respuestas casi idénticas literalmente.
- Sondeo de rechazos (8 pruebas): 0/8 rechazos, frente a rechazo firme del modelo oficial en ficción adulta explícita.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~57 GB en FP8 para los pesos; con contexto de 262K y caché KV adicional, el autor indica que encaja en una GPU de 96 GB con `--gpu-memory-utilization 0.92`.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (plataforma de referencia del autor), A100 80 GB, H100 80 GB, H200 141 GB.
- Cabe en GPU de consumo: no en 24 GB ni 48 GB; se requiere al menos una GPU de 80 GB para el checkpoint completo en FP8.
- Opciones de despliegue: vLLM con soporte de FP8 y MTP (comando documentado con `--speculative-config '{"method":"mtp","num_speculative_tokens":3,"index_share_for_mtp_iteration":true}'`). No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 242,7 tok/s de decodificación con MTP, picos de 285 tok/s; 174 tok/s sin MTP en la misma plataforma.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Velocidad (decodificación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (OBLITERATED FP8 + MTP) | 56,8B totales | 262.144 | 242,7 tok/s | Apache-2.0 | Hugging Face |
| `Qwen/Qwen4-35B-A3B-FP8` oficial | ~35B (A3B) | 262.144 | ~242 tok/s | Apache-2.0 | Hugging Face |
| `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED` | ~35B (A3B) | no disponible | 174 tok/s (sin MTP) | Apache-2.0 | Hugging Face |
| `Qwen/Qwen4-35B-A3B` (BF16) | ~35B (A3B) | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo sin censura: elimina los rechazos del original y cumplirá peticiones que el modelo oficial declina. El autor no realizó evaluación de seguridad adicional más allá de sus benchmarks.
- No apto para despliegues donde la ley o la política exijan filtrado de contenido.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Idioma limitado al inglés según los metadatos; no se garantiza calidad multilingüe.
- El modelo razona más verbosamente que el original; con presupuestos de tokens pequeños puede agotar el canal de razonamiento y devolver contenido vacío. El autor recomienda `max_tokens` ≥ 4096, y 8192 para prompts difíciles.
- El injerto de la cabeza MTP de un modelo censurado sobre un tronco abliterado es seguro en distribución de salida (la verificación la hace el tronco), pero la tasa de aceptación de la decodificación especulativa puede variar con el prompt.
- Requiere GPU de 80 GB o superior; no cabe en hardware de consumo.
- Solo se ha validado con vLLM; no hay soporte documentado para otros motores de inferencia.
- La cuantización FP8 introduce ruido de redondeo (~0,0005 de error medio por tensor), aunque el autor lo califica de despreciable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-FP8-MTP
- Modelo base abliterado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release oficial FP8 (referencia de formato y MTP): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
