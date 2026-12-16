# philipjohnbasile/Nonian-1.0-Turbo-MLX

## Resumen

Nonian 1.0 Turbo (MLX) es una versión recuantizada del modelo Qwen/Qwen4-35B-A3B, publicada por philipjohnbasile bajo la marca Wisp Science Lab. No es un modelo entrenado desde cero: los pesos base no se reentrenan, sino que se recuantizan a "Fast-MixQ 4/4/4" y se poda la cabeza de salida a 129.657 filas (denominado Fovea-EN), lo que reduce el vocabulario a inglés y código. El resultado son 34,56 GB de tensores repartidos en nueve shards en formato safetensors para la librería MLX de Apple.

El modelo está orientado a Apple Silicon y su propuesta de valor es el rendimiento en inferencia: según la model card, con decodificación especulativa DFlash2 alcanza 228,0 tokens por segundo en MBPP y 257,1 en HumanEval, frente a 78,8 y 78,1 del Qwen4-35B-A3B 4-bit de mlx-community en MLX-LM. Es una release de inferencia y recuantización, con licencia Apache-2.0 y un runtime propio obligatorio, ya que mlx-lm estándar no interpreta correctamente la cabeza podada junto con su mapa de IDs.

La relevancia actual es acotada pero concreta: para desarrolladores con Mac de memoria unificada alta (48 GB o más recomendados) que quieran ejecutar localmente un MoE de 35B parámetros con A3B activos en tareas de código e inglés, con aceleración especulativa. Para otros idiomas el autor recomienda explícitamente la variante Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags del modelo; arquitectura interna exacta no disponible) |
| Parametros totales | 35B (según nombre del modelo base Qwen4-35B-A3B; no verificado) |
| Parametros activos | A3B (según nombre del modelo base; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (tag), Fast-MixQ 4/4/4 (recuantización descrita en la model card) |
| Idiomas soportados | Inglés (en); solo inglés y código en esta variante |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, 34,56 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y A3B activos según la nomenclatura del modelo base. No hay información en la model card sobre número de capas, dimensión oculta, número de expertos ni estrategia de enrutamiento. Tampoco se documenta el entrenamiento original: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de esta release está en la recuantización y el runtime, no en el entrenamiento. La cabeza de salida se poda de 248.320 filas a 129.657 (Fovea-EN), lo que limita el modelo a inglés y código. La decodificación usa DFlash2, un esquema de decodificación especulativa con un modelo borrador separado (Nonian-1.0-DFlash2-4bit). La model card advierte de que la salida no está garantizada como idéntica a la decodificación serial: el servidor solicita verificación especulativa exacta, pero una prueba independiente mostró diferencias frente a respuestas seriales; sí se verificó que el runtime reproducía 40/40 respuestas de MBPP byte a byte frente a una ejecución previa. Se mencionan además mejoras de runtime (hotfix "Mac 6-fix" con aceleración de TTFT de 19,2x a 30,5x en prompts repetidos) y un modo opcional Wide-Spec Fast-Apply con aceleración de 2,64x.

## Capacidades

- Generación de texto en inglés y generación de código, con especial énfasis en tareas de programación (MBPP, HumanEval).
- Razonamiento multi-paso y modo de razonamiento extendido: el runtime puede prolongar el razonamiento más allá del límite de tokens solicitado.
- Tool calling y evaluación de agentes: la model card reporta una evaluación de 16 tareas de coding, fast-apply y tool-calling con 11/16 (68,8%) en pass@1 y 154,5 tok/s.
- Decodificación especulativa DFlash2 con modelo borrador de 4 bits.
- Capacidades multilingües: limitadas al inglés. En el test de restricción de idioma de IFEval (31 prompts) obtuvo 9/31 frente a 24/31 del modelo stock; el autor indica explícitamente que no se use para idiomas distintos del inglés.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Autocompletado y generación de código en local para desarrolladores en Mac: el modelo está optimizado para tareas de programación con 228-257 tok/s en MBPP y HumanEval, lo que permite un bucle de edición interactivo con latencia baja en Apple Silicon.
- Asistentes de código integrados en el IDE con relleno de código (FIM): la model card menciona mejoras de TTFT en prompts de tipo `fim_repeat` (591,71 ms a 19,42 ms), lo que lo hace adecuado para autocompletado sensible a la latencia.
- Agentes de tool calling en pipelines de automatización: con 11/16 en la evaluación de tool-calling y fast-apply, puede usarse como ejecutor de llamadas a funciones en flujos de trabajo de desarrollo, siempre que las tareas sean en inglés.
- Evaluación y benchmarking reproducible de decodificación especulativa: el modelo se distribuye con runtime, modelo borrador y recibos de medición, útil para investigadores que quieran reproducir resultados de DFlash2 en hardware Apple.
- Servidor local de generación de texto vía API HTTP: el runtime `nonian_cli.py mlx-serve` expone un servidor en 127.0.0.1:8097, apto para prototipos privados sin salida a la nube.
- Cliente de escritorio con MetalBar.app: para usuarios de macOS 15 o superior que quieran un acceso tipo menú-bar al servidor local sin escribir comandos.

## Benchmarks y rendimiento

Datos publicados en la model card (Apple M5 Max, 128 GB, temperatura 0, una pasada por ítem):

| Benchmark | Stock Qwen4-35B-A3B 4-bit | Nonian 1.0 Turbo + DFlash2 |
|---|---|---|
| MBPP (257 tareas), tokens/s | 78,8 | 228,0 (2,90x) |
| MBPP, tiempo por respuesta correcta | 18,97 s | 4,34 s (4,37x menos) |
| HumanEval (164 tareas), tokens/s | 78,1 | 257,1 (3,29x) |
| Respuestas cortadas por límite de salida (6 suites, 1.720 ítems) | 151 | 8 |
| IFEval con restricción de idioma (31 prompts) | 24/31 | 9/31 |
| Eval 16 tareas coding/fast-apply/tool-calling | no disponible | 11/16 (68,8%), 154,5 tok/s |
| Decode con oMLX v0.8.6rc2 (k=7, lru_cache) | no disponible | 303,71 tok/s, 76,70% aceptación |

Nota: la comparación se hizo con Turbo solicitando 2.048 tokens de salida y stock 12.288, y la propia model card advierte de que la salida de Turbo no está garantizada como idéntica a la decodificación serial.

## Requisitos de hardware

- VRAM/memoria unificada: 48 GB o más recomendados. RSS estable observado de 21,4 a 23,2 GiB; carga en frío de aproximadamente 33 a 34 GiB. Solo se midió en un Mac de 128 GB.
- GPU: exclusivamente Apple Silicon (MLX); no hay soporte documentado para CUDA ni ROCm.
- GPU de consumo: sí cabe en Mac con memoria unificada de 48 GB o superior; no es ejecutable en GPUs NVIDIA/AMD de consumo con este formato.
- Despliegue: runtime propio `nonian_cli.py mlx-serve` del repositorio philipjohnbasile/Nonian-1.0, con modelo borrador DFlash2-4bit. No es compatible con mlx-lm estándar, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 228-257 tok/s en MBPP/HumanEval; 303,71 tok/s con oMLX v0.8.6rc2; TTFT de 20,25 ms en `chat_repeat` y 19,42 ms en `fim_repeat` tras el hotfix; 710,1 ms en el gate ABBA cold-4k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nonian 1.0 Turbo (MLX) | 35B totales / A3B activos | no disponible | 228-257 tok/s en MBPP/HumanEval; IFEval idioma 9/31 | Apache-2.0 | Hugging Face, solo Apple Silicon |
| Qwen4-35B-A3B 4-bit (mlx-community) | 35B totales / A3B activos | no disponible | 78,8 tok/s MBPP; 78,1 tok/s HumanEval; IFEval idioma 24/31 | Apache-2.0 (heredada) | Hugging Face, MLX-LM |
| Nonian 1.0 Studio (MLX) | 35B totales / A3B activos | no disponible | 4,01x menos tiempo por respuesta correcta frente a stock; IFEval idioma 31/31 | Apache-2.0 | Hugging Face, Apple Silicon |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se dispone de datos de modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés y código: la cabeza de salida podada a 129.657 filas degrada gravemente el rendimiento en otros idiomas (9/31 en IFEval de restricción de idioma). Para multilingüe hay que usar Nonian 1.0 Studio.
- Runtime obligatorio: mlx-lm estándar no lee correctamente la cabeza podada junto con su mapa de IDs y usar números de fila compactos como IDs de token altera la salida.
- Salida no determinista frente a decodificación serial: la verificación especulativa exacta no garantiza respuestas idénticas a la decodificación serial según una prueba independiente del autor.
- Hardware restringido: solo Apple Silicon; las mediciones se hicieron en un único M5 Max de 128 GB, por lo que el rendimiento en configuraciones de 48 GB no está verificado.
- Riesgo de alucinación: no se documenta evaluación de factualidad ni de tasas de alucinación.
- Sesgos: no se documentan análisis de sesgo; al ser una recuantización sin reentrenamiento, hereda los sesgos del modelo base Qwen4-35B-A3B.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Contexto máximo no documentado: no se indica la longitud de contexto soportada, lo que dificulta planificar despliegues con ventanas largas.
- Modelo con muy poca adopción (75 descargas, 0 likes) y fecha de creación en diciembre de 2026; no hay validación independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Nonian-1.0-Turbo-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime y recibos: https://huggingface.co/philipjohnbasile/Nonian-1.0/tree/main/runtime
- Modelo borrador DFlash2: https://huggingface.co/philipjohnbasile/Nonian-1.0-DFlash2-4bit
- Variante multilingüe Studio: https://huggingface.co/philipjohnbasile/Nonian-1.0-Studio-MLX
- Colección Nonian 1.0: https://huggingface.co/collections/philipjohnbasile/nonian-10-6b1ea8660a6b14db7ff8f91f
- Recibo de medición gate1: https://huggingface.co/philipjohnbasile/Nonian-1.0/blob/main/receipts/gate1_paired_ledger.json
- Referencia stock 4-bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Wisp Science Lab: https://wisp.science/
