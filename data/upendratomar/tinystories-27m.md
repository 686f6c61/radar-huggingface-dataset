# UpendraTomar/tinystories-27m

## Resumen

TinyStories 27M es un modelo de lenguaje de 27 millones de parametros entrenado desde cero por UpendraTomar sobre el dataset TinyStories, utilizando la implementacion de referencia llama2.c de Andrej Karpathy. Se trata de un modelo base (no ajustado para instrucciones ni para conversacion) especializado en continuar textos narrativos infantiles breves en ingles. Su arquitectura es un transformer estilo Llama con 8 capas, dimension de 512, 8 cabezas de atencion, ventana de contexto de 256 tokens y vocabulario de 4096 tokens.

El modelo es relevante como referencia educativa y de investigacion: reproduce a escala minima el flujo completo de entrenamiento de un LLM (tokenizador, entrenamiento, checkpoint y exportacion a formato binario de llama2.c), y cabe en cualquier GPU de consumo. El entrenamiento se realizo en una RTX 4050 Laptop durante aproximadamente 3,5 horas, procesando 655 millones de tokens (alrededor de 0,68 pasadas sobre los datos de entrenamiento). Su licencia MIT permite uso y modificacion sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (decoder-only), 8 capas, dim 512, 8 cabezas |
| Parametros totales | 27 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en float32; llama2.c permite cuantizacion int8 en run.c) |
| Idiomas soportados | ingles (dataset TinyStories); no se declaran otros idiomas |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y formato binario de llama2.c (model.bin); tokenizador SentencePiece (tok4096.model) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama con normalizacion RMSNorm, activacion SwiGLU, embeddings rotatorios (RoPE) y atencion causal estandar, implementada en llama2.c. El vocabulario de 4096 tokens se obtuvo con un tokenizador SentencePiece propio (tok4096.model), que debe colocarse en `llama2.c/data/` para la inferencia.

El entrenamiento se realizo desde cero (sin inicializacion desde pesos preentrenados) durante 20.000 iteraciones con 32.768 tokens por iteracion, procesando un total de 655 millones de tokens sobre el dataset TinyStories (aproximadamente 4,97 millones de historias, 978 millones de tokens, de los cuales 958 millones son de entrenamiento y 19,7 millones de validacion). La perdida final fue de 1,1294 en entrenamiento y 1,1226 en validacion (por token, con vocabulario de 4096). No se aplicaron tecnicas de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto narrativo breve en ingles: continuacion de historias infantiles sencillas con vocabulario limitado.
- Modelo base sin ajuste por instrucciones: no responde a ordenes ni mantiene conversaciones.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agentes ni de razonamiento multi-paso.
- Sin capacidades multilingues declaradas: el entrenamiento se limita a TinyStories en ingles.
- Sin modo de razonamiento (thinking), vision ni audio.
- Capacidad de continuacion autoregresiva con temperatura y top-k configurables (por ejemplo, temperatura 0,7 y top_k 40 en los ejemplos de la model card).

## Casos de uso

- Investigacion educativa sobre entrenamiento de LLM: sirve para estudiar el ciclo completo de entrenamiento desde cero (tokenizacion, bucle de entrenamiento, evaluacion de perdida) en una GPU de consumo, con coste computacional minimo.
- Generacion de cuentos infantiles sinteticos: el modelo produce historias breves y coherentes a nivel de frase con un prompt como "Once upon a time", util para generar datos sinteticos de texto simple para experimentos de destilacion o augmentacion.
- Pruebas de infraestructura de inferencia: por su tamano reducido y el formato model.bin de llama2.c, permite validar pipelines de despliegue (run.c, sample.py) en CPU sin necesidad de GPU.
- Benchmark de tokenizadores y arquitecturas a escala pequena: comparar configuraciones (dim, capas, vocabulario) en experimentos controlados con el dataset TinyStories como referencia reproducible.
- Demostraciones interactivas en navegador: el autor publica un Space de Hugging Face para probar la generacion en el navegador, adecuado para divulgacion.
- Estudio de fenomenos de escala: analizar como emergen o no capacidades linguisticas basicas (coherencia local, repeticion, perdida de personajes) con solo 27 millones de parametros y 0,68 epocas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida por token: 1,1294 en entrenamiento y 1,1226 en validacion (vocabulario de 4096 tokens).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (27 millones de parametros, aproximadamente 108 MB de pesos) mas el estado de la cache KV para 256 tokens de contexto; el repositorio ocupa 0,9 GB por incluir checkpoints y resultados.
- GPU recomendadas: cualquier GPU de consumo; el entrenamiento se realizo en una RTX 4050 Laptop. Para inferencia basta CPU.
- Cabe en cualquier GPU de consumo y tambien en CPU, como muestra el comando de ejemplo con `--device=cpu`.
- Opciones de despliegue: llama2.c (`sample.py` para el checkpoint .pt y `run.c` para model.bin), ademas del Space de demostracion en Hugging Face. No se indica soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyStories 27M (este modelo) | 27M | 256 | TinyStories, desde cero, 655M tokens | MIT | Hugging Face, llama2.c |
| TinyStories 1M-33M (variantes de referencia de llama2.c) | 1M-33M | 256 | TinyStories, desde cero | MIT | Repositorio llama2.c |
| GPT-2 small | 124M | 1024 | WebText, desde cero | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada; la comparacion se limita a parametros, contexto, origen de datos y licencia.

## Limitaciones y advertencias

- Escribe unicamente historias infantiles sencillas en ingles; no sigue instrucciones ni mantiene conversaciones.
- Pierde el seguimiento de personajes en historias largas y a veces genera frases fluidas pero ilogicas, segun la propia model card.
- Ventana de contexto muy limitada (256 tokens), lo que restringe la coherencia a nivel de parrafo.
- Entrenamiento incompleto: solo 0,68 pasadas sobre los datos de entrenamiento (655M de 958M tokens), por lo que el modelo no ha visto el dataset completo.
- Riesgo de alucinacion y de repeticiones propias de un modelo base pequeno sin ajuste.
- Sesgos: no se documentan sesgos especificos; al entrenarse solo con TinyStories, el dominio y el estilo estan fuertemente sesgados hacia narrativa infantil.
- Licencia MIT: sin restricciones para uso comercial, pero el modelo no es apto para tareas de produccion que requieran instrucciones o fiabilidad.
- No se declaran idiomas soportados en los metadatos; el uso en castellano no esta respaldado por el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/UpendraTomar/tinystories-27m
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/UpendraTomar/tinystories-demo
- Codigo y notas del experimento: https://github.com/upendra-sin1100/tinystories-gpt-from-scratch
- llama2.c (Karpathy): https://github.com/karpathy/llama2.c
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
