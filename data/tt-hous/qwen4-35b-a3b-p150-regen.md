# tt-hous/qwen4-35b-a3b-p150-regen

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. Este repositorio concreto, publicado por el usuario tt-hous, no contiene los pesos originales en formato estandar, sino un paquete de despliegue optimizado para una unica chip Tenstorrent Blackhole de 32 GB, empaquetado como bundle de tt-model-manager v6.

El paquete incluye un motor de inferencia en C++20 denominado tt-lab, con firmware Blackhole embebido, que expone una API compatible con OpenAI directamente sobre el acelerador, sin necesidad de Python, PyTorch, TT-Metal ni Docker en el host. Los pesos se han convertido a formatos de punto flotante en bloque (BFP4 para expertos enrutados y tabla de embeddings n-gram, BFP8 para matrices densas, router, cache KV y torre de vision), con un total de 34,1 GB distribuidos en tres ficheros.

La relevancia de este repositorio es fundamentalmente de infraestructura: demuestra la ejecucion de un modelo multimodal MoE de gran tamano con 262.144 tokens de contexto sobre hardware de inferencia no-GPU (Tenstorrent Blackhole), con perfiles de servicio configurables para uno o cuatro usuarios y soporte de decodificacion especulativa mediante prediccion multi-token (MTP). No obstante, el propio autor advierte de que las pruebas se realizaron en una chip de una tarjeta p300c, no en una p150 real, y el repositorio no contiene informacion sobre el modelo base mas alla de su identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion lineal Gated DeltaNet (GDN) y torre de vision |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | aproximadamente 3.000 millones (MoE, segun nombre del modelo base) |
| Longitud de contexto | 262.144 tokens (1 usuario, sin cache de prefijo); 131.072 tokens (1 usuario, con cache); 32.768 tokens por usuario (4 usuarios) |
| Tipos de cuantizacion | BFP4 (expertos enrutados, experto compartido, tabla de embeddings n-gram), BFP8 (router, matrices densas, cache KV, torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TTQ (formato propietario de Tenstorrent), fichero binario de tabla de embeddings y tokenizer.json |
| Hardware objetivo | 1 chip Tenstorrent Blackhole, 32 GB de memoria |
| Tamano de pesos | 34,1 GB en total (22,13 GB modelo + 11,52 GB tabla PLE + 0,48 GB vision) |
| API | Compatible con OpenAI, puerto 127.0.0.1:20000 por defecto |
| Version del bundle | tt-model-manager v6 |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas de atencion estandar con capas de atencion lineal Gated DeltaNet (GDN), segun se deduce de la terminologia empleada en la model card. Se trata de un transformer de mezcla de expertos con un experto compartido y expertos enrutados, ademas de una torre de vision para entrada de imagenes y una tabla de embeddings n-gram (PLE) que reside en memoria del host. El modelo incorpora una capa de prediccion multi-token (MTP) que actua como mecanismo de decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El repositorio unicamente documenta el proceso de conversion: cuantizacion por redondeo al mas cercano (round to nearest) sin datos de calibracion, partiendo de la revision c06f0c19d9411aba77f8d5948f69ae825c7161cb del modelo Qwen/Qwen4-35B-A3B. La innovacion tecnica destacable de este paquete es el motor tt-lab: un binario C++20 con firmware embebido que gestiona la inferencia completa sobre la chip, incluyendo cache de prefijo para prompts repetidos y perfiles de concurrencia configurables.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) activable y parametrizable mediante reasoning_effort (xhigh, high, low, off).
- Procesamiento de imagenes (image-text-to-text): responde preguntas sobre contenido visual, colores, posiciones y elementos de una imagen.
- Soporte de tool calling y function calling en el formato de chat del modelo base.
- Capacidades de agente y razonamiento multi-paso gracias al modo de pensamiento y al soporte de herramientas.
- Contexto largo de hasta 262.144 tokens para un unico usuario, adecuado para documentos extensos o conversaciones prolongadas.
- Decodificacion especulativa mediante MTP (prediccion multi-token) con 1 a 3 borradores, desactivada por defecto.
- Cache de prefijo para acelerar turnos sucesivos en conversaciones multi-turno.
- Servicio concurrente para hasta 4 usuarios con 32.768 tokens de contexto cada uno.
- Capacidades multilingues: no disponible (no se especifican idiomas en la informacion proporcionada).

## Casos de uso

- Asistente conversacional multi-turno con contexto largo: con 131.072 tokens de contexto y cache de prefijo activada, el modelo mantiene conversaciones extensas recordando turnos anteriores sin reprocesar el prompt completo, lo que reduce la latencia del segundo turno en adelante.
- Analisis de documentos extensos: el perfil por defecto de 262.144 tokens permite ingerir informes, expedientes o bases de codigo completas en una sola peticion, sin fragmentacion ni recuperacion externa.
- Atencion al cliente automatizada: el soporte de tool calling permite integrar el modelo con sistemas de ticketing, consulta de pedidos o bases de conocimiento, y el servicio para 4 usuarios concurrentes cubre equipos pequenos de soporte.
- Procesamiento de imagenes en flujos documentales: la torre de vision en BFP8 permite extraer informacion de capturas, graficos o formularios escaneados y responder preguntas sobre su contenido mediante la API compatible con OpenAI.
- Razonamiento y generacion de codigo en pipelines: el modo de pensamiento con reasoning_effort configurable y el soporte de function calling permiten integrarlo como agente de codigo que consulta herramientas, ejecuta pasos y razona antes de responder.
- Despliegue en entornos sin GPU: el motor tt-lab no requiere Python, PyTorch ni Docker en el host, lo que facilita su instalacion en servidores con aceleradores Tenstorrent y sistemas Linux x86_64 con el driver KMD 2.11.0 o superior.
- Evaluacion de hardware alternativo: util para equipos que quieran medir el rendimiento de un MoE multimodal de 35.000 millones de parametros sobre una chip Blackhole de 32 GB antes de comprometerse con una infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta datos operativos: el servidor esta listo unos 10 segundos despues del arranque con los ficheros de pesos en la cache de pagina, y el tiempo hasta el primer token (TTFT) depende del tamano del prompt, sin que se proporcionen cifras concretas.

## Requisitos de hardware

- VRAM / memoria del acelerador: 32 GB en una unica chip Tenstorrent Blackhole; los pesos ocupan 34,1 GB, de los cuales 11,52 GB de la tabla de embeddings n-gram residen en memoria del host.
- GPU recomendadas: no aplica; el modelo esta disenado exclusivamente para chips Tenstorrent Blackhole. El autor probo una chip de una tarjeta p300c en un QuietBox 2 (equivalente a una p150), aunque no existe una ejecucion confirmada en una p150 real.
- Compatibilidad con GPU de consumo: no disponible; no se contempla ejecucion en GPU NVIDIA o AMD en la informacion proporcionada.
- Requisitos de host: Linux x86_64, driver KMD (tenstorrent-dkms) 2.11.0 o superior, ffmpeg en el PATH para entrada de imagenes, y la herramienta tt-model de tt-model-manager.
- Opciones de despliegue: tt-model serve (recomendado), o bien bash install.sh y bash run.sh en una copia del repositorio. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Seleccion de chip: por defecto usa la chip 0; se puede cambiar con las variables TT_VISIBLE_DEVICES o TT_LAB_DEVICES.
- Latencia y throughput: no disponible (no se publican cifras de TTFT ni de tokens por segundo).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento del modelo base Qwen4-35B-A3B ni de alternativas comparables, y este repositorio es un paquete de despliegue especifico para hardware Tenstorrent, por lo que no existe una comparacion directa publicada con otros modelos o formatos.

## Limitaciones y advertencias

- El repositorio no ha sido probado en una tarjeta p150 real: las pruebas se realizaron en una chip de una p300c, que el autor considera equivalente, pero no existe confirmacion en el hardware objetivo del nombre del repositorio.
- La cuantizacion BFP4 en los expertos enrutados y en la tabla de embeddings puede degradar la calidad respecto al modelo original en precision completa; no se documenta ninguna evaluacion de la perdida de calidad.
- El perfil por defecto no tiene cache de prefijo porque la memoria de la chip esta llena, lo que implica que cada peticion reprocesa el prompt completo y aumenta la latencia en prompts largos.
- El modo MTP (decodificacion especulativa) esta desactivado por defecto y su activacion reduce el contexto disponible a 32.768 tokens.
- El modelo razona antes de responder: con max_tokens pequenos la respuesta puede quedar truncada dentro del bloque de razonamiento.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-04), por lo que no cuenta con validacion de la comunidad.
- El tamano del repositorio en Hugging Face es de 0,0 GB, lo que sugiere que los pesos se descargan desde otro repositorio (tt-hous/Qwen4-35B-A3B-p150-ttq) o no estan alojados en este espacio.
- No se especifican los idiomas soportados ni sesgos conocidos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce si la cuantizacion o el formato TTQ imponen restricciones adicionales.
- El modelo depende de un driver propietario (tenstorrent-dkms) y de un binario precompilado (tt-lab) cuya reproducibilidad se documenta mediante hashes sha256, pero cuya auditoria de seguridad no se detalla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tt-hous/qwen4-35b-a3b-p150-regen
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos en formato TTQ: https://huggingface.co/tt-hous/Qwen4-35B-A3B-p150-ttq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Codigo fuente del motor (dentro del repositorio): extra_code/qwen4_35b_a3b_regen/
- Documentacion de Tenstorrent: no disponible en la informacion proporcionada.
