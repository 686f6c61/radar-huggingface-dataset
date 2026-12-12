# Squeal-Studio/drakon_58m-instruct

## Resumen

drakon_58m-instruct es la version afinada por instrucciones (SFT) del modelo base drakon_58m-base, un modelo de lenguaje compacto de aproximadamente 58 millones de parametros entrenado desde cero por Squeal-Studio, con el ruso como idioma principal y una proporcion menor de ingles (alrededor del 10% de los tokens de preentrenamiento). Emplea la arquitectura hibrida propietaria Drakon, que combina convolucion causal depthwise, MinGRU y atencion causal completa con RoPE, con un bloque de atencion cada tres bloques.

El modelo resuelve el problema de disponer de un SLM (small language model) conversacional de codigo abierto para experimentacion e investigacion en ruso, con un coste computacional minimo y licencia Apache 2.0. Su ventana de contexto es de 2048 tokens y utiliza un tokenizador BPE propio con un vocabulario de 24.064 entradas.

Es relevante ahora por su enfoque arquitectonico poco habitual (hibrido recurrente-convolucional-atencion) y por su tamano reducido, que permite ejecutarlo en hardware muy modesto, incluida CPU. El autor lo presenta explicitamente como modelo de investigacion y educacion, con rendimiento limitado en tareas complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drakon hibrida: Depthwise Causal Conv + MinGRU + Full Causal Attention con RoPE (patron [ConvMinGRU, ConvMinGRU, Attention] x 6) |
| Parametros totales | 57.783.744 (~58M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Ruso (principal) e ingles (~10% de los tokens de preentrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

La arquitectura Drakon consta de 18 capas con hidden_size de 576, 9 cabezas de atencion, kernel de convolucion de tamano 4, FFN con ratio 2.0, normalizacion RMSNorm en pre-norm y dropout 0.0. Solo 6 de las 18 capas son de atencion completa; las 12 restantes son bloques ConvMinGRU. El modelo usa RoPE como codificacion posicional y un tokenizador BPE propio con vocab_size de 24.064.

El preentrenamiento se realizo desde cero sobre texto principalmente ruso, con una cuota menor de ingles. La fase de instruccion (SFT) se ejecuto durante 2 epocas y 1.347 pasos, con learning rate pico de 1.5e-4 decaendo hasta aproximadamente 5e-5. El dataset de SFT contiene 27.722 dialogos, 39.281 respuestas del asistente, unos 23,5 millones de caracteres y aproximadamente 7,1 millones de tokens, con un 80,2% de dialogos en ruso y un 19,8% en ingles (subconjuntos de SmolTalk2). Incluye 1.468 mensajes de sistema. La perdida de validacion final fue de 1,9659 (perplejidad 7,14). El modelo incorpora un modo de generacion rapida greedy con CUDA Graphs (`fast_generate`) solo para CUDA.

## Capacidades

- Generacion de texto conversacional multi-turno en ruso e ingles, con soporte de mensajes de sistema en la plantilla de chat.
- Respuestas a instrucciones generales y tareas sencillas de redaccion, resumen y reformulacion.
- Conversacion con contexto de hasta 2048 tokens.
- Generacion con muestreo configurable (temperature, top_k, repetition_penalty) y decodificacion greedy acelerada mediante CUDA Graphs en GPU.
- Capacidad multilingue limitada a ruso e ingles.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se mencionan etiquetas think en la model card.

## Casos de uso

- Experimentacion en investigacion de arquitecturas hibridas: el modelo sirve como banco de pruebas reproducible para comparar bloques MinGRU frente a atencion completa en un SLM de 58M, gracias a su patron de capas documentado y su licencia permisiva.
- Educacion y docencia: permite ejecutar un modelo conversacional en ruso en portatiles o entornos sin GPU, lo que facilita practicas de ajuste fino y evaluacion en asignaturas de NLP.
- Generacion de texto acotada en ruso: redaccion de felicitaciones, correos breves o mensajes cortos, tal como ilustra el ejemplo de uso de la model card.
- Prototipado rapido de asistentes conversacionales: sirve para validar pipelines de chat (plantilla de mensajes, formato de turnos) antes de escalar a modelos mayores.
- Filtrado y clasificacion ligera de texto: con contexto de 2048 tokens puede procesar documentos cortos para tareas de etiquetado o extraccion simple en entornos con recursos limitados.
- Investigacion sobre SFT y datos sinteticos: el desglose detallado del dataset (drakon-synth, SmolTalk2, saiga_scored) permite estudiar el efecto de la mezcla de datos en modelos pequenos.
- Despliegue en dispositivos de borde: su tamano de aproximadamente 0,2 GB en safetensors permite incluirlo en demos locales o entornos embebidos con CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion reportada es la perdida de validacion y la perplejidad durante el SFT:

| Paso | Epoca | Val loss | Perplejidad |
|---|---:|---:|---:|
| 150 | 1 | 2,1884 | 8,92 |
| 300 | 1 | 2,1356 | 8,46 |
| 674 | 1 | 2,0703 | 7,93 |
| 900 | 2 | 2,0338 | 7,64 |
| 1.200 | 2 | 1,9853 | 7,28 |
| 1.347 | 2 | 1,9659 | 7,14 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 231 MB de pesos) y alrededor de 120 MB en fp16; con cache KV para 2048 tokens el consumo total sigue siendo muy reducido.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100. Una RTX 4090 o similar queda sobredimensionada para este modelo.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050 o integradas con suficiente memoria compartida; tambien funciona en CPU sin problemas.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponibles. La model card menciona una decodificacion greedy acelerada con CUDA Graphs (`fast_generate`) en CUDA, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Idiomas |
|---|---:|---:|---|---|---|
| Squeal-Studio/drakon_58m-instruct | ~58M | 2048 | Hibrida Conv + MinGRU + Attention | Apache 2.0 | RU, EN |
| Qwen2.5-0.5B-Instruct | ~494M | 32.768 | Transformer denso | Apache 2.0 | Multilingue |
| SmolLM2-135M-Instruct | ~135M | 8192 | Transformer denso | Apache 2.0 | EN (principal) |
| TinyLlama-1.1B-Chat | ~1,1B | 2048 | Transformer denso | Apache 2.0 | EN (principal) |

La comparativa se limita a parametros, contexto y licencia, ya que no hay benchmarks publicados del modelo Drakon que permitan contrastar rendimiento. Frente a estos modelos, drakon_58m-instruct destaca por su menor tamano y su enfoque arquitectonico hibrido, pero su cobertura multilingue y su contexto son mas limitados.

## Limitaciones y advertencias

- Modelo declarado por el autor como de investigacion y educacion; el rendimiento en tareas complejas sera limitado por su tamano de 58M.
- Riesgo elevado de alucinacion y de respuestas incoherentes en razonamiento multi-paso, matematicas o codigo.
- Contexto maximo de 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Cobertura linguistica restringida a ruso e ingles; no hay garantia de calidad en castellano ni en otros idiomas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar dicho codigo antes de usarlo en produccion.
- No se documentan evaluaciones de sesgo, seguridad ni alineacion; no se recomienda su uso en aplicaciones de cara al usuario sin filtros adicionales.
- Licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja implicitamente el despliegue en produccion por las limitaciones de calidad.
- No hay pesos cuantizados publicados ni integracion confirmada con runtimes de inferencia habituales distintos de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Squeal-Studio/drakon_58m-instruct
- Modelo base: https://huggingface.co/Squeal-Studio/drakon_58m-base
- Dataset de SFT: https://huggingface.co/datasets/Squeal-Studio/drakon-open
- Dataset ru_turbo_saiga (Ilya Gusev): https://huggingface.co/datasets/IlyaGusev/ru_turbo_saiga
- README del modelo: https://huggingface.co/Squeal-Studio/drakon_58m-instruct/raw/main/README.md
