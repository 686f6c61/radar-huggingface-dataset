# shivansh292/climbmix-164m-nanochat

## Resumen

ClimbMix-164M es un modelo de lenguaje causal de tipo base, desarrollado por el usuario shivansh292, entrenado desde cero con el framework nanochat de Andrej Karpathy. Se trata de un transformer estilo SmolLM con 164,5 millones de parametros unicos (203,1 millones contabilizados en el Hub por el almacenamiento duplicado de la tabla de embeddings compartida) y una ventana de contexto de 2048 tokens. Su entrenamiento se realizo sobre aproximadamente 5000 millones de tokens con un presupuesto de computo modesto: unas 95 horas en una GPU RTX 5050 Mobile de 8 GB de VRAM.

El modelo no ha recibido ajuste por instrucciones ni RLHF, por lo que funciona como completador de texto y no como asistente conversacional. Su relevancia es principalmente educativa y de investigacion: demuestra que es viable entrenar un LLM funcional desde cero en hardware de consumo, y sirve como referencia reproducible para estudiar el proceso completo de preentrenamiento (tokenizador, arquitectura, curvas de perdida y evaluacion en bits por byte).

La arquitectura emplea atencion con GQA en proporcion 3:1, 32 capas y una dimension de embedding de 768, con un tokenizador BPE propio de 50.304 tokens entrenado sobre FineWeb-Edu. La licencia MIT permite uso comercial sin restricciones, aunque el rendimiento del modelo es propio de su escala y debe evaluarse con expectativas ajustadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, estilo SmolLM, con GQA 3:1 |
| Parametros totales | 164,5 M unicos (203,1 M en safetensors por embeddings compartidos duplicados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (atencion causal completa, patron L) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), tokenizador en tokenizer.pkl |

## Arquitectura y entrenamiento

El modelo sigue el diseno de nanochat: 32 capas transformer con `n_embd=768`, atencion con 12 cabezas de consulta y 4 cabezas clave/valor (`head_dim=64`), y embeddings de entrada y salida compartidos (tied embeddings). El tokenizador es un BPE propio (`rustbpe`) con vocabulario de 50.304 tokens, entrenado sobre aproximadamente 10 GB de FineWeb-Edu con `doc_cap=1.048.576`. El entrenamiento cubrio unos 5.000 millones de tokens en 9.539 pasos con un tamano de lote de 524.288 tokens por paso (`device_batch_size=2`), todo en una RTX 5050 Mobile de 8 GB durante 94,9 horas.

No hubo fases de RLHF, DPO ni SFT: es un modelo base puro. La perdida de entrenamiento final suavizada fue de 3,2125 y la mejor BPB de validacion fue 0,9301 (0,9420 en el paso final). El script de inferencia incluido aplica un fallback de PyTorch SDPA cuando FlashAttention no esta instalado, lo que permite ejecutar el modelo en CPU. El autor senala que el tokenizador original se perdio al desregistrar WSL y se regenero por ser `rustbpe` determinista.

## Capacidades

- Generacion de texto en ingles como completador de secuencias (modelo base, sin modo chat).
- Razonamiento limitado y conocimiento factual acotado, propio de un modelo de 164 M de parametros entrenado con 5 B de tokens.
- Capacidad de continuacion de prompts narrativos, cientificos y divulgativos con coherencia local.
- No dispone de tool calling ni function calling.
- No dispone de soporte para agentes ni razonamiento multi-paso estructurado.
- Soporte multilingue limitado al ingles.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- Inferencia con decodificacion por muestreo (temperatura, top-k, penalizacion de repeticion) mediante script PyTorch propio.

## Casos de uso

- Investigacion educativa sobre preentrenamiento: el modelo permite reproducir y estudiar el pipeline completo de nanochat (tokenizador, configuracion, curvas de perdida) en una sola GPU de consumo, con codigo y pesos publicados.
- Experimentos de escalado y ablaciones: al ser un modelo pequeno y de entrenamiento documentado, sirve como linea base para comparar cambios de arquitectura, tokenizador o datos sin requerir grandes presupuestos de computo.
- Generacion de texto de relleno en prototipos: puede emplearse para completar prompts en demos de interfaces o pruebas de pipelines de generacion de texto donde no se requiera calidad de produccion.
- Docencia y divulgacion: sus salidas (con alucinaciones evidentes y coherencia superficial) son utiles para ilustrar de forma practica las limitaciones de los LLM pequenos y el fenomeno de la alucinacion confiada.
- Evaluacion de tecnicas de decodificacion: el script de inferencia con temperatura, top-k y penalizacion de repeticion permite experimentar con estrategias de muestreo sobre un modelo ligero que corre en CPU o GPU integrada.
- Pruebas de integracion con nanochat: sirve para validar instalaciones de nanochat, dependencias de PyTorch/safetensors/tiktoken y flujos de carga de pesos antes de pasar a modelos mayores.
- Benchmarking de hardware de consumo: al caber en 8 GB de VRAM o incluso en CPU, permite medir latencia y throughput en equipos modestos como referencia de coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento documentados son las metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Mejor BPB de validacion | 0,9301 |
| BPB de validacion en paso final | 0,9420 |
| Perdida de entrenamiento final (suavizada) | 3,2125 |
| Tokens entrenados | ~5,0 B |
| Pasos de entrenamiento | 9.539 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en precision completa (el repositorio ocupa 0,7 GB); menos de 1 GB en la practica, dado el tamano de 164,5 M de parametros.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el propio autor entreno en una RTX 5050 Mobile de 8 GB, y la inferencia cabe holgadamente en GTX 1060, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, y tambien en CPU mediante el fallback de PyTorch SDPA incluido en el script del autor.
- Opciones de despliegue: script PyTorch propio con safetensors y tiktoken; demo en Google Colab con interfaz Gradio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no hay pesos GGUF publicados).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClimbMix-164M | 164,5 M | 2048 | ~5 B tokens, from scratch | MIT | Hugging Face, safetensors |
| SmolLM-135M | 135 M | 2048 | ~600 B tokens | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135 M | 8192 | ~2 T tokens | Apache 2.0 | Hugging Face |
| GPT-2 small | 124 M | 1024 | ~40 GB de texto | MIT | Hugging Face |

La comparativa se basa en datos publicos de los modelos alternativos; no se dispone de benchmarks directos de ClimbMix-164M frente a ellos. Frente a SmolLM y SmolLM2, ClimbMix-164M usa un presupuesto de entrenamiento mucho menor (5 B frente a cientos de miles de millones o billones de tokens), por lo que cabe esperar una calidad inferior en tareas de lenguaje, aunque su valor reside en la reproducibilidad y el caracter educativo del proceso.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde a ordenes ni mantiene conversaciones; solo completa texto.
- Riesgo alto de alucinacion: el propio autor documenta ejemplos como "Andreessen Nikola Tesla" o "roots of a plant's leaves", propios de un modelo de esta escala.
- La decodificacion greedy entra casi siempre en bucles de repeticion; se recomienda muestreo con temperatura, top-k y penalizacion de repeticion.
- Ventana de contexto corta (2048 tokens) y solo ingles; no apto para tareas multilingues ni documentos largos.
- Calidad limitada para produccion: no debe usarse en aplicaciones donde la precision factual sea critica.
- Licencia MIT: permite uso comercial, modificacion y redistribucion sin restricciones, manteniendo el aviso de copyright.
- El tokenizador original se perdio y se regenero; el autor indica que `rustbpe` es determinista, pero conviene verificar la consistencia del tokenizador incluido en el repositorio.
- No hay pesos cuantizados ni soporte documentado para motores de inferencia optimizados (vLLM, llama.cpp, Ollama), lo que limita su despliegue en entornos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shivansh292/climbmix-164m-nanochat
- Repositorio nanochat de Andrej Karpathy: https://github.com/karpathy/nanochat
- Demo en Google Colab: https://colab.research.google.com/drive/1b7hSqfndKQaD6gWzStSt0hThX0l1OcG9?usp=sharing
- FineWeb-Edu (dataset de entrenamiento del tokenizador): no se proporciona enlace en la informacion disponible.
