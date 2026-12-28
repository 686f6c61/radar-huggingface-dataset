# rabindra-dahal/en-ne-llm-v1-gguf

## Resumen

MiniQwenGemma-En-Ne-v1-F16 es un modelo de traduccion automatica neuronal bilingue ingles-nepali desarrollado por Rabindra Dahal y publicado en Hugging Face bajo el identificador `rabindra-dahal/en-ne-llm-v1-gguf`. Se trata de un transformer decoder-only de 100,1 millones de parametros entrenado desde cero sobre aproximadamente un millon de pares de frases paralelas deduplicadas, con soporte nativo de aprendizaje en contexto few-shot multi-turno.

El modelo emplea una arquitectura compatible con Llama (campo `arch="llama"` en GGUF), con 12 capas, dimension oculta de 768, atencion de consulta agrupada (12 cabezas de consulta y 4 de clave-valor) y normalizacion RMSNorm. Su ventana de contexto es de solo 256 tokens, lo que lo limita a traduccion a nivel de frase o parrafo corto.

Es relevante por su enfoque de entrenamiento desde cero con recursos muy limitados (dos GPU NVIDIA Tesla T4 en Kaggle) y por ofrecer un formato GGUF F16 listo para su uso en llama.cpp y LM Studio, lo que facilita la inferencia local en CPU sin infraestructura especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only compatible con Llama, con Grouped-Query Attention y SwiGLU |
| Parametros totales | 100,1 millones (124.668.672 segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | F16 (16 bits sin perdida); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) y nepali (ne) |
| Licencia | no disponible |
| Formato de pesos | GGUF (F16, aproximadamente 190 MB); pesos con RoPE pre-permutado para llama.cpp y LM Studio |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo Llama con 12 capas, `d_model` de 768, atencion de consulta agrupada (12 cabezas de consulta y 4 cabezas de clave-valor con RoPE), capa feed-forward SwiGLU con `intermediate_size` de 2048, normalizacion RMSNorm con epsilon 1e-6 y embeddings de entrada y salida compartidos (weight-tied). El tokenizador es un SentencePiece BPE bilingue de 32.000 tokens de vocabulario que incluye los tokens de control `<|user|>` y `<|assistant|>`.

El entrenamiento se realizo desde cero en PyTorch sobre aproximadamente un millon de pares de frases paralelas deduplicadas, construidos a partir de los corpus NLLB de Meta AI y OPUS-100 de Helsinki-NLP, complementados con anclas conversacionales en nepali. No se documenta el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. La exportacion a GGUF se realizo con el ecosistema `gguf` y SentencePiece de Google. El entrenamiento se llevo a cabo con dos GPU NVIDIA Tesla T4 (30 GB de VRAM en total) proporcionadas por Kaggle.

## Capacidades

- Traduccion de frases en ambos sentidos: ingles a nepali y nepali a ingles.
- Aprendizaje en contexto few-shot multi-turno mediante ejemplos proporcionados en el prompt.
- Formato de prompt estructurado con tokens de control `<|user|>` y `<|assistant|>`.
- Generacion de texto limitada al ambito de la traduccion; no es un chatbot generalista.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No dispone de capacidades de vision, audio ni generacion de codigo.
- Capacidad multilingue restringida exclusivamente al par ingles-nepali.

## Casos de uso

- Traduccion de frases sueltas en aplicaciones de mensajeria: el modelo traduce frases cortas en ambos sentidos con temperatura baja (0,1-0,2), adecuado para integrarse en un chat que traduzca mensajes individuales entre usuarios angloparlantes y nepaloparlantes.
- Traduccion de contenido web de longitud corta: titulares, descripciones de productos y resenas breves pueden traducirse frase a frase dividiendo el texto antes de enviarlo al modelo, dado el limite de 256 tokens.
- Traduccion asistida en atencion al cliente: para conversaciones con nepali como idioma de entrada, el modelo puede traducir cada turno individualmente a ingles antes de pasarlo a un sistema de gestion de tickets.
- Generacion de subtitulos y transcripciones: cada linea de un subtitulo o transcripcion puede traducirse de forma independiente, aprovechando la baja latencia en CPU y el tamano reducido del modelo.
- Prototipado de pipelines de traduccion en entornos sin GPU: al ejecutarse con llama.cpp o LM Studio en CPU, permite validar flujos de traduccion en portatiles o servidores sin acelerador antes de migrar a modelos mayores.
- Investigacion academica sobre traduccion de bajos recursos: el modelo sirve como linea base reproducible para experimentos con nepali, dado que se entrena desde cero con datos publicos (NLLB, OPUS-100) y documenta su configuracion completa.
- Traduccion de formularios y campos de texto corto: nombres de municipios, direcciones o descripciones breves pueden traducirse en un contexto de 256 tokens, siempre con verificacion humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 190 MB en F16, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es sobrada; el modelo se entreno en dos Tesla T4, pero la inferencia no requiere GPU dedicada.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1 GB de VRAM libre; tambien funciona en CPU.
- Opciones de despliegue: llama.cpp (con `llama-cli`), LM Studio, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card indica que es "lo bastante rapido para ejecutarse en tiempo real en CPU de portatiles estandar".

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo es un transformer decoder-only de 100,1 millones de parametros con contexto de 256 tokens, licencia no disponible y solo disponible en GGUF F16; no se conocen alternativas comparables documentadas en la informacion recibida.

## Limitaciones y advertencias

- Ambito restringido: entrenado exclusivamente para traduccion de frases ingles-nepali; no es un chatbot de instrucciones generales, ni un modelo de razonamiento, ni un asistente de codigo.
- Ventana de contexto de 256 tokens: la entrada, los ejemplos few-shot y la salida generada deben caber en ese limite (aproximadamente 150-180 palabras); los parrafos largos deben dividirse frase a frase.
- Escala compacta de 100 millones de parametros: puede malinterpretar modismos poco frecuentes, clausulas anidadas complejas, jerga de dominio especifico o formatos exactos de numeros y fechas.
- Riesgo de alucinacion en traducciones de contenido ambiguo o fuera del dominio de entrenamiento; la model card recomienda temperatura de 0,1-0,2 y repeat penalty de 1,15-1,25 para reducir deriva creativa.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido, por lo que debe verificarse antes de cualquier despliegue en produccion.
- Sin garantia para usos de alto riesgo: las traducciones no deben usarse sin verificacion humana en documentos legales, medicos, financieros, gubernamentales o de inmigracion certificados.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- No se documentan resultados de benchmarks que permitan evaluar la calidad de traduccion de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/rabindra-dahal/en-ne-llm-v1-gguf
- Perfil del autor: https://huggingface.co/rabindra-dahal
- Kaggle: https://kaggle.com
- Meta AI NLLB: https://huggingface.co
- Helsinki-NLP OPUS-100: https://huggingface.co
- SentencePiece: https://github.com
- Ecosistema gguf: https://github.com
