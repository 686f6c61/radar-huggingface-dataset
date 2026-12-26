# tonydamage/Dialog-DCN-1-1.7B-NVFP4A16

## Resumen

Dialog-DCN-1-1.7B-NVFP4A16 es una versión cuantizada en NVFP4 (W4A16, solo pesos) de PolyAI/Dialog-DCN-1-1.7B, un modelo de decisión sobre audio desarrollado originalmente por PolyAI. En lugar de transcribir audio o generar texto libre, el modelo responde preguntas de opción múltiple directamente a partir de la señal de audio, tanto de grabaciones como de flujos en directo. Está pensado para tareas de clasificación y decisión sobre contenido hablado: identidad del hablante, intención, atributos prosódicos y similares.

La derivada ha sido publicada por el usuario tonydamage y aplica una cuantización de solo pesos mediante NVIDIA llm-compressor (receta NVFP4A16, sin datos de calibración ni entrenamiento adicional). El resultado reduce el tamaño del repositorio de 3,8 GiB en bf16 a unos 2,05 GB, manteniendo casi intacta la precisión frente al modelo original: en un subconjunto estratificado de EARS-bench obtiene 0,923 frente a 0,927 en bf16. Es relevante para despliegues en producción con vLLM porque permite servir el modelo con menos memoria residente (~5,0 GiB frente a ~7,5 GiB) en hardware con soporte de FP4 o con kernels Marlin W4A16.

La arquitectura subyacente deriva de Qwen3-ASR-1.7B (familia Qwen3, con torre de audio y proyector multimodal), e incluye 1.700 millones de parámetros en el modelo base, de los cuales las capas lineales del LLM se han cuantizado a NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-ASR) con torre de audio y proyector multimodal; 196 capas lineales del LLM cuantizadas |
| Parametros totales | 1,7B (según nombre y modelo base; recuento de parámetros no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A16 solo pesos: fp4_e2m1 con escalas fp8_e4m3 por bloque 1x16 y escala global fp32; activaciones en bf16; formato compressed-tensors `nvfp4-pack-quantized` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (obra derivada de PolyAI/Dialog-DCN-1-1.7B y Qwen3-ASR-1.7B) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Dialog-DCN-1-1.7B es un fine-tune de Qwen3-ASR-1.7B, un modelo de reconocimiento automático de voz de la familia Qwen3. Sobre esa arquitectura, PolyAI añadió un mecanismo de decisión que obliga al modelo a elegir entre opciones dadas a partir del audio, en lugar de generar una transcripción o texto libre. La derivada aquí descrita no ha recibido entrenamiento adicional: es una cuantización post-entrenamiento (PTQ) pura realizada con llm-compressor 0.16.0 usando la receta `QuantizationModifier` con esquema `NVFP4A16`, observer `memoryless_mse` y `ignore` sobre `lm_head`, `audio_tower` y `multi_modal_projector`. Se cuantizaron únicamente las 196 capas lineales del LLM; la torre de audio y el proyector se mantienen en bf16 porque la implementación de Qwen3-ASR en vLLM no carga esos pesos empaquetados.

No se usaron datos de calibración ni se incluyó contenido de datasets. El `lm_head` se mantiene en bf16 y el motor Dialog-DCN lo poda en tiempo de carga.

## Capacidades

- Respuesta a preguntas de opción múltiple sobre audio: el modelo devuelve la opción elegida y su probabilidad, sin generar texto.
- Procesamiento de grabaciones de audio y de flujos en directo (streaming de PCM de 16 kHz).
- Clasificación de contenido hablado (pipeline `audio-classification`).
- Evaluado en EARS-bench, que cubre tareas como identidad del hablante, énfasis frente a significado, grado de acorde y tipo de error de TTS.
- Servido mediante vLLM con la API del repositorio Dialog-DCN (`/v1/ask` para audio grabado y `WS /v1/stream` para directo).
- Soporte de cuantización compressed-tensors para despliegue con menor huella de memoria.

## Casos de uso

- Atención al cliente en tiempo real: el modelo puede clasificar la intención del cliente a partir de una grabación o flujo de audio y disparar la respuesta adecuada sin necesidad de transcripción intermedia, reduciendo latencia y coste.
- Enrutamiento de llamadas en centralitas: dado un audio entrante, decidir entre opciones (ventas, soporte, facturación) mediante la probabilidad asignada a cada opción.
- Control de calidad de locuciones TTS: evaluar grabaciones sintéticas para detectar tipos de error concretos (por ejemplo, correctitud de pronunciación o entonación) eligiendo entre categorías definidas.
- Análisis de reuniones y entrevistas: etiquetar fragmentos de audio según atributos definidos por el usuario (hablante, tono, tema) mediante preguntas de opción múltiple formuladas sobre la marcha.
- Moderación y verificación de hablante: comprobar en streaming si la voz coincide con una identidad esperada o pertenece a una categoría conocida, usando la salida probabilística del modelo.
- Integración en pipelines de CI/CD o análisis por lotes: ejecutar `/v1/ask` sobre un conjunto de grabaciones para generar etiquetas de decisión reutilizables por otros sistemas.

## Benchmarks y rendimiento

| Prueba | NVFP4A16 | bf16 (referencia) | Diferencia |
|---|---|---|---|
| EARS-bench (subconjunto estratificado: 520 preguntas, 13 de 38 conjuntos, 5 pistas, semilla 42) | 0,923 | 0,927 | -0,4 pp (4 regresiones, 2 mejoras) |
| Golden-set A/B en grabaciones de prueba del repo | 0/4 cambios de argmax | — | Sin cambios |
| Memoria residente del contenedor de servicio | ~5,0 GiB | ~7,5 GiB | ~2,5 GiB menos |
| Tamaño de pesos | 2,05 GB | 3,8 GiB | — |

La puntuación de EARS sigue la regla documentada: la probabilidad de la opción dorada debe ser estrictamente superior a la de todas las demás; empate cuenta como fallo. Las diferencias observadas se atribuyen a juicios perceptivos limítrofes. Medido en DGX Spark (GB10) con vLLM 0.36 el 2026-12-26.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5,0 GiB residentes para el contenedor de servicio (frente a ~7,5 GiB en bf16 con el mismo presupuesto de KV), según las mediciones del autor en DGX Spark.
- GPU recomendadas: NVIDIA GB10 (SM 12.x), que ejecuta los pesos NVFP4 mediante el kernel Marlin W4A16; GPUs con SM 10.0 o superior, donde se usan las rutas FP4 nativas. Otras GPUs no están documentadas en la información disponible.
- Cabe en GPU de consumidor en función de la VRAM total; el repositorio no detalla modelos concretos compatibles.
- Opciones de despliegue: vLLM con compressed-tensors y el servidor Dialog-DCN (`python -m dialog_dcn.server --model <repo o carpeta> --port 8000`), con endpoints `/v1/ask` y `WS /v1/stream`. Otras herramientas (llama.cpp, Ollama, TGI) no constan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en EARS-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dialog-DCN-1-1.7B-NVFP4A16 (este) | 1,7B (cuantizado W4A16) | No disponible | 0,923 (subconjunto 520 preguntas) | Apache-2.0 | Hugging Face, vLLM |
| PolyAI/Dialog-DCN-1-1.7B (bf16) | 1,7B | No disponible | 0,927 (mismo subconjunto) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-ASR-1.7B (base) | 1,7B | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de decisión sobre audio en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: aunque el modelo no genera texto libre, elige entre opciones dadas; una elección errónea en juicios perceptivos limítrofes puede propagarse como falsa etiqueta en producción.
- La cuantización introduce una pérdida pequeña pero medible (-0,4 pp en EARS-bench, 4 regresiones frente a 2 mejoras).
- No dispone de datos documentados sobre sesgos conocidos, longitud de contexto ni idiomas soportados; conviene evaluar antes de usarlo con idiomas distintos del inglés.
- Licencia Apache-2.0, con términos derivados: es obra derivada de PolyAI/Dialog-DCN-1-1.7B, que a su vez es fine-tune de Qwen/Qwen3-ASR-1.7B. Los avisos y licencias originales (`NOTICE`, `LICENSE-Qwen3-ASR`) se incluyen en el repositorio; las condiciones de reutilización comercial deben revisarse contra esos documentos.
- La torre de audio y el proyector multimodal permanecen en bf16, por lo que el ahorro de memoria no es proporcional al tamaño de pesos cuantizados.
- El rendimiento en hardware SM 12.x usa el kernel Marlin W4A16 en lugar de cómputo FP4 nativo; el autor no documenta latencia ni throughput en otras GPUs.
- El alcance del recuento de parámetros no está verificado; no conviene inferir VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tonydamage/Dialog-DCN-1-1.7B-NVFP4A16
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1-1.7B
- Modelo Qwen3-ASR base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio Dialog-DCN: https://github.com/PolyAI-LDN/dialog-dcn-1
- NVIDIA llm-compressor: https://github.com/vllm-project/llm-compressor
- Página del modelo original en PolyAI: https://poly.ai/dialog-dcn-1
