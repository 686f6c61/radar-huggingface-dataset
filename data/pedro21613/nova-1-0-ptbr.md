# Pedro21613/Nova-1.0-PTBR

## Resumen
Nova-1.0-PTBR es un modelo de lenguaje causal de tipo Transformer decoder-only, estilo Llama, entrenado desde cero por el autor Pedro21613 y publicado bajo el identificador Pedro21613/Nova-1.0-PTBR en Hugging Face. Se presenta como el primer modelo de la serie Nova, especializado en portugues de Brasil y con enfasis en cultura brasilena (historia, geografia, literatura, cocina, musica y folclore). Es relevante porque documenta de forma transparente el proceso de entrenamiento completo de un modelo pequeno y abierto, útil como referencia academica y de prototipado rapido en portugues.

El modelo tiene 138.440.448 parametros (~138,44M), una ventana de contexto de 512 tokens, 18 capas, dimension oculta 768 y atencion Grouped-Query Attention con 12 cabezas de consulta y 4 cabezas de clave/valor. Usa tokenizador ByteLevel BPE entrenado desde cero con vocabulario de 32.768 tokens. El repositorio ocupa 0,3 GB y los pesos se distribuyen en `model.safetensors` en fp16 (264,07 MB), con licencia Apache 2.0.

El entrenamiento se realizo integramente en Kaggle sobre 2x NVIDIA Tesla T4, con un preentrenamiento corto (860 pasos, ~56M tokens vistos) y un ajuste supervisado posterior sobre alpaca-cleaned-pt. Se trata de un checkpoint experimental inicial, no un asistente de produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (causal LM) |
| Parametros totales | 138.440.448 (~138,44M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; sin variantes GGUF/int8/int4 en la informacion disponible) |
| Idiomas soportados | Portugal-Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, fp16), PyTorch |

Datos adicionales de arquitectura: 18 capas, `d_model=768`, `n_heads=12`, `n_kv_heads=4`, RoPE con `theta=10000`, MLP SwiGLU con `d_ff=2048`, normalizacion RMSNorm con `eps=1e-5` y `tie_word_embeddings=true`. Tokenizador ByteLevel BPE con `vocab_size=32768`. Requiere el archivo `modeling_nova.py` propio del repositorio para instanciar `NovaForCausalLM`.

## Arquitectura y entrenamiento
La arquitectura es un Transformer causal decoder-only de inspiracion Llama con atencion Grouped-Query (12 cabezas de consulta frente a 4 de clave/valor), RoPE, RMSNorm y MLP SwiGLU. Los embeddings de entrada y la cabeza de salida comparten peso. El tokenizador ByteLevel BPE se entreno desde cero con vocabulario de 32.768 entradas, pensado para portugues.

El preentrenamiento se ejecuto en Kaggle con 2x Tesla T4 usando DDP y AMP en fp16, durante 45,16 minutos y 860 pasos, con 56,36 millones de tokens vistos. El corpus procede de 55.722 articulos de la Wikipedia en portugues (`wikimedia/wikipedia`, version `20231101.pt`): 20.510 articulos priorizados de cultura brasilena y 35.072 articulos generales, mas textos curados sobre cultura de Brasil e identidad Nova. La perdida de entrenamiento bajo de 10,57 a 4,0237; la perdida de validacion final fue 4,1001 con perplejidad 60,34, sobre 51.710.110 tokens de entrenamiento y 1.061.307 de validacion. Despues se aplico un SFT de conversacion durante 10,05 minutos y 370 pasos sobre `pinzhenchen/alpaca-cleaned-pt` (25.000 ejemplos) mas Q&As curados sobre Nova y cultura brasilena, hasta 25.600 ejemplos en total, con perdida final de SFT de 3,2689. No se documenta RLHF ni DPO.

## Capacidades
- Generacion de texto autoregresiva en portugues de Brasil con ventana de 512 tokens.
- Conversacion de un solo turno o multi-turno corto siguiendo el formato especial con etiquetas `<|system|>`, `<|user|>`, `<|assistant|>` y `<|end|>`.
- Conocimiento tematico de cultura brasilena: historia, geografia, literatura, cocina, musica y folclore.
- Preguntas y respuestas factuales basicas (el ejemplo de la model card cita correctamente a Machado de Assis como primer presidente de la Academia Brasileira de Letras).
- Generacion con muestreo configurable (`temperature`, `top_k`, `top_p`, `eos_ids`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo portugues (etiqueta de idioma `pt`); no se documentan otros idiomas.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles. El autor menciona como trabajo futuro la integracion en un pipeline de voz en tiempo real (STT + Nova + TTS), sin implementacion actual.

## Casos de uso
- Prototipado academico de modelos from-scratch: sirve para reproducir el pipeline completo (tokenizador, preentrenamiento, SFT) con coste bajo en 2x T4 y comparar curvas de perdida y perplejidad frente a referencias en portugues.
- Fines educativos en portugues de Brasil: responde a preguntas sobre personajes historicos y culturales brasilenos con respuestas cortas, util como demo en aulas o talleres sobre IA abierta.
- Generacion de texto breve en portugues para ejercicios linguisticos o textos de relleno, aprovechando su tokenizador BPE entrenado especificamente para el idioma.
- Base de partida para ajuste fino (fine-tuning) en dominios concretos de portugues: al ser un checkpoint pequeno de 138M con licencia Apache 2.0, puede reentrenarse en una sola GPU consumer para tareas acotadas de clasificacion o generacion.
- Evaluacion de tecnicas de inferencia en modelos pequenos: permite probar cuantizacion, decodificacion y longitudes de secuencia (hasta 512 tokens) en entornos con poca VRAM.
- Demo de chatbot en consola: la model card incluye un ejemplo funcional de carga de pesos y generacion con prompt de sistema, util como tutorial de despliegue minimo con PyTorch y safetensors.
- Investigacion sobre corpus en portugues: el modelo se entreno sobre un subconjunto documentado de Wikipedia (55.722 articulos) y su perplejidad de validacion (60,34) puede usarse como linea base de referencia para experimentos posteriores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Los unicos datos cuantitativos publicados son las perdidas y perplejidades de entrenamiento y validacion descritas en la seccion de arquitectura y entrenamiento, ademas de dos ejemplos cualitativos de salida de la model card (Machado de Assis y generos musicales de Brasil).

## Requisitos de hardware
- VRAM estimada para inferencia en fp16: aproximadamente 0,28 GB de pesos (264,07 MB) mas el overhead de activaciones y KV cache para 512 tokens; cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: 2x NVIDIA Tesla T4 para el entrenamiento documentado (DDP + AMP fp16); en inferencia basta con una T4, una RTX 3060, una RTX 4090 o incluso CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual; el cuello de botella no es VRAM sino la propia calidad del checkpoint.
- Opciones de despliegue: la model card solo documenta carga manual con `safetensors`, `tokenizers` y el archivo `modeling_nova.py` de PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles. El unico dato relacionado con tiempos es el entrenamiento (45,16 min de preentrenamiento y 10,05 min de SFT en 2x T4), no la inferencia.

## Comparativa con modelos similares
No se han publicado comparativas en la informacion disponible. Como referencias de categoria (modelos causales pequenos de ~100-150M de parametros para portugues o multilingues) podrian citarse modelos como GPT-2 pequeno o Tucano (modelos en portugues), pero no se dispone de datos comparativos verificados en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nova-1.0-PTBR | 138,44M | 512 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes a la fecha de creacion |
| Alternativas de ~100-150M en portugues | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Checkpoint experimental inicial: solo ~56,36M tokens vistos de preentrenamiento y ~55 minutos de entrenamiento total en 2x T4; el autor advierte explicitamente de que puede mezclar hechos, repetir fragmentos y alucinar en preguntas abiertas.
- En el propio ejemplo de la model card la salida repite elementos ("maracatu, maracatu" y "choro, axé, sertanejo, choro, axé, sertanejo"), senal de degeneracion en generacion libre.
- Ventana de contexto muy corta (512 tokens): insuficiente para documentos largos, conversaciones extensas o tareas RAG con contexto amplio.
- Solo portugues (`pt`): no hay soporte documentado de castellano ni de otros idiomas.
- No se documenta tool calling, agentes, vision, audio ni modo de razonamiento.
- Sesgos: al entrenarse sobre Wikipedia en portugues con un subconjunto priorizado de cultura brasilena, hereda los sesgos y la cobertura de esas fuentes; no se documentan evaluaciones de sesgo.
- Sobreajuste probable y dominio limitado: la perplejidad de validacion es alta (60,34) y el SFT se hizo sobre un conjunto de 25.600 ejemplos, insuficiente para un comportamiento de asistente robusto.
- Terminologia tecnica en la model card escrita en portugues; la ausencia de cuantizaciones publicadas obliga a trabajar con PyTorch y el `modeling_nova.py` del repositorio, no con runners estandar como llama.cpp u Ollama.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion y conservacion del aviso de licencia, pero el propio autor desaconseja usarlo como sustituto de LLMs de miles de millones de parametros.
- No hay resultados de benchmarks ni evaluaciones independientes; no debe desplegarse en produccion sin validacion propia.

## Enlaces
- Hugging Face: https://huggingface.co/Pedro21613/Nova-1.0-PTBR
- Dataset de preentrenamiento: `wikimedia/wikipedia` version `20231101.pt` (referenciado en la model card)
- Dataset de SFT: `pinzhenchen/alpaca-cleaned-pt` (referenciado en la model card)
- Paper, blog, repositorio adicional o demo: no disponibles en la informacion proporcionada
