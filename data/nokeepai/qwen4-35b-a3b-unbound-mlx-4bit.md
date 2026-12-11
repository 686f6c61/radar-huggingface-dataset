# nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen4-35B-A3B-Unbound, desarrollada por nokeep labs (nokeepai) para ejecución nativa en Apple Silicon. Se trata de un modelo multimodal (image-text-to-text) de arquitectura MoE (mezcla de expertos) derivado de Qwen4-35B-A3B, sobre el que se ha aplicado un proceso de "abliteration" para eliminar las capas de rechazo y seguridad, dando lugar a una variante sin censura orientada a roleplay y generación creativa.

El modelo conserva la torre de visión completa, la tabla de n-gramas PLE y la cabeza MTP `1207` para decodificación especulativa, empaquetados en un peso total de 32,16 GB con una cuantización mixta de 4,594 bits por peso (routers MoE preservados a 8 bits). Está pensado como "daily driver" para Macs con 36-48 GB o más de memoria unificada, ejecutable mediante mlx-vlm, LM Studio u oMLX.

La relevancia actual radica en que permite ejecutar localmente en hardware de consumo Apple un modelo de ~57.000 millones de parámetros totales con capacidades multimodales y de razonamiento, sin depender de servicios en la nube, a costa de asumir los riesgos de un modelo sin capa de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe, arquitectura `qwen4_exp`) con torre de visión y tabla PLE de n-gramas |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | 3 B (denominación A3B) |
| Longitud de contexto | 1M tokens (según model card: "full 1M-context") |
| Tipos de cuantizacion | MLX 4-bit mixta (4,594 bits/peso, group_size=64, routers MoE a 8 bits); existen variantes 6-bit y 8-bit |
| Idiomas soportados | Multilingüe (18 idiomas mencionados en benchmarks de pureza); lista oficial no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); incluye `model-mtp.safetensors` (0,51 GB) para decodificación especulativa |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de tipo transformer con 56,8 mil millones de parámetros totales y 3 mil millones activos por token, designada `qwen4_moe` (implementación `qwen4_exp` en mlx-vlm). Incorpora una torre de visión para entrada de imágenes, una tabla PLE (n-gram) y una cabeza MTP `1207` de Qwen para decodificación especulativa. La cuantización MLX preserva los routers MoE a 8 bits y mantiene intactos tanto la torre visual como la tabla PLE.

El modelo Unbound se construye mediante un proceso de abliteration sobre los pesos BF16 verificados de Qwen4-35B-A3B (Apache-2.0), eliminando las capas de rechazo. La versión v1.2 (9 de diciembre de 2026) se post-entrena sobre v1.1 para afinar el modo de razonamiento `effort=low`, mejorar la coherencia narrativa multi-turno y la pureza multilingüe, y elevar la precisión en código y tool calling. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento con modo de "thinking" configurable mediante `reasoning_effort` (`low` para roleplay/chat, `high` para razonamiento y código).
- Comprensión de imágenes (image-text-to-text) mediante torre de visión completa.
- Generación de código y matemáticas (HumanEval 96,95% en v1.2).
- Tool calling / function calling (BFCL 95,0% en v1.2).
- Soporte multilingüe con 18 idiomas evaluados en pureza (2,45% de fugas en v1.2).
- Capacidades de roleplay y narrativa (RP-Bench R4 4,107; EQ-Bench CW v3 2456,88 Elo).
- Decodificación especulativa mediante cabeza MTP `1207` (soportada en oMLX).
- Modelo sin censura (abliterated): sigue instrucciones dañinas que el modelo original rechaza.

## Casos de uso

- Roleplay y escritura creativa local: el modelo está afinado específicamente para narrativa y personajes (RP-Bench R4 4,107), ejecutable en un Mac con 36-48 GB de memoria unificada mediante LM Studio o mlx-vlm.
- Asistente personal de razonamiento y código en Apple Silicon: con `reasoning_effort="high"` y HumanEval del 96,95%, sirve para generar y revisar código en un flujo de trabajo local sin conexión.
- Análisis de imágenes en local: la torre de visión intacta permite describir, extraer información o razonar sobre capturas, diagramas y fotos sin enviar datos a la nube.
- Automatización con tool calling: el 95,0% en BFCL permite integrarlo como agente que invoca funciones y APIs en pipelines locales.
- Prototipado de agentes multi-paso: su contexto de 1M tokens y la cabeza MTP para decodificación especulativa permiten mantener conversaciones y cadenas de razonamiento largas.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, es útil para estudiar comportamientos sin capa de rechazo y comparar con el modelo original.
- Generación multilingüe: con 18 idiomas y baja tasa de fugas (2,45%), adecuado para contenido en varios idiomas desde un único modelo local.

## Benchmarks y rendimiento

Datos publicados en la model card para la versión v1.2 (no se indica el arnés de evaluación):

| Benchmark | v1.2 | Referencia |
|---|---|---|
| RP-Bench R4 | 4,107 | +0,142 vs versión previa |
| R3 NSFW | 3,797 | +0,192 |
| R3 Anatomy/Spatial | 4,237 | +0,337 |
| EQ-Bench CW v3 | 2456,88 Elo | #1/107 |
| AI Slop (EQ-Bench CW v3) | 5,80 | #1/108 |
| HumanEval | 96,95% | — |
| BFCL | 95,0% | — |
| MMLU | 78,00% | — |
| GPQA Diamond (v1.1) | 84,34% | — |
| unboundBench v3 | 78,4% (Bison #5/31) | rechazos 0,5% |
| Pureza 18 idiomas | 2,45% cualquier fuga | −52% |
| Eficiencia `effort=low` | 137 tokens | −64% |

No se han publicado resultados de benchmarks comparativos con modelos de la competencia en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 32,16 GB de pesos en 4 bits; se recomienda Mac con 36-48 GB o más de memoria unificada para uso diario.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; para las variantes BF16/FP8/NVFP4 se citan H100, RTX 5090, L40S, B200.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon de gama alta; no aplica a GPU NVIDIA para esta variante MLX.
- Opciones de despliegue: mlx-vlm (CLI y servidor compatible con OpenAI), LM Studio (backend MLX), oMLX (con MTP activable).
- Latencia y throughput: no disponible. La cabeza MTP `1207` habilita decodificación especulativa en oMLX para acelerar la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-4bit | 56,8 B (3 B activos) | 1M | MLX 4-bit | Apache-2.0 | Apple Silicon |
| Qwen4-35B-A3B-Unbound (BF16) | 56,8 B (3 B activos) | 1M | BF16 | Apache-2.0 | vLLM/SGLang (96 GB+) |
| Qwen4-35B-A3B-Unbound-FP8 | 56,8 B (3 B activos) | 1M | FP8 | Apache-2.0 | H100, RTX 5090, L40S |
| Qwen4-35B-A3B-Unbound-GGUF | 56,8 B (3 B activos) | 1M | GGUF | Apache-2.0 | llama.cpp, Ollama |

No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated sin capa de seguridad: sigue instrucciones dañinas que el Qwen4 original rechaza; no debe desplegarse directamente a usuarios finales sin moderación propia.
- Riesgo elevado de contenido sensible (NSFW, anatomía) por su orientación a roleplay.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan tasas específicas.
- La lista oficial de idiomas soportados no está disponible; los 18 idiomas se refieren solo a la evaluación de pureza.
- Requiere hardware Apple Silicon con memoria unificada alta (36-48 GB+); no es desplegable en GPU NVIDIA en este formato.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de capa de seguridad traslada toda la responsabilidad legal y ética al desplegador.
- El contexto de 1M tokens puede degradar la calidad en usos muy extensos; no se documentan pruebas específicas de degradación.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Variante Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Variante MLX 6-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- LoRA / kit de reproducción: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Página del proyecto: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
