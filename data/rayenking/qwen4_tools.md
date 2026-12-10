# rayenking/qwen4_tools

## Resumen

`rayenking/qwen4_tools` no es un modelo de lenguaje en si, sino un repositorio de utilidades que empaqueta los binarios de `llama-server` (llama.cpp 1.1.1-dev, commit 279ba5e, compilados con CUDA 13 para arquitectura sm_75) y un script de arranque (`run_qwen4.sh`) para desplegar el modelo **Qwen4-35B-A3B abliterated** sobre GPUs gratuitas de Google Colab o Kaggle. El objetivo es levantar un endpoint compatible con la API de OpenAI, expuesto a internet mediante un tunel de Cloudflare (`trycloudflare.com`) y protegido con una clave API, de forma que cualquier cliente (openCode, scripts Python, aplicaciones de terceros) pueda consumirlo desde fuera del entorno de ejecucion.

El modelo servido es una variante abliterated (sin mecanismos de rechazo) del Qwen4-35B-A3B, una arquitectura Mixture of Experts con 35 000 millones de parametros totales y aproximadamente 3000 millones activos por token. El repositorio incluye ademas un fichero "engram" de tabla n-gram de unos 11,5 GB que se carga por mmap desde disco y no consume VRAM. El paquete ocupa 0,1 GB porque solo contiene binarios y scripts; los pesos del modelo se descargan en tiempo de ejecucion desde el repositorio `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`.

La relevancia practica es la de ofrecer un procedimiento reproducible y automatizado para tener un servidor de inferencia con 128K de contexto en hardware gratuito, con seleccion automatica de cuantizacion segun la VRAM disponible y soporte de niveles de razonamiento (`reasoning_effort`). Es una herramienta de despliegue, no un modelo entrenado por el autor del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo servido: Qwen4-35B-A3B, Mixture of Experts) |
| Parametros totales | 35 000 millones (modelo servido) |
| Parametros activos | ~3000 millones por token (MoE) |
| Longitud de contexto | 131 072 tokens (128K, valor por defecto y maximo probado) |
| Tipos de cuantizacion | `UD-Q4_K_XL` (~4 bits, requiere ~30 GB VRAM) y `UD-IQ2_XS` (~2 bits, cabe en 15 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (el repositorio distribuye binarios CUDA y scripts, no pesos) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo; solo la infraestructura de servicio. El modelo servido es un Qwen4-35B-A3B en variante abliterated, es decir, con las direcciones de rechazo eliminadas mediante tecnicas de abliteration sobre los pesos publicados. La inferencia se realiza con llama.cpp compilado para sm_75 (T4), con soporte de flash attention en el perfil de 2 bits y cuantizacion del KV cache en `q8_0` para ese mismo perfil; el perfil de 4 bits usa KV en `f16`. El fichero engram (tabla n-gram de ~11,5 GB) se carga con `--load-mode mmap --lazy-mode on`, de modo que reside en disco y no ocupa VRAM.

El script selecciona automaticamente la cuantizacion: si la VRAM total es igual o superior a 28 GB (Kaggle con 2x T4) usa `UD-Q4_K_XL`; en caso contrario (Colab con 1x T4) usa `UD-IQ2_XS`. El servidor expone la API de OpenAI en `/v1` y admite control del nivel de razonamiento mediante `chat_template_kwargs.reasoning_effort` con los valores `xhigh`, `high` (por defecto), `low` y `off`; el valor `none` devuelve error 500. El contenido de razonamiento se entrega en `message.reasoning_content` y la respuesta final en `message.content`.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable en cuatro niveles (`xhigh`, `high`, `low`, `off`).
- Separacion explicita entre traza de razonamiento (`reasoning_content`) y respuesta final (`content`), util para pipelines que auditan el proceso.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`), con streaming SSE.
- Autenticacion por cabecera `Authorization: Bearer <key>`; sin clave se devuelve 401.
- Contexto de 131 072 tokens, adecuado para sesiones largas de agente y repositorios de codigo extensos.
- Uso previsto con clientes tipo openCode, con parametros de limite de contexto y salida configurables en `opencode.json` (contexto 131 072, salida 16 384).
- Capacidades multilingues, de tool calling o de vision del modelo subyacente: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en openCode: el script esta pensado para conectarse desde openCode con `reasoning_effort: low` y limites de contexto de 128K, evitando compactaciones prematuras en sesiones largas sobre un repositorio.
- Backend de pruebas para aplicaciones que consumen la API de OpenAI: permite sustituir `base_url` por la URL del tunel y validar integraciones sin coste de API, con clave propia y streaming.
- Experimentacion con niveles de razonamiento: comparar `xhigh`, `high`, `low` y `off` sobre el mismo prompt para medir coste en tokens y latencia en tareas de matematicas o logica.
- Evaluacion de modelos abliterated: estudiar el comportamiento sin rechazos en entornos controlados y con acceso restringido por clave.
- Demostraciones y prototipos docentes: desplegar un endpoint publico temporal en Colab o Kaggle en 4-12 minutos, sin infraestructura propia, para ensenar integracion de LLM via API.
- Pruebas de agentes multi-paso: el contexto de 128K y la separacion de `reasoning_content` permiten registrar la traza de pensamiento y depurar bucles de agente.
- Validacion de cuantizaciones: comparar calidad y velocidad entre `UD-Q4_K_XL` (2x T4) y `UD-IQ2_XS` (1x T4) sobre las mismas tareas para decidir el compromiso calidad/throughput.

## Benchmarks y rendimiento

Datos de rendimiento medidos por el autor en el propio repositorio (no son benchmarks de calidad tipo MMLU o HumanEval):

| Plataforma | GPU | Cuantizacion | Contexto | VRAM | Velocidad |
|---|---|---|---|---|---|
| Kaggle | 2x T4 (2x15 GB) | UD-Q4_K_XL (4 bits) | 128K, KV f16 | ~13,2 + 14,1 GB | ~25 tokens/s |
| Colab | 1x T4 (15 GB) | UD-IQ2_XS (2 bits) | 128K, KV q8_0 + flash attention | ~14,1 GB | ~31 tokens/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: ~30 GB para `UD-Q4_K_XL`; ~15 GB para `UD-IQ2_XS` con KV en `q8_0` y flash attention.
- GPU compatibles: T4 (sm_75) es el objetivo de los binarios incluidos. Otras arquitecturas requeririan recompilar llama.cpp para su compute capability.
- Configuraciones probadas: Kaggle con 2x T4 (selecciona 4 bits) y Colab con 1x T4 (selecciona 2 bits). El umbral de seleccion automatica es 28 GB de VRAM total.
- Cabe en GPU de consumo: no hay datos para RTX 4090 u otras; los binarios incluidos estan compilados solo para sm_75, por lo que en una 4090 (sm_89) habria que recompilar.
- Despliegue: llama.cpp (`llama-server`) con API OpenAI; tunel mediante cloudflared (`trycloudflare.com`). No se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: ~25 tokens/s en 2x T4 con 4 bits y ~31 tokens/s en 1x T4 con 2 bits. El tunel de Cloudflare corta peticiones sin datos durante ~100 s (error 524), por lo que se recomienda `stream: true`.
- Almacenamiento: fichero engram de ~11,5 GB en disco (mmap, sin VRAM) mas los pesos GGUF descargados en tiempo de ejecucion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos comparables ni resultados de calidad que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio no contiene el modelo: solo binarios y scripts. Los pesos se descargan de `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`, cuyo autor y licencia no se detallan aqui.
- Modelo abliterated: los mecanismos de rechazo han sido eliminados. Cualquier persona con la URL y la clave puede generar contenido sin filtros; no debe exponerse publicamente sin control de acceso.
- La URL del tunel cambia en cada reinicio y el servidor, el modelo y el tunel desaparecen al terminar la sesion de Colab o Kaggle.
- Colab gratuito prohibe el uso de proxies remotos y el acceso principalmente mediante interfaces web de terceros; el tunel puede ser cortado sin aviso y conlleva riesgo de suspension de la cuenta.
- Kaggle limita a 12 horas por sesion y ~30 horas de GPU semanales, con colas de espera en horas punta.
- El tunel de Cloudflare quick tunnel corta peticiones inactivas a los ~100 s (error 524); es necesario usar streaming, especialmente con thinking activado.
- El valor `reasoning_effort: none` produce error 500; para desactivar el razonamiento debe usarse `enable_thinking: false` o `reasoning_effort: off`.
- La cuantizacion de 2 bits presenta calidad inferior a la de 4 bits segun el propio autor.
- Sin datos sobre sesgos, tasa de alucinacion, idiomas soportados ni restricciones de licencia para uso comercial.
- Los binarios estan compilados exclusivamente para sm_75 (T4); no son portables a otras GPU sin recompilacion.
- Riesgo operativo: la clave API se guarda en `/tmp/api_key.txt` si no se proporciona; no debe compartirse el notebook ni capturas que la contengan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rayenking/qwen4_tools
- Modelo GGUF servido: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Script de arranque: https://huggingface.co/rayenking/qwen4_tools/resolve/main/run_qwen4.sh
- Binarios CUDA sm_75: https://huggingface.co/rayenking/qwen4_tools/resolve/main/llama-bin-cuda-sm75.tgz
- llama.cpp (proyecto upstream): https://github.com/ggml-org/llama.cpp
- Cloudflare quick tunnels: https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/do-more-with-tunnels/trycloudflare/
- Google Colab: https://colab.research.google.com/
- Kaggle: https://www.kaggle.com/
