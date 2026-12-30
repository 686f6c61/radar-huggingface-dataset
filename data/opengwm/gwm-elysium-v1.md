# OpenGWM/GWM-Elysium-v1

## Resumen

GWM-Elysium-v1 es un adaptador LoRA de 16,6 GB desarrollado por SII-OpenGWM Elysium Team (Shanghai Innovation Institute) que convierte el modelo base MiniMax-H3 en un world model orientado a la generacion interactiva de video y audio en tiempo real. Su propuesta central es que el usuario pueda dirigir una escena mientras esta se desarrolla: cada instruccion nueva modifica lo que ocurre a continuacion sin alterar los fotogramas ya generados, gracias a un esquema de difusion causal.

El modelo unifica siete tareas en un unico renderizador en streaming: generacion de video con audio sincronizado, edicion de video, generacion guiada por referencia, proxy rendering, avatar conversacional e interaccion sobre camara en directo. Produce bloques de 17 fotogramas a 24 fps con solo cuatro pasos de denoising y audio estereo a 32 kHz en las tareas audiovisuales.

Su relevancia actual radica en que combina generacion audiovisual de alta fidelidad con latencia compatible con interaccion en tiempo real, algo poco habitual en modelos de video abiertos. Al publicarse como adaptador LoRA sobre MiniMax-H3, el coste de almacenamiento y distribucion se reduce frente a un modelo completo, aunque la inferencia local exige cargar tambien el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre MiniMax-H3 (modelo de difusion para video y audio); arquitectura interna del base no disponible |
| Parametros totales | No disponible (el adaptador LoRA ocupa 16,6 GB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License Agreement (licencia "other") |
| Formato de pesos | safetensors (adaptador LoRA) + ficheros de configuracion de inferencia |

## Arquitectura y entrenamiento

GWM-Elysium-v1 se distribuye como un adaptador LoRA que se aplica sobre MiniMax-H3 Ref2VA, el modelo base de MiniMaxAI. El pipeline declarado es image-text-to-video y la libreria asociada es gwm-elysium. La innovacion tecnica principal es el denoising causal en cuatro pasos: en lugar de regenerar la secuencia completa, el modelo genera bloques de 17 fotogramas a 24 fps de forma incremental, de modo que las instrucciones posteriores condicionan solo los fotogramas futuros y preservan los ya emitidos. Esto habilita la edicion interactiva y el streaming en tiempo real.

En las tareas audiovisuales el modelo genera simultaneamente video y audio estereo a 32 kHz, sincronizados. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El repositorio incluye dos ficheros de configuracion de inferencia junto al adaptador.

## Capacidades

- Generacion de video a partir de texto (text-to-video) e imagen (image-to-video), con audio sincronizado en las tareas audiovisuales.
- Edicion de video (video-to-video): modificacion de elementos de una escena manteniendo el resto, como cambiar vestuario u objetos.
- Generacion guiada por referencia: seguir un sujeto u objeto de una imagen de referencia a lo largo de la secuencia.
- Proxy rendering: uso de una malla o proxy whitebox para fijar la trayectoria de camara y objetos.
- Avatar conversacional: generacion de personajes con gestos y cambios de vestuario ligados al desarrollo de una conversacion.
- Interaccion en tiempo real sobre camara en directo (interactive-video, real-time-streaming).
- Control interactivo multi-instruccion: cada nueva instruccion modifica la continuacion sin reescribir fotogramas pasados.
- Salida en streaming de 17 fotogramas por bloque a 24 fps con cuatro pasos de denoising.
- Audio estereo a 32 kHz en tareas audiovisuales.
- No se documentan capacidades de tool calling, agentes ni razonamiento simbolico; el modelo es exclusivamente generativo audiovisual.

## Casos de uso

- Edicion de video en postproduccion: sustituir objetos, vestuario o elementos de una escena manteniendo la vista y el resto del plano, como en el ejemplo del lago esmeralda con cambio de barco y ropa de la pareja.
- Previsualizacion de planos (previz) en cine y videojuegos: usar proxy rendering con una malla whitebox para fijar la trayectoria de camara y vehiculos antes del render final, acelerando la iteracion creativa.
- Generacion de clips publicitarios con audio: producir anuncios cortos con video y sonido sincronizado en una sola pasada, reduciendo el pipeline de montaje.
- Avatares conversacionales para atencion al cliente o formacion: generar personajes que reaccionan con gestos y cambios visuales segun el hilo de la conversacion, utiles en demos interactivas y e-learning.
- Prototipado de escenas para videojuegos y mundos virtuales: generar variaciones de una escena a partir de una imagen de referencia y dirigir la camara en tiempo real durante el diseno de niveles.
- Instalaciones artisticas y experiencias interactivas: renderizado en streaming que responde a instrucciones del publico o a una camara en directo, gracias a la generacion causal por bloques.
- Creacion de contenido para redes sociales: clips de texto a video con audio integrado generados en pocos pasos de denoising, adecuados para iteracion rapida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento declarados son operativos: 17 fotogramas por bloque a 24 fps, cuatro pasos de denoising y audio estereo a 32 kHz.

## Requisitos de hardware

- El adaptador LoRA ocupa 16,6 GB en safetensors, pero la inferencia local requiere ademas el modelo base MiniMax-H3 Ref2VA y el codigo de inferencia de GWM-Elysium, por lo que la VRAM total necesaria es considerablemente mayor que la del adaptador.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del adaptador y del modelo base, es previsible que requiera GPU de centro de datos (A100, H100 o equivalentes), aunque no se confirma.
- Compatibilidad con GPU de consumo: no disponible; no se documenta que quepa en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: el repositorio indica el uso del codigo de inferencia de GWM-Elysium junto a MiniMax-H3 Ref2VA; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de difusion de video).
- Latencia y throughput: se declara generacion en streaming de 17 fotogramas por bloque a 24 fps con cuatro pasos de denoising; no se especifican tiempos por bloque ni throughput en segundos de video por segundo de computo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la informacion proporcionada para establecer una comparativa cuantitativa con otros world models o modelos de generacion de video. La unica referencia estructural es el propio modelo base:

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GWM-Elysium-v1 | Adaptador LoRA sobre MiniMax-H3 | No disponible (adaptador de 16,6 GB) | No disponible | MiniMax H3 Community License | Hugging Face (OpenGWM/GWM-Elysium-v1) |
| MiniMax-H3 Ref2VA | Modelo base | No disponible | No disponible | MiniMax H3 Community License | Hugging Face (MiniMaxAI/MiniMax-H3) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo generativo de video y audio, son previsibles sesgos de representacion heredados del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinacion visual: como modelo de difusion, puede generar detalles inconsistentes entre bloques consecutivos; el esquema causal preserva fotogramas pasados, pero no garantiza coherencia perfecta en la continuacion.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados; las instrucciones de los ejemplos estan en ingles y no se confirma soporte multilingue.
- Restricciones de licencia: se distribuye bajo MiniMax H3 Community License Agreement, no bajo una licencia permisiva tipo Apache o MIT; es imprescindible revisar sus terminos antes de cualquier uso comercial.
- Dependencia del modelo base: el adaptador no es autonomo; requiere MiniMax-H3 Ref2VA y el codigo de inferencia de GWM-Elysium, lo que condiciona el despliegue y la portabilidad.
- Madurez del proyecto: el repositorio tiene 0 descargas y 7 likes en el momento de la consulta, y la libreria gwm-elysium es especifica del proyecto; la documentacion y el ecosistema de herramientas son limitados.
- Produccion: no hay datos publicados de benchmarks, latencia por bloque ni requisitos de VRAM verificados, por lo que cualquier despliegue en produccion deberia validarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/OpenGWM/GWM-Elysium-v1
- Pagina del proyecto: https://opengwm.github.io/GWM-Elysium-v1/
- Galeria de demos (60+): https://opengwm.github.io/GWM-Elysium-v1/#demos
- Codigo en GitHub: https://github.com/OpenGWM/GWM-Elysium
- Paper (arXiv 2612.45408): https://arxiv.org/abs/2612.45408
- Modelo base MiniMax-H3 Ref2VA: https://huggingface.co/MiniMaxAI/MiniMax-H3/tree/12253298adb81e36757eabebb81d2ba1c0cc70cc/Ref2VA
- Licencia: https://huggingface.co/OpenGWM/GWM-Elysium-v1/blob/main/LICENSE
