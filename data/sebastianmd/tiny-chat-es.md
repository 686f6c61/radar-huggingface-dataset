# SebastianMD/tiny-chat-es

## Resumen

Tiny Chat ES es un modelo de chat en castellano de 46.936.576 par\u00e1metros entrenado desde cero por SebastianMD sobre una \u00fanica GPU de port\u00e1til. El proyecto cubre el pipeline completo: preentrenamiento con texto general en castellano y ajuste supervisado (SFT) sobre conversaciones multi-turno. Se publica como proyecto educativo para estudiar de principio a fin c\u00f3mo se preentrena, se afina y se sirve un modelo conversacional peque\u00f1o, no como un asistente \u00fatil en producci\u00f3n.

La arquitectura es un transformer decoder-only de 12 capas, 8 cabezas de atenci\u00f3n y anchura 512, con rmsnorm, SwiGLU, RoPE, atenci\u00f3n SDPA de PyTorch y embeddings atados entre entrada y cabeza de salida. La longitud de contexto es de solo 512 tokens y el vocabulario de 16.384 tokens (BPE a nivel de byte). Los pesos se distribuyen en fp32 en un \u00fanico `model.safetensors`.

Su relevancia es did\u00e1ctica: demuestra que con 8 GB de VRAM, bf16 y unas dos horas de c\u00f3mputo se puede obtener un modelo que escribe castellano fluido y respeta el formato de chat, aunque su contenido sea con frecuencia incorrecto o alucinado. No es una arquitectura `transformers`: requiere el c\u00f3digo del repositorio del autor para cargarse.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (12 capas, 8 cabezas, anchura 512; rmsnorm, SwiGLU, RoPE, SDPA) |
| Par\u00e1metros totales | 46.936.576 (embeddings de entrada y cabeza de salida atados) |
| Par\u00e1metros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizaci\u00f3n | no disponible (pesos publicados en fp32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Castellano (`language: es`); no se detallan otros idiomas |
| Licencia | CC BY-NC-SA 3.0 (solo uso no comercial, con atribuci\u00f3n y compartir igual) |
| Formato de pesos | safetensors (`model.safetensors`, fp32); tokenizer en `chat_bpe.json`; configuraci\u00f3n en `config.json` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con 8 cabezas de atenci\u00f3n y dimensi\u00f3n 512, normalizaci\u00f3n RMSNorm, MLP SwiGLU, embeddings posicionales rotatorios (RoPE) y atenci\u00f3n implementada con `torch.nn.functional.scaled_dot_product_attention`. Los embeddings de entrada y la cabeza de salida est\u00e1n atados, por lo que `lm_head.weight` se omite del checkpoint al ser el mismo tensor que `token_embed.weight`. El vocabulario es de 16.384 tokens con un tokenizador BPE a nivel de byte (`chat_bpe.json`). Al no ser una arquitectura nativa de `transformers`, debe cargarse con el c\u00f3digo del repositorio del autor.

El entrenamiento consta de dos fases. El preentrenamiento usa la porci\u00f3n `spa_Latn` de FineWeb-2 y WikiHow ES, con unos 229 millones de tokens vistos en 14.000 pasos y una loss de validaci\u00f3n de aproximadamente 2,95. El SFT emplea hilos en castellano de oasst2 m\u00e1s preguntas y respuestas de WikiHow con plantilla, en 2.000 pasos, con la loss calculada solo sobre los tokens del asistente y una loss de validaci\u00f3n de 2,09. Todo el entrenamiento se realiz\u00f3 en una NVIDIA RTX 5060 Laptop GPU de 8 GB en bf16: unos 100 minutos de preentrenamiento y unos 15 minutos de SFT. El c\u00f3digo de entrenamiento adapta el proyecto `FareedKhan-dev/train-llm-from-scratch` (MIT). No se documenta RLHF ni DPO.

## Capacidades

- Generaci\u00f3n de texto en castellano con fluidez superficial y formato conversacional correcto.
- Seguimiento del formato de chat con tokens especiales `<|system|>`, `<|user|>`, `<|assistant|>` y `<|end|>`, tomando turnos y deteniendo la generaci\u00f3n al llegar a `<|end|>`.
- Respuesta a preguntas de tipo "c\u00f3mo hacer" con listas de pasos, gracias al ajuste sobre WikiHow ES.
- Conversaci\u00f3n multi-turno dentro de la ventana de 512 tokens.
- No dispone de tool calling ni function calling documentados.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- No dispone de visi\u00f3n, audio ni modo de razonamiento (thinking) documentados.
- Capacidad multiling\u00fce limitada: el modelo est\u00e1 entrenado y etiquetado solo para castellano.

## Casos de uso

- Docencia y estudio del pipeline de LLM: permite recorrer preentrenamiento, SFT, tokenizaci\u00f3n BPE y servicio de inferencia en un solo repositorio, con un coste de c\u00f3mputo de unas dos horas en una GPU de port\u00e1til.
- Pr\u00e1cticas de ingenier\u00eda de datos: sirve para experimentar con mezclas de FineWeb-2, WikiHow ES y oasst2 y observar el efecto en la loss de validaci\u00f3n y en el comportamiento conversacional.
- Prototipado de interfaces de chat: el servidor web incluido (`web/server.py`, en `http://127.0.0.1:8000`) y la CLI (`chat_cli.py`) permiten montar una demo conversacional local sin infraestructura adicional.
- Investigaci\u00f3n sobre modelos peque\u00f1os: \u00fatil como l\u00ednea base de 47M par\u00e1metros para comparar t\u00e9cnicas de tokenizaci\u00f3n, atenci\u00f3n o regularizaci\u00f3n en castellano.
- Experimentos de formateo y control de turnos: el esquema de tokens especiales con ids fijos (0 a 4) facilita probar enmascaramiento de loss y parada de generaci\u00f3n.
- Evaluaci\u00f3n de alucinaci\u00f3n a peque\u00f1a escala: al ser un modelo de 47M par\u00e1metros con contenido frecuentemente incorrecto, resulta apropiado para dise\u00f1ar y validar protocolos de detecci\u00f3n de alucinaciones en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informaci\u00f3n disponible. La model card solo reporta losses de validaci\u00f3n: aproximadamente 2,95 en preentrenamiento y 2,09 en SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan unos 188 MB (46,9M par\u00e1metros × 4 bytes), por lo que el modelo cabe holgadamente en cualquier GPU consumer con 2 GB o m\u00e1s.
- GPU recomendadas: cualquier GPU moderna; el autor entren\u00f3 con una NVIDIA RTX 5060 Laptop GPU de 8 GB en bf16. Para inferencia basta una RTX 3050, RTX 4060 o superior.
- Cabe en GPU consumer: s\u00ed, en pr\u00e1cticamente todas las GPU dedicadas actuales e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: al ser una arquitectura PyTorch personalizada, no es compatible directamente con vLLM, TGI, llama.cpp ni Ollama; se sirve con el c\u00f3digo del repositorio (`chat_cli.py` o `web/server.py`).
- Latencia y throughput: no disponibles en la informaci\u00f3n proporcionada; por el tama\u00f1o del modelo y la ventana de 512 tokens, se espera una latencia muy baja en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Par\u00e1metros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tiny Chat ES | 46,9M | 512 | CC BY-NC-SA 3.0 | Hugging Face + repo de c\u00f3digo |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables en la informaci\u00f3n proporcionada que permitan una comparaci\u00f3n cuantitativa rigurosa.

## Limitaciones y advertencias

- El propio autor advierte de que es un proyecto educativo y no un asistente \u00fatil; el contenido de las respuestas es a menudo incorrecto o alucinado.
- No debe usarse como fuente de hechos ni de consejo (m\u00e9dico, legal, t\u00e9cnico u otros).
- Licencia CC BY-NC-SA 3.0: prohibido el uso comercial, con obligaci\u00f3n de atribuci\u00f3n y de compartir igual las obras derivadas.
- La licencia deriva de que los datos de entrenamiento incluyen WikiHow ES (CC BY-NC-SA 3.0).
- Ventana de contexto muy corta (512 tokens), lo que limita conversaciones largas y documentos extensos.
- Capacidad multiling\u00fce no documentada; el modelo est\u00e1 entrenado solo en castellano.
- Sesgos conocidos: no documentados por el autor; al entrenar con FineWeb-2 y oasst2 es probable que herede sesgos de esas fuentes, pero no se aporta an\u00e1lisis.
- No es una arquitectura `transformers`: requiere el c\u00f3digo del repositorio para cargarse, lo que complica su integraci\u00f3n en stacks est\u00e1ndar.
- No se documentan versiones cuantizadas ni soporte en motores de inferencia habituales.
- Con 47M par\u00e1metros y 229M tokens vistos, la cobertura de conocimiento factual es muy reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SebastianMD/tiny-chat-es
- Repositorio de c\u00f3digo: https://github.com/SebasSystem/tiny-chat-es
- Proyecto base de entrenamiento: https://github.com/FareedKhan-dev/train-llm-from-scratch
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset WikiHow ES: https://huggingface.co/datasets/somosnlp/wikihow_es
- Dataset OpenAssistant oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
