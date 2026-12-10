# SadikNawazAI/sadik-ai-model

## Resumen

SADIK AI 4B es un paquete de distribucion listo para ejecutar en local que empaqueta una cuantizacion GGUF Q4_K_M sin modificar del modelo Qwen3.5-4B-Base, desarrollado originalmente por el equipo Qwen de Alibaba. El autor del repositorio, SadikNawazAI, no ha reentrenado ni ajustado los pesos: su aportacion consiste en el empaquetado del fichero GGUF (2,6 GB), la redaccion de un system prompt propio, scripts de arranque para Ollama, LM Studio, llama.cpp, Docker, vLLM y Google Colab, ademas de un envoltorio FastAPI compatible con la API de OpenAI.

El interes practico del paquete reside en reducir a un solo comando la puesta en marcha de un modelo de 4.205.751.296 parametros en hardware de consumo, sin necesidad de clave de API, cuenta en la nube ni entorno Python. Al estar basado en Qwen3.5-4B-Base (un modelo de razonamiento con soporte multilingue), hereda las capacidades del modelo original, aunque el paquete es exclusivamente de texto: el codificador de vision del modelo multimodal original no se incluye.

La licencia Apache-2.0 del modelo base se mantiene, lo que permite uso comercial sin restricciones adicionales por parte del autor del empaquetado. La relevancia actual del repositorio es limitada en terminos de investigacion (no aporta pesos nuevos ni evaluaciones), pero resulta util como referencia de despliegue reproducible para entornos con recursos ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B-Base) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (configuracion recomendada en el paquete; el modelo base puede soportar mas, no confirmado en la informacion disponible) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | en, hi, zh, ja, de (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors solo como referencia del modelo base) |

## Arquitectura y entrenamiento

El paquete no introduce cambios arquitectonicos: los pesos son una cuantizacion Q4_K_M del checkpoint Qwen3.5-4B-Base, un transformer decoder-only de 4,2 mil millones de parametros. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF, DPO u otras tecnicas de alineacion; esa informacion corresponderia a la model card de Qwen, no a este repositorio.

La unica innovacion atribuible al paquete es de ingenieria de despliegue: un `Modelfile` de Ollama con system prompt propio, un `docker-compose.yml` que levanta llama.cpp con Open WebUI, un `api_server.py` que expone una API compatible con OpenAI sobre Ollama, un cuaderno de Colab y un `Dockerfile` basado en Ollama. El autor etiqueta explicitamente el paquete como "no entrenado por Sadik" y advierte que la ruta de vLLM con GGUF para Qwen3.5 es experimental y no ha sido probada en GPU con este fichero concreto.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat de Qwen incluida en el GGUF.
- Modo de razonamiento (etiquetas think) heredado de Qwen3.5, desactivable mediante `--think=false` en Ollama, `--reasoning off` en llama.cpp o `"think": false` en la API.
- Capacidades multilingues declaradas para ingles, hindi, chino, japones y aleman.
- Servido a traves de API compatible con OpenAI (endpoint `/v1`) mediante el envoltorio FastAPI incluido.
- Integracion con Ollama, LM Studio, llama.cpp, Docker (llama.cpp + Open WebUI) y Google Colab.
- Soporte experimental de vLLM mediante el plugin `vllm-gguf-plugin`.
- No incluye vision: el codificador multimodal del modelo original ha sido descartado.
- No se documenta soporte de tool calling ni de flujos de agentes en la informacion disponible.

## Casos de uso

- Asistente conversacional local sin conexion: el GGUF de 2,6 GB se ejecuta en CPU o GPU de consumo mediante Ollama con un solo comando, adecuado para entornos con requisitos de privacidad o sin acceso a APIs en la nube.
- Prototipado rapido de aplicaciones de chat: el envoltorio `api_server.py` expone un endpoint compatible con OpenAI en `http://localhost:8000/v1`, lo que permite apuntar clientes existentes (SDKs de OpenAI, LangChain, etc.) sin cambiar codigo.
- Despliegue en estaciones de trabajo con GPU modesta: al tratarse de una cuantizacion Q4_K_M de 4B, cabe en GPUs de consumo y permite iterar sobre prompts y plantillas de chat sin coste por token.
- Educacion y demostraciones: el cuaderno de Colab y el `docker-compose.yml` con Open WebUI facilitan talleres o pruebas de concepto sobre modelos de razonamiento sin infraestructura dedicada.
- Generacion de texto multilingue en ingles, hindi, chino, japones y aleman para tareas de redaccion o traduccion asistida en local.
- Entorno de pruebas para comparar el comportamiento con y sin traza de razonamiento: los scripts permiten alternar `--think=false` y `--think=true` para evaluar la calidad de las respuestas directas frente a las razonadas.
- Base para experimentos de cuantizacion: al ser un GGUF Q4_K_M de un modelo Apache-2.0, sirve como referencia para medir degradacion de calidad frente al checkpoint original en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB para el fichero Q4_K_M, mas overhead de contexto (KV cache) segun la longitud de contexto configurada (4096 tokens recomendados).
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM deberia poder cargarlo; el paquete menciona una T4 de Colab como opcion mas rapida que CPU.
- CPU: funciona sin GPU, aunque el autor indica que una GPU es "mucho mas rapida"; no se proporcionan cifras de latencia ni throughput.
- Opciones de despliegue documentadas: Ollama (ruta recomendada y probada), LM Studio, llama.cpp (`llama-cli` y `llama-server`), Docker con llama.cpp + Open WebUI, Google Colab y vLLM (experimental, no probado en GPU con este fichero).
- Para NVIDIA en Docker: cambiar la imagen a `ghcr.io/ggml-org/llama.cpp:server-cuda` y descomentar el bloque GPU del `docker-compose.yml`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SADIK AI 4B (este repo) | 4,2 B | 4096 recomendado | GGUF Q4_K_M | Apache-2.0 | Empaquetado de Qwen3.5-4B-Base con scripts de despliegue |
| Qwen3.5-4B-Base (original) | 4,2 B | no disponible en la informacion | safetensors | Apache-2.0 | Modelo base sin cuantizar; incluye capacidades multimodales que este paquete descarta |
| Alternativas de ~4B en GGUF | no disponible | no disponible | GGUF | no disponible | No se dispone de datos verificados en la informacion proporcionada para establecer comparacion |

No se dispone de datos de rendimiento comparativo entre este paquete y otras alternativas de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El paquete no aporta pesos nuevos ni ajuste fino: es una cuantizacion Q4_K_M de Qwen3.5-4B-Base, por lo que cualquier limitacion del modelo base se hereda integramente.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al checkpoint en safetensors; no se han publicado evaluaciones de esa degradacion en este repositorio.
- El modelo es de razonamiento: sin desactivar el modo think (`--think=false`, `--reasoning off` o `"think": false`), puede consumir toda la respuesta en una traza oculta y devolver una respuesta vacia, segun advierte el propio autor.
- Solo texto: el codificador de vision del modelo multimodal original no esta incluido.
- La ruta de vLLM con GGUF para Qwen3.5 es experimental y este fichero concreto no ha sido probado en GPU por el autor; las rutas probadas son Ollama y llama.cpp.
- El contexto recomendado en el paquete es de 4096 tokens; no se confirma en la informacion disponible si el modelo base soporta ventanas mayores ni como se comporta la cuantizacion con contextos largos.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al tratarse de un modelo de 4B sin ajuste adicional, cabe esperar las limitaciones tipicas de su escala, pero no se aportan datos concretos.
- Licencia Apache-2.0: permite uso comercial, pero el aviso `NOTICE` del repositorio exige mantener la atribucion al modelo base Qwen.
- El repositorio tiene un volumen muy bajo de adopcion (184 descargas, 1 like) y no cuenta con evaluacion independiente; no debe tratarse como un modelo validado en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SadikNawazAI/sadik-ai-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Google Colab: https://colab.research.google.com
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs o demos.
