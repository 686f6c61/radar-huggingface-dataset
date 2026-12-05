# This-Is-NPC/Qwen4-35B-A3B-NPU2-Q3

## Resumen

Qwen4-35B-A3B-NPU2-Q3 es un paquete de pesos pre-cuantizados del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parametros totales y 3000 millones activos por token, empaquetado especificamente para su ejecucion en las NPU AMD XDNA2 (arquitectura AIE2P). Lo publica el usuario This-Is-NPC bajo licencia Apache 2.0, y no se trata de un modelo entrenado desde cero, sino de una distribucion de inferencia optimizada para hardware de PC con IA integrada.

El paquete resuelve un problema concreto: hacer viable un modelo MoE de 35B en un equipo con 24 GB de RAM y una NPU AMD, mediante una cuantizacion mixta muy agresiva en las capas de expertos enrutados (Q3_A64 ponderada con imatrix, 3,50 bits por peso) y manteniendo en Q4_K o BF16 las capas criticas (atencion, DeltaNet, capas densas, lm_head y el modulo MTP de decodificacion especulativa). La integracion con FastFlowLM (FLM) permite lanzarlo con un unico comando y una etiqueta de modelo.

La relevancia actual radica en que demuestra la viabilidad de servir modelos MoE de gran tamano en NPU de consumo con decodificacion especulativa multi-token (MTP) y tasas de aceptacion superiores al 60%, alcanzando hasta 14,62 tok/s sostenidos. Es un artefacto de despliegue, no una publicacion de investigacion, por lo que la informacion sobre entrenamiento, benchmarks o idiomas es practicamente inexistente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet, atencion y modulo MTP (multi-token prediction) |
| Parametros totales | 35B (Qwen4-35B-A3B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 4096 tokens en la medicion reportada (limite real del modelo base: no disponible) |
| Tipos de cuantizacion | Mixta: Q3_A64 imatrix (3,50 bpw) en expertos enrutados (capas 4-35); Q4_K/BF16 en capas 0-3 y 36-39, densas, atencion, DeltaNet, shared, HC, PLE, lm_head y MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | q4nx (formato propio de FastFlowLM para NPU) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, que incorpora capas DeltaNet (atencion lineal de estado recurrente) junto con atencion tradicional y un modulo MTP (multi-token prediction) para decodificacion especulativa. La model card no aporta informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO; esos datos corresponden al modelo original y no se detallan en este paquete.

La innovacion tecnica de esta publicacion esta en el empaquetado, no en el entrenamiento: una cuantizacion mixta que aplica Q3_A64 ponderada por imatrix solo a los expertos enrutados de las capas intermedias (4 a 35), preservando en precision casi completa las capas de borde y todos los modulos sensibles (atencion, DeltaNet, lm_head, MTP). El paquete incluye tres ficheros: `model.q4nx` (16,93 GiB), `mtp.q4nx` (578,7 MiB) y `ple_ngram.q4nx` (14 GiB, mapeado en memoria). El modulo MTP permite decodificacion especulativa con una tasa de aceptacion medida del 60,3%-61,8%, equivalente a 2,28 tokens por ciclo.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque la cuantizacion Q3 en expertos puede degradar tareas de razonamiento complejo.
- Codigo y matematicas: presumiblemente soportadas por el modelo base, pero sin verificacion en la model card.
- Decodificacion especulativa multi-token (MTP) integrada, con aceptacion del 60,3%-61,8%.
- Ejecucion en NPU AMD XDNA2 (AIE2P) mediante FastFlowLM, con gestion de buffers fijados en NPU (~4,9 GiB).
- Soporte de contexto configurable via `--ctx-len` (medido a 4096 tokens).
- Tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles con Ryzen AI: el paquete esta disenado para ejecutarse en equipos con NPU XDNA2 y 24 GB de RAM, permitiendo servir un MoE de 35B sin GPU dedicada.
- Asistentes de escritorio offline: con 11,91 GiB de RSS en host y cero swap, es adecuado para asistentes que deben funcionar sin conexion y con consumo energetico bajo en NPU.
- Procesamiento de documentos con contexto medio: la ventana de 4096 tokens permite resumir articulos, correos o informes tecnicos en local.
- Generacion de codigo asistida en IDE: la velocidad sostenida de 14,62 tok/s hace viable autocompletado y explicacion de fragmentos en un flujo interactivo.
- Prototipado de agentes con decodificacion especulativa: el modulo MTP acelera la generacion en escenarios multi-turno donde la latencia importa.
- Evaluacion de cuantizaciones en NPU: util para investigadores que comparan Q3_A64 con imatrix frente a otras recetas en hardware AMD.
- Despliegue en entornos con restricciones de memoria: el uso de mmap para `ple_ngram.q4nx` (14 GiB) reduce la presion sobre RAM fisica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos son de rendimiento de inferencia en Ryzen AI 5 340 (XDNA2, `--ctx-len 4096`, sin variables de entorno):

| Metrica | Valor medido |
|---|---|
| Host RSS | 11,91 GiB |
| Memoria total (incl. BOs NPU fijados ~4,9 GiB) | ~16,4 GiB |
| Swap | 0 |
| Aceptacion MTP | 60,3%-61,8% |
| Tokens por ciclo | 2,28 |
| Throughput sostenido | 14,62 tok/s |
| Throughput pico | 22,38 tok/s |
| Tamano `model.q4nx` | 16,93 GiB |
| Tamano `mtp.q4nx` | 578,7 MiB |
| Tamano `ple_ngram.q4nx` | 14 GiB (mmap) |

## Requisitos de hardware

- RAM: 24 GB recomendados; medido con 11,91 GiB de RSS en host y ~16,4 GiB totales incluyendo buffers NPU.
- NPU: AMD XDNA2 (AIE2P), probado en Ryzen AI 5 340.
- GPU dedicada: no requerida; el paquete esta orientado a NPU, no a CUDA.
- Almacenamiento: ~32,9 GB de repo (los tres ficheros q4nx suman aproximadamente 31,5 GiB).
- Software: FastFlowLM (FLM) con la etiqueta `qwen4-moe:35b-a3b-q3`.
- Despliegue alternativo: no disponible; el formato q4nx es especifico de FLM y no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 14,62 tok/s sostenidos y 22,38 tok/s pico en el hardware medido.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NPU2-Q3 | 35B | 3B | 4096 (medido) | q4nx | Apache 2.0 | NPU AMD XDNA2 |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | safetensors (presumible) | no disponible | GPU |
| Otros MoE ~30B en GGUF | ~30B | variable | variable | GGUF | variable | CPU/GPU |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a caracteristicas estructurales; el paquete q4nx no es portable a otros runtimes, lo que limita la comparacion directa.

## Limitaciones y advertencias

- La cuantizacion Q3_A64 en expertos enrutados puede degradar razonamiento, matematicas y codigo frente al modelo base en BF16.
- No hay benchmarks de calidad publicados; el rendimiento real en tareas downstream es desconocido.
- La ventana de contexto medida es de 4096 tokens; no se documenta el limite maximo del modelo base ni el soportado por FLM.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingue.
- El formato q4nx es propietario de FastFlowLM y solo funciona en NPU AMD XDNA2; no hay portabilidad a GPU o CPU.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-05); no hay validacion de la comunidad.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales no reflejados aqui.
- El uso de mmap para `ple_ngram.q4nx` (14 GiB) requiere almacenamiento rapido para evitar penalizaciones de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/This-Is-NPC/Qwen4-35B-A3B-NPU2-Q3
- FastFlowLM: no disponible en la informacion proporcionada
- Documentacion de AMD XDNA2 / AIE2P: no disponible en la informacion proporcionada
- Paper o blog del modelo base Qwen4-35B-A3B: no disponible en la informacion proporcionada
