# ytyiury/GPT2_Small_Pretrained

## Resumen

GPT2_Small_Pretrained es un modelo de lenguaje decoder-only de 124 millones de parametros entrenado desde cero por el usuario ytyiury, siguiendo la arquitectura GPT-2 Small. Emplea el tokenizador BPE original de GPT-2 con un vocabulario de 50.257 tokens y una longitud de contexto de 1.024 tokens. El modelo se entreno sobre un subconjunto de 2.000 millones de tokens del dataset FineWeb-Edu 10BT, filtrando contenido educativo en ingles con una puntuacion de confianza de 0,95.

El proyecto tiene un caracter claramente didactico: el autor documenta decisiones de diseno, errores de implementacion (como el uso de post-LayerNorm en lugar de pre-LayerNorm) y ajustes de hiperparametros durante el entrenamiento. No se trata de un modelo orientado a produccion ni de un competidor de modelos actuales, sino de un ejercicio de formacion en el que se reproducen las practicas de preentrenamiento de GPT-2 con recursos limitados (una unica NVIDIA A100 de 40 GB).

La relevancia de esta ficha es acotada: sirve como referencia de un modelo de juguete con licencia Apache 2.0, util para experimentacion educativa, prototipado rapido de pipelines de generacion de texto y estudio de tecnicas de entrenamiento. No debe confundirse con los pesos oficiales de GPT-2 publicados por OpenAI, aunque comparte arquitectura y tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT-2), atencion multi-cabeza causal, post-LayerNorm |
| Parametros totales | 124.439.808 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (no se especifican en la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se detalla en la model card) |

## Arquitectura y entrenamiento

El modelo sigue fielmente la arquitectura GPT-2 Small: 12 capas transformer, dimension de embedding de 768, dimension feed-forward de 3.072, 12 cabezas de atencion con dimension de cabeza de 64, activacion GELU con aproximacion tanh, embeddings posicionales absolutos aprendidos y weight tying entre la matriz de embedding y la cabeza de salida (lo que reduce el recuento en 38.597.376 parametros). Una desviacion respecto al GPT-2 original es el uso de post-LayerNorm en lugar de pre-LayerNorm, decision que el autor reconoce como un error de comprension corregido a posteriori. La atencion usa la implementacion SDPA de PyTorch para aprovechar kernels optimizados en GPU.

El entrenamiento se realizo en dos fases sobre FineWeb-Edu 10BT: un preentrenamiento inicial de 750.049.345 tokens con learning rate 3e-4 y una continuacion de 1.250.052.856 tokens con learning rate 1e-4 y programador constante, sumando 2.000.102.201 tokens de entrenamiento y 105.526.317 de validacion (ratio 95/5). Se uso AdamW fusionado, weight decay 0,01, gradient clipping 1,0, precision mixta BF16, torch.compile y un unico A100 de 40 GB. El batch crecio de 8 a 32 secuencias de 1.024 tokens, pasando de 8.192 a 32.768 tokens por paso de optimizador. No se menciona RLHF, DPO ni ajuste fino posterior; es un modelo estrictamente preentrenado.

## Capacidades

- Generacion de texto autoregresiva en ingles mediante prediccion del siguiente token.
- Modelado de lenguaje base: no dispone de ajuste por instrucciones ni de formato conversacional.
- Razonamiento limitado y emergente, propio de un modelo de 124M parametros sin alineacion.
- Generacion de codigo y matematicas muy basica, sin garantias de correccion.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso estructurado.
- Sin vision, audio ni modo thinking.
- Multilingue limitado: el tokenizador BPE de GPT-2 es multilingue, pero el entrenamiento es exclusivamente en ingles.

## Casos de uso

- Experimentacion educativa: reproducir el pipeline completo de preentrenamiento de un GPT-2 Small, comparar curvas de perdida y estudiar el efecto de decisiones como post-LayerNorm frente a pre-LayerNorm.
- Prototipado rapido de pipelines de generacion: validar integraciones con librerias como transformers antes de invertir en modelos mayores, gracias a su tamano reducido y licencia permisiva.
- Generacion de texto de relleno o sintetico en ingles para pruebas de sistemas downstream (clasificadores, sistemas de recuperacion, interfaces) donde no se requiere calidad alta.
- Fine-tuning ligero en tareas de dominio especifico en ingles con recursos modestos: al tener 124M parametros, cabe en GPUs de consumo y permite ajustes rapidos sobre corpus pequenos.
- Investigacion sobre tecnicas de entrenamiento: analisis de inestabilidad de gradientes con post-LayerNorm, efecto del weight tying o del cambio de learning rate en la fase de continuacion.
- Benchmarking de infraestructura: medir throughput y latencia de frameworks de inferencia (vLLM, llama.cpp, TGI) con un modelo de referencia de bajo coste.
- Ensenanza de conceptos de tokenizacion: usar el tokenizador BPE original de GPT-2 para ilustrar segmentacion subword en asignaturas de PLN.

## Benchmarks y rendimiento

La model card solo reporta metricas de validacion del preentrenamiento:

| Metrica | Valor |
|---|---|
| Mejor perdida de validacion | 3,3342 |
| Mejor perplejidad | 28,05 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 500 MB de pesos (124M parametros x 4 bytes), mas overhead de activaciones y cache KV para contexto de 1.024 tokens.
- VRAM estimada en BF16/FP16: aproximadamente 250 MB de pesos.
- En cuantizacion de 8 bits: en torno a 125 MB; en 4 bits: en torno a 65 MB (estimaciones teoricas, no verificadas en la model card).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia comoda. Tambien funciona en CPU.
- Cabe holgadamente en GPUs de consumo e incluso en entornos integrados.
- Opciones de despliegue: transformers (PyTorch), llama.cpp si se convierte a GGUF, Ollama tras conversion, TGI y vLLM (aunque el beneficio de vLLM es limitado por el tamano).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera un throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GPT2_Small_Pretrained (ytyiury) | 124M | 1.024 | Apache 2.0 | Hugging Face |
| GPT-2 Small (OpenAI) | 124M | 1.024 | MIT (pesos publicados) | Hugging Face |
| GPT-2 Medium (OpenAI) | 355M | 1.024 | MIT | Hugging Face |
| DistilGPT-2 (Hugging Face) | 82M | 1.024 | Apache 2.0 | Hugging Face |

La comparativa se limita a parametros, contexto, licencia y disponibilidad porque no hay benchmarks publicados para este modelo que permitan contrastar rendimiento. Frente a GPT-2 Small oficial, este modelo parte de un corpus mas filtrado (FineWeb-Edu) pero con menos tokens (2B frente a los aproximadamente 40B de GPT-2 en WebText), y presenta la desviacion de post-LayerNorm, por lo que no cabe esperar paridad de calidad. DistilGPT-2 ofrece un tamano menor con destilacion supervisada, lo que suele traducirse en mejor calidad por parametro.

## Limitaciones y advertencias

- Modelo exclusivamente preentrenado: no sigue instrucciones ni mantiene conversaciones; requiere prompting de completado.
- Entrenado solo en ingles; el rendimiento en castellano sera deficiente aunque el tokenizador lo soporte parcialmente.
- Ventana de contexto de solo 1.024 tokens, insuficiente para documentos largos o dialogos extensos.
- Corpus de entrenamiento de 2B tokens, muy por debajo de lo recomendado por las leyes de escalado para 124M parametros, lo que limita la calidad.
- Uso de post-LayerNorm, reconocido por el autor como error, puede provocar mayor inestabilidad y peor convergencia que una implementacion pre-norm.
- Riesgo elevado de alucinacion y de generar texto incoherente o factualmente incorrecto.
- Sesgos inhererentes a FineWeb-Edu (contenido educativo en ingles) y al tokenizador GPT-2, con posible infrarrepresentacion de variedades no estandar.
- No apto para produccion sin validacion exhaustiva; pensado como proyecto educativo.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace inviable su uso directo en aplicaciones reales sin ajuste fino.
- No se especifican formatos de pesos ni cuantizaciones oficiales; la conversion a GGUF u otros formatos corre a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytyiury/GPT2_Small_Pretrained
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Repositorio oficial de GPT-2 (OpenAI): https://github.com/openai/gpt-2
- Curso Stanford CS 336 (referenciado por el autor): https://stanford-cs336.github.io/
- Documentacion de transformers: https://huggingface.co/docs/transformers
