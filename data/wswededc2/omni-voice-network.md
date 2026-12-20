# wswededc2/omni-voice-network

## Resumen

Omni Voice Network es un proyecto de red descentralizada de voz Speech-to-Speech construido sobre la familia de modelos multimodales Omni de Qwen, concretamente sobre `Qwen/Qwen2.5-Omni-7B` como valor por defecto. No se trata de un modelo nuevo entrenado por el autor, sino de una infraestructura de orquestacion que distribuye la inferencia de voz entre un coordinador central ligero (un Space de Gradio en CPU) y un numero ilimitado de nodos trabajadores con hardware privado que se conectan mediante tuneles HTTPS de cloudflared, sin necesidad de abrir puertos ni disponer de IP estatica.

El problema que resuelve es el coste y la complejidad de desplegar modelos Speech-to-Speech de 7B parametros: el coordinador actua como registro de nodos en memoria, gestiona heartbeats (timeout de 60 segundos), aplica failover hacia nodos vivos y expone una interfaz Gradio con grabacion de microfono y reproductor de audio. Los trabajadores cargan el modelo Omni con cuantizacion 4-bit u 8-bit via bitsandbytes, procesan la conversacion estrictamente en memoria sin escribir a disco y se auto-registran en el coordinador con heartbeats cada 30 segundos.

El proyecto es relevante para desarrolladores que quieran experimentar con inferencia distribuida de bajo coste en hardware heterogeneo (CUDA, ROCm o CPU) y para quienes necesiten desplegar Speech-to-Speech sin infraestructura dedicada. El repositorio de Hugging Face tiene 0 descargas y 0 likes, sin pipeline declarado ni licencia especificada en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: orquesta el modelo multimodal Omni (por defecto Qwen2.5-Omni-7B) mediante un coordinador FastAPI/Gradio y nodos trabajadores |
| Parametros totales | 7B (corresponden al modelo Omni subyacente por defecto, no al proyecto de red) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit, 8-bit y precision completa (`QUANT=auto|4bit|8bit|none`); `auto` aplica 4-bit en GPU y precision completa en CPU |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (los pesos son los del modelo Omni descargado de Hugging Face; el proyecto en si distribuye codigo Python, notebooks y un `space_deploy.zip`) |

## Arquitectura y entrenamiento

Omni Voice Network no entrena ningun modelo: es un sistema de orquestacion de inferencia distribuida. El coordinador (`app.py`) mantiene un registro de nodos en memoria y expone endpoints REST: `POST /api/register`, `POST /api/heartbeat` (un nodo que lleva mas de 60 segundos en silencio se elimina), `POST /api/voice_chat` con failover al nodo vivo mas libre, y `GET /api/health`. La interfaz web es una aplicacion Gradio con contador de nodos, grabacion desde microfono y reproductor de la respuesta.

Cada trabajador (`worker.py`) detecta automaticamente el hardware disponible en el orden CUDA, ROCm y CPU, descarga el modelo Omni desde Hugging Face, aplica cuantizacion 4-bit u 8-bit con bitsandbytes para reducir el consumo de VRAM y levanta un tunel cloudflared que le proporciona una URL publica `https://*.trycloudflare.com`. El procesamiento Speech-to-Speech se realiza integramente en memoria, sin escrituras ni registros en disco. La autenticacion entre nodos se realiza mediante un secreto compartido (`NETWORK_SECRET`) que se comprueba en la cabecera `X-Network-Secret` de cada peticion. El proyecto incluye tambien un notebook `worker_kaggle.ipynb` de tres celdas para desplegar un trabajador en Kaggle o Colab con un ciclo de heartbeat de 12 horas, y un notebook `worker_kaggle_all_in_one.ipynb` que levanta coordinador y trabajador en la misma instancia.

## Capacidades

- Conversacion de voz Speech-to-Speech: recibe audio del usuario y devuelve audio sintetizado, con seleccion de voz mediante la variable `SPEAKER` (por defecto `Chelsie`).
- Multimodalidad heredada del modelo Omni subyacente (Qwen2.5-Omni-7B), que combina comprension de audio, texto e imagen.
- Registro dinamico de nodos trabajadores con heartbeats periodicos cada 30 segundos y eliminacion automatica tras 60 segundos sin senal.
- Failover automatico: `POST /api/voice_chat` redirige la peticion al nodo vivo mas libre si el nodo seleccionado falla.
- Despliegue sin puertos abiertos ni IP estatica gracias a los tuneles salientes de cloudflared.
- Modo de prueba en seco (`WORKER_DRY_RUN=1`) que valida la conectividad de red sin cargar el modelo, devolviendo audio de relleno.
- Deteccion automatica de acelerador: CUDA, ROCm o CPU.
- Autenticacion opcional mediante secreto de red compartido en cabecera HTTP.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni modo thinking en la informacion disponible.

## Casos de uso

- Prototipado de asistentes de voz sin infraestructura dedicada: un desarrollador puede levantar el coordinador en un Space gratuito de CPU y conectar su propio PC como trabajador con GPU, obteniendo un asistente Speech-to-Speech accesible por URL publica sin abrir puertos.
- Reparto de carga entre varios nodos voluntarios: el coordinador enruta cada peticion al nodo vivo mas libre, lo que permite agregar capacidad de inferencia de voz a partir de hardware heterogeneo (varias GPU consumer, instancias ROCm o incluso CPU).
- Experimentacion academica con inferencia distribuida: el proyecto sirve como banco de pruebas para estudiar registro de nodos, heartbeats, failover y tunelizacion saliente en arquitecturas de inferencia descentralizada.
- Ejecucion gratuita en Kaggle o Colab: los notebooks incluidos permiten levantar un trabajador con modelo Omni durante hasta 12 horas en modo Save & Run All, util para demos o pruebas de concepto sin coste de GPU.
- Demostraciones publicas de voz con privacidad de audio: al procesarse todo en memoria y no escribirse audio a disco, el flujo es adecuado para demos donde el audio del usuario no debe persistir.
- Validacion de red sin GPU: el modo `WORKER_DRY_RUN=1` permite probar el registro, los heartbeats y el enrutado del coordinador antes de descargar el modelo de 7B, util en integracion continua o entornos sin acelerador.
- Despliegue en entornos con red restringida: al usar tuneles salientes de cloudflared, el sistema funciona detras de NAT o cortafuegos corporativos que bloquean conexiones entrantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo Omni por defecto (Qwen2.5-Omni-7B): aproximadamente 7 GB en bf16 y aproximadamente 4,5 GB en cuantizacion 4-bit, segun las notas del propio proyecto.
- Segun la model card, la version 4-bit del Thinker cabe en una GPU con 6 GB de VRAM.
- GPU recomendadas: no se especifican modelos concretos; el trabajador detecta CUDA, ROCm o CPU automaticamente. Cualquier GPU consumer con al menos 6 GB de VRAM es suficiente en 4-bit.
- Cabe en GPU consumer: si, con cuantizacion 4-bit en tarjetas de 6 GB o mas; con 8-bit o precision completa se requiere mas VRAM (no se da cifra exacta).
- Opciones de despliegue: coordinador con FastAPI y Uvicorn mas interfaz Gradio; trabajadores con PyTorch, Transformers, Accelerate y bitsandbytes; tuneles con cloudflared; notebooks para Kaggle y Colab. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de calidad: con cuantizacion 4-bit el componente Talker puede degradar la calidad de la voz; el proyecto recomienda `QUANT=8bit` o `QUANT=none` cuando haya VRAM disponible.

## Comparativa con modelos similares

No disponible. El proyecto no es un modelo con benchmarks propios, sino una capa de orquestacion sobre Qwen2.5-Omni-7B, y la informacion proporcionada no incluye comparativas con otras redes de inferencia distribuida ni con otros modelos Speech-to-Speech.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, sin licencia declarada ni pipeline en los metadatos de Hugging Face; el uso comercial queda sujeto a la licencia del modelo Omni subyacente, que no se detalla en la informacion disponible.
- No existe una version 3B de Qwen2.5-Omni: la minima es 7B, lo que fija un suelo de aproximadamente 4,5 GB de VRAM en 4-bit.
- La cuantizacion 4-bit puede degradar la calidad de la voz generada por el componente Talker.
- El despliegue en Hugging Face Spaces con Gradio o Docker requiere suscripcion PRO: en el momento de la publicacion (20.12.2026) el plan gratuito devolvia `402 Payment Required`, segun el propio autor.
- Los nodos trabajadores en Kaggle o Colab tienen una vida maxima de aproximadamente 12 horas en modo Save & Run All.
- El registro de nodos reside en memoria del coordinador: un reinicio del coordinador pierde el estado y obliga a los trabajadores a re-registrarse.
- Los tuneles de cloudflared exponen URLs publicas `trycloudflare.com`; sin `NETWORK_SECRET` configurado, cualquier cliente que descubra la URL podria invocar el endpoint de chat.
- El proyecto advierte de que los tokens insertados en chats o lugares publicos deben considerarse comprometidos y revocarse tras la configuracion.
- No se documentan sesgos, riesgos de alucinacion ni cobertura idiomatica especificos; estas propiedades dependen del modelo Omni subyacente.
- El proyecto esta orientado a prototipado y experimentacion: no se documentan garantias de disponibilidad, escalado ni seguridad para produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wswededc2/omni-voice-network
- Modelo Omni por defecto referenciado: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- Binarios de cloudflared: https://github.com/cloudflare/cloudflared/releases
