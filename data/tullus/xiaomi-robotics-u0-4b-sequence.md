# TULLUS/Xiaomi-Robotics-U0-4B-Sequence

## Resumen

Xiaomi-Robotics-U0 es un modelo fundacional de mundo (world foundation model) de tipo any-to-any desarrollado por Xiaomi Robotics, inicializado a partir de EMU3.5 y entrenado con un objetivo unico de prediccion del siguiente token sobre un espacio de tokens visuales discreto compartido. La familia completa incluye variantes de 34B y de 4B, ademas de checkpoints "Sequence" orientados a tareas secuenciales de robotica. Esta ficha cubre el checkpoint `TULLUS/Xiaomi-Robotics-U0-4B-Sequence`, un fine-tune publicado por el usuario TULLUS sobre `XiaomiRobotics/Xiaomi-Robotics-U0-4B-Sequence`, con 5.082.093.056 parametros reales en safetensors y licencia Apache 2.0.

El modelo unifica generacion de imagen texto-a-imagen (T2I), edicion imagen-a-imagen (X2I), generacion de escenas embodied multi-vista, transferencia de observaciones y generacion intercalada de subtareas y video para robótica. Frente a pipelines especializados, emplea un unico transformer autorregresivo que procesa texto, imagenes y observaciones de robot en la misma secuencia de tokens, lo que simplifica el despliegue y permite reutilizar el mismo backend de inferencia.

Es relevante ahora porque Xiaomi ha liberado pesos, codigo de inferencia y codigo de entrenamiento FSDP, junto con un mecanismo de aceleracion propio (FlashAR) que decodifica tokens visuales en grupos anti-diagonales y alcanza 5,44 s/imagen a 1024x1024 en una sola GPU H20, 82,86 veces mas rapido que la ejecucion autorregresiva eager. La variante Sequence aqui descrita anade soporte para `interleave_subtask` e `interleave_video` con backend eager.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo multimodal con tokenizador visual discreto compartido (inicializado desde EMU3.5) |
| Parametros totales | 5.082.093.056 (5,08B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con `custom_code` |

## Arquitectura y entrenamiento

La arquitectura es un transformer autorregresivo que opera sobre un unico objetivo de prediccion del siguiente token aplicado a secuencias multimodales. Texto, imagenes y observaciones embodied se codifican en un espacio de tokens discreto compartido mediante un tokenizador visual (BAAI/Emu3.5-VisionTokenizer), de modo que todas las modalidades se modelan con la misma cabeza y la misma logica de decodificacion. El modelo se inicializa desde EMU3.5 y se especializa en sintesis embodied: generacion de escenas multi-vista, transferencia de observaciones y rollouts de video con subtareas intercaladas.

El checkpoint base `Xiaomi-Robotics-U0-4B-Sequence` corresponde a la variante de 4B orientada a tareas secuenciales (`interleave_subtask`, `interleave_video`) con backend eager. El fine-tune de TULLUS mantiene la misma arquitectura y anade la etiqueta any-to-any en el pipeline. Xiaomi publico codigo de entrenamiento FSDP en septiembre de 2026, aunque la composicion exacta del dataset, el numero de tokens de entrenamiento y el uso de RLHF o DPO no se detallan en la informacion disponible. La innovacion tecnica destacada es FlashAR, que decodifica tokens visuales en grupos anti-diagonales y admite batching con vLLM para inferencia de alta resolucion.

## Capacidades

- Generacion de imagen a partir de texto (T2I), incluyendo resoluciones de 1024x1024.
- Edicion y generacion condicionada por imagen de referencia (X2I).
- Generacion de escenas embodied multi-vista a partir de descripcion de escena y tarea.
- Transferencia de observaciones embodied a escenas RGB multi-vista objetivo.
- Generacion intercalada de subtareas y observaciones (`interleave_subtask`).
- Generacion de rollouts de video embodied (`interleave_video`) con backend eager.
- Procesamiento any-to-any: entrada y salida en texto, imagen y observaciones de robot dentro de una misma secuencia.
- Aceleracion FlashAR con decodificacion en grupos anti-diagonales y soporte de batching en vLLM.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Planificacion de tareas de manipulacion robotica: el modelo recibe la observacion inicial y la instruccion de tarea y genera una secuencia intercalada de subtareas en texto y observaciones, util como planificador de alto nivel para un controlador de bajo nivel.
- Simulacion y aumento de datos para entrenamiento de politicas: `Scene Gen` produce observaciones multi-vista sinteticas de escenas descritas, lo que permite ampliar datasets de robotica sin coste de captura real.
- Transferencia de dominio entre camaras o entornos: la tarea `Transfer` convierte una observacion condicionada en una escena RGB multi-vista objetivo, util para adaptar datos entre montajes de sensores distintos.
- Generacion de video de rollout para evaluacion offline: `interleave_video` permite previsualizar la evolucion de una tarea antes de ejecutarla en hardware, reduciendo riesgo en pruebas con robots reales.
- Edicion de imagenes tecnicas y de producto: la tarea X2I admite una imagen de referencia mas una instruccion para generar variantes o correcciones, aprovechando el mismo backbone multimodal.
- Generacion de imagenes de catalogo o documentacion: T2I a 1024x1024 con FlashAR y vLLM alcanza 5,44 s/imagen en una H20, adecuado para lotes moderados en produccion.
- Prototipado de interfaces embodied en Gradio: el repositorio de inferencia incluye entry points Gradio y configuraciones componibles, lo que facilita demos rapidas de las seis tareas publicas.

## Benchmarks y rendimiento

La informacion disponible solo incluye metricas de velocidad de inferencia para FlashAR, no resultados de benchmarks academicos estandar.

| Metrica | Valor | Contexto |
|---|---|---|
| T2I 1024x1024, FlashAR + vLLM | 5,44 s/imagen | Una GPU H20 |
| Aceleracion frente a AR eager | 82,86x | Misma resolucion y hardware |
| Aceleracion frente a FlashAR eager | 3,04x | Misma resolucion y hardware |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,08B parametros, en FP16 se requieren aproximadamente 10-11 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits unos 5-6 GB y en 4 bits unos 3-4 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: H20 (referencia de rendimiento publicada), A100 y H100 para despliegues de produccion; RTX 4090 (24 GB) es viable en FP16 para las tareas de imagen, con margen limitado para contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en FP16 y en tarjetas de 8-12 GB si se dispone de cuantizacion, que no esta publicada oficialmente.
- Opciones de despliegue: vLLM con los patch sets AR / FlashAR incluidos en el repositorio de inferencia, ejecucion eager nativa, y entry points Gradio. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,44 s/imagen a 1024x1024 en una H20 con FlashAR + vLLM; el resto de combinaciones no dispone de cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TULLUS/Xiaomi-Robotics-U0-4B-Sequence | 5,08B | no disponible | T2I, X2I, Scene Gen, Transfer, interleave_subtask, interleave_video | Apache 2.0 | Hugging Face |
| XiaomiRobotics/Xiaomi-Robotics-U0 | 34B | no disponible | T2I, X2I, Scene Gen, Transfer | Apache 2.0 | Hugging Face, ModelScope |
| XiaomiRobotics/Xiaomi-Robotics-U0-4B | no disponible | no disponible | T2I, X2I, Scene Gen, Transfer | Apache 2.0 | Hugging Face |
| XiaomiRobotics/Xiaomi-Robotics-U0-FlashAR | no disponible | no disponible | T2I, X2I, Scene Gen, Transfer, con aceleracion FlashAR | Apache 2.0 | Hugging Face, ModelScope |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El fine-tune de TULLUS no documenta datos de entrenamiento adicionales, hiperparametros ni evaluacion propia; su comportamiento puede diferir del checkpoint base de Xiaomi.
- No se publican resultados de benchmarks, por lo que el rendimiento cualitativo frente al modelo base no esta verificado.
- No hay informacion sobre sesgos, composicion del dataset ni filtrado de datos, lo que impide evaluar riesgos de sesgo de forma rigurosa.
- Riesgo de alucinacion en la generacion de subtareas y observaciones: las predicciones de escenas o rollouts pueden ser fisicamente inconsistentes y no deben usarse como unica fuente para control de robot real.
- La longitud de contexto no esta publicada, lo que limita la planificacion de cargas con secuencias largas.
- Los idiomas soportados no estan documentados; el rendimiento fuera del ingles no puede asumirse.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de `custom_code` y de un tokenizador visual externo (Emu3.5-VisionTokenizer), cuyas condiciones deben revisarse por separado.
- Las variantes Sequence requieren backend eager para `interleave_subtask` e `interleave_video`, sin la aceleracion FlashAR, lo que implica mayor latencia.
- El modelo esta orientado a investigacion en robotica; su uso en produccion requiere validacion adicional y salvaguardas en el bucle de control.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TULLUS/Xiaomi-Robotics-U0-4B-Sequence
- Modelo base: https://huggingface.co/XiaomiRobotics/Xiaomi-Robotics-U0-4B-Sequence
- Paper (arXiv 2607.11643): https://arxiv.org/abs/2607.11643
- Pagina del proyecto: https://robotics.xiaomi.com/xiaomi-robotics-u0.html
- Coleccion en Hugging Face: https://huggingface.co/collections/XiaomiRobotics/xiaomi-robotics-u0
- Coleccion en ModelScope: https://modelscope.cn/collections/XiaomiRobotics/Xiaomi-Robotics-U0
- Repositorio de inferencia: https://github.com/XiaomiRobotics/Xiaomi-Robotics-U0/blob/main/inference/README.md
- Repositorio principal: https://github.com/XiaomiRobotics/Xiaomi-Robotics-U0
- Tokenizador visual: https://huggingface.co/BAAI/Emu3.5-VisionTokenizer/
