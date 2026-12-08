# WhiteMoonsoil-OmegaLab/omega-1b-5b-lookup-head-w8a8

## Resumen

Omega-1B es un modelo de lenguaje recurrente de 1.000 millones de parametros entrenado con 5.000 millones de tokens, publicado por el laboratorio WhiteMoonsoil-OmegaLab. El checkpoint disponible en Hugging Face corresponde a una variante cuantizada en W8A8 (activaciones y pesos en INT8) que incorpora una "lookup correction" y tres matrices de salida cuantizadas, disenada para decodificacion en streaming con un estado recurrente de 2.048 bytes por flujo. El modelo se presenta como una alternativa de bajo coste de memoria para generacion token a token en hardware de consumo.

La relevancia del modelo radica en su enfoque: en lugar de una arquitectura transformer clasica, emplea un modelo de lenguaje recurrente con estado comprimido, lo que reduce drasticamente la memoria necesaria para mantener contexto entre pasos. El autor reporta velocidades de decodificacion de entre 841,7 y 930,2 tokens por segundo en una RTX 5070 Ti Laptop GPU, con un tiempo hasta el primer token de 101,02 ms en la ejecucion mediana, lo que lo situa en un regimen de latencia muy baja para inferencia en streaming.

Sin embargo, la informacion publica es muy limitada: los pesos se mantienen privados, no se especifican licencia, idiomas ni pipeline, y no hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). La unica evaluacion linguistica reportada es una prueba sobre 192 pares minimos de BLiMP filtrados por BabyLM, donde la variante INT8 mixta prefiere la frase gramatical en 140/192 pares (72,9%), frente a 138/192 (71,9%) del control pre-cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje recurrente (recurrent-language-model) con estado recurrente de 2.048 bytes por flujo |
| Parametros totales | 1.000 millones (1B), segun la nomenclatura del checkpoint |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (el estado recurrente se limita a 2.048 bytes por flujo) |
| Tipos de cuantizacion | W8A8 (pesos y activaciones en INT8); variante "mixed-INT8"; tres matrices de salida W8A8 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (pesos mantenidos privados; runtime con SHA-256 `350efb86d182e07e1dd33f7117d68852b8631ba889fccea7cdce24d8d8e41d1d`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de lenguaje recurrente, no un transformer convencional. El estado recurrente ocupa 2.048 bytes por flujo, lo que implica una representacion comprimida del historial de contexto en lugar de una cache KV que crece linealmente con la longitud de la secuencia. Esta eleccion explica la huella de memoria reducida y la velocidad de decodificacion reportada en streaming.

El checkpoint corresponde a una fase de entrenamiento con 5.000 millones de tokens (5B-training-token checkpoint) e incorpora una correccion tipo lookup ("lookup correction") junto con tres matrices de salida cuantizadas en W8A8. La cuantizacion W8A8 aplica INT8 tanto a pesos como a activaciones, y el autor distingue una variante "mixed-INT8". No se detalla la composicion del dataset de entrenamiento, si hubo RLHF o DPO, ni la innovacion exacta de la correccion lookup. Tampoco se especifica el numero de capas, dimension del modelo ni mecanismo de atencion.

## Capacidades

- Generacion de texto autoregresiva en modo streaming, con decodificacion codiciosa (greedy) y batch size 1 segun las pruebas del autor.
- Razonamiento de un solo paso con prompt canonico "reasoning-v1" empleado en las mediciones de velocidad; no se documenta un modo de razonamiento multi-paso explicito.
- Capacidad linguistica limitada y medida: 72,9% de preferencia por la frase gramatical en 192 pares minimos BLiMP (ocho fenomenos).
- Inferencia en CPU mediante ONNX Runtime, con coincidencia exacta (128/128 elecciones greedy) respecto a la referencia CUDA cuantizada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generacion de texto en streaming de baja latencia: el modelo alcanza un tiempo hasta el primer token de 101,02 ms y entre 841,7 y 930,2 tokens/s en una RTX 5070 Ti Laptop GPU, adecuado para interfaces de autocompletado o chat en tiempo real donde la latencia percibida es critica.
- Despliegue en hardware de consumo: con 1B de parametros en W8A8 y un estado recurrente de solo 2.048 bytes por flujo, cabe en GPUs de portatil y en CPU via ONNX Runtime, lo que permite prototipado local sin infraestructura de servidor.
- Procesamiento por lotes de gran volumen en CPU: la verificacion ONNX Runtime con coincidencia 128/128 frente a CUDA sugiere que el modelo puede ejecutarse en entornos sin GPU para tareas de generacion masiva donde el throughput importa mas que la latencia.
- Filtrado y puntuacion linguistica: la evaluacion BLiMP indica que el modelo distingue frases gramaticales de agramaticales en un 72,9% de los casos, lo que permite usarlo como heuristica de calidad en pipelines de datos o como filtro de corpus.
- Investigacion en modelos recurrentes: sirve como referencia para estudiar el compromiso entre estado comprimido (2.048 bytes) y calidad linguistica, comparando la variante W8A8 con el control pre-cuantizacion (71,9% en BLiMP).
- Experimentacion con cuantizacion INT8: la comparacion entre la variante mixed-INT8 (72,9%) y el control (71,9%) ofrece un punto de partida para medir el impacto de W8A8 en modelos pequenos.
- Generacion de texto corto en entornos embebidos o edge: el bajo coste de estado por flujo facilita mantener varias sesiones concurrentes en memoria reducida, aunque la calidad en tareas abiertas no esta documentada.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| Decodificacion (tokens/s) | 930,2 / 899,9 / 841,7 | RTX 5070 Ti Laptop GPU, PyTorch CUDA, Windows, batch 1, greedy, 256 tokens de salida, 1 warmup + 5 peticiones |
| Decodificacion sostenida (tokens/s) | 435,5 | Tras un minuto de generacion continua |
| Tiempo hasta el primer token | 101,02 ms | Ejecucion mediana de las tres pruebas |
| BLiMP filtrado BabyLM (variante mixed-INT8) | 140/192 (72,9%) | 192 pares minimos, ocho fenomenos |
| BLiMP filtrado BabyLM (control pre-cuantizacion) | 138/192 (71,9%) | Mismo subconjunto |
| Coincidencia ONNX Runtime CPU vs CUDA | 128/128 elecciones greedy | 2.048 bytes de historial recurrente por flujo |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 1B de parametros en W8A8, la huella de pesos ronda los 1 GB, mas el estado recurrente de 2.048 bytes por flujo, lo que sugiere un consumo muy inferior al de un transformer de tamano equivalente (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el autor valida en una RTX 5070 Ti Laptop GPU; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun la prueba en RTX 5070 Ti Laptop GPU; tambien se valida en CPU mediante ONNX Runtime.
- Opciones de despliegue: PyTorch CUDA (Windows) y ONNX Runtime CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 101,02 ms hasta el primer token y 841,7-930,2 tokens/s en la GPU probada; 435,5 tokens/s en generacion sostenida tras un minuto.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (recurrentes de 1B cuantizados) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Pesos privados: el repositorio no publica los pesos, solo la model card y el SHA-256 del paquete de runtime, por lo que no es posible reproducir las mediciones ni desplegar el modelo de forma independiente.
- Licencia no especificada: no se indica licencia, lo que impide evaluar el uso comercial.
- Idiomas no documentados: se desconoce la cobertura linguistica real; la unica evaluacion es en ingles (BLiMP).
- Evaluacion linguistica muy limitada: 192 pares minimos en ocho fenomenos no constituyen una validacion de calidad general; no hay benchmarks de razonamiento, codigo ni matematicas.
- Riesgo de alucinacion: no evaluado ni documentado.
- Sesgos: no documentados.
- Contexto: el estado recurrente de 2.048 bytes por flujo implica una representacion muy comprimida del historial; no se especifica la longitud de contexto efectiva ni su degradacion con secuencias largas.
- Rendimiento dependiente del hardware: las cifras de velocidad se obtuvieron en una RTX 5070 Ti Laptop GPU con PyTorch CUDA en Windows; no hay datos en otras plataformas.
- Caida de throughput en generacion sostenida: de 841,7-930,2 tokens/s a 435,5 tokens/s tras un minuto, lo que sugiere limitaciones termicas o de gestion de estado en ejecuciones largas.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; proyecto sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/WhiteMoonsoil-OmegaLab/omega-1b-5b-lookup-head-w8a8
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
