# This-Is-NPC/Qwen4-35B-A3B-NPU2-16GB

## Resumen

Qwen4-35B-A3B-NPU2-16GB es un paquete pre-cuantizado del modelo Qwen4-35B-A3B, publicado por el usuario This-Is-NPC, orientado a la ejecución local sobre NPUs AMD XDNA2 (AIE2P) mediante el runtime FastFlowLM (FLM). No se trata de un modelo entrenado desde cero, sino de una distribución de pesos optimizada para caber en aproximadamente 16 GB de memoria RAM de sistema manteniendo una calidad de cuantización alta. El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, según se deduce de la nomenclatura A3B.

La relevancia de este paquete reside en que demuestra la viabilidad de ejecutar un modelo MoE de 35B en hardware de consumo con NPU integrada (por ejemplo, un Ryzen AI 5 340) sin recurrir a swap y con un tiempo de carga de 28,8 segundos. Incorpora decodificación especulativa mediante Multi-Token Prediction (MTP), con una tasa de aceptación medida del 62,2 % (2,22 tokens por ciclo), y emplea una estrategia de cuantización mixta calibrada con imatrix que asigna distintos niveles de bits por peso según la sensibilidad de cada capa.

El paquete se distribuye bajo licencia Apache 2.0 e incluye los artefactos `model.q4nx` (14,33 GiB), `mtp.q4nx` (470,7 MiB) y `ple_ngram.q4nx` (14 GiB, cargado por mmap). Está pensado exclusivamente para el ecosistema FastFlowLM sobre NPU AMD, no para GPU o CPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas DeltaNet y MTP; empaquetado para NPU AMD XDNA2 (AIE2P) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 4096 tokens (configuración medida; no se especifica máximo teórico) |
| Tipos de cuantizacion | Mixta: Q4_K/BF16 en capas densas, atención, DeltaNet, shared, lm_head y MTP denso; Q3_A64 (3,50 bpw) en capas 0-3 y 36-39, las 40 matrices `down_proj` y expertos enrutados MTP; Q2_A32_256 (2,625 bpw, MSE-ALS grupo 32) en expertos `up_proj`/`gate_proj` de capas 4-35 |
| Idiomas soportados | No disponible (la model card menciona precisión exacta en portugués, matemáticas y Python, pero no una lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.q4nx` (formato propietario de FastFlowLM): `model.q4nx`, `mtp.q4nx`, `ple_ngram.q4nx` |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 35B parámetros totales y 3B activos, e incorpora capas DeltaNet (atención lineal) junto con módulos densos de atención clásica, según se deduce de la descripción de la cuantización. El paquete incluye un cabezal MTP (Multi-Token Prediction) que actúa como mecanismo de decodificación especulativa, y un componente `ple_ngram` cargado mediante mmap que presumiblemente implementa un mecanismo de n-gramas para predicción de tokens auxiliar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card solo documenta el proceso de cuantización: calibración con imatrix y asignación diferenciada de precisión por capa (MSE-ALS con grupos de 32 para los expertos intermedios), buscando minimizar la pérdida de calidad en las capas más sensibles (primeras y últimas, y todas las `down_proj`).

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento matemático: la model card reporta "exactitud exacta" en pruebas de matemáticas (sin especificar el benchmark).
- Generación de código: se reporta precisión exacta en Python.
- Capacidad multilingüe: se menciona precisión exacta en portugués, aunque no se detalla la lista completa de idiomas.
- Decodificación especulativa con MTP: 62,2 % de aceptación, 2,22 tokens por ciclo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking explícito: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Inferencia local en portátiles con NPU AMD XDNA2: el paquete está diseñado para ejecutarse con `flm run qwen4-moe:35b-a3b-16gb --ctx-len 4096` en equipos como el Ryzen AI 5 340, con un consumo de RAM de 12,83 GiB y sin swap, lo que permite desplegar un modelo de 35B en un portátil de consumo.
- Asistentes de código en local para Python: la model card reporta precisión exacta en Python, por lo que puede emplearse como asistente de autocompletado o revisión de código en entornos sin conexión.
- Procesamiento de documentos en portugués: al reportarse precisión exacta en portugués, es adecuado para tareas de resumen o extracción sobre textos en ese idioma dentro de la ventana de 4096 tokens.
- Razonamiento matemático en entornos educativos o de análisis: útil para resolver problemas paso a paso en local, sin depender de APIs externas.
- Prototipado de pipelines de IA en hardware NPU: sirve como banco de pruebas para desarrolladores que quieran evaluar FastFlowLM y la aceleración XDNA2 antes de invertir en infraestructura GPU.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local y bajo licencia Apache 2.0, permite procesar datos sensibles sin enviarlos a la nube.
- Evaluación de técnicas de cuantización mixta: investigadores pueden usar este paquete como referencia para estudiar el impacto de Q2/Q3/Q4 por capa en la calidad final.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Solo se reportan métricas de ejecución:

| Metrica | Valor |
|---|---|
| RAM del host (RSS) | 12,83 GiB |
| RAM total (incl. BOs NPU fijados) | ~14,1 GiB |
| Tiempo de carga | 28,8 s |
| Aceptación MTP | 62,2 % (2,22 tok/ciclo) |
| Contexto medido | 4096 tokens |
| Hardware de medida | Ryzen AI 5 340 (XDNA2) |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- RAM: aproximadamente 14,1 GiB en total (12,83 GiB de RSS del host más ~1,3 GiB de buffers de NPU fijados), sin swap.
- Almacenamiento: el repositorio ocupa 30 GB; los artefactos principales son `model.q4nx` (14,33 GiB), `mtp.q4nx` (470,7 MiB) y `ple_ngram.q4nx` (14 GiB, mmap).
- NPU: AMD XDNA2 (AIE2P), probado en Ryzen AI 5 340.
- GPU: no aplica; el paquete está diseñado para NPU AMD, no para CUDA.
- ¿Cabe en GPU de consumo? No disponible; el formato `.q4nx` es específico de FastFlowLM y no es compatible con llama.cpp, vLLM u Ollama.
- Despliegue: exclusivamente mediante FastFlowLM (`flm run`).
- Latencia y throughput: no se reportan tokens por segundo absolutos; solo la tasa de aceptación MTP (2,22 tok/ciclo) y el tiempo de carga (28,8 s).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NPU2-16GB | 35B | 3B | 4096 (medido) | Apache 2.0 | NPU AMD XDNA2 |
| Qwen4-35B-A3B (base) | 35B | 3B | No disponible | No disponible | GPU/CPU genérico |
| Otros MoE de ~30-40B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente sobre modelos comparables en la documentación proporcionada para establecer una comparativa rigurosa de rendimiento.

## Limitaciones y advertencias

- El paquete solo funciona con FastFlowLM sobre NPU AMD XDNA2; no es portable a GPU NVIDIA, CPU genérica ni otros runtimes.
- La cuantización agresiva en los expertos intermedios (Q2_A32_256, 2,625 bpw) puede degradar la calidad en tareas distintas a las validadas (portugués, matemáticas, Python).
- La ventana de contexto medida es de 4096 tokens; no se documenta el máximo soportado ni el comportamiento más allá de esa longitud.
- No se han publicado benchmarks estándar de calidad, por lo que no es posible comparar su rendimiento con el modelo base sin evaluaciones propias.
- La lista de idiomas soportados no está documentada; solo se valida el portugués.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos de lenguaje.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el formato `.q4nx` y la dependencia de FastFlowLM pueden limitar la integración en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-05; se trata de una publicación muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/This-Is-NPC/Qwen4-35B-A3B-NPU2-16GB
- FastFlowLM (runtime referenciado en la model card): no disponible como enlace en la información proporcionada
- Paper o blog del modelo base Qwen4-35B-A3B: no disponible
- Repositorio o demo adicional: no disponible
