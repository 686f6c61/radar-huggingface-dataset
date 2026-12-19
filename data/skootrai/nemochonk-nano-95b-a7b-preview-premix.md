# SkootrAI/NemoChonk-Nano-95B-A7B-Preview-premix

## Resumen

NemoChonk-Nano-95B-A7B-Preview-premix es una cuantización mixta no oficial del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, empaquetada por Skootr en el formato de pesos propietario `.2sw` para su motor de inferencia 2stroke. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 95.000 millones de parámetros totales y 7.000 millones activos, que procesa texto e imágenes (pipeline `image-text-to-text`) y está asociado al ecosistema Mistral 5.

La relevancia de esta versión radica en la reducción de tamaño: pasa de 63,29 GB en su formato nativo MXFP4/BF16 a 55,51 GB (51,70 GiB), con pesos en GPU de entre 47,56 y 48,43 GiB. Eso permite ejecutarlo en sistemas Apple Silicon con 64 GB de memoria unificada, además de acelerar la inferencia en GPUs de mayor capacidad. La build incluye un drafter especulativo MTP de una capa, un vision tower cuantizado a 8 bits y tokenizer y configuración embebidos en el propio archivo.

La contrapartida principal es la dependencia del motor 2stroke: el archivo `.2sw` no es GGUF, Safetensors ni MLX, por lo que no puede cargarse en vLLM, llama.cpp, Ollama ni TGI sin conversión previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con vision tower y drafter especulativo MTP de 1 capa |
| Parametros totales | 95B (según denominación del modelo base) |
| Parametros activos | 7B (según denominación del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: MXFP4 (expertos MoE), NVFP4 (lineales GDP, FFN compartido y FFN denso), FP8 (capas de borde 0, 1, 42, 43, atención MQA y proyecciones down/up MoE), Q8_0 (embeddings, lm_head y vision tower) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia `other` con nombre explícito) |
| Formato de pesos | `.2sw` (formato propietario de 2stroke, 60.861 tensores, 55,51 GB / 51,70 GiB) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE con 128 expertos y top-10 activos, según detalla la model card de esta cuantización. La atención es de tipo MQA (multi-query attention). La build premix distribuye la precisión de forma jerárquica: los expertos dispersos se cuantizan a MXFP4 de 4 bits, las capas intermedias (GDP, FFN compartido y FFN denso) a NVFP4, las capas de borde y las proyecciones de atención y de los expertos down/up a FP8, y los embeddings, la cabeza de salida y el vision tower a Q8_0. El drafter especulativo es una capa MTP nativa con expertos MXFP4 y lineales FP8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable de esta build es la decodificación especulativa integrada mediante el drafter MTP, que en las mediciones del autor eleva el throughput de decodificación entre un 6% y un 66% según la tarea y la tasa de aceptación del borrador.

## Capacidades

- Generación de texto y razonamiento en modo conversacional, con opción de activar o desactivar el modo de pensamiento (`enable_thinking`).
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), con vision tower cuantizado a 8 bits.
- Capacidad de código y matemáticas, evidenciada por la evaluación en dominios HumanEval y GSM8K.
- Decodificación especulativa nativa mediante drafter MTP de una capa.
- Servido mediante API compatible con OpenAI en el endpoint `/v1` del motor 2stroke.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistente multimodal en local para estaciones de trabajo con Apple Silicon de 64 GB: el modelo cabe en memoria unificada (51,70 GiB) y ofrece 61,2 tok/s en decodificación plana y hasta 77,0 tok/s con decodificación especulativa en un M1 Ultra, lo que permite uso interactivo con imágenes y texto sin depender de la nube.
- Servicio de chat compatible con OpenAI en infraestructura propia: el motor 2stroke expone `http://127.0.0.1:8080/v1` con el identificador `nemochonk-nano-95b`, de modo que cualquier cliente compatible con la API de OpenAI puede conectarse sin cambios de código.
- Procesamiento por lotes en GPU profesional: en una RTX PRO 6000 Blackwell (96 GB) el prefill alcanza 11.853 tok/s con `pp512` y 16.537 tok/s con `pp2048`, adecuado para cargas de resumen o clasificación de documentos con imágenes.
- Generación de código asistida en entornos con memoria limitada: la evaluación en HumanEval muestra una divergencia KL de 0,0549 y un 96,09% de acuerdo top-1 frente al modelo nativo, por lo que la pérdida de calidad es acotada para tareas de programación.
- Razonamiento matemático en pipelines de evaluación: el dominio GSM8K mantiene un 95,32% de acuerdo top-1 y un incremento de perplejidad de +3,58% respecto al original, suficiente para prototipado de solucionadores paso a paso.
- Despliegue en clústeres de memoria unificada como DGX Spark (128 GB): con 3.820 tok/s de prefill en `pp2048` y hasta 79,5 tok/s con especulación, resulta viable para servir a varios usuarios concurrentes con caché KV de 4 bits.
- Integración en flujos de verificación de integridad de modelos: el archivo incluye SHA-256 verificado y el motor ofrece `2stroke models verify` para comprobar cabecera, secciones y hashes de cada tensor antes de servir en producción.

## Benchmarks y rendimiento

Calidad frente al modelo nativo `mistralai/NemoChonk-Nano-95B-A7B-Preview` (KV en FP16 nativo), evaluada sobre 32 ventanas de 1.024 tokens (32.752 tokens puntuados) con caché KV `turbo4` de 4 bits:

| Dominio (8.188 tok cada uno) | Divergencia KL | Acuerdo top-1 | Acuerdo top-5 | dPPL |
|---|---:|---:|---:|---:|
| Code (HumanEval) | 0,0549 | 96,09% | 99,88% | +4,45% |
| Math (GSM8K) | 0,0614 | 95,32% | 99,85% | +3,58% |
| WikiText-2 (test) | 0,0402 | 90,28% | 99,79% | +2,75% |
| UltraChat (test_sft) | 0,0288 | 92,38% | 99,87% | +1,07% |
| Global (32.752 tok) | 0,0463 | 93,52% | 99,85% | +2,96% |

Rendimiento medido con `2stroke serve` (v2026.12.18, temperatura 0, caché KV `turbo4`, `--prefix-cache=false`, `enable_thinking=False`):

| Hardware | Prefill pp512 | Prefill pp2048 | Decode plano (MTP off) | Decode especulativo (`--spec`) | Decode 4s / 8s (agg) |
|---|---:|---:|---:|---:|---:|
| AMD Strix Halo iGPU (gfx1151, unificada) | 1.164 tok/s | 1.571 tok/s | 44,9 tok/s | 47,7-66,5 tok/s | 111,1 / 145,8 |
| Apple M1 Ultra (Metal, 64 GB unificada) | 585 tok/s | 661 tok/s | 61,2 tok/s | 55,3-77,0 tok/s | 148,6 / 153,2 |
| NVIDIA DGX Spark (GB10, sm_121, 128 GB unificada) | 2.370 tok/s | 3.820 tok/s | 50,2 tok/s | 57,5-79,5 tok/s | 104,6 / 157,9 |
| NVIDIA RTX PRO 6000 Blackwell (sm_120, 96 GB) | 11.853 tok/s | 16.537 tok/s | 198,9 tok/s | 230,6-329,5 tok/s | 602,2 / 863,9 |

El rango del decode especulativo refleja la variación entre prosa y código con `--spec-tokens=3`.

## Requisitos de hardware

- VRAM estimada: pesos en GPU de 47,56 a 48,43 GiB; archivo total de 55,51 GB (51,70 GiB).
- Cabe en Apple Silicon con 64 GB de memoria unificada (verificado en M1 Ultra).
- Cabe en GPUs con 48 GB o más de VRAM; la RTX PRO 6000 Blackwell de 96 GB es la referencia medida.
- Sistemas de memoria unificada de 128 GB como NVIDIA DGX Spark (GB10) e iGPU AMD Strix Halo (gfx1151) también soportados.
- No se ha medido en GPUs de consumo como RTX 4090 (24 GB), que no tienen capacidad para los pesos.
- Despliegue: exclusivamente mediante el motor 2stroke (`2stroke pull`, `2stroke chat`, `2stroke serve --port=8080`), con interfaz web integrada y API compatible con OpenAI.
- Throughput de referencia: 198,9 tok/s en decodificación plana y hasta 329,5 tok/s con especulación en RTX PRO 6000 Blackwell; 44,9 a 66,5 tok/s en Strix Halo.
- Opciones de offload de memoria y decodificación especulativa configurables en 2stroke.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkootrAI/NemoChonk-Nano-95B-A7B-Preview-premix | 95B totales / 7B activos | no disponible | `.2sw` (2stroke) | Mistral 5 Ecosystem Open-Weight | Hugging Face, 0 descargas, 0 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95B totales / 7B activos | no disponible | MXFP4/BF16 nativo (63,29 GB) | Mistral 5 Ecosystem Open-Weight | Hugging Face, modelo oficial de Mistral AI |
| Otras cuantizaciones del mismo base (GGUF, MLX) | 95B totales / 7B activos | no disponible | GGUF / MLX | Sujeta a la licencia del base | no disponible en la información proporcionada |

La diferencia clave frente al original es el tamaño (55,51 GB frente a 63,29 GB) y la inclusión del drafter especulativo y el vision tower cuantizado; frente a cuantizaciones GGUF o MLX, la diferencia es el motor de ejecución, ya que esta build solo funciona en 2stroke.

## Limitaciones y advertencias

- El archivo `.2sw` solo se ejecuta en el motor 2stroke; no es compatible con GGUF, Safetensors, MLX, vLLM, llama.cpp, Ollama ni TGI.
- Es una cuantización no oficial, no afiliada ni respaldada por Mistral AI; la calidad puede diferir del modelo original.
- La cuantización introduce pérdida medible: divergencia KL global de 0,0463, acuerdo top-1 del 93,52% y aumento de perplejidad de +2,96% frente al original, con mayor degradación en código (+4,45% dPPL) y matemáticas (+3,58% dPPL).
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo generativo, requiere validación en producción.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Longitud de contexto: no disponible.
- Restricciones de uso comercial: sujetas a la Mistral 5 Ecosystem Open-Weight License; debe consultarse el archivo `LICENSE.md` del repositorio antes de uso comercial.
- El rendimiento medido en RTX PRO 6000 Blackwell corresponde a una tarjeta Max-Q de 300 W, por lo que las cifras pueden variar en otras configuraciones.
- El throughput especulativo depende de la tasa de aceptación del drafter y varía entre prosa y código.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/SkootrAI/NemoChonk-Nano-95B-A7B-Preview-premix
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor 2stroke (GitHub): https://github.com/SkootrAI/2stroke
- Skootr: https://skootr.ai
- Script de instalación de 2stroke: https://skootr.ai/2stroke.sh
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
