# Sariel00/Cecilia_srv

## Resumen
Cecilia es un sistema de inferencia local empaquetado como repositorio de modelos para placas RK3588 (por ejemplo, NanoPC-T6 LTS y M6), orientado a ejecutar de forma offline un asistente multimodal completo: conversacion de texto, preguntas y respuestas sobre audio, reconocimiento automatico del habla, sintesis de voz con clonacion de timbre, OCR y analisis documental, deteccion de objetos, codificacion multimodal para recuperacion semantica y generacion de animacion y expresiones faciales. Lo desarrolla el usuario Sariel00 y se publica en Hugging Face con licencia compuesta ("component-specific"), con un tamano de repositorio de 31,1 GB y actualizacion el 30 de diciembre de 2026.

En lugar de un unico modelo, Cecilia es un conjunto de piezas: el agente `cecilia-agent`, los modelos Ling y LLaDA para texto y razonamiento sobre audio, el subsistema ASR `cecilia-sbf-asr`, los motores TTS `cecilia-hojo-tts` y `cecilia-m5-tts` (derivado este ultimo de `ASLP-lab/M5-TTS-50M-VoiceClone`), los modelos de embedding `tencent/WeMM-Embedding-Omni-0.9B` y `google/embeddinggemma-2`, el modulo visual con `PaddlePaddle/PP-OCRv6_small_det_onnx` y `PaddlePaddle/PP-OCRv6_small_rec_onnx`, y componentes de animacion como Ardy y Express4D.

Su relevancia actual reside en que propone una alternativa local a la nube para dispositivos de voz y vision: un gateway en Python que expone interfaces compatibles con OpenAI (`/v1/models`, `/v1/chat/completions` con SSE) sobre procesos de inferencia en C++ que usan RKNPU y CPU, con carga y descarga selectiva de modelos, memoria entre sesiones y soporte de MCP, herramientas externas y busqueda web. Los idiomas declarados en la model card son chino e ingles; el castellano no figura entre los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multimodular sobre RKNPU + CPU: LLM (Ling-3.0-tiny), modelo de difusion de lenguaje LLaDA3.0-Live, ASR, TTS con clonacion de voz, modelos de embedding multimodales, OCR y deteccion de objetos. Arquitectura interna de cada componente: no disponible (el autor solo detalla los modelos base y los formatos de despliegue) |
| Parametros totales | No disponible (LLaDA3.0-Live sin detallar; M5-TTS-50M-VoiceClone declarado como 50M; WeMM-Embedding-Omni-0.9B como 0,9B; PP-OCRv6_small_det/rec sin cifra; Ling-3.0-tiny sin cifra en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma explicita: la ficha declara `base_model:quantized:ASLP-lab/M5-TTS-50M-VoiceClone` y pesos en safetensors y ONNX/RKNN |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Component-specific (licencia propia de cada componente; el codigo propio de Cecilia es Apache-2.0; el backend NPU abierto es AGPL-3.0-only; los pesos de Ling son CC BY-NC 4.0; LLaDA con licencias propias por componente) |
| Formato de pesos | Safetensors, ONNX y formato propietario `custom-format` (RKNN/RKNPU) |

## Arquitectura y entrenamiento
Cecilia no entrena un modelo propio: hace de orquestador y de runtime. El plano de datos esta formado por procesos de inferencia en C++ que invocan la aceleracion NPU del SoC RK3588 (RKNPU) y, cuando hace falta, la CPU, mientras que un gateway en Python coordina peticiones mediante IPC local y expone endpoints con estilo OpenAI. Los pesos se almacenan en safetensors y ONNX, y los kernels especializados en el formato propietario que la ficha etiqueta como `custom-format`. La carga es dinamica por modulo, de modo que se puede levantar solo ASR para tareas de transcripcion y cargar despues TTS, embeddings o vision segun la peticion.

El pilar de razonamiento de texto es Ling-3.0-tiny y, por encima, el Agente; el pilar de comprension y generacion de audio es LLaDA3.0-Live, que se descompone en un "Thinker" (preguntas en texto o audio, con referencia por ID a varias grabaciones, con opciones de memoria, continuacion de conversacion y uso de herramientas) y un "Talker" (sintesis de voz a 24 kHz que puede consumir texto de forma incremental). Para la voz se combinan dos motores: Hojo, por defecto, y M5, derivado de M5-TTS-50M-VoiceClone, ambos con clonacion de timbre y transcripcion con marcas temporales ("Synsub") que permite alineacion de subtitulos, visemas y marcas de disparo sobre los flujos PCM o Opus. La recuperacion semantica combina WeMM-Embedding-Omni-0.9B (texto, imagen, audio y fotogramas de video en un mismo espacio) con EmbeddingGemma-2. El modulo visual incorpora OCR en chino e ingles via PP-OCRv6_small (deteccion y reconocimiento) y capacidad de descripcion de escenas, localizacion de objetos y generacion de mascaras. En la capa de animacion, Ardy (Core8/Essence y Mini) produce coordenadas esqueleticas Core27 por fotograma y Express4D produce curvas de expresion ARKit y rotaciones de cabeza y ojos a partir de instrucciones en ingles. La model card no detalla dataset, numero de tokens, tecnicas de alineacion como RLHF o DPO, ni innovaciones de atencion; no hay informacion disponible al respecto.

## Capacidades
- Generacion de texto en chino e ingles, con streaming SSE y opcion de reutilizacion de prefijos de prompt repetidos.
- Razonamiento y comprension de audio: preguntas escritas o habladas sobre grabaciones, con referencia a varias pistas por identificador y opcion de reproducir la respuesta con voz.
- Reconocimiento automatico del habla: subida de audio completo o streaming, con resultados simples o detallados con marcas temporales.
- Sintesis de voz con clonacion de timbre, en dos motores (Hojo y M5), salida PCM, Opus y MP3, y WebSocket bidireccional para sintetizar mientras se recibe texto.
- Subtitulado sincronizado: "Synsub" devuelve subtitulos, visemas y marcas de disparo por SSE acompañando al audio.
- Consulta y respuesta sobre audio en tiempo real con deteccion de interrupcion del usuario.
- Recuperacion multimodal: codificacion de texto, imagen, audio y video en un espacio vectorial comun para busqueda cruzada.
- Vision por computador: OCR en chino e ingles, deteccion y localizacion de objetos, generacion de mascaras y descripcion de escena.
- Procesamiento documental: ingesta de imagenes, PDF y texto como adjuntos de conversacion y almacenamiento en base de conocimiento local con citas.
- Uso de herramientas y agentes: invocacion de herramientas integradas, MCP, habilidads ("Skill") y delegacion de tareas entre ventanas; busqueda web opcional.
- Memoria entre sesiones con resolucion de conflictos y sustituciones; cuando el usuario marca una contradiccion se omiten las entradas obsoletas.
- Decision de texto tipo JEV: seleccion de candidato, verdadero/falso, gradacion o eleccion multiple con probabilidades, tambien para elegir herramientas.
- Animacion generada: esqueletos Core27 por fotograma y curvas de expresion ARKit a partir de ordenes en ingles.
- Interfaz compatible con OpenAI y panel web de administracion, con tres perfiles de rendimiento (rendimiento, equilibrado y ahorro de energia).
- Multilinguismo limitado a chino e ingles.

## Casos de uso
- Terminal de voz de escritorio completamente offline: un microfono envia la pregunta al Thinker de LLaDA3.0-Live y el texto devuelto se pasa en streaming al Talker; la primera frase empieza a sonar mientras llega el resto, y el audio nunca sale de la placa. Es el escenario para el que el autor describe la arquitectura.
- Atencion en mostrador o kiosco sin conectividad: `cecilia-sbf-asr` transcribe la consulta, la base de conocimiento local recupera los parrafos relevantes y TTS con clonacion responde con la voz elegida por el negocio.
- Almacen documental y extraccion de datos: se suben facturas o albaranes escaneados, PP-OCRv6 extrae el texto en chino e ingles, el Agente coteja los campos contra la base de conocimiento y cita las paginas de origen.
- Busqueda y archivo multimedia local: WeMM-Embedding-Omni-0.9B indexa fotos, grabaciones y fotogramas de video en un mismo espacio; una consulta en texto o una grabacion de referencia recupera material similar sin enviar datos a terceros.
- Documentacion tecnica asistida en campo: el operario fotografia una placa o un manual, lo asocia al chat como locucion y el Agente consulta el manual indexado, cita el fragmento y lo lee en voz alta.
- Automatizacion con agentes y herramientas: un flujo de trabajo usa el endpoint `/v1/chat/completions` con `cecilia-agent`, que decide entre busqueda web, lectura de archivo o consulta de memoria y devuelve el resultado de forma incremental para integrarlo en un pipeline de CI o en un script de operaciones.
- Personajes digitales y avatares: el TTS devuelve subtitulos y visemas junto al PCM, Ardy genera los fotogramas de esqueleto y Express4D las curvas ARKit, permitiendo que un avatar de escritorio sincronico labios y animaciones con la voz del usuario clonado.
- Monitorizacion visual en el borde: `cecilia-vision` detecta y localiza objetos en imagenes capturadas periodicamente y genera descripciones o mascaras para un panel de supervision industrial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona un documento de referencias de placa ("benchmark.md") con latencia del primer paquete, velocidad de generacion sostenida, consumo de recursos y comparativas de precision segun placa, contexto y cuantizacion; esos valores no aparecen en la informacion proporcionada.

## Requisitos de hardware
- Plataforma objetivo: SoC Rockchip RK3588 con aceleracion RKNPU. El ejemplo de instalacion de la model card es una placa NanoPC-T6 LTS; tambien se menciona y la placa M6.
- Almacenamiento: el repositorio completo ocupa 31,1 GB, descargable con Git LFS, y se desplega en la placa con `deploy/install.sh`.
- Memoria y VRAM: no disponible. La inferencia se reparte entre NPU (pesos RKNpu) y CPU, con profiles de rendimiento que limitan los procesos a los cuatro nucleos grandes (rendimiento), todos los nucleos (equilibrado) o con escalado dinamico de frecuencia (ahorro de energia).
- GPU de escritorio: no disponible, el diseno no apunta a GPUs NVIDIA o AMD; el acento esta en el SoC embebido.
- Opciones de despliegue: gateway HTTP local en `http://127.0.0.1:9091/v1`, panel web en `http://板端IP:9091/panel`, servicios gestionados por systemd, WebSocket para conversacion en directo y streaming de la sintesis, y endpoints SSE compatibles con OpenAI. No se refieren opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la informacion proporcionada; se remite al documento de referencias por placa.
- Permisos y dependencias en la placa: rsync, sesion de usuario de systemd, acceso DRM a RKNPU y permisos sudo; la primera instalacion requiere conexion de red para obtener dependencias, despues el funcionamiento es offine.
- Seguridad: el gateway y el panel no tienen autenticacion integrada; la configuracion por defecto solo escucha en la red local y esta pensada para un usuario unico de confianza.

## Comparativa con modelos similares
No disponible con datos cuantitativos. Cecilia no entra en la misma categoria que un LLM aislado, sino que compite con conjuntos de despliegue en el borde; a continuacion se comparan los componentes declarados con sus modelos base y con alternativas equivalentes en el aparato.

| Criterio | Cecilia (sistema completo) | Distribucion tipo llama.cpp en RK3588 | Asistente en la nube (API) |
|---|---|---|---|
| Componentes | LLM, LLaDA para audio, ASR, TTS con clonacion, embeddings multimodales, OCR, deteccion, animacion | Un unico LLM cuantizado | Servicios mixtos por proveedor |
| Conectividad | Offline tras la instalacion | Offline | Requiere red |
| Idiomas declarados | Chino e ingles | Segun el modelo | Variable |
| Licencia | Component-specific, con pesos Ling CC BY-NC 4.0 | Segun el modelo | Contractual |
| Rendimiento medido | No disponible en la informacion (remite a benchmark.md) | No disponible | No disponible |
| Tokenizacion y pesos | Safetensors, ONNX, custom-format | GGUF habitual | Transparente para el cliente |

Respecto a las piezas sueltas: Ling-3.0-tiny (inclusionAI) y LLaDA3.0-Live (inclusionAI) son modelos base recogidos en el proyecto, no productos de Sariel00; M5-TTS-50M-VoiceClone (ASLP-lab) es el modelo base cuantizado de la sintetizacion M5; WeMM-Embedding-Omni-0.9B (tencent) y EmbeddingGemma-2 (google) son los codificadores; PP-OCRv6_small_det/rec (PaddlePaddle) son los modelos OCR. Cactus-Compute/mirage se declara como modelo base de alguna pieza, pero su papel no se detalla.

## Limitaciones y advertencias
- Licencias mixtas y restrictivas: la ficha declara `license_name: component-specific`. El codigo propio es Apache-2.0, pero el backend NPU abierto usa AGPL-3.0-only y los pesos de Ling estan bajo CC BY-NC 4.0, lo que prohibe el uso comercial de esas piezas concretas. LLaDA3.0-Live y el resto de componentes tienen licencias propias recogidas en `models/README.md` y `models/llada3-live/README.md#来源与许可`.
- Riesgo de alucinacion: no hay informacion ni evaluacion de tasas de alucinacion en la model card; los agentes con herramientas y base de conocimiento dependen de la calidad de las citas devueltas para su verificacion.
- Idiomas: solo chino e ingles. No se declara soporte de castellano ni herramientas de normalizacion o fonemizacion para TTS en castellano.
- Contexto: la longitud de ventana de los modelos de lenguaje no se documenta, por lo que las estrategias de troceado y de recuperacion deben fijarse experimentalmente.
- Seguridad de red: el gateway y el panel no incluyen autenticacion; exponerlos fuera de la LAN requiere un proxy o control externo.
- Multiusuario y cosesion: la configuracion por defecto asume un usuario de confianza; varias ventanas del mismo Agente comparten memoria entre sesiones.
- Funciones experimentales: la animacion de personajes en tiempo real y las expresiones faciales se etiquetan como experimentales en la documentacion (Live y `docs/LIVE.md#实时角色动作实验`).
- Dependencia de hardware: el rendimiento depende del RKNPU y del modelo de placa; los kernels usan un formato propietario (`custom-format`) y no son portables a otro SoC sin importar un camino de conversacion de kernels.
- Atencion al tiempo real: el streaming con interrupcion depende del cliente WebSocket; si la redse dividen en paquetes desiguales, el autor indica que el subtitulado se referencia al numero real de muestras reproducidas, no a marcas de reloj de red.
- Muchas capacidades no tienen metricas publicadas: precision, latencia y velocidad de generacion deben medirse en la placa objetivo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Sariel00/Cecilia_srv
- Licencias de modelos: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/models/README.md
- Licencia de LLaDA3.0-Live: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/models/llada3-live/README.md
- Modelo base Ling-3.0-tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Modelo base LLaDA3.0-Live: https://huggingface.co/inclusionAI/LLaDA3.0-Live
- Modelo base M5-TTS-50M-VoiceClone: https://huggingface.co/ASLP-lab/M5-TTS-50M-VoiceClone
- Modelo base WeMM-Embedding-Omni-0.9B: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Modelo base EmbeddingGemma-2: https://huggingface.co/google/embeddinggemma-2
- Modelo base Cactus-Compute/mirage: https://huggingface.co/Cactus-Compute/mirage
- Modelos base OCR (deteccion): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- Modelos base OCR (reconocimiento): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
