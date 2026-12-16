# RobinHU73/vintage-llm-350m

## Resumen

Vintage-LLM 350M es un modelo de lenguaje decoder-only de 359,8 millones de parametros entrenado desde cero por Xinrui Hu sobre libros en ingles anteriores a 1940 (texto de dominio publico con limpieza de paginas, aproximadamente 8.400 millones de tokens de entrenamiento). El objetivo del proyecto es reproducir el estilo de escritura de la literatura antigua en ingles, no servir como asistente conversacional.

Arquitectura transformer clasica implementada en PyTorch puro con RoPE, SwiGLU, RMSNorm, atencion causal con SDPA y embeddings de entrada y salida compartidos (tied). Tiene 24 capas, anchura 1024, 16 cabezas de atencion y una longitud de contexto de 1024 tokens. El tokenizador es un BPE a nivel de byte de 50.304 tokens.

Es un modelo base (base model) sin ajuste por instrucciones, con licencia MIT y publicado junto a scripts de entrenamiento, inferencia y un servidor FastAPI. Su interes es principalmente de investigacion y didactico: muestra un pipeline completo de preentrenamiento desde cero en un dominio linguistico muy concreto (ingles pre-1940) con un presupuesto de computo modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RoPE, SwiGLU, RMSNorm, atencion causal SDPA, embeddings tied) |
| Parametros totales | 359,8 M (24 capas x 1024 de anchura, 16 cabezas, SwiGLU oculto 2816) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch float; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch weights-only checkpoint (`pre350_final_weights.pt` con `model`, `config`, `iter_num`) |
| Tokenizador | BPE a nivel de byte de 50.304 tokens (`tokenizer.json`, libreria HF `tokenizers`) |
| Perdida de validacion final | focus_val 2,875 (paso 16000 de 16000) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama-like estandar: transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU con dimension intermedia 2816, embeddings rotatorios (RoPE) para la posicion y atencion causal implementada con `scaled_dot_product_attention` (SDPA). Los embeddings de entrada y salida estan compartidos (weight tying), lo que reduce el numero de parametros. La implementacion es PyTorch puro, sin kernels personalizados ni FlashAttention, y la definicion del modelo esta en `train.py` (clases `Configuration` y `Model`).

El entrenamiento se realizo desde cero sobre libros en ingles anteriores a 1940, con texto de dominio publico sometido a limpieza de paginas, totalizando unos 8.400 millones de tokens. El checkpoint final corresponde al paso 16000 de 16000 y reporta una perdida de validacion `focus_val` de 2,875. No se indica en la informacion disponible si hubo fases de RLHF, DPO o ajuste por instrucciones; de hecho, la model card especifica explicitamente que es un modelo base no entrenado para instrucciones ni para actuar como chatbot.

## Capacidades

- Generacion de texto autoregresiva en ingles, con continuacion de prompts estilo libro antiguo.
- Capacidad de imitar registro y vocabulario de literatura inglesa pre-1940.
- Razonamiento y matematicas: no se documentan capacidades especificas; al ser un modelo base de 350 M entrenado en un dominio estrecho, el rendimiento en tareas de razonamiento no esta garantizado.
- Codigo: no disponible; no se menciona entrenamiento en codigo.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado (modelo base).
- Multilingue: solo ingles; no se reporta soporte de otros idiomas.
- Capacidades especiales: ninguna documentada (sin modo thinking, sin vision, sin audio).
- Modo de uso: continuacion de texto con parametros de muestreo (`temperature`, `top_k`).

## Casos de uso

- Generacion de texto de estilo historico: dado un prompt como "Knowledge is", el modelo continua el texto en un registro propio de libros antiguos, util para experimentos de estilo literario o narrativa ambientada en epoca.
- Investigacion sobre modelos entrenados desde cero: el repositorio incluye `train.py` y `inference.py`, lo que permite reproducir el pipeline, estudiar la dinamica de entrenamiento y comparar con modelos preentrenados equivalentes.
- Experimentos academicos de dominio estrecho: el modelo es un caso de estudio de como un preentrenamiento de 8.400 millones de tokens en un corpus tematico (ingles pre-1940) modela la distribucion linguistica de ese dominio.
- Base para fine-tuning posterior: al ser un modelo base con licencia MIT y 359,8 M de parametros, puede usarse como punto de partida para ajustes supervisados en tareas especificas de generacion de texto en ingles.
- Demostracion de despliegue ligero: el repositorio incluye `server.py` con FastAPI (`POST /generate`, `GET /health` y pagina web en `/`), lo que facilita montar un servicio de generacion en local o en un contenedor.
- Pruebas de tokenizacion y analisis de vocabulario: el tokenizador BPE de 50.304 tokens entrenado sobre el corpus antiguo puede analizarse para estudiar diferencias de segmentacion frente a tokenizadores modernos.
- Docencia y prototipado: por su tamano reducido y su codigo autocontenido, es adecuado para demostrar conceptos de arquitectura transformer y entrenamiento desde cero en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion final `focus_val` 2,875 en el paso 16000 de 16000.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision float32, los 359,8 M de parametros ocupan aproximadamente 1,4 GB; en float16/bfloat16, unos 0,7 GB. La cifra de 1,4 GB del tamano del repositorio es coherente con pesos en float32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede ejecutar en GPUs consumer como GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, y tambien en CPU.
- Cabe en GPU consumer: si, con amplio margen, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: el repositorio incluye un servidor FastAPI (`uvicorn server:app --host 0.0.0.0 --port 8080`) y un script de inferencia por linea de comandos (`inference.py`). No se publican pesos en GGUF, por lo que no hay integracion directa documentada con llama.cpp, Ollama o vLLM; el despliegue se realiza con PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Vintage-LLM 350M | 359,8 M | 1024 | MIT | PyTorch weights-only, repo HF | Entrenado desde cero en ingles pre-1940, modelo base |
| GPT-2 (small) | 124 M | 1024 | MIT | safetensors, ampliamente disponible | Modelo base en ingles, muchos formatos y herramientas |
| GPT-2 (medium) | 355 M | 1024 | MIT | safetensors, ampliamente disponible | Tamano comparable, ecosistema maduro (GGUF, llama.cpp, etc.) |
| Pythia 410M | 410 M | 2048 | Apache 2.0 | safetensors, repo HF | Modelo base entrenado en The Pile, con checkpoints intermedios |

La comparativa se ofrece como referencia de categoria (modelos base de ~350-400 M en ingles). No se dispone de datos de benchmarks del modelo Vintage-LLM 350M para comparar rendimiento numerico frente a estas alternativas.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde a preguntas ni sigue comandos; solo continua texto.
- Entrenado exclusivamente en ingles pre-1940: el vocabulario, la ortografia y el estilo reflejan ese corpus; el comportamiento fuera de ese dominio no esta documentado.
- Sesgos conocidos: no se reportan analisis de sesgos; el corpus de libros antiguos puede contener sesgos historicos de la epoca.
- Riesgo de alucinacion: como todo modelo generativo, puede producir texto factualmente incorrecto; no esta orientado a tareas de conocimiento factual.
- Contexto limitado a 1024 tokens, lo que restringe tareas que requieran ventanas largas.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- No se publican pesos en formatos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en herramientas estandar de inferencia optimizada.
- No se documentan metricas de benchmarks ni evaluaciones de seguridad, por lo que su uso en produccion requeriria evaluacion propia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RobinHU73/vintage-llm-350m
- Codigo en GitHub: https://github.com/xhu703981/Pre-Internet-LLM-
