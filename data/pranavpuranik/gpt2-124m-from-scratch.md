# pranavpuranik/gpt2-124m-from-scratch

## Resumen

GPT-2 124M from scratch es una reproduccion independiente del modelo GPT-2 pequeno de OpenAI, preentrenado desde pesos aleatorios por Pranav Puranik sobre aproximadamente 10.000 millones de tokens del subconjunto `sample-10BT` de FineWeb-Edu. Emplea la arquitectura transformer decoder-only clasica de GPT-2 (12 capas, 12 cabezas de atencion, 768 dimensiones de embedding y 1.024 tokens de contexto) con 124,4 millones de parametros totales.

El modelo se publica como base model de generacion de texto en ingles, sin ajuste por instrucciones ni alineamiento posterior. Su relevancia es principalmente educativa y experimental: demuestra que con solo 2 GPU y 10.000 millones de tokens se puede igualar y superar ligeramente la puntuacion de HellaSwag del GPT-2 original de OpenAI (30,51% frente a 29,45%), que se estima entreno con unos 100.000 millones de tokens. Es un punto de partida reproducible para estudiar preentrenamiento, tokenizacion, escalado y experimentos de post-entrenamiento sobre modelos pequenos.

El repositorio ocupa 0,5 GB en safetensors, es compatible con la libreria `transformers` y con text-generation-inference, y no declara licencia en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2), 12 capas, 12 cabezas, 768 dimensiones |
| Parametros totales | 124.439.808 (124,4 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (compatible con transformers); no se publican GGUF |
| Vocabulario | 50.257 tokens (tokenizer GPT-2 estandar; el padding de 50.304 usado en entrenamiento se elimino) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only identico al GPT-2 de 124M: 12 bloques con 12 cabezas de atencion multi-cabeza, dimension de modelo 768, atencion causal con contexto de 1.024 tokens y tokenizer BPE de GPT-2. El codigo de entrenamiento sigue la implementacion de la clase de GPT-2 de Andrej Karpathy, adaptada a un flujo de preentrenamiento propio publicado en GitHub. Durante el entrenamiento el vocabulario se relleno a 50.304 filas por eficiencia; las 47 filas no utilizadas se eliminaron en la version publicada para coincidir con el tokenizer estandar.

El preentrenamiento uso el split `sample-10BT` del dataset FineWeb-Edu (texto web educativo filtrado en ingles), con 19.073 pasos de 524.288 tokens cada uno, lo que suma aproximadamente 10.000 millones de tokens. El optimizador fue AdamW con un pico de learning rate de 0,0006 tras 715 pasos de warmup y decaimiento coseno posterior. El entrenamiento se ejecuto en 2 GPU. No hay datos de RLHF, DPO ni SFT: es un modelo puramente preentrenado. La perdida de validacion final reportada es 3,0560.

## Capacidades

- Generacion de texto autoregresiva en ingles: continuacion de prompts con coherencia local y estilo de texto web educativo.
- Modelado de lenguaje base: util como punto de partida para fine-tuning y experimentos de post-entrenamiento.
- Generacion repetible/no determinista: el pipeline de transformers muestrea por defecto de los 50 tokens mas probables, por lo que cada ejecucion produce texto distinto.
- No soporta instrucciones ni preguntas: no es un modelo chat ni instruction-tuned.
- No dispone de tool calling, function calling ni soporte de agentes.
- No tiene capacidades de vision, audio ni razonamiento multi-paso estructurado.
- Multilingue limitado: solo ingles.
- Compatible con text-generation-inference y endpoints (tags `text-generation-inference` y `endpoints_compatible`).

## Casos de uso

- Docencia de preentrenamiento de LLM: reproducir paso a paso el entrenamiento de un transformer de 124M, comparando perdidas, checkpoints y comportamiento generativo en una demo interactiva (Space) con cuatro puntos del entrenamiento.
- Experimentos academicos de escalado y datos: usar el modelo como linea base de 124M para estudiar el efecto de la composicion del dataset (FineWeb-Edu frente a otras mezclas) o del numero de tokens en benchmarks como HellaSwag.
- Comparacion frente a GPT-2 de OpenAI: banco de pruebas controlado y abierto (codigo y pesos disponibles) para medir la eficiencia de datos de un entrenamiento moderno (10B tokens) frente al original (estimado 100B).
- Punto de partida para SFT o RLHF: el modelo sirve como checkpoint base para practicar pipelines de post-entrenamiento (instrucciones, preferencia, fusion, LoRA) en modelos pequenos y de bajo coste.
- Generacion de texto controlada en pipelines de investigacion: completar frases, medir perplejidad o evaluar tokenizacion mediante el pipeline de transformers en scripts offline.
- Evaluacion de tecnicas de inferencia: probar decodificacion (muestreo top-k, temperatura, beam search), cuantizacion o kernels optimizados en un modelo embarazable en GPU consumer con una sola ejecucion.
- Tests de infraestructura de despliegue: validar integraciones de TGI o endpoints compatibles con `transformers` antes de escalar a modelos mas grandes.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Modelo (124M params) | Tokens de entrenamiento | HellaSwag (accuracy) | Perdida de validacion |
|---|---|---|---|
| GPT-2 de OpenAI | ~100B (estimacion de Karpathy) | 29,45% | no disponible |
| gpt2-124m-from-scratch | 10B | 30,51% | 3,0560 |
| GPT-3 (tamano minimo) | 300B | 33,7% | no disponible |
| Azar | - | 25% | - |

HellaSwag se evaluo sobre los 10.042 ejemplos de validacion eligiendo el final con menor perdida media por token. No se han publicado resultados de otros benchmarks (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~0,5 GB (124,4M parametros x 4 bytes).
- VRAM estimada en FP16/BF16: ~0,25 GB mas overhead de buffers KV y activaciones; inferior a 1 GB en la practica.
- VRAM estimada en INT8/INT4: por debajo de 0,2 GB; la cuantizacion no esta documentada por el autor, pero el modelo es trivial de cuantizar.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, 4060, 4090) con menos de 1 GB de VRAM libre; tambien GPU de datacenter (A100, H100) sin ventaja practica por el tamano. Cabe en CPU.
- Entrenamiento: el autor uso 2 GPU para el preentrenamiento completo; el tamano de modelo no se especifica.
- Opciones de despliegue: `transformers` (pipeline), text-generation-inference (soportado por tag), endpoints compatibles; llama.cpp/Ollama y GGUF no estan publicados en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano (124M) se espera inferencia de milisegundos por token en GPU consumer, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag | Licencia | Formato |
|---|---|---|---|---|---|
| gpt2-124m-from-scratch | 124,4 M | 1.024 | 30,51% | no disponible | safetensors |
| GPT-2 de OpenAI (124M) | 124 M | 1.024 | 29,45% (segun Karpathy) | MIT (publicada originalmente) | safetensors/PyTorch |
| GPT-3 (tamano minimo) | 125 M (referencia) | 2.048 | 33,7% | no abierta | no disponible |
| GPT-Neo 125M (EleutherAI) | 125 M | 2.048 | no disponible en la informacion | MIT | safetensors |

La comparativa directa muestra que el modelo del autor supera a GPT-2 de OpenAI en HellaSwag con un orden de magnitud menos de tokens declarados, a igualdad de arquitectura y tamano. Frente a GPT-3 minimo queda algo por debajo (30,51% frente a 33,7%), pero con un presupuesto de tokens muy inferior.

## Limitaciones y advertencias

- Es un modelo base sin post-entrenamiento: no sigue instrucciones, no responde preguntas de forma fiable y tiende a continuar texto en lugar de atender peticiones.
- Riesgo alto de alucinacion: inventa hechos y datos sin control.
- Sesgos: al entrenarse con texto web (FineWeb-Edu) puede reproducir sesgos presentes en el corpus.
- Idioma: solo ingles; el rendimiento fuera del ingles no esta documentado y previsiblemente sera pobre.
- Contexto muy corto (1.024 tokens): no apto para conversaciones largas, RAG extendido ni documentos extensos.
- Licencia no declarada: no consta permiso explicito de uso comercial en el repositorio; antes de uso productivo conviene contactar al autor o verificar la licencia en el Hub.
- Datos de benchmarks no verificados (`verified: false` en la model-index); la comparativa con GPT-2 se basa en estimaciones de terceros (Karpathy).
- Uso recomendado por el propio autor: aprendizaje y experimentos, no produccion.
- Doce meses de fecha de creacion (27/12/2026) y 0 descargas/0 likes en la informacion disponible: ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/pranavpuranik/gpt2-124m-from-scratch
- Demo interactiva (Space): https://huggingface.co/spaces/pranavpuranik/gpt2-from-scratch
- Codigo de entrenamiento (GitHub): https://github.com/PuranikPranav/gpt2-from-scratch
- Web personal del autor: https://puranikpranav.github.io
- LinkedIn del autor: https://www.linkedin.com/in/pranav-puranik-b968aa194
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de GPT-3 (referencia citada, arXiv:2005.14165): https://arxiv.org/abs/2005.14165
- Clase de GPT-2 de Andrej Karpathy (YouTube): https://www.youtube.com/watch?v=l8pRSuU81PU
- Discusion de Karpathy sobre estimacion de tokens de GPT-2: https://github.com/karpathy/llm.c/discussions/677
- Notebook de evaluacion HellaSwag de Karpathy: https://github.com/karpathy/build-nanogpt/blob/master/play.ipynb
- Contacto del autor: puranikpranav131@gmail.com
