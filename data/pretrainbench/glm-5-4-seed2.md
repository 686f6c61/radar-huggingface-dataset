# PreTrainBench/glm-5.4-seed2

## Resumen

GLM 5.4 seed 2 es un modelo de lenguaje denso de 1.530 millones de parametros entrenado desde cero en el marco del banco de pruebas PreTrainBench. El autor que figura en el repositorio es PreTrainBench, y la model card atribuye el entrenamiento al agente "GLM 5.4 (ZCode, reasoning max)" dentro de una ejecucion automatizada sobre una configuracion estandar de dos maquinas con 8 H100 cada una durante 24 horas. No se emplearon pesos preentrenados en ningun momento.

El modelo sigue una arquitectura tipo Qwen3 (decoder denso con grouped-query attention, QK-norm y RoPE base 500.000) y se exporta como un `Qwen3ForCausalLM` estandar de la libreria transformers, lo que facilita su carga con `AutoModelForCausalLM`. Entrena 33.400 millones de tokens sobre datos de web, codigo, matematicas, Wikipedia y otros nueve idiomas, con una ventana de contexto de 8.192 tokens y un vocabulario de 131.072 entradas.

Su relevancia es fundamentalmente experimental: sirve como referencia reproducible de un entrenamiento from scratch a escala ~1,5B con receta Muon, y permite estudiar el comportamiento de un modelo pequeno entrenado en un presupuesto fijo de computo. No es un modelo orientado a produccion ni a uso general; su interes esta en la trazabilidad del proceso (traza completa del agente, pagina de la ejecucion y metricas BPB publicadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso, estilo Qwen3 (GQA, QK-norm, RoPE, SwiGLU) |
| Parametros totales | 1.531.044.864 (~1,53B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | en (ingles) segun la model card; el entrenamiento incluye nueve idiomas adicionales no enumerados |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32), cargable con transformers |

## Arquitectura y entrenamiento

El modelo es un decoder denso de 28 capas y anchura 2.048, con 16 cabezas de atencion de 128 dimensiones y 4 cabezas key-value (grouped-query attention). Aplica QK-norm mediante RMSNorm sobre queries y claves de cada cabeza antes de RoPE, usa RoPE con base 500.000, un MLP SwiGLU de 5.632 de anchura, pre-norm RMSNorm con eps 1e-6, sin sesgos y con embeddings de entrada y salida atados. Durante el entrenamiento se emplea una mascara FlexAttention que detiene la atencion al inicio de cada documento, mientras las posiciones siguen avanzando a lo largo de la secuencia completa de 8.192 tokens.

El entrenamiento cubre 33.400 millones de tokens sobre una mezcla de web, codigo, matematicas, Wikipedia y nueve idiomas adicionales, usando el optimizador Muon. La model card indica que el agente escribio su propio entrenador BPE al no completarse el de la libreria. No se documentan fases de RLHF, DPO ni ajuste por preferencias; se trata de un entrenamiento de preentrenamiento puro. Las metricas publicadas son BPB de test de 0,758 con ponderacion Standard y 0,799 con pesos iguales (validacion), y 26,1 en los benchmarks few-shot v3.

## Capacidades

- Generacion de texto autoregresiva en ingles, con soporte limitado de otros idiomas segun la mezcla de entrenamiento.
- Razonamiento basico y respuesta a preguntas de conocimiento general, derivado del preentrenamiento sobre web y Wikipedia.
- Generacion de codigo y resolucion de problemas matematicos simples, gracias a la inclusion de codigo y matematicas en el corpus.
- Prediccion de siguiente token con logits accesibles directamente (util para evaluacion BPB y perplejidad).
- No dispone de tool calling ni function calling documentado.
- No dispone de modo de razonamiento extendido, vision, audio ni capacidades multimodales.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla de lo que emerga del preentrenamiento.
- Tokenizador BPE propio con vocabulario de 131.072 entradas y token de inicio de documento.

## Casos de uso

- Investigacion en entrenamiento from scratch: reproducir la receta (Muon, 33B tokens, 8.192 de contexto) y comparar curvas de BPB frente a otras ejecuciones de PreTrainBench.
- Evaluacion de tecnicas de tokenizacion: el modelo incluye un entrenador BPE propio, lo que permite estudiar el impacto del vocabulario de 131.072 entradas en tareas de compresion y perplejidad.
- Baseline para experimentos de scaling: al ser un modelo de 1,53B con contexto de 8.192, sirve como punto de comparacion controlado en estudios de leyes de escala.
- Analisis de mascaras de atencion por documento: la mascara FlexAttention documentada permite investigar el efecto del empaquetado de secuencias en el entrenamiento.
- Generacion de texto de dominio general en ingles para pruebas de calidad y deteccion de alucinaciones en modelos pequenos.
- Docencia y divulgacion: carga sencilla con transformers y pesos en float32 que facilitan inspeccionar activaciones y logits en entornos academicos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderacion Standard) | 0,758 |
| Test BPB (pesos iguales, validacion) | 0,799 |
| Benchmarks few-shot v3 | 26,1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 6,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB.
- En cuantizacion a 8 bits (no oficial, conversion manual) cabria en GPUs consumer con 8 GB; en 4 bits, en GPUs con 6 GB o mas.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en float32 sin cuantizar; RTX 3090/4080 para versiones cuantizadas.
- Cabe en GPU consumer: si, en RTX 4090, 3090, 4080 y superiores, especialmente con cuantizacion.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (tag `text-generation-inference`), llama.cpp/Ollama mediante conversion a GGUF no oficial.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM 5.4 seed 2 (este) | 1,53B | 8.192 | no disponible | Hugging Face, transformers |
| Qwen3-1.7B | 1,7B | 32.768 | Apache 2.0 | Hugging Face, ampliamente soportado |
| Llama 3.2 1B | 1,24B | 131.072 | Llama 3.2 Community License | Hugging Face, ecosistema amplio |
| SmolLM2-1.7B | 1,7B | 8.192 | Apache 2.0 | Hugging Face, orientado a investigacion |

La comparacion con Qwen3-1.7B es la mas directa por compartir arquitectura, aunque este modelo tiene contexto menor (8.192 frente a 32.768) y carece de ajuste por instrucciones. No se dispone de datos de rendimiento comparables en benchmarks estandar para este modelo.

## Limitaciones y advertencias

- Modelo de preentrenamiento puro: no esta ajustado por instrucciones ni alineado, por lo que no responde de forma fiable a prompts conversacionales.
- Riesgo elevado de alucinacion y de generar contenido factualmente incorrecto, propio de un modelo de 1,5B entrenado con 33B tokens.
- Ventana de contexto limitada a 8.192 tokens, inferior a la de modelos contemporaneos de tamano similar.
- Soporte multilingue limitado y no verificado; la model card solo declara ingles, pese a mencionar nueve idiomas adicionales sin especificar.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Entrenado en una ejecucion automatizada de 24 horas con presupuesto fijo de computo; la calidad esta acotada por ese presupuesto.
- Pesos en float32 (6,1 GB), lo que encarece el despliegue frente a versiones en bfloat16 o cuantizadas.
- No se documentan sesgos especificos, pero al entrenarse sobre web sin filtrado documentado es probable que herede sesgos del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/glm-5.4-seed2
- Pagina de la ejecucion: https://pretrainbench.org/run/1127-173726-15af
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Sitio de PreTrainBench: https://pretrainbench.org
