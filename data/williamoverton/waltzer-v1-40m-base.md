# williamoverton/waltzer-v1-40M-base

## Resumen

Waltzer v1 40M base es un modelo de lenguaje causal de 40,4 millones de parametros entrenado desde cero por williamoverton en una unica GPU GeForce RTX 2080. Su rasgo distintivo es el uso de un nucleo de bloques compartidos que se recorre dos veces por cada pase hacia delante (arquitectura "looped"), con 12 bloques distintos pero 20 aplicaciones de bloque por token. Es el primer modelo de la familia Waltzer y se publica como base model, sin ajuste por instrucciones ni entrenamiento para tool calling.

Con 800 tokens de contexto, tokenizador BPE a nivel de byte de 8.192 IDs y pesos en FP32 en formato safetensors, el modelo esta pensado como experimento de investigacion sobre cuan lejos puede llegar un LM pequeno con pesos compartidos en bucle y un presupuesto de entrenamiento de aproximadamente 200 millones de tokens objetivo. Su interes practico es acotado: no compite con modelos de produccion, pero sirve como referencia reproducible de arquitectura, pipeline de datos y evaluacion para quienes investigan modelos pequenos entrenados en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con convolucion depthwise causal, atencion local y global, y nucleo compartido en bucle (2 pases) |
| Parametros totales | 40.385.536 |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 800 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; el ejemplo de generacion usa autocast FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC0-1.0 |
| Formato de pesos | safetensors (FP32), con config.json y tokenizer.json incluidos; tambien se distribuye codigo PyTorch y exportacion ONNX en los tags |

Otras especificaciones de la model card:

| Parametro | Valor |
|---|---|
| Ancho oculto | 512 |
| Atencion | 8 cabezas de 64 dimensiones, con compuertas por token aprendidas |
| Convolucion | Depthwise causal con compuerta, ancho 7 |
| Feed-forward | SwiGLU, ancho intermedio 1.024, producto con compuerta limitado a +/-2.048 |
| Embeddings posicionales | Posiciones absolutas aprendidas |
| Tokenizador | BPE a nivel de byte, 8.192 IDs (12 reservados), fin de documento = 8191 |
| Pesos de salida | No atados a los embeddings de entrada |
| Bloques distintos / aplicaciones | 12 bloques distintos, 20 aplicaciones por forward |

## Arquitectura y entrenamiento

El modelo apila un bloque de convolucion seguido de un bloque de atencion causal completa tanto a la entrada como a la salida. Entre ambos, un nucleo compartido ejecuta dos veces la secuencia `Conv -> Local-64 -> Conv -> Global -> Conv -> Local-128 -> Conv -> Global`, donde las ventanas locales incluyen el token actual. Antes del segundo pase, el estado original de entrada del nucleo se suma al estado mas reciente y se aplica LayerNorm. Cada bloque normaliza las entradas de mezclador y feed-forward, y actualiza con RMSNorm. La atencion usa 8 cabezas de 64 dimensiones con compuertas de cabeza por token aprendidas, y el feed-forward es SwiGLU con ancho intermedio 1.024 y producto con compuerta limitado a +/-2.048.

El preentrenamiento se hizo con prediccion de siguiente token sobre texto empaquetado, AdamW fusionado, precision mixta FP16 y tamano de lote de seis secuencias de 800 tokens. El learning rate calento durante 4 millones de tokens objetivo nominales hasta 3e-4, decayo a 3e-5 a los 200 millones y se mantuvo ahi. La mezcla final de fuentes por actualizacion del optimizador fue: Wikipedia en ingles 15,0 %, Stack Exchange Q&A 3,6 %, FineWeb `sample-10BT` 28,7 %, arXiv Papers 16,5 %, YouTube Commons 14,6 %, PrimeIntellect Verifiable Math Problems 0,5 %, SwallowMath 6,1 % y FineWeb-Edu 15,0 %. FineWeb y FineWeb-Edu no se deduplicaron entre si, y el contador de tokens cuenta 4.800 objetivos por actualizacion completada, sin medir tokens unicos ni restar objetivos enmascarados por el filtrado de citas de Wikipedia. El ultimo checkpoint validado corresponde a la actualizacion 1.369.700.

## Capacidades

- Generacion de texto autoregresiva en ingles a partir de un prefijo o prompt.
- Modelo base: no esta ajustado por instrucciones, no sigue ordenes y no esta entrenado para tool calling.
- Razonamiento y matematicas solo a nivel de modelado de lenguaje; incluye datos de SwallowMath y problemas verificables de matematicas en la mezcla, pero sin evaluacion publicada de rendimiento.
- Capacidad multilingue limitada al ingles, segun la model card.
- Sin vision, audio, modo de pensamiento explicito ni capacidades de agente.
- Generacion con streaming de tokens, semilla configurable y parada por fin de documento o por limite de 800 tokens.

## Casos de uso

- Investigacion de arquitecturas con pesos compartidos: el modelo permite reproducir y estudiar el efecto de aplicar dos veces un nucleo de bloques con 12 bloques distintos y 20 aplicaciones por forward, comparando perdida de validacion frente a un transformer de parametros equivalentes.
- Experimentos de entrenamiento en hardware de consumo: al haberse entrenado en una RTX 2080 con un pipeline documentado (Linux x86-64, Python 3.14, PyTorch 2.15), sirve como caso de referencia para validar recetas de precision mixta FP16 y AdamW fusionado en GPUs Turing.
- Generacion de continuaciones de texto en ingles para demos y pruebas de infraestructura: el script `generate.py` con streaming y contador de tokens por segundo permite medir latencia y throughput de un LM pequeno sin depender de Transformers.
- Banco de pruebas de cuantizacion y despliegue: con 40,4 millones de parametros y pesos FP32 en safetensors, es util para validar conversiones a otros formatos y comparar precision frente a velocidad en entornos controlados.
- Estudio de mezclas de datos: la model card documenta proporciones finales por fuente (Wikipedia, FineWeb, arXiv, YouTube, Stack Exchange, matematicas), lo que permite analizar como afecta cada fuente a la perdida por dominio en ventanas de validacion fijas.
- Docencia y formacion: un modelo de 40M entrenado desde cero con codigo y documentacion publicos en GitHub es un ejemplo completo y trazable de tokenizador BPE, arquitectura causal, bucle de bloques y evaluacion por ventanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe una evaluacion interna de perdida de siguiente token sobre ventanas fijas de validacion (60 ventanas por fuente, ponderadas por la cuota de muestreo), con la ultima validacion en la actualizacion 1.369.700; no se ofrecen cifras concretas de esa perdida ni resultados de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP32 ocupan aproximadamente 161 MB (40.385.536 parametros x 4 bytes); el repositorio completo ocupa 0,2 GB. Con autocast FP16 el uso de memoria es aun menor.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor lo entreno y ejecuta en una GeForce RTX 2080. En GPUs Turing se indica instalar un fork fijado de FlashAttention con instrucciones de compilacion para PyTorch 2.15.
- Cabe en GPU de consumo: si, con amplio margen, en cualquier GPU consumer con al menos 1 GB de VRAM.
- Opciones de despliegue: el ejemplo oficial usa PyTorch puro con el codigo y el tokenizador incluidos en el repositorio, no Transformers. Los tags del Hub incluyen ONNX, aunque la model card no detalla un flujo de despliegue con ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el script informa de tokens generados por segundo en la ultima linea de stderr, incluyendo el streaming de texto pero excluyendo la carga del modelo y la tokenizacion del prompt; no se publican cifras concretas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de benchmarks ni comparaciones con otros modelos de tamano o tarea equivalentes.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a ordenes, no mantiene formato de chat y no soporta tool calling.
- Contexto muy corto (800 tokens), lo que limita conversaciones multi-turno y documentos largos.
- Solo ingles; no hay soporte multilingue.
- Riesgo de alucinacion alto por tamano (40,4 millones de parametros) y por un presupuesto de entrenamiento de aproximadamente 200 millones de tokens objetivo, muy por debajo de lo habitual en modelos de produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en tareas estandar.
- La evaluacion interna usa perdida de validacion con cambios de mezcla a lo largo del entrenamiento; la propia model card advierte que las perdidas a ambos lados de esos cambios no son directamente comparables.
- El contador de tokens de entrenamiento no mide tokens unicos ni descuenta objetivos enmascarados, y FineWeb y FineWeb-Edu no se deduplicaron entre si.
- Licencia CC0-1.0: permite uso comercial y modificacion sin restricciones, pero el modelo no ofrece garantias de calidad para produccion.
- Dependencias de ejecucion especificas: el ejemplo oficial requiere el codigo del repositorio, `safetensors` y, en Turing, un fork concreto de FlashAttention; no se garantiza compatibilidad con pilas estandar como Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/williamoverton/waltzer-v1-40M-base
- Codigo y documentacion del proyecto: https://github.com/williamoverton/models-from-scratch
- Fork de FlashAttention para Turing: https://github.com/williamoverton/flash-attention-2080ti/tree/3b3e89957f702999a8d1759c36be9136066c1d59
- Dataset FineWeb `sample-10BT`: https://huggingface.co/datasets/HuggingFaceFW/fineweb/viewer/sample-10BT
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/tree/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9
- Dataset arXiv Papers: https://huggingface.co/datasets/common-pile/arxiv_papers/tree/963fe980c55b353980653f1a27c1dc0c8a2d7058
- Dataset YouTube Commons: https://huggingface.co/datasets/common-pile/youtube/tree/1c521ef383cf87402cb9a7b999d3032d8107c972
- Dataset Stack Exchange Q&A: https://huggingface.co/datasets/flax-sentence-embeddings/stackexchange_title_best_voted_answer_jsonl/tree/88957a0e825f49aeb2a7bfd828cb46b79010b286
- Dataset PrimeIntellect Verifiable Math Problems: https://huggingface.co/datasets/PrimeIntellect/verifiable-math-problems/tree/2ad7c92aaa5efa5a4a8c74e43d57b432529f339b
- Dataset SwallowMath: https://huggingface.co/datasets/tokyotech-llm/swallow-math/tree/014870710de3c5c70e75a61f7c4946185799f958
