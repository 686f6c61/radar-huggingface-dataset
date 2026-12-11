# vttanhdv/tammy-intent-qwen3-4b-v3.2

## Resumen

Tammy intent classifier v3.2 (TV360) es un ajuste fino supervisado del modelo Qwen3-4B-Instruct-2507 de Alibaba, desarrollado por el usuario vttanhdv. Su proposito es muy concreto: mapear una peticion de voz en vietnamita, procedente del decodificador TV360, a uno de los 41 pares produccion de `intent`/`sub_intent` definidos por el servicio, o a la categoria `other`/`fallback` cuando el dispositivo no puede ejecutar la accion solicitada. La salida es un objeto JSON con dos campos, lo que lo convierte en un clasificador de intenciones mas que en un generador de texto libre.

El modelo parte de una arquitectura transformer densa de 4.022 millones de parametros, con un ajuste LoRA de rango 32 que se ha fusionado en los pesos finales en bf16. No se trata de un modelo generalista: requiere un prompt de sistema y un formato de entrada exactos (definidos en `deploy/system_prompt.txt` y `deploy/tammy_prompt.py`) para funcionar correctamente, y su despliegue previsto es mediante vLLM sobre una o dos GPU A30 (24 GB) con una pasarela propia que restringe la salida a las 42 etiquetas validas.

Su relevancia es acotada pero clara: demuestra como un modelo base de 4B puede especializarse mediante LoRA para una tarea de clasificacion cerrada con latencias de 55-75 ms por peticion tras el calentamiento, lo que resulta adecuado para un asistente de voz embebido en un decodificador de television. El modelo esta etiquetado unicamente para vietnamita y no declara licencia en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino con LoRA r32 fusionado en bf16 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el despliegue documentado usa bf16 |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (libreria transformers); despliegue via vLLM |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Tamano del repositorio | 8.1 GB |
| Tarea | Clasificacion de intenciones (41 pares intent/sub_intent + fallback) |
| Etiquetas de salida | 42 (41 pares mas `other`/`fallback`) |

## Arquitectura y entrenamiento

El modelo es un Qwen3-4B-Instruct-2507 completo al que se le ha aplicado un ajuste fino supervisado con LoRA de rango 32, posteriormente fusionado en los pesos base y guardado en bf16. La arquitectura subyacente es un transformer denso de la familia Qwen3, sin mezcla de expertos ni mecanismos de atencion lineal declarados en la informacion disponible. El ajuste no introduce cambios estructurales en el modelo: la innovacion esta en la especializacion de la tarea y en el contrato de entrada/salida.

El entrenamiento se orienta a una clasificacion cerrada sobre el dominio de comandos de TV360. La model card documenta los conjuntos de evaluacion (trafico real retenido, benchmark FAT, conjunto de desarrollo y conjunto de regresion) pero no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo exige su prompt de sistema y su plantilla exactos; la pasarela de despliegue restringe la generacion a las 42 etiquetas validas y parsea la salida JSON, lo que reduce el riesgo de respuestas fuera de catalogo.

## Capacidades

- Clasificacion de intenciones en vietnamita para comandos de voz sobre el decodificador TV360, con salida JSON estructurada de dos campos (`intent` y `sub_intent`).
- Cobertura de 11 categorias de intencion de alto nivel: `device_control`, `volume_control`, `content_open`, `open_schedule`, `playback_control`, `navigate_screen`, `content_query`, `make_conversation`, `navigate_app`, `viettel_home` y `media_qa`, mas `other`/`fallback`.
- Gestion de 41 pares intent/sub_intent de produccion, incluyendo control de reproduccion (pausa, avance, rebobinado, skip intro), navegacion de canales y pantallas, apertura de apps (YouTube, Spotify), busqueda de contenido y consultas de informacion de peliculas.
- Deteccion de comandos no soportados mediante la etiqueta `fallback`.
- Integracion con vLLM y con Text Generation Inference segun las etiquetas del repositorio.
- Capacidad de conversacion multi-turno limitada al contexto que la pasarela pasa en el campo `history` de la peticion.
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Control por voz de un decodificador TV360: el modelo recibe la transcripcion de la peticion del usuario y devuelve el par `intent`/`sub_intent` que el middleware del dispositivo ejecuta (encender, cambiar de canal, pausar). Es adecuado porque la salida esta restringida a las 42 etiquetas de produccion y la latencia tras el calentamiento es de 55-75 ms.
- Enrutado de comandos de reproduccion: peticiones como pausar, reanudar, avance rapido, rebobinado o saltar intro se mapean a `playback_control` con el sub-intent correspondiente, lo que permite al reproductor actuar sin ambiguedad.
- Apertura y cierre de aplicaciones de streaming: comandos para abrir o cerrar YouTube o Spotify se clasifican en `navigate_app`, habilitando la gestion del ciclo de vida de apps desde el mando de voz.
- Busqueda y recomendacion de contenido: las peticiones de busqueda o recomendacion se dirigen a `content_query`, con sub-intents especificos para busquedas en YouTube y Spotify, lo que permite lanzar la busqueda en el servicio correcto.
- Navegacion de interfaz: comandos como volver al inicio, ir a la pagina anterior o navegacion rapida se clasifican en `navigate_screen`, utiles para controlar la UI del decodificador por voz.
- Consulta de informacion de peliculas: la intencion `media_qa` con sub-intent `movie_info` permite responder preguntas sobre la pelicula en curso o en pantalla.
- Despliegue en produccion con alta disponibilidad: con dos GPU A30, la pasarela balancea en round-robin entre dos copias del modelo y conmuta a la superviviente si una falla, lo que aporta tolerancia a errores en un servicio de atencion continua.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Tamano | Micro-F1 (= accuracy) | Macro-F1 |
|---|---|---|---|
| Trafico real retenido | 3.643 | 91,9 | 87,6 |
| Benchmark FAT | 11.489 | 96,5 | 91,8 |
| Conjunto de desarrollo | 2.516 | 93,0 | 81,3 |
| Conjunto de regresion | 851 | 87,5 | 80,9 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo esta especializado en clasificacion de intenciones y no se evalua como modelo de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB para los pesos, mas la cache KV; el autor indica que `MEM=0.5` de una A30 (24 GB) sigue funcionando.
- GPU recomendadas: NVIDIA A30 (24 GB) es el objetivo declarado; el modelo cabe en una sola A30. No se documentan pruebas en otras GPU.
- Cabe en GPU de consumo: no se documenta explicitamente, pero con ~9 GB de pesos en bf16 seria viable en tarjetas con 16 GB o mas; no hay confirmacion del autor.
- Despliegue: vLLM (imagen `vllm/vllm-openai:v0.32.0-cu129-ubuntu2404` o la imagen corregida `tammy-vllm:0.32.0-cu129`), con una pasarela propia (`tammy_gateway.py`) que expone solo `POST /classify` y `GET /health`.
- Topologia recomendada: una copia del modelo por GPU; con dos A30 se ejecutan dos copias (puertos 8101 y 8102) y la pasarela hace round-robin con failover. No se recomienda tensor parallel por PCIe por el incremento de latencia.
- Latencia: aproximadamente 1 s en las primeras peticiones tras el arranque (calentamiento) y 55-75 ms en regimen estable.
- Requisitos de software: driver NVIDIA >= 575 para la imagen CUDA 12.9, NVIDIA Container Toolkit y Python 3.8+ para el script de pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tammy intent classifier v3.2 | 4,02 B | No disponible | Clasificacion de intenciones (vietnamita, TV360) | No disponible | Hugging Face (30 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02 B | No disponible en esta ficha | Generacion de texto generalista | No disponible en esta ficha | Hugging Face |
| Clasificadores de intenciones tipo BERT/RoBERTa ajustados | 0,1-0,3 B tipicamente | 512 tokens tipicamente | Clasificacion de texto | Variable segun modelo base | Hugging Face |

La comparacion con el modelo base es la mas directa: Tammy hereda el tamano y la arquitectura de Qwen3-4B-Instruct-2507 pero sustituye la generacion abierta por una clasificacion cerrada de 42 etiquetas con un contrato de prompt estricto. Frente a clasificadores encoder-only mas pequenos, el uso de un decoder de 4B aporta mejor comprension de lenguaje natural y contexto conversacional, a costa de mayor VRAM y latencia. No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo es util para la tarea de clasificacion de intenciones de TV360 en vietnamita; no debe emplearse como modelo generativo general.
- Dependencia estricta del prompt: requiere el prompt de sistema y la plantilla exactos (`deploy/system_prompt.txt` y `deploy/tammy_prompt.py`); usarlo con otro formato degrada la precision.
- Idioma unico: solo se declara soporte de vietnamita; no hay evidencia de comportamiento en castellano u otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Qwen3-4B-Instruct-2507 y la del ajuste antes de un despliegue en produccion.
- Riesgo de alucinacion en la etiqueta: aunque la pasarela restringe la salida a las 42 etiquetas, el modelo podria asignar una intencion incorrecta en peticiones ambiguas o fuera de dominio; el conjunto de regresion muestra un macro-F1 de 80,9, inferior al de otros conjuntos, lo que indica variabilidad entre dominios.
- Dependencia de la pasarela: la seguridad y el contrato de API dependen de `tammy_gateway.py`; la model card advierte de configurar siempre `API_KEY` porque el puerto esta abierto.
- Sin datos de sesgo: no se documentan sesgos conocidos ni evaluaciones de robustez frente a acentos, ruido de transcripcion o variaciones dialectales del vietnamita.
- Longitud de contexto no documentada: se desconoce cuantos turnos de historial puede manejar de forma fiable.
- Madurez limitada: 30 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion amplia ni de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vttanhdv/tammy-intent-qwen3-4b-v3.2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Documentacion de Text Generation Inference: https://huggingface.co/docs/text-generation-inference
