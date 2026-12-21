# Qapdex/idun-one-rkllm-models

## Resumen

Idun One RKLLM Models es un artefacto de inferencia en formato `.rkllm` derivado de Qwen2.5-1.5B-Instruct, publicado por Qapdex para ejecutarse en la NPU de los SoC Rockchip RK3576 (y compatibles como RK3588). No es un modelo cargable con `transformers`: se trata de un binario cuantizado en W8A8 generado mediante el pipeline de RKLLM-Toolkit 1.3.1 y consumido por el runtime RKLLM (`rknn-llm`). Su proposito es habilitar inferencia de un LLM de 1.5B parametros completamente en dispositivo (on-device) en placas embebidas como Sige5 o BPI-M5 Pro.

El modelo hereda la arquitectura y capacidades de Qwen2.5-1.5B-Instruct (transformer decoder-only, 1.5B parametros, contexto original de 32K en el modelo base) pero con la ventana de contexto limitada a 2048 tokens en este artefacto concreto. La cuantizacion W8A8 se realizo con 12 muestras de calibracion en aleman con formato ChatML, ampliadas posteriormente a 20 muestras en el repositorio `idun-sdk`, con una recuantizacion pendiente que reemplazara este fichero.

Su relevancia radica en que demuestra el flujo completo de despliegue de un LLM en NPU Rockchip para escenarios de triaje y guardarrailes en produccion, aunque la calidad de la cuantizacion en dispositivo aun no ha sido evaluada formalmente (evaluacion abierta, HER-4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.5B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (limitada en el artefacto; el base soporta 32K) |
| Tipos de cuantizacion | W8A8 (algoritmo `normal`, 2 nucleos NPU, optimization_level 0) |
| Idiomas soportados | Ingles (en), aleman (de) |
| Licencia | Apache-2.0 (modelo base); artefacto sin licencia separada estipulada |
| Formato de pesos | `.rkllm` (binario RKLLM, no safetensors ni GGUF) |
| Tamano del fichero | 2.051.409.748 bytes (~2.1 GB) |
| SHA-256 | `683cc3006158e3d6a6a9e325f696dc99dd2e8d0c34c87cdfec946abfe4f719d2` |
| Toolkit | RKLLM-Toolkit 1.3.1 (airockchip/rknn-llm, cp312) |
| Dispositivo objetivo | Rockchip RK3576 / RK3588 (NPU) |

## Arquitectura y entrenamiento

El artefacto no introduce entrenamiento nuevo: es una cuantizacion post-entrenamiento W8A8 de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion por query/key/value agrupada y RoPE, entrenado originalmente por Alibaba Qwen con datos multilingues (ingles y chino principalmente) y ajustado con instrucciones. El pipeline de RKLLM-Toolkit convierte los pesos a un formato ejecutable en la NPU Rockchip con cuantizacion de pesos y activaciones a 8 bits.

La calibracion se realizo con 12 muestras alemanas curadas a mano en formato ChatML en el momento de la publicacion; el dataset del repositorio `idun-sdk` se amplio a 20 muestras el 2026-12-21 y hay una recuantizacion en curso (run 50721019180) que sustituira este fichero. La generacion se ejecuto en GitHub Actions (ubuntu-latest, 16 GB RAM, x86_64, Python 3.12.16, run 50717208188). No se documenta RLHF, DPO ni innovaciones tecnicas adicionales en el artefacto.

## Capacidades

- Generacion de texto en ingles y aleman (idiomas declarados en la model card).
- Razonamiento y respuesta a instrucciones heredados de Qwen2.5-1.5B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas en este artefacto).
- Respuestas cortas de triaje y guardarrailes: la model card indica que las respuestas de triaje y guardrail son de un solo token o cortas.
- Contexto efectivo limitado a 2048 tokens en este artefacto.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Ejecucion en NPU Rockchip mediante el runtime RKLLM; existe una ruta alternativa de fallback en CPU con llama.cpp, pero no forma parte de este fichero.

## Casos de uso

- Triaje en dispositivo en placas RK3576: clasificar solicitudes o incidencias con respuestas de un solo token o muy cortas, aprovechando que el artefacto esta calibrado para ese tipo de salidas y se ejecuta en NPU sin conexion a la nube.
- Guardarrailes locales: filtrar o etiquetar entradas de usuario antes de enviarlas a un modelo mayor, con latencia baja al residir en el propio dispositivo.
- Asistentes embebidos en aleman para dispositivos industriales o de consumo: conversaciones breves con contexto de hasta 2048 tokens en placas Sige5 o BPI-M5 Pro.
- Clasificacion y extraccion de campos en formularios o tickets: el modelo de 1.5B es suficiente para tareas de etiquetado estructurado cuando la salida es corta.
- Prototipado de pipelines on-device: validar el flujo RKLLM-Toolkit -> runtime RKLLM en RK3576 antes de escalar a modelos mayores o a produccion.
- Fallback sin conectividad: inferencia local en entornos sin red donde no se puede depender de APIs en la nube, usando el runtime RKLLM en la NPU.
- Evaluacion comparativa de cuantizacion: servir como artefacto de referencia para medir el impacto de W8A8 frente al modelo base en tareas de triaje (evaluacion actualmente abierta, HER-4).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la calidad de la cuantizacion en dispositivo no ha sido evaluada todavia (evaluacion abierta, HER-4).

## Requisitos de hardware

- VRAM/RAM: el fichero ocupa ~2.1 GB; el modelo se carga en la NPU del RK3576/RK3588 con 2 nucleos NPU configurados. La model card menciona carga en CPU/float32 para el contexto maximo de 2048.
- GPU recomendadas: no aplica; el artefacto esta disenado para NPU Rockchip RK3576/RK3588, no para GPU NVIDIA/AMD.
- Consumer GPU: no es ejecutable en GPU de consumo con este formato; requeriria reconvertir el modelo base a otro formato (por ejemplo, GGUF o safetensors).
- Opciones de despliegue: runtime RKLLM (`rknn-llm`, API `RKLLM`) en el dispositivo objetivo; fallback en CPU mediante llama.cpp como ruta separada no incluida en este fichero.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Portabilidad: el artefacto se genero contra el contrato del toolkit/runtime RKLLM 1.3.1 y no es portable entre versiones de runtime o plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Idun One RKLLM (Qwen2.5-1.5B) | 1.5B | 2048 (artefacto) | `.rkllm` W8A8 | Apache-2.0 (base) | Hugging Face (Qapdex) |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K | safetensors | Apache-2.0 | Hugging Face (Qwen) |
| Qwen2.5-1.5B-Instruct GGUF (llama.cpp) | 1.5B | 32K (segun config) | GGUF (Q4/Q5/Q8) | Apache-2.0 | Hugging Face (comunidad) |

El artefacto de Qapdex es el unico de la comparativa orientado a NPU Rockchip; frente al modelo base pierde ventana de contexto (2048 frente a 32K) y anade dependencia del runtime RKLLM, pero gana ejecucion on-device en hardware embebido.

## Limitaciones y advertencias

- No es un modelo cargable con `transformers` ni `from_pretrained`; usar con el runtime RKLLM exclusivamente.
- Ventana de contexto reducida a 2048 tokens en este artefacto, muy por debajo de los 32K del modelo base.
- Calidad de cuantizacion W8A8 no evaluada (HER-4 abierto); no hay benchmarks publicados.
- Dataset de calibracion pequeno (12 muestras alemanas en la publicacion, 20 tras la ampliacion) y curado a mano; la recuantizacion pendiente (run 50721019180) sustituira este fichero.
- Solo idiomas declarados: ingles y aleman; el modelo base tiene sesgo hacia chino e ingles, y el artefacto no documenta evaluacion en castellano.
- Riesgo de alucinacion inherente a un modelo de 1.5B, agravado por la cuantizacion a 8 bits.
- Sin licencia separada estipulada para el artefacto: el uso y la redistribucion quedan a criterio de quien lo revise; se entrega "as is".
- Dependencia estricta de la version del runtime RKLLM (generado con 1.3.1); no portable entre versiones o plataformas.
- No se documenta soporte de tool calling, agentes ni modo thinking; las respuestas de triaje y guardrail son de un solo token o cortas.

## Enlaces

- Hugging Face: https://huggingface.co/Qapdex/idun-one-rkllm-models
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- RKLLM-Toolkit / rknn-llm: https://github.com/airockchip/rknn-llm
- Repositorio idun-sdk (documentacion de calibracion y benchmarks, referenciado en la model card): no disponible como URL directa en la informacion proporcionada
