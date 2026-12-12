# Rin1101/Qwen4-35B-A3B-ReBF

## Resumen

Qwen4-35B-A3B-ReBF es un paquete de pesos del modelo Qwen4-35B-A3B de Alibaba Qwen, reempaquetado por el desarrollador independiente Rin1101 en el formato ReBF (Recomputed Bit-Folding o similar, segun la nomenclatura del autor). No es un modelo nuevo ni un fine-tune: los pesos BF16 originales se conservan sin perdida y se re-codifican en un formato propietario que permite ejecutar el modelo en memoria muy inferior a su tamano fisico. El repositorio ocupa 94,4 GB y contiene 2.825.352.355 parametros segun safetensors, aunque la model card declara 113,65 GB de pesos BF16 y una arquitectura MoE de 35B totales con 3B activos.

La propuesta tecnica es radical: en lugar de cuantizar (perder precision) o destilar (perder capacidad), ReBF explota la entropia real de los pesos BF16 (10,48 bits efectivos frente a 16 teoricos) y la naturaleza dispersa de los MoE para mantener solo una parte de los expertos en memoria, leyendo el resto desde disco a medida que los tokens los necesitan. El autor demuestra 113,65 GB de modelo corriendo en un Mac mini de 16 GB con presion de memoria normal y sin swap, a 3,38 tok/s en modo exacto.

Es relevante ahora porque abre la puerta a ejecutar modelos MoE de gran tamano en hardware consumer Apple Silicon sin degradar la salida respecto al modelo original. La contrapartida es que requiere un motor propio (ReBF), no es compatible con llama.cpp, Ollama nativo ni transformers, y la velocidad es baja comparada con una cuantizacion agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), segun tags `qwen4_moe` |
| Parametros totales | 35B declarados en el nombre; 2.825.352.355 en safetensors del repo (discrepancia no aclarada) |
| Parametros activos | 3B (por el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No es cuantizacion; re-codificacion lossless BF16 a 11,2-11,4 bits por peso (layout GPU) o 10,515 bits (decodificacion valor a valor) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en formato ReBF (no GGUF, no MLX estandar) |
| Tamano del repo | 94,4 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Libreria | mlx (Apple Silicon) |
| Fecha de creacion | 2026-12-11 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parametros totales y 3B activos por token, desarrollado por Qwen (Alibaba). Rin1101 no entrena ni modifica el modelo: el paquete ReBF conserva el 100% de los pesos BF16 originales, verificados bit a bit en las 30.720 matrices de expertos contra el checkpoint original. La innovacion esta en el formato y el motor de ejecucion, no en el modelo.

Tecnicamente, ReBF se apoya en tres observaciones: (1) los pesos BF16 de estos checkpoints tienen una entropia real de 10,48 bits, por lo que caben en 11,2-11,4 bits sin perdida; (2) los pesos vecinos aportan como maximo 0,009 bits de informacion mutua, lo que permite comprimir de forma casi independiente; (3) en un MoE, cada token activa solo una fraccion de los expertos, de modo que el resto puede residir en disco y leerse bajo demanda. El motor calcula directamente sobre los pesos empaquetados y mantiene la aritmetica identica a mlx-lm en modo exacto: logits iguales en 360 de 360 pasos segun el autor. No hay RLHF ni DPO adicionales; se heredan los del modelo base.

## Capacidades

- Generacion de texto y razonamiento: el modelo escribe su razonamiento antes de la respuesta, como el original (etiquetas think), y el servidor devuelve el razonamiento separado del texto final (`thinking` o `reasoning_content`).
- Codigo y matematicas: capacidades heredadas del Qwen4-35B-A3B base, no documentadas de forma especifica en este paquete.
- Tool calling / function calling: no documentado en la model card del paquete; depende de las capacidades del modelo base.
- Agentes y razonamiento multi-paso: no documentado en este paquete.
- Multilingue: no disponible; la model card no lista idiomas.
- Vision: el paquete incluye la parte de vision del original sin cambios (`aux.safetensors`), pero el motor ReBF no la carga, por lo que en la practica es solo texto.
- API compatible con Ollama y OpenAI chat: el servidor local (`serve.py`) expone ambos protocolos en el puerto 11434.
- Modo exacto y modo rapido: el modo exacto reproduce bit a bit la salida de mlx-lm; el modo rapido puede divergir donde dos tokens estan casi empatados.

## Casos de uso

- Ejecucion de un MoE de 35B en Apple Silicon consumer: un Mac mini de 16 GB puede correr el modelo completo con 9,5 GB de presupuesto de memoria a 3,38 tok/s, sin swap y con presion de memoria normal, segun las trazas del autor.
- Investigacion sobre compresion lossless de pesos: el paquete sirve como referencia reproducible para estudiar la entropia real de checkpoints BF16 y tecnicas de re-codificacion sin perdida.
- Validacion de conformidad de pesos: el script `conformance.py` compara las 30.720 matrices de expertos contra los bytes originales, util para auditar pipelines de empaquetado.
- Prototipado de asistentes conversacionales locales: el servidor expone API compatible con OpenAI y Ollama, lo que permite conectar clientes existentes apuntando a la direccion local.
- Despliegue en portatiles Apple de 64 GB: en un M5 Pro con presupuesto de 20-30 GB se alcanzan 10,79-12,87 tok/s en modo exacto y 14,76-19,21 en modo rapido, suficiente para generacion interactiva con razonamiento.
- Benchmarking de motores de inferencia: comparar latencia y throughput entre modos exacto y rapido con distintos presupuestos de memoria (10, 20, 30 GB) sobre el mismo modelo y hardware.
- Educacion y demostraciones: mostrar que un modelo de 113,65 GB puede ejecutarse en 16 GB sin cuantizar es un caso didactico sobre memoria virtual y acceso a disco bajo demanda.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad con ocho prompts de 160 tokens cada una, siempre el token mas probable, el 2026-12-11:

| Maquina | Presupuesto memoria | Exacto (tok/s) | Rapido (tok/s) | Expertos leidos de disco por token | Expertos en memoria |
|---|---|---|---|---|---|
| Apple M6, 16 GB (Mac mini) | 9,5 GB | 3,38 | 3,80 | 109 | no disponible |
| Apple M5 Pro, 64 GB | 10 GB | 6,99 | 8,02 | 101 | 10% |
| Apple M5 Pro, 64 GB | 20 GB | 10,79 | 14,76 | 31 | 32% |
| Apple M5 Pro, 64 GB | 30 GB | 12,87 | 19,21 | 11 | 54% |
| Apple M5 Pro, 64 GB | 40 GB (dato truncado) | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica validacion de fidelidad es la equivalencia bit a bit con mlx-lm en modo exacto (logits iguales en 360 de 360 pasos) y la verificacion de las 30.720 matrices de expertos contra el original.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete ocupa 94,4 GB en disco; en ejecucion el proceso se mantiene por debajo de 9,3 GB con presupuesto de 9,5 GB en un Mac de 16 GB. Con presupuestos de 20-30 GB se reduce la lectura de disco y sube el throughput.
- GPU recomendadas: Apple Silicon exclusivamente (M6, M5 Pro y superiores segun las mediciones). El preview para NVIDIA (ReBF-CUDA) no ejecuta este modelo todavia.
- Consumer GPU: si, en Macs consumer con Apple Silicon; no hay soporte documentado para RTX 4090, A100 ni H100 con este paquete.
- Opciones de despliegue: motor ReBF (`run_resident.py` para CLI, `serve.py` para servidor con API Ollama y OpenAI en el puerto 11434). No es compatible con llama.cpp, Ollama nativo (`ollama create` falla) ni transformers/stock mlx-lm.
- Requisitos de software: Python 3.11+, `mlx` 0.32.3 (usado), `mlx-lm` en el commit 3c5fda5c, 95 GB de disco libre.
- Latencia y throughput: 3,38-3,80 tok/s en M6 de 16 GB; 6,99-19,21 tok/s en M5 Pro de 64 GB segun presupuesto y modo. El modo exacto es mas lento que el rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo | Throughput |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-ReBF | 35B totales / 3B activos | no disponible | ReBF (safetensors empaquetado) | Apache-2.0 | Apple Silicon | 3,38-19,21 tok/s |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache-2.0 | GPU con ~114 GB+ | no disponible |
| Qwen3-Next-80B-A3B-Instruct-ReBF | 80B totales / 3B activos | no disponible | ReBF | Apache-2.0 | Apple Silicon | no disponible |
| Cuantizacion GGUF Q4 del original | 35B totales / 3B activos | no disponible | GGUF | Apache-2.0 | Consumer GPU / CPU | mayor, con perdida de precision |

La comparativa con cuantizaciones GGUF es la mas relevante en la practica: una Q4 reduce el modelo a ~20 GB con mayor velocidad, pero no es lossless. ReBF apuesta por fidelidad bit a bit a cambio de throughput y dependencia de un motor propietario.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier sesgo, alucinacion o limitacion del Qwen4-35B-A3B base se hereda sin cambios; la model card no documenta sesgos especificos.
- Riesgo de alucinacion: el modelo razona antes de responder, pero el paquete no incluye evaluaciones de veracidad ni de calidad; no hay benchmarks publicados.
- Idiomas: no disponibles en la model card; no se puede confirmar cobertura multilingue.
- Contexto: no disponible; no se documenta la ventana maxima ni su comportamiento con contextos largos.
- Licencia Apache-2.0 permite uso comercial, pero el motor ReBF es un componente separado con su propia licencia (consultar el repositorio ReBF).
- Dependencia de un motor propietario: no carga en llama.cpp, transformers ni Ollama nativo; `ollama create` no funciona. Los programas escritos para Ollama deben apuntar al servidor ReBF.
- Solo texto en la practica: la parte de vision esta en el paquete pero el motor no la carga.
- Throughput bajo en hardware de 16 GB (3,38-3,80 tok/s); inadecuado para aplicaciones interactivas exigentes en ese hardware.
- El modo rapido puede divergir de la salida de mlx-lm cuando dos tokens estan casi empatados; para reproducibilidad estricta hay que usar `--exact`.
- Discrepancia de parametros: el nombre indica 35B, la model card menciona 113,65 GB BF16 y safetensors reporta 2.825.352.355 parametros; conviene verificar antes de dimensionar despliegues.
- Requiere 95 GB de disco libre y verificacion de conformidad previa (`conformance.py`) para garantizar la integridad de los pesos.
- El preview ReBF-CUDA no ejecuta este modelo; no hay soporte NVIDIA documentado.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/Rin1101/Qwen4-35B-A3B-ReBF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio principal del motor ReBF: https://huggingface.co/Rin1101/ReBF
- Conversor ReBF-Converter: https://huggingface.co/Rin1101/ReBF-Converter
- Otro paquete ReBF (Qwen3-Next-80B-A3B-Instruct): https://huggingface.co/Rin1101/Qwen3-Next-80B-A3B-Instruct-ReBF
- Traza de memoria en Mac de 16 GB: https://huggingface.co/Rin1101/ReBF/resolve/main/figures/16GB-memory-trace.png
- Monitor de actividad en Mac de 16 GB: https://huggingface.co/Rin1101/ReBF/resolve/main/figures/16GB-activity-monitor.png
