# rabindra-dahal/en-ne-llm-v1-gguf

## Resumen

MiniQwenGemma-En-Ne-v1 es un modelo de traduccion automatica neuronal bidireccional ingles-nepali desarrollado por Rabindra Dahal y entrenado desde cero sobre aproximadamente un millon de pares de frases paralelas deduplicadas. Con 100,1 millones de parametros, esta disenado como un traductor especializado de frases que cabe en cualquier portatil, no como un asistente generalista.

Su arquitectura sigue el esquema de un transformer decoder-only compatible con Llama (12 capas, dimension oculta de 768, atencion con grouped-query attention y SwiGLU), con una ventana de contexto de solo 256 tokens. La distribucion en formato GGUF incluye una plantilla de chat Jinja que detecta automaticamente el alfabeto devanagari para decidir la direccion de la traduccion sin prefijos manuales, lo que simplifica su uso en LM Studio y en `llama.cpp`.

Resulta relevante ahora porque demuestra que un modelo de traduccion de 100M entrenado integramente en hardware gratuito (dos Tesla T4 en Kaggle) puede ofrecer inferencia en tiempo real en CPU con un flujo de uso plug-and-play, aunque su alcance es estrictamente la traduccion de frases entre ambos idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only compatible con Llama (`arch="llama"` en GGUF), 12 capas, dimension oculta 768, GQA (12 cabezas query, 4 cabezas KV, RoPE), SwiGLU (intermediate_size 2048), RMSNorm (eps 1e-6) |
| Parametros totales | 100,1M segun la model card; 124.668.672 segun los metadatos del Hub (embeddings entrada/salida compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | F16 sin perdida en el archivo publicado (~191 MB); no se documentan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Ingles (en) y nepali (ne) |
| Licencia | no disponible |
| Formato de pesos | GGUF (16 bits, F16), con plantilla Jinja de chat integrada, parametros de muestreo por defecto (`temp=0.1`) y pesos RoPE prealineados |
| Tokenizador | SentencePiece BPE de 32.000 entradas, bilingue, con tokens de control `<|user|>` y `<|assistant|>` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only compatible con Llama entrenado desde cero. Usa grouped-query attention con 12 cabezas de consulta y 4 de clave-valor, RoPE para codificacion posicional, SwiGLU como capa feed-forward con dimension intermedia de 2048, RMSNorm con epsilon 1e-6 y embeddings de entrada y salida compartidos. La ventana de contexto es de 256 tokens, suficiente para frases o parrafos cortos (aproximadamente 150-180 palabras segun la model card).

El entrenamiento se realizo en PyTorch sobre dos NVIDIA Tesla T4 (30 GB de VRAM en total) proporcionadas por Kaggle, con datos procedentes de corpus paralelos deduplicados de Meta AI NLLB (`allenai/nllb`) y Helsinki-NLP OPUS-100 (`Helsinki-NLP/opus-100`), complementados con frases conversacionales en nepali curadas manualmente. No se menciona en la informacion disponible el uso de RLHF, DPO ni destilacion. La exportacion se hizo con SentencePiece y el ecosistema `gguf`, y una innovacion practica destacable es la plantilla Jinja embebida en el propio GGUF, que inspecciona la entrada buscando caracteres devanagari (U+0900-U+097F) para elegir la direccion de traduccion automaticamente.

## Capacidades

- Traduccion bidireccional ingles a nepali y nepali a ingles a nivel de frase, detectando el idioma de origen por el alfabeto.
- Formato conversacional con tokens de control `<|user|>` y `<|assistant|>` y plantilla Jinja integrada en el GGUF.
- Deteccion automatica de idioma sin prefijos obligatorios; tambien admite prefijos manuales como "Translate to Nepali:" o "Translate to English:".
- Compatibilidad directa con LM Studio, `llama.cpp` y endpoints compatibles con la API de chat.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generacion de codigo ni matematicas avanzadas.
- No dispone de capacidades de vision ni de audio.
- Entrenado exclusivamente para traduccion; no es un chatbot de proposito general ni un asistente de instrucciones.

## Casos de uso

- Traduccion de mensajes en aplicaciones de mensajeria: para chats o soporte informal entre usuarios angloparlantes y nepaloparlantes, el modelo traduce frases sueltas en tiempo real con deteccion automatica de idioma y baja latencia en CPU.
- Localizacion rapida de contenido web o comentarios: para traducir titulares, descripciones cortas, resenas o comentarios de redes sociales en lotes, ya que la ventana de 256 tokens cubre frases y parrafos breves y el formato F16 permite ejecutarlo en portatiles.
- Asistencia a estudiantes o investigadores: como herramienta de consulta offline para traducir frases de estudio o lectura introductoria entre ingles y nepali sin depender de servicios en la nube.
- Prototipado de pipelines de traduccion: como componente de referencia para validar arquitecturas, cuantizaciones o formatos GGUF en un modelo pequeno antes de escalar a modelos mayores.
- Subtitulado o transcripcion de frases cortas: para traducir segmentos cortos de audio transcritos previamente, siempre que se dividan en frases que respeten el limite de contexto.
- Integracion en entornos sin conexion: despliegue en ONG, escuelas o administraciones locales con conectividad limitada, donde un GGUF de 191 MB puede ejecutarse en CPU mediante `llama.cpp` o LM Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 0,2-0,4 GB (pesos de 191 MB mas la memoria de contexto de 256 tokens), por lo que cabe en cualquier GPU consumer, integrada o incluso en CPU.
- GPU recomendadas: innecesarias para este tamano; funciona en CPU, en RTX 4090, A100 o H100 sin aprovechamiento relevante de su capacidad. La model card indica que es lo bastante rapido para ejecutarse en tiempo real en CPU de portatil.
- Opciones de despliegue: `llama.cpp` (`llama-cli` con `--jinja`), LM Studio y endpoints compatibles con la API de chat. No se documentan soporte de vLLM ni TGI.
- Configuracion recomendada en la model card: `n_ctx=256`, `temp=0.1-0.2`, `repeat_penalty=1.15-1.25`, `max_tokens=64-128` y stop string `<|user|>`.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| MiniQwenGemma-En-Ne-v1 (este) | 100,1M | 256 tokens | no disponible | GGUF F16 | Traduccion EN ↔ NE de frases, deteccion automatica de idioma |
| NLLB-200 distilled 600M | 600M | 512 tokens | CC-BY-NC 4.0 (segun publicacion original; no verificado en la informacion disponible) | Hugging Face Transformers, CTranslate2 | Traduccion multilingue (200 idiomas) |
| Helsinki-NLP opus-mt-en-ne | ~75M | no disponible | no disponible | Hugging Face Transformers, Marian | Traduccion unidireccional EN → NE |
| Helsinki-NLP opus-mt-ne-en | ~75M | no disponible | no disponible | Hugging Face Transformers, Marian | Traduccion unidireccional NE → EN |

Nota: los datos de los modelos comparables no provienen de la informacion proporcionada para esta ficha y deben verificarse en sus respectivas fichas antes de usarse en produccion.

## Limitaciones y advertencias

- Alcance estrictamente limitado a la traduccion de frases ingles ↔ nepali; no es un chatbot generalista ni un asistente de razonamiento o de codigo.
- Ventana de contexto de solo 256 tokens (aproximadamente 150-180 palabras): los parrafos largos deben dividirse frase por frase antes de traducirlos.
- Con 100,1M de parametros puede fallar en modismos poco frecuentes, clausulas anidadas complejas, jerga especializada y formatos exactos de numeros o fechas.
- Riesgo de alucinacion y de reproduccion de sesgos presentes en los corpus paralelos de NLLB y OPUS-100, que no se han auditado en la informacion disponible.
- Restricciones de licencia desconocidas: la licencia figura como "no disponible", por lo que conviene contactar con el autor antes de cualquier uso comercial.
- No debe usarse sin revision humana en contextos legales, medicos, financieros, gubernamentales o de inmigracion.
- El modelo no incluye mecanismo de tool calling ni de razonamiento multi-paso.
- Discrepancia entre el recuento de parametros de la model card (100,1M) y los metadatos del Hub (124.668.672), posiblemente por los embeddings compartidos; conviene verificarla antes de dimensionar recursos.
- En LM Studio es necesario desactivar Structured Output / JSON Schema para que la plantilla Jinja funcione correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/rabindra-dahal/en-ne-llm-v1-gguf
- Perfil del autor: https://huggingface.co/rabindra-dahal
- NLLB (Meta AI): https://huggingface.co/allenai/nllb
- OPUS-100 (Helsinki-NLP): https://huggingface.co/Helsinki-NLP/opus-100
- Kaggle (infraestructura de entrenamiento): https://kaggle.com
- SentencePiece: https://github.com
- Ecosistema GGUF: https://github.com
