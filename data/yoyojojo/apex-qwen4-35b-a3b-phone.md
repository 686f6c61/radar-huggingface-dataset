# Yoyojojo/APEX-Qwen4-35B-A3B-Phone

## Resumen

APEX-Qwen4-35B-A3B-Phone es un paquete de inferencia en dispositivo (on-device) para Android que ejecuta el modelo Qwen4-35B-A3B, un Mixture-of-Experts (MoE) de 35.000 millones de parametros del que solo se activan aproximadamente 3.000 millones por token. El repositorio, publicado por el usuario Yoyojojo y derivado del modelo cuantizado `davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF`, incluye tanto los pesos adaptados como el motor APEX, un runtime escrito desde cero para telefonos Android con GPU Adreno (via Vulkan) y NPU Hexagon.

El objetivo es ofrecer inferencia completamente offline en movil: sin nube, sin servidor y sin conexion a internet una vez instalado. El autor reporta velocidades de 18-27 tokens/s en el perfil de 24 GB (Snapdragon 8 Elite Gen 5) y de 6,4-11,6 tokens/s en el perfil de 12 GB, con ventana de contexto de hasta 64K, soporte de vision y una API compatible con OpenAI en `http://127.0.0.1:28744/v1`. Ademas, el modelo es "abliterated" (se ha eliminado total o parcialmente el mecanismo de rechazo), lo que condiciona su uso seguro en produccion.

Es relevante ahora porque demuestra que un MoE de 35B puede ejecutarse de forma local en hardware movil con cuantizacion de 3 bits, decodificacion especulativa y reparto entre CPU/GPU/NPU, aunque a costa de un formato de pesos propietario y un flujo de instalacion dependiente del motor APEX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (derivada de Qwen4-35B-A3B) |
| Parametros totales | ~35B |
| Parametros activos | ~3B (por token) |
| Longitud de contexto | 64K (hasta 64K segun el perfil del dispositivo) |
| Tipos de cuantizacion | 3 bits (formato propietario APEX: trunk + expert store + drafters + bloques NPU) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | Formato dividido propio de APEX (no GGUF estandar; no compatible con llama.cpp, Ollama, LM Studio ni vLLM) |

| Metadato adicional | Valor |
|---|---|
| Repositorio | Yoyojojo/APEX-Qwen4-35B-A3B-Phone |
| Tamano del repo | 34,9 GB |
| Modelo base | davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF |
| Pipeline | image-text-to-text |
| Descargas | 2.467 |
| Likes | 1 |
| Fecha de creacion | 2026-12-20 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con capa Mixture-of-Experts de ~35B parametros totales y ~3B activos por token. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. El modelo base es `davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF`, y el repositorio actual es una re-cuantizacion/adaptacion de ese modelo base (`base_model_relation: quantized`).

Las innovaciones tecnicas destacables estan mas en el runtime que en el entrenamiento: decodificacion especulativa con "drafters" dedicados (etiqueta `speculative-decoding`, `mtp`), reparto de computo entre GPU Adreno (Vulkan) y NPU Hexagon (etiqueta `npu`, `vulkan`), cuantizacion de 3 bits con almacenamiento separado de expertos (`expert store`) para poder cargar solo los expertos activos en RAM, y un "memory fabric" del motor APEX que ajusta perfiles segun la memoria disponible (24 GB, 12 GB, 16 GB, Snapdragon 8 Gen 3). Los ficheros se dividen en trunk, expert store, drafters y bloques NPU, y el autor indica que el formato no es GGUF estandar y solo funciona con el motor APEX (`install.sh` + `apex-api`).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`), sujeta a perfil de dispositivo (en el perfil de 12 GB el autor indica "GPU only, no images").
- Uso de herramientas del agente integradas en el dashboard: shell, ficheros, web y MCP.
- Soporte de tool calling / function calling a traves de la API compatible con OpenAI.
- Agentes y razonamiento multi-paso: la model card menciona "agent chat" que escribe, ejecuta y corrige codigo con sus herramientas.
- Servidor local concurrente: hasta 3 usuarios a la vez segun la portada de la model card.
- Decodificacion especulativa con drafters propios ("exact drafting" reportado en el panel del motor).
- Integracion con herramientas OpenAI-compatible apuntando a `http://127.0.0.1:28744/v1` con modelo `qwen4-35b-a3b`.
- Modelo "abliterated": se ha eliminado el mecanismo de rechazo; el autor no describe expansivamente el alcance de esta modificacion.

## Casos de uso

- Asistente offline en movil sin conectividad: el motor APEX y el modelo se instalan en el telefono y funcionan sin internet tras la instalacion; util en entornos sin cobertura, viajes o escenarios de privacidad donde no se quiere enviar datos a la nube.
- Agente de programacion en el telefono: el dashboard incluye herramientas de shell, ficheros y web que permiten al modelo escribir, ejecutar y corregir codigo en Termux; encaja con el flujo "agent chat" descrito por el autor.
- Atencion al cliente o asistencia en un servidor local: la API compatible con OpenAI en `127.0.0.1:28744/v1` y el soporte de hasta 3 usuarios concurrentes permiten montar un pequeno servidor de chat local para pruebas o demos.
- Analisis de imagenes en dispositivo: el pipeline `image-text-to-text` permite describir o razonar sobre imagenes locales sin subirlas a ningun servicio externo (en el perfil de 24 GB con Snapdragon 8 Elite Gen 5).
- Automatizacion personal con MCP: el agente puede invocar herramientas MCP, shell y ficheros para tareas de automatizacion del propio telefono (gestión de archivos, ejecucion de comandos, consultas web).
- Prototipado de agentes para desarrolladores: al exponer una API compatible con OpenAI, se pueden conectar clientes y frameworks de agentes existentes para validar flujos sin coste de API en la nube.
- Evaluacion de inferencia en el borde: util para investigadores que quieran medir comportamiento de un MoE de 35B con cuantizacion de 3 bits y decodificacion especulativa en GPU Adreno + NPU Hexagon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de rendimiento del motor en hardware concreto:

| Metrica | Valor reportado |
|---|---|
| Velocidad (Snapdragon 8 Elite Gen 5, 24 GB) | 18-27 tokens/s |
| Velocidad (perfil 12 GB, Snapdragon 8 Elite Gen 5) | 6,4-11,6 tokens/s (unos 5 GB de RAM usada) |
| Contexto maximo reportado | 64K |
| Usuarios concurrentes | hasta 3 |
| Temp. GPU reportada | bajo techo de 90 °C |

## Requisitos de hardware

- Android 64 bits, 12 GB de RAM o mas (perfil minimo), ~40 GB de almacenamiento libre y Snapdragon reciente con GPU Adreno.
- Snapdragon 8 Elite Gen 5 con 24 GB (Red Magic 11 Pro, probado por el autor): GPU + NPU, ambos drafters, imagenes y contexto de 64K.
- Snapdragon 8 Elite Gen 5 con 12/16 GB: mismo modelo completo con menos expertos en RAM, 6,4-11,6 tokens/s, solo GPU, sin imagenes.
- Snapdragon 8 Gen 3: el autor indica que lo probo en un dispositivo "Gala..." (texto truncado en la informacion proporcionada), sin detalle de perfil.
- No cabe en GPU de consumo x86 (RTX 4090, etc.) con este formato, porque los pesos estan en formato propietario APEX y el runtime solo corre en Android/Termux.
- Opciones de despliegue: exclusivamente el motor APEX (`install.sh`, `apex-api`, `apex-test`, `apex-stop`, `apex-update`) dentro de Termux o NewTermux. La model card advierte explicitamente de que los snippets automaticos de Hugging Face (llama.cpp, Ollama, LM Studio, vLLM) no aplican.
- Web UI local en `http://127.0.0.1:28744` y endpoint OpenAI-compatible en `/v1`.
- Latencia/throughput estimados: los indicados arriba por el autor; no hay cifras de latencia p99 ni de consumo energetico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| APEX-Qwen4-35B-A3B-Phone (este) | ~35B totales / ~3B activos | 64K | Apache 2.0 | Hugging Face, solo motor APEX en Android | Formato propietario, 3 bits, abliterated |
| davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF (modelo base) | ~35B / ~3B activos | no disponible | no disponible en la informacion | Hugging Face (GGUF) | Modelo base cuantizado del que deriva este repo; compatible con runtimes GGUF |
| Qwen4-35B-A3B original | ~35B / ~3B activos | no disponible | no disponible en la informacion | no disponible en la informacion | Modelo de referencia, no descrito en esta ficha |

La comparativa con otros modelos moviles del mismo rango (por ejemplo, MoE de 3-7B activos para Android) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "abliterated": se ha retirado el mecanismo de rechazo, por lo que puede producir contenido que otros modelos rechazarian. Requiere filtros y moderacion adicionales si se usa en produccion.
- Riesgo de alucinacion estandar en modelos de lenguaje; no hay evaluaciones publicadas de fidelidad en esta informacion.
- Solo soporta ingles (`language: [en]`); no hay evidencia de capacidades multilingues.
- La modalidad de vision depende del perfil de hardware: en el perfil de 12 GB el autor indica que no se procesan imagenes.
- El formato de pesos no es GGUF estandar: no es portable a llama.cpp, Ollama, LM Studio ni vLLM, y no se puede ejecutar en servidores x86 ni en GPUs de consumo con los runtimes habituales.
- Dependencia total del motor APEX y de Termux/NewTermux; el autor advierte de que la version de Termux de Play Store no funciona y de que Android puede matar el proceso durante la descarga ("signal 9").
- La instalacion descarga ~30 GB y requiere ~40 GB libres; el instalador reintenta durante aproximadamente una hora si se corta la conexion.
- El autor reporta que en telefonos de 12 GB "la mayor parte del modelo se lee de almacenamiento", con velocidades de 6,4-11,6 tokens/s; no es adecuado para cargas interactivas exigentes en esos perfiles.
- La licencia del modelo base `davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF` no esta indicada en la informacion disponible; conviene verificarla antes de uso comercial, aunque el repo declara Apache 2.0.
- El repositorio tiene una adopcion muy baja (1 like, 2.467 descargas) y fue actualizado por ultima vez el 2026-12-24; el soporte comunitario es limitado.
- La model card no documenta el procedimiento de abliteration ni evaluaciones de seguridad.
- El contexto de 64K solo se alcanza en el perfil de 24 GB segun la tabla de chips del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yoyojojo/APEX-Qwen4-35B-A3B-Phone
- Modelo base: https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF
- NewTermux (APK recomendado): https://github.com/The412Banner/NewTermux/releases/latest
- Termux en F-Droid: https://f-droid.org/packages/com.termux/
- Termux en GitHub: https://github.com/termux/termux-app/releases
- Instalador APEX: https://huggingface.co/Yoyojojo/APEX-Qwen4-35B-A3B-Phone/resolve/main/install.sh
- API local (tras instalar): http://127.0.0.1:28744 y http://127.0.0.1:28744/v1
