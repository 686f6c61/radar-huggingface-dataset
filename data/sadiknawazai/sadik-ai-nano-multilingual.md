# SadikNawazAI/sadik-ai-nano-multilingual

## Resumen

SadikAI Nano Multilingual es un modelo de lenguaje decoder-only de 7,9 millones de parametros entrenado desde cero por Sadik Nawaz, un autor de 11 anos, sobre texto en ingles, hindi, hinglish y codigo. La arquitectura es compatible con Llama (RMSNorm, RoPE, GQA, SwiGLU y embeddings atados), y esta publicacion anade un checkpoint estandar `LlamaForCausalLM` para Hugging Face, de modo que los mismos pesos se ejecutan en Transformers, vLLM, llama.cpp, Ollama y LM Studio.

El modelo es deliberadamente diminuto: 7.866.048 parametros totales (1.574.592 no pertenecientes a los embeddings), 4 capas, dimension oculta de 192, 6 cabezas de atencion con 2 cabezas KV (GQA) y un vocabulario de 32.768 tokens mediante BPE a nivel de byte. Su ventana de contexto es de solo 256 tokens, una decision explicita del autor.

Es relevante ahora como ejemplo didactico y de ingenieria: demuestra el ciclo completo de un modelo from scratch (tokenizador, entrenamiento, conversion a safetensors y GGUF, plantilla de chat, despliegue en Docker y vLLM) con un coste de inferencia practicamente nulo. El propio autor lo etiqueta con honestidad como un modelo base de prediccion del siguiente token, no como un chatbot que sigue instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm, RoPE, GQA, SwiGLU, embeddings atados) |
| Parametros totales | 7.866.048 (1.574.592 sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | GGUF F32 publicado (32,6 MB, 38 tensores); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles, hindi, hinglish y codigo |
| Licencia | MIT |
| Formato de pesos | safetensors (Transformers) y GGUF (F32) |
| Capas / dimension / cabezas | 4 / 192 / 6 (GQA con 2 cabezas KV) |
| Vocabulario | 32.768 tokens (BPE a nivel de byte) |
| RoPE | base 10000, half-split, dimension de cabeza 32 |
| Normalizacion | RMSNorm |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con las convenciones de Llama: normalizacion RMSNorm, embeddings rotatorios (RoPE) con base 10000 y esquema half-split sobre una dimension de cabeza de 32, atencion con query grouping (6 cabezas de consulta y 2 cabezas KV), activacion SwiGLU y pesos de embedding atados entre la capa de entrada y la de salida. Consta de 4 capas con dimension oculta de 192. El tokenizador es un BPE a nivel de byte con 32.768 entradas, entrenado sobre ingles, hindi y codigo.

El autor indica que el modelo se entreno desde cero, aunque la informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La publicacion de esta version no modifica los pesos originales: solo reorganiza el checkpoint en el formato `LlamaForCausalLM` y anade `config.json`, `model.safetensors`, `tokenizer_config.json`, `special_tokens_map.json` y `generation_config.json`. El autor verifica que, sobre el prompt de validacion "The sun is", los logits del checkpoint de Hugging Face coinciden exactamente con la implementacion original (diferencia absoluta maxima de 0.0 e idéntico argmax).

## Capacidades

- Generacion de texto por continuacion de prompt (modelo base de prediccion del siguiente token).
- Escritura de relatos y poemas cortos, segun el autor.
- Cobertura multilingue limitada a ingles, hindi y hinglish.
- Generacion de fragmentos de codigo dentro de la distribucion de entrenamiento.
- No dispone de plantilla de chat en el tokenizador; se incluye `base_chat_template.jinja` para interfaces de chat, pero no convierte el modelo en instructivo.
- No soporta de forma fiable tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene vision ni audio.
- Las funciones de memoria, busqueda web, matematicas, codigo y generacion de medios que aparecen en la aplicacion `app/` son caracteristicas de la aplicacion, no capacidades de los 7,9 millones de pesos.

## Casos de uso

- Material didactico de entrenamiento: sirve para explicar el ciclo completo de un modelo from scratch (tokenizacion, entrenamiento, conversion a safetensors y GGUF, plantilla de chat y despliegue) con un coste de computo minimo en CPU.
- Pruebas de integracion de pipelines: al ser un `LlamaForCausalLM` estandar, permite validar extremo a extremo cadenas con Transformers, vLLM, llama.cpp, Ollama, LM Studio y Docker sin depender de GPU.
- Demostraciones en vivo y talleres: el GGUF F32 de 32,6 MB se ejecuta en CPU y arranca en segundos, lo que facilita sesiones formativas o charlas sin infraestructura.
- Prototipado de interfaces de chat: la plantilla `base_chat_template.jinja` y el `docker-compose.yml` con llama.cpp y Open WebUI permiten montar una UI de chat funcional en local para probar flujos de producto.
- Generacion de texto creativo muy acotado: continuacion de prompts para relatos y poemas breves dentro de la ventana de 256 tokens, util como ejemplo de salida de un modelo pequeno.
- Verificacion de paridad de pesos: el checkpoint permite comprobar que una reimplementacion propia produce los mismos logits que la version de referencia, como hizo el autor con el prompt "The sun is".
- Benchmarking de infraestructura ligera: sirve para medir latencia y throughput de servidores OpenAI-compatibles (llama-server, vLLM) en entornos sin GPU antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula. El GGUF F32 ocupa 32,6 MB y el checkpoint safetensors en float32 ronda los 31 MB de pesos, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (por ejemplo, una RTX 3060 o superior) es mas que suficiente; tambien funciona en CPU y en un runtime gratuito de Google Colab.
- Cabe en GPU consumer: si, en todas; tambien en CPU y en entornos embebidos.
- Opciones de despliegue: Transformers, llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, vLLM (`vllm serve --max-model-len 256`), Docker Compose con llama.cpp y Open WebUI, y el cuaderno de Colab incluido.
- Latencia y throughput estimados: no disponibles. Con 4 capas y 256 tokens de contexto, la latencia esperada es de milisegundos por token en CPU, pero no se han publicado cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SadikAI Nano Multilingual | 7,9 M | 256 | MIT | Hugging Face, GGUF, Ollama, vLLM | Modelo base from scratch, ingles/hindi/codigo |
| TinyLlama 1.1B | 1,1 B | 2048 | Apache 2.0 | Hugging Face, GGUF | Modelo base mucho mayor, mayor calidad de texto |
| SmolLM-135M | 135 M | 2048 | Apache 2.0 | Hugging Face, GGUF | Base pequeno de Hugging Face, mas capaz |
| Qwen2.5-0.5B | 0,5 B | 32768 | Apache 2.0 | Hugging Face, GGUF | Base multilingue con contexto largo |

La comparacion es asimetrica: SadikAI Nano es dos ordenes de magnitud menor que las alternativas y su contexto es de 256 tokens frente a los miles de tokens de los modelos citados. Su interes es didactico y de integracion, no de calidad de generacion.

## Limitaciones y advertencias

- Es un modelo base, no un modelo instructivo: continua texto y no responde de forma fiable a preguntas ni sigue instrucciones.
- Alucina con frecuencia y su calidad de generacion es muy inferior a la de modelos modernos, tal como reconoce el autor.
- La ventana de contexto de 256 tokens es intencional y muy limitada; no admite conversaciones largas ni documentos extensos.
- Cobertura multilingue restringida a ingles, hindi y hinglish; el castellano no esta soportado de forma explicita.
- No se han publicado detalles sobre el dataset de entrenamiento, por lo que no se puede evaluar la presencia de sesgos ni de datos problematicos.
- Las capacidades de la aplicacion `app/` (memoria, busqueda web, matematicas, generacion de medios) no provienen de los pesos y no deben atribuirse al modelo.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo no es adecuado para produccion por su calidad y tamano.
- El soporte en vLLM no ha sido verificado por el autor, aunque la arquitectura es un Llama estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SadikNawazAI/sadik-ai-nano-multilingual
- Repositorio de la aplicacion de chat incluida en el repo (carpeta `app/`)
- Cuaderno de Colab: `SadikAI_Colab.ipynb` en el repositorio del modelo
- Plantilla de chat: `base_chat_template.jinja` en el repositorio del modelo
- Configuracion Docker: `docker-compose.yml` en el repositorio del modelo
- Modelfile de Ollama: `Modelfile` en el repositorio del modelo
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
