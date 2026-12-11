# SadikNawazAI/sadik-ai-medium-multilingual

## Resumen

SadikAI Medium Multilingual es un modelo de lenguaje de tipo decoder-only transformer entrenado desde cero por Sadik Nawaz, un autor de 11 anos, con un total de 7.866.048 parametros (aproximadamente 7,9 millones). A pesar del nombre "Medium", se trata de una red deliberadamente diminuta, disenada para ejecutarse offline en una CPU de 4 nucleos sin GPU. La arquitectura es compatible con Llama (RMSNorm, RoPE, GQA, SwiGLU y embeddings atados), lo que permite cargarlo con `LlamaForCausalLM` estandar de Hugging Face y con herramientas del ecosistema como llama.cpp, Ollama, LM Studio o vLLM.

El modelo es un modelo base de prediccion del siguiente token, no un chatbot ajustado por instrucciones. Su entrenamiento cubre ingles, hindi, hinglish, codigo, matematicas y conocimiento general. Esta pensado como proyecto educativo y como demostracion de que es posible entrenar y publicar un transformer funcional con recursos minimos. La release incluye pesos en safetensors, un GGUF en F16 de 16,9 MB, una plantilla de chat basica y un `docker-compose.yml` para levantar llama.cpp con Open WebUI.

Su relevancia actual es fundamentalmente didactica: sirve como referencia reproducible de un pipeline completo (tokenizador, entrenamiento, conversion a GGUF, despliegue) y como banco de pruebas para integraciones de inferencia ligera. No compite en capacidad con modelos de escala superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only compatible con Llama (RMSNorm, RoPE, GQA, SwiGLU, embeddings atados) |
| Parametros totales | 7.866.048 (aproximadamente 7,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (valor usado en los ejemplos de despliegue: `-c 256`, `--max-model-len 256`) |
| Tipos de cuantizacion | F16 (GGUF publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en), hindi (hi), hinglish |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), GGUF F16 (`sadik-ai-medium-multilingual-f16.gguf`, 16,9 MB, 38 tensores) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con las mismas decisiones de diseno que la familia Llama: normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE), atencion con query grouping (GQA), activacion SwiGLU y pesos de embedding atados entre entrada y salida. El checkpoint original se reorganizo al esquema `LlamaForCausalLM` sin modificar los pesos; segun la model card, los logits en el prompt de validacion "The sun is" coinciden exactamente con la implementacion original (diferencia absoluta maxima 0.0 e identico argmax).

El entrenamiento se realizo desde cero sobre un corpus que combina ingles, hindi, hinglish, codigo, matematicas y conocimiento general. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; al ser un modelo base, no se documenta ajuste por instrucciones. La innovacion principal del proyecto es de ingenieria y de acceso: publicar un pipeline completo y reproducible (tokenizador, pesos, GGUF, plantilla de chat, Docker y cuaderno de Colab) para un modelo que cabe en 16,9 MB y corre en CPU.

## Capacidades

- Generacion de texto por continuacion de prompt (modelo base, no instruct).
- Prediccion del siguiente token en ingles, hindi y hinglish.
- Cobertura parcial de codigo y matematicas basicas segun el corpus de entrenamiento.
- Ejecucion en CPU sin GPU, con latencia baja por el tamano reducido.
- Compatibilidad con tooling de inferencia: Transformers, llama.cpp, Ollama, LM Studio, vLLM y Docker.
- Plantilla `base_chat_template.jinja` para interfaces de chat: une el texto de los mensajes, pero no convierte el modelo en instruct.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.
- No usa etiquetas think ni modos de pensamiento.

## Casos de uso

- Educacion y docencia: sirve para explicar de forma practica el ciclo completo de un transformer, desde la tokenizacion hasta el despliegue en GGUF, con un modelo que los alumnos pueden entrenar y ejecutar en un portatil.
- Prototipado de integraciones de inferencia: permite validar pipelines con llama.cpp, vLLM, Ollama o LM Studio sin coste de GPU y con tiempos de arranque minimos.
- Pruebas de infraestructura y CI: su tamano (16,9 MB) lo hace adecuado como modelo de humo en tests automatizados de servidores compatibles con OpenAI (`/v1/completions`), contenedores Docker y plantillas Jinja.
- Demostraciones offline en entornos sin conectividad: al ejecutarse en CPU de 4 nucleos, puede desplegarse en dispositivos embebidos o aulas sin acceso a red para mostrar generacion de texto en ingles e hindi.
- Generacion de texto creativo breve: continuacion de relatos o poemas cortos a partir de un prompt, util como ejemplo de modelado de lenguaje en el aula.
- Investigacion sobre modelos diminutos: banco de pruebas para estudiar el efecto del contexto corto (256 tokens), el vocabulario multilingue y las limitaciones de un modelo base de menos de 10 M de parametros.
- Integracion en aplicaciones de chat con Open WebUI: mediante el `docker-compose.yml` incluido, se puede levantar un stack completo de demostracion con llama.cpp como backend y Open WebUI como frontend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el GGUF F16 ocupa 16,9 MB y los pesos en safetensors en float32 rondan los 31 MB, por lo que cabe en cualquier GPU consumer e incluso en memoria compartida.
- GPU recomendadas: no requiere GPU. Funciona en CPU de 4 nucleos segun la model card; cualquier GPU (RTX 4090, A100, H100) lo ejecutaria sin problema, pero es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en GPUs integradas.
- Opciones de despliegue: Transformers (probado con la version 4.57), llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/SadikNawazAI/sadik-ai-medium-multilingual`), LM Studio, vLLM (`vllm serve ... --max-model-len 256`) y Docker con `docker compose up` (llama.cpp + Open WebUI).
- Latencia y throughput: no se documentan cifras concretas; por el tamano y la ejecucion en CPU, la generacion es inmediata para contextos de 256 tokens.
- Contexto maximo recomendado en despliegue: 256 tokens (`-c 256`, `--max-model-len 256`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| SadikAI Medium Multilingual | 7,9 M | 256 | en, hi, hinglish | MIT | safetensors, GGUF | Modelo base educativo, from scratch, CPU-only |
| TinyLlama 1.1B | 1,1 B | 2048 | en (principalmente) | Apache 2.0 | safetensors, GGUF | Modelo base de mayor escala, requiere mas recursos |
| SmolLM-135M | 135 M | 2048 | en | Apache 2.0 | safetensors, GGUF | Base compacto con mejor calidad de texto |
| GPT-2 small | 124 M | 1024 | en | MIT | safetensors, GGUF | Referencia historica de modelo base pequeno |

La comparativa es orientativa: los tres modelos alternativos superan en ordenes de magnitud el numero de parametros y el contexto, por lo que la comparacion relevante es de proposito (modelo base educativo y desplegable en CPU) mas que de capacidad.

## Limitaciones y advertencias

- Es un modelo base, no un chatbot: no sigue instrucciones de forma fiable y tiende a continuar el texto en lugar de responder preguntas.
- Contexto muy limitado (256 tokens), insuficiente para conversaciones multi-turno o documentos largos.
- Capacidad linguistica y de conocimiento general muy restringida por el tamano (7,9 M de parametros); riesgo alto de incoherencias y alucinaciones.
- Cobertura multilingue limitada a ingles, hindi y hinglish; no se documenta soporte de castellano.
- No dispone de tool calling, agentes, vision ni audio; las funciones del `app/` (memoria, busqueda web, matematicas, lecciones) son capa de aplicacion, no capacidades de los pesos.
- La licencia MIT permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion mas alla de demos o tests.
- La plantilla de chat incluida no convierte el modelo en instruct; usarla en `/v1/chat/completions` no garantiza respuestas coherentes.
- vLLM no fue probado por el autor en su maquina, aunque la arquitectura es un Llama estandar.

## Enlaces

- Hugging Face: https://huggingface.co/SadikNawazAI/sadik-ai-medium-multilingual
- GGUF en el repositorio: `sadik-ai-medium-multilingual-f16.gguf` (16,9 MB)
- Plantilla de chat: `base_chat_template.jinja`
- Docker compose: `docker-compose.yml` (llama.cpp + Open WebUI)
- Cuaderno de Colab: `SadikAI_Colab.ipynb`
- Modelfile para Ollama: `Modelfile`
- Aplicacion de chat local: `app/chat_server.py`
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales fuera del repositorio de Hugging Face.
