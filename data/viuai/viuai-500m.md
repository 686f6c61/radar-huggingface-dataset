# ViuAI/ViuAI-500M

## Resumen

ViuAI-500M, también denominado ViuAI Sarus-500M, es un modelo de lenguaje pequeño (SLM) de 495 millones de parámetros desarrollado desde cero por ViuAI Research. Se trata de un transformer causal denso con 24 capas, dimensión oculta de 1.280, atención agrupada (GQA 5:1) y una ventana de contexto de 2.048 tokens, pensado para inferencia de baja latencia en CPU y dispositivos edge con una huella de aproximadamente 944 MB.

El modelo se presenta como un SLM alineado mediante SFT sobre 21 dominios estructurados (STEM NCERT de clases 6 a 12, historia y política de la India, seguimiento de instrucciones y lógica) seguido de DPO. La model card incluye un aviso de estado de publicación (25 de noviembre de 2026) que indica que se trata de un modelo PyTorch personalizado, no registrado como AutoModel de Transformers, que las afirmaciones históricas de calidad y rendimiento no han sido verificadas de forma independiente y que los pesos entrenados y los manifiestos de datos completos no están presentes en el snapshot local.

Su relevancia radica en ser un ejemplo de SLM entrenado de forma independiente y con licencia Apache 2.0, orientado a despliegue ligero, aunque el estado de publicación y el tamaño del repositorio (840,2 GB) introducen cautelas importantes para su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (decoder-only) con GQA 5:1, RoPE (theta=10.000,0), RMSNorm (epsilon=1e-5), SwiGLU y weight tying |
| Parametros totales | 494.866.432 (~495M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch `.pt`; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (segun la model card); soporte de hindi y hinglish requiere evaluacion independiente segun el aviso de publicacion |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (checkpoint `dpo_checkpoints/dpo_5k/dpo_5k_final.pt`, 944 MB) y codigo Python propio (`code/model.py`, `code/config.py`) |

Otras especificaciones de la model card:

| Hiperparametro | Valor |
|---|---|
| Capas | 24 |
| Dimension oculta | 1.280 |
| Cabezas de atencion | 20 query / 4 KV |
| Dimension intermedia FFN | 3.456 |
| Vocabulario | 64.003 (BPE a nivel de byte) |
| Tokens especiales | `<|user|>` (64000), `<|assistant|>` (64001), `<|endofturn|>` (64002) |

## Arquitectura y entrenamiento

Sarus-500M es un transformer autoregresivo denso de 24 bloques con normalizacion previa (RMSNorm) en atencion y FFN, atencion agrupada con ratio 5:1 (20 cabezas query frente a 4 KV) para reducir el coste de memoria en decodificacion, y embeddings posicionales rotatorios con theta de 10.000,0. La proyeccion FFN usa SwiGLU con dimension intermedia de 3.456 y la cabeza de salida comparte pesos con el embedding de tokens (weight tying). El tokenizador es un BPE a nivel de byte con 64.003 entradas y tokens especiales explicitos para delimitar turnos.

El entrenamiento se describe en dos fases: primero un SFT sobre 21 dominios estructurados (STEM NCERT de clases 6 a 12, historia y politica de la India, seguimiento de instrucciones y logica) y despues una alineacion mediante DPO, con un checkpoint final `dpo_5k_final.pt` de 944 MB presentado como el recomendado para despliegue. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles del proceso de DPO (tamano del conjunto de preferencias, hiperparametros). El aviso de publicacion del 25 de noviembre de 2026 indica que los pesos entrenados y los manifiestos de datos completos no estan presentes en el snapshot local.

## Capacidades

- Generacion de texto autoregresiva con formato conversacional de turnos mediante los tokens especiales `<|user|>`, `<|assistant|>` y `<|endofturn|>`.
- Seguimiento de instrucciones y respuestas directas, sin modo de razonamiento explicito ni etiquetas think.
- Conocimiento de dominios educativos: STEM NCERT de clases 6 a 12, historia y politica de la India.
- Razonamiento basico y logica, segun los dominios de SFT declarados.
- Capacidad multilingue limitada: ingles segun la model card; hindi y hinglish requieren evaluacion independiente.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni decodificacion especulativa.

## Casos de uso

- Asistente educativo en dispositivos edge: el modelo puede responder preguntas de STEM de clases 6 a 12 con una huella de 944 MB y contexto de 2.048 tokens, lo que permite ejecutarlo en CPU de portatiles o placas embebidas sin GPU dedicada.
- Chatbot de baja latencia en CPU: con GQA 5:1 y un checkpoint de 944 MB, es adecuado para entornos donde no hay acelerador y se prioriza el tiempo de primera respuesta sobre la profundidad de conocimiento.
- Prototipado de pipelines de generacion de texto: al ser un modelo PyTorch personalizado con codigo incluido (`code/model.py`, `code/config.py`), sirve como base para experimentar con arquitecturas SLM y tecnicas de alineacion DPO.
- Aplicaciones educativas de historia y politica de la India: los dominios de SFT cubren contenido curricular especifico que puede aprovecharse en tutoria automatizada de ese ambito.
- Evaluacion de alineacion y seguridad en SLM: el par de checkpoints SFT y DPO permite comparar el efecto de DPO sobre el comportamiento del modelo en un mismo backbone de 495M.
- Generacion de texto en entornos con restricciones de memoria: el formato `.pt` y el weight tying reducen el espacio de almacenamiento, util en despliegues con cuotas estrictas de disco o RAM.
- Base para fine-tuning ligero: con licencia Apache 2.0 y 495M de parametros, es viable ajustarlo en una unica GPU consumer para tareas de nicho.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El aviso de publicacion de la model card indica explicitamente que las afirmaciones historicas de calidad y rendimiento no han sido verificadas de forma independiente y que las vistas previas de palabras clave no deben tratarse como puntuaciones de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en precision de 32 bits para el checkpoint de 944 MB; en fp16/bf16 se reduce a unos 500 MB de pesos, mas el coste de la cache KV para 2.048 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y en CPU sin acelerador.
- Opciones de despliegue: el modelo no es un AutoModel registrado de Transformers, por lo que no es compatible directamente con vLLM, TGI, Ollama ni llama.cpp; el despliegue documentado es mediante el script Python propio con `torch`, `tokenizers` y `huggingface_hub`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ViuAI-500M (Sarus-500M) | ~495M | 2.048 | Apache 2.0 | Pesos `.pt` en HF; no registrado en Transformers |
| SmolLM2-360M | 360M | 8.192 | Apache 2.0 | Integrado en Transformers, GGUF, llama.cpp |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Integrado en Transformers, GGUF, vLLM |
| Gemma 2 2B | 2.600M | 8.192 | Gemma Terms | Integrado en Transformers, GGUF |

La comparativa se limita a parametros, contexto, licencia y disponibilidad; no hay datos de benchmarks publicados para ViuAI-500M que permitan comparar rendimiento de forma rigurosa.

## Limitaciones y advertencias

- El aviso de publicacion del 25 de noviembre de 2026 indica que el modelo es un PyTorch personalizado no registrado como AutoModel de Transformers, que las afirmaciones historicas de calidad, throughput y preparacion para produccion no han sido verificadas de forma independiente y que los pesos entrenados y manifiestos de datos completos no estan presentes en el snapshot local.
- El tamano del repositorio es de 840,2 GB, muy superior al checkpoint de 944 MB, lo que sugiere artefactos adicionales no documentados; conviene revisar el contenido antes de descargar.
- Ventana de contexto muy limitada (2.048 tokens), insuficiente para tareas de contexto largo.
- El soporte de hindi y hinglish requiere evaluacion independiente en conjuntos de prueba reservados; no debe asumirse a partir de la model card.
- Riesgo de alucinacion propio de un SLM de 495M sin benchmarks publicados que lo acoten.
- No hay evidencia de soporte de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para flujos agenticos.
- La licencia Apache 2.0 permite uso comercial, pero el estado de publicacion y la ausencia de pesos verificados desaconsejan su uso en produccion sin validacion propia.
- El codigo de inferencia debe fijarse a una version concreta y ejecutarse solo desde fuentes de confianza, segun el propio aviso del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ViuAI/ViuAI-500M
- No se han encontrado en la busqueda web otros enlaces relevantes (papers, blogs, repositorios o demos) para este modelo.
