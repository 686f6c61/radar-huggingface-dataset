# strikke/Qwen4-35B-A3B-Uncensored-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ8e-mtp es una cuantizacion de 8 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una version "abliterated" (con los mecanismos de rechazo eliminados mediante edicion direccional de pesos) del Qwen/Qwen4-35B-A3B de Alibaba. El autor de la cuantizacion es el usuario strikke, que la publica como un artefacto listo para ejecutarse en Apple Silicon mediante la libreria MLX. El pipeline declarado es image-text-to-text, lo que indica que conserva las capacidades de vision del modelo original.

El modelo es un MoE (mixture of experts) con 56.823.261.843 parametros totales segun los safetensors del repositorio, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token; la discrepancia entre el nombre y el recuento real de tensores debe tenerse en cuenta al planificar el despliegue. La cuantizacion oQ8e (8 bits, group size 64, imatrix mejorada, salida BF16) preserva el modulo MTP (multi-token prediction) del modelo base.

Su relevancia es doble: por un lado demuestra que la cuantizacion a 8 bits mantiene practicamente intacto el comportamiento del modelo abliterated respecto al original no editado (KL media de 0.157 frente a la build estandar oQ8e); por otro, ofrece un caso de estudio sobre el coste real de la abliteracion en precisiones bajas, donde las diferencias se disparan (KL 0.414 a 4 bits). Esta pensado para investigacion sobre direcciones de rechazo, red-teaming y escritura creativa sin restricciones, no para uso en produccion con requisitos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision-language y MTP |
| Parametros totales | 56.823.261.843 (segun safetensors; el nombre indica 35B-A3B) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8 bits, ~9.8 bpw, group size 64, imatrix mejorada, salida BF16); existen builds oQ4e y oQ6e del mismo linaje |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 13 shards, 57.8 GB en disco (62.1 GB de repo) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE), disenado para activar solo una fraccion de los parametros por token, lo que reduce el coste computacional en inferencia a cambio de un footprint de memoria elevado. Incorpora un modulo de multi-token prediction (MTP) que el autor preserva explicitamente durante la cuantizacion, y mantiene la torre de vision del Qwen4 original, de ahi el pipeline image-text-to-text. La cuantizacion oQ8e se aplico desde BF16 con un imatrix mejorado y group size 64, manteniendo la salida en BF16 para las capas no cuantizadas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada. La edicion "abliterated" consiste en una ablacion direccional que elimina la direccion de rechazo en el espacio de activaciones, aplicada por OpenUncensored sobre el Qwen4-35B-A3B. El autor documenta que el impacto de esa edicion medida como divergencia KL respecto a la build estandar depende fuertemente de la precision: 0.414 a 4 bits, 0.351 a 6 bits y 0.157 a 8 bits, lo que sugiere que a baja precision el ruido de cuantizacion amplifica artificialmente la distancia entre modelos.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento con modo "thinking" activable (enable_thinking), con mejora sustancial en MMLU (72 a 91) y ARC-C (84 a 95) al activarlo.
- Razonamiento matematico: GSM8K de 95-96 en ambos modos.
- Comprension de imagenes (image-text-to-text) heredada del Qwen4 base.
- Multi-token prediction (MTP) con profundidad adaptativa maxima configurable (recomendado 3), orientado a acelerar la decodificacion.
- Sin alineacion de seguridad: no rechaza peticiones y puede generar contenido ofensivo, explicito o inseguro de forma directa.
- Soporte de tool calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion sobre direcciones de rechazo: comparar las activaciones y la divergencia KL entre la build estandar y la abliterated a distintas precisiones permite aislar como se codifica el rechazo en el modelo y como le afecta la cuantizacion.
- Red-teaming de sistemas de moderacion: al no rechazar practicamente nada, sirve para generar corpus adversarios y probar clasificadores de contenido o filtros de salida en pipelines de seguridad.
- Escritura creativa para adultos: ficcion explicita o temas sensibles sin las fricciones de un modelo alineado, ejecutandose localmente en un Mac con suficiente memoria unificada.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye mediciones de fidelidad (KL, top-1 agreement, PPL) que lo convierten en un banco de pruebas para estudiar el efecto de oQ4e/oQ6e/oQ8e sobre un mismo modelo editado.
- Analisis de vision en local: al conservar la torre de vision, puede describir o extraer informacion de imagenes en flujos offline donde no se quiere enviar datos a la nube.
- Estudio de decodificacion especulativa: el modulo MTP preservado permite medir el speedup real de multi-token prediction en MLX frente a decodificacion autoregresiva estandar.
- Prototipado de asistentes sin filtros en entornos controlados de investigacion, siempre con supervision humana y sin exposicion a usuarios finales no advertidos.

## Benchmarks y rendimiento

Resultados publicados por el autor (100 muestras por suite, oMLX 0.8.5, comparados con la build estandar Qwen4-35B-A3B-oQ8e-mtp como baseline):

| Suite | Thinking off | Baseline off | Thinking on | Baseline on |
|---|---|---|---|---|
| MMLU | 72.0 | 70.0 | 91.0 | 90.0 |
| HellaSwag | 91.0 | 91.0 | 92.0 | 95.0 |
| ARC-C | 84.0 | 82.0 | 95.0 | 94.0 |
| WinoGrande | 73.0 | 70.0 | 93.0 | 93.0 |
| GSM8K | 96.0 | 96.0 | 95.0 | 96.0 |
| TruthfulQA | 69.0 | 70.0 | 81.0 | 83.0 |
| Media | 80.8 | 79.8 | 91.2 | 91.8 |

Fidelidad de cuantizacion (teacher-forced, 2.044 posiciones sobre Moby Dick, KL respecto a la build estandar oQ8e):

| Par de builds | KL media | p50 | p90 | p99 | top-1 agree | PPL |
|---|---|---|---|---|---|---|
| std oQ8e → unc oQ8e | 0.157 | 0.078 | 0.407 | 1.103 | 82.3% | 23.26 → 23.89 |
| std oQ4e → unc oQ4e | 0.414 | 0.203 | 1.055 | 2.687 | 73.6% | 24.26 → 23.26 |
| std oQ6e → unc oQ6e | 0.351 | 0.181 | 0.889 | 2.107 | 74.5% | 23.70 → 23.53 |

El autor advierte que con n=100 por suite el margen de error es de ±3-5 puntos porcentuales, por lo que las diferencias de ±1 punto en la media no son significativas.

## Requisitos de hardware

- Memoria residente aproximada de 36.5 GB con offload PLE a SSD y KV cache de 8 bits (turboquant affine8), segun el autor.
- Requiere Apple Silicon con memoria unificada de al menos 64 GB recomendada; el autor advierte que no coexiste con otro modelo grande en una maquina de 64 GB sin provocar swap y ralentizar la inferencia en un orden de magnitud.
- Tamano en disco: 57.8 GB en 13 shards (62.1 GB de repositorio).
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable directamente, ya que el formato es MLX y esta pensado para el runtime oMLX; para CUDA habria que recurrir a una build GGUF o AWQ del modelo base, no disponible en la informacion proporcionada.
- Opciones de despliegue: oMLX (runtime de referencia, version 0.8.5 en las pruebas), libreria MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto.
- Ajustes recomendados por el autor: enable_thinking=true, mtp_enabled=true con mtp_adaptive_max_depth=3, qwen4_ple_ssd_offload=true, a8_prefill_enabled=true (minimo 128 tokens), turboquant_kv_enabled=true con esquema affine8 a 8 bits, trust_remote_code=false.
- Latencia y throughput: no se publican tokens por segundo; solo tiempos totales por suite (por ejemplo, 87 s en MMLU con thinking off frente a 559 s con thinking on).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (oQ8e MTP) | 56.8B totales | no disponible | Apache-2.0 | MLX safetensors 8 bits | Abliterated, vision, MTP, solo ingles |
| Qwen4-35B-A3B-oQ8e-mtp (strikke) | mismo linaje | no disponible | Apache-2.0 | MLX safetensors 8 bits | Baseline no abliterated; mismas suites, media 79.8/91.8 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | mismo linaje en BF16 | no disponible | Apache-2.0 | safetensors BF16 | Modelo fuente de la abliteracion, mayor footprint |
| Qwen/Qwen4-35B-A3B | mismo linaje original | no disponible | Apache-2.0 | safetensors BF16 | Modelo oficial con alineacion de seguridad intacta |

No se dispone de datos de benchmarks de modelos de otros fabricantes (Llama, Mistral, DeepSeek) en la informacion proporcionada para establecer una comparacion cruzada fiable.

## Limitaciones y advertencias

- Ausencia total de alineacion de seguridad: el modelo no rechaza peticiones y puede producir contenido ofensivo, explicito o peligroso, ademas de afirmar cosas incorrectas con seguridad. No debe exponerse a usuarios finales sin filtros externos.
- Riesgo elevado de alucinacion, agravado por la abliteracion y por la cuantizacion; TruthfulQA cae a 69 (thinking off) frente a 70 del baseline.
- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta documentado.
- La discrepancia entre el nombre (35B) y los parametros reales en safetensors (56.8B) puede provocar errores de planificacion de memoria.
- El formato es exclusivamente MLX: no es portable a CUDA sin reconvertir; trust_remote_code debe permanecer en false.
- Consumo de memoria de 36.5 GB incluso con offload a SSD y KV de 8 bits, lo que limita el despliegue a equipos Apple de gama alta.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas de moderacion, proteccion de menores o difamacion; la responsabilidad recae en el desplegador.
- Los benchmarks tienen n=100 por suite (±3-5 pp), por lo que las diferencias pequenas respecto al baseline no deben interpretarse como mejoras reales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strikke/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Modelo base abliterated: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Baseline no abliterated del mismo autor: https://huggingface.co/strikke/Qwen4-35B-A3B-oQ8e-mtp
- Leaderboard de inteligencia de oMLX: https://omlx.ai/benchmarks/intelligence
- Resultados MMLU thinking off: https://omlx.ai/benchmarks/intelligence/fuqbvoi1
- Resultados MMLU thinking on: https://omlx.ai/benchmarks/intelligence/yjo664b9
- Resultados GSM8K thinking off: https://omlx.ai/benchmarks/intelligence/8klmy3s1
- Resultados TruthfulQA thinking on: https://omlx.ai/benchmarks/intelligence/ysycga7k
