# t8star/OpenUncensored-DeepSeek-V4.1-Flash-1214-native-GGUF

## Resumen

OpenUncensored-DeepSeek-V4.1-Flash-1214-native-GGUF es un paquete de inferencia offline distribuido por el usuario t8star para el motor Strata-T8, derivado de los pesos OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (a su vez una variante sin censura de DeepSeek-V4.1-Flash-1214 de DeepSeek-AI). No es un GGUF generico de un solo archivo: es un conjunto nativo con formato mixto que requiere el motor Strata-T8 y un indice propietario para cargarse.

El paquete ocupa 511,6 GB e incluye el peso principal (299,08 GB en formato nativo con tensores MXFP4 para expertos y Q8_0), dos tablas Engram obligatorias en safetensors (101,54 GB cada una), una torre de vision opcional (971 MB) y un modelo borrador DSpark opcional (8,50 GB) para decodificacion especulativa. El contexto maximo declarado en esta edicion es de 8192 tokens y el modelo usa una arquitectura de mezcla de expertos (MoE) de DeepSeek con modo de razonamiento y soporte de imagen y video.

Su relevancia es limitada pero especifica: cubre el nicho de despliegue local en Windows con GPU NVIDIA CUDA 13, chat sin filtros de contenido, API compatible con OpenAI y analisis de imagen y video por fotogramas con marca de tiempo. No esta pensado para servidores Linux ni para cargadores GGUF genericos como llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia DeepSeek V4), con mezcla de formatos nativos MXFP4/Q8_0 y tablas Engram |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la edicion Full usa 6 expertos por token; Faster reduce el numero) |
| Longitud de contexto | 8192 tokens (limite de esta edicion) |
| Tipos de cuantizacion | Formato nativo mixto: MXFP4 en expertos, Q8_0 y otros tensores; no es IQ3 ni Q4_K_M |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF nativo (peso principal) mas dos shards safetensors Engram, vision.bin y dspark.bin |
| Tamano del paquete | 511,6 GB (texto: 502,16 GB; texto+vision: 503,13 GB; texto+draft: 510,66 GB) |
| Modo de razonamiento | Si, con etiquetas think |
| Entrada multimodal | Imagen y video (fotogramas con marca de tiempo), requiere vision/ |
| Motor de inferencia | Strata-T8 0.2.31-t8.1 o compatible (Windows x64) |
| Requisitos minimos | GPU NVIDIA con CUDA 13, driver 580+, 12 GB VRAM, 46 GB RAM, SSD con ~550 GB libres |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos de la familia DeepSeek V4.1 Flash, en su variante 1214, sobre la que se ha aplicado una edicion de pesos "uncensored" por parte de OpenUncensored. El paquete de t8star no cambia la arquitectura: la convierte a un formato nativo para Strata-T8 que combina tensores MXFP4 en los expertos con Q8_0 en otros modulos, y la separa en un peso principal GGUF mas dos tablas Engram en safetensors que el motor necesita para funcionar.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base uso RLHF, DPO u otras tecnicas de alineacion. La variante OpenUncensored elimina o reduce las capas de rechazo del modelo original, pero no se documenta el metodo exacto de edicion. Como innovaciones tecnicas del paquete destaca el uso de DSpark, un modelo borrador de 8,50 GB para decodificacion especulativa opcional, y el analisis de video por fotogramas con marca de tiempo (no es codificacion temporal nativa como en otros modelos).

## Capacidades

- Generacion de texto en chino e ingles con modo de razonamiento activable mediante etiquetas think.
- Razonamiento multi-paso y resolucion de problemas complejos, heredado de la familia DeepSeek V4.
- Generacion de codigo y matematicas (capacidad esperada del modelo base, sin benchmarks publicados en esta informacion).
- Entrada de imagen y video: analisis visual con vision/ y analisis de video mediante fotogramas con marca de tiempo.
- Chat multi-turno con contexto de hasta 8192 tokens.
- API local compatible con OpenAI (Base URL e ID de modelo configurables desde la interfaz de Strata-T8).
- Integracion con ComfyUI mediante nodo dedicado (Comfyui-Strata-T8).
- Modo sin censura: respuestas sin filtros de rechazo, orientado a contenido sensible o restringido.
- Aceleracion opcional con DSpark (decodificacion especulativa) y modo "calidad prioritaria" en GPU SM 8.9 para texto.

## Casos de uso

- Chat local sin filtros en Windows: el paquete esta disenado para ejecutarse en un PC con GPU NVIDIA via Strata-T8, ofreciendo conversaciones multi-turno con contexto de 8192 tokens sin las restricciones de contenido del modelo oficial.
- Asistente de codigo en estaciones de trabajo: al exponer una API compatible con OpenAI, puede conectarse a editores e IDEs que consuman ese protocolo, con el modelo como backend local.
- Analisis de imagenes y documentos escaneados: con vision/ activado, el modelo procesa imagenes junto a texto para tareas de descripcion, extraccion o interpretacion visual.
- Analisis de video por fotogramas: extraccion de fotogramas con marca de tiempo para resumir o describir contenido audiovisual, util en revision de material grabado.
- Flujos creativos en ComfyUI: el nodo Comfyui-Strata-T8 permite integrar el modelo en pipelines de generacion visual como modulo de texto o analisis.
- Prototipado de agentes con API local: la API OpenAI-compatible permite conectar frameworks de agentes sin depender de servicios en la nube.
- Investigacion sobre modelos sin censura: util para estudiar comportamiento de modelos editados y comparar con la version oficial de DeepSeek.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el minimo de arranque es 12 GB, pero el peso principal de 299 GB y las tablas Engram de 101,54 GB cada una implican un uso de memoria y disco muy superior para carga completa.
- GPU recomendadas: NVIDIA con CUDA 13 y driver 580 o superior. El modo "calidad prioritaria" requiere GPU SM 8.9 (por ejemplo, RTX 40xx o superior).
- Cabe en GPU consumer: solo con cuantizacion/offload agresivo; el paquete completo de 511 GB no cabe en una GPU consumer. El minimo de 12 GB VRAM es un umbral de arranque, no de rendimiento fluido.
- RAM del sistema: minimo 46 GB.
- Almacenamiento: SSD rapido con al menos 550 GB libres para el paquete completo; no usar FAT32.
- Opciones de despliegue: exclusivamente Strata-T8 (Windows x64, version 0.2.31-t8.1 o compatible). No verificado en llama.cpp, Ollama, vLLM ni TGI; el autor advierte que no es un GGUF generico.
- Latencia y throughput: no disponibles. El autor indica que DSpark y el modo calidad prioritaria no garantizan aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| OpenUncensored-DeepSeek-V4.1-Flash-1214-native-GGUF (este) | no disponible (MoE) | 8192 | MIT | Strata-T8 (Windows) | Paquete nativo 511 GB, sin censura, vision opcional |
| DeepSeek-V4.1-Flash-1214 (oficial) | no disponible | no disponible en esta info | no disponible | Multiples motores | Modelo base oficial de DeepSeek-AI |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible en esta info | no disponible | Multiples motores | Pesos sin censura de los que deriva este paquete |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un GGUF generico: requiere Strata-T8 y su indice propietario; no funciona en llama.cpp, Ollama u otros cargadores estandar.
- Contexto limitado a 8192 tokens en esta edicion, muy por debajo de lo habitual en modelos de su clase.
- Solo chino e ingles; sin soporte documentado de espanol u otros idiomas.
- Requiere Windows x64 y GPU NVIDIA con CUDA 13; sin soporte Linux documentado.
- El paquete completo ocupa 511,6 GB y exige SSD rapido; la carga inicial y la verificacion SHA-256 generan una lectura intensiva de disco.
- Riesgo de alucinacion y de contenido sensible: el autor advierte explicitamente que las respuestas pueden ser inexactas o incluir material delicado.
- La variante "uncensored" elimina filtros de seguridad; no es adecuada para entornos de produccion con requisitos de moderacion.
- No se puede mezclar con otros indices, tokenizadores, torres de vision o pesos borrador de otras versiones (1017, 1214 oficial u otros GGUF).
- El analisis de video usa fotogramas con marca de tiempo, no codificacion temporal nativa; la transcripcion de audio requiere un modelo ASR externo no incluido.
- No se han publicado benchmarks que respalden el rendimiento.
- Licencia MIT con obligacion de conservar avisos de copyright y licencia de los pesos originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t8star/OpenUncensored-DeepSeek-V4.1-Flash-1214-native-GGUF
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos sin censura de origen: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Strata-T8 (GitHub): https://github.com/T8mars/Strata-T8
- Strata-T8 Releases: https://github.com/T8mars/Strata-T8/releases/tag/v0.2.31-t8.1
- Nodo ComfyUI: https://github.com/T8mars/Comfyui-Strata-T8
- Motor Strata: https://github.com/Niko1221/Strata
- Pagina del autor: https://huggingface.co/t8star
- Documentacion de ajustes DeepSeek: https://github.com/T8mars/Strata-T8/blob/v0.2.31-t8.1/docs/DEEPSEEK-T8.zh-CN.md
- Archivos del repositorio: https://huggingface.co/t8star/OpenUncensored-DeepSeek-V4.1-Flash-1214-native-GGUF/tree/main
