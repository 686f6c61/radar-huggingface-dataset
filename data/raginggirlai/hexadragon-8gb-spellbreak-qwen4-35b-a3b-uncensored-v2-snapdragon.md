# RagingGirlAI/HexaDragon-8GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon

## Resumen

HexaDragon-8GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon es una cuantizacion extrema del modelo Spellbreak-Qwen4-35B-A3B-uncensored-v2, un modelo MoE (mezcla de expertos) de Qwen4 con 35 000 millones de parametros totales y 3 000 millones activos, publicado por RagingGirlAI. Su objetivo es ejecutar un modelo de ese tamano en equipos Snapdragon X con solo 8 GB de memoria, incluyendo el uso combinado de CPU y NPU (Hexagon).

La ficha corresponde a un repositorio concreto orientado a dispositivos Snapdragon con Linux ARM64. El autor incluye su propio motor de inferencia (`engine-omarchy-v1`, HexaDragon-8GB v1.1) y un formato de pesos propio `.hd16` que no es compatible con llama.cpp. La cuantizacion se genero con una receta de auto-mejora recursiva (RSI) procedente de la variante Chiseled del mismo modelo base.

Es relevante porque demuestra una via para llevar modelos MoE de ~20 000 millones de parametros reales a hardware de borde con memoria muy limitada, delegando los expertos enrutados y una tabla de n-gramas a almacenamiento SSD. La variante es "uncensored/abliterated", es decir, sin salvaguardas de contenido, bajo licencia Apache 2.0 y solo en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo Qwen4, con Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 20.480.458.752 segun metadatos del Hub; ~35B segun nombre del modelo (35B-A3B) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `.hd16` (formato propietario del motor HexaDragon) y GGUF asociados (tabla de n-gramas IQ4_NL, proyector Q8_0, draft model de ~1 bit) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hd16` (principal), GGUF (componentes auxiliares) |
| Tamano del repo | 26.1 GB |
| Modelo base | spellbreak/Qwen4-35B-A3B-uncensored (relacion: quantized) |
| Pipeline | image-text-to-text |
| Hardware objetivo | Qualcomm Snapdragon X (ARM64, Linux), NPU Hexagon + CPU |
| Motor de inferencia | HexaDragon-8GB v1.1 (`engine-omarchy-v1`), propio, propietario/ributable en Rust |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE de variantes A3B, con expertos enrutados y un presupuesto de activacion de aproximadamente 3000 millones de parametros por token. Sobre esa base se anade Multi-Token Prediction (MTP) y un modelo borrador (*draft model*) de ~1 bit (0.4 GB) para acelerar la generacion mediante decodificacion especulativa dentro del motor HexaDragon. Incluye asimismo un proyector de vision (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`, 0.6 GB) que aporta capacidades image-text-to-text.

El proceso de cuantizacion es el destacable: se genero con una receta llamada RSI (recursive self-improvement) obtenida de la variante `HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon`, concretamente del build `RSI8-52`. En ese esquema, un agente de IA construye una version, la evalua, aprende y construye la siguiente. Los pesos de este checkpoint provienen directamente del original 8-bit de Spellbreak; solo la tabla de n-gramas y el proyector de vision se heredan del modelo base. No se aportan datos de entrenamiento (tokens, composicion del dataset, presencia de RLHF/DPO), por lo que esos detalles quedan como no disponibles. La etiqueta "abliterated/uncensored" indica que se ha eliminado el comportamiento de rechazo del modelo base, sin que la model card detalle la metodologia.

## Capacidades

- Generacion de texto en ingles con calidad de modelo de ~35B de parametros totales y ~3B activos.
- Procesamiento multimodal imagen-texto mediante el proyector de vision incluido (pipeline `image-text-to-text`).
- Decodificacion especulativa nativa con modelo borrador MTP de ~1 bit para aumentar throughput.
- Inferencia en dispositivo (on-device) en Snapdragon X con 8 GB de RAM, combinando CPU y NPU Hexagon.
- Apoyo a arquitectura de memoria bajo demanda: expertos enrutados y tabla de n-gramas residentes en SSD, leidos a peticion.
- Modo sin censura: no aplica salvaguardas de contenido; respuestas sin rechazos preconfigurados.
- Soporte de tool calling y agentes: no disponible (no documentado en la informacion proporcionada).
- Capacidades multilingues: solo ingles.
- Modo thinking: no disponible.

## Casos de uso

- Asistente local en portatiles Snapdragon X con 8 GB: ejecuta un modelo de calidad ~35B desplazando expertos a SSD y usando NPU Hexagon, permitiendo chat privado sin conexion.
- Analisis de imagenes en dispositivo: el proyector de vision permite describir capturas, diagramas o fotos a partir de una entrada imagen-texto sin enviar datos a la nube.
- Busqueda y resumen sobre corpus en ingles con latencia contenida: el modelo borrador MTP reduce el coste por token en tareas de generacion larga.
- Generacion de texto sin filtros en entornos de investigacion: util para estudios sobre comportamiento de modelos "abliterated" y comparativas de seguridad.
- Prototipado de agentes locales: permitiria integrarse en flujos de codigo en un dispositivo ARM64 Linux, aunque la model card no documenta tool calling de forma explicita.
- Uso educativo y de experimentacion con cuantizacion extrema: caso replicable para investigar tecnicas de offload a SSD y RSI aplicadas a MoE.
- Despliegue de chatbots personales en ingles bajo licencia Apache 2.0: sin restricciones comerciales conocidas, aunque con las advertencias de seguridad de un modelo sin censura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las mediciones completas se realizaron con la variante Chiseled y con el motor HexaDragon propio, pero no incluye tablas de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- RAM: 8 GB como minimo (variante presente); el autor ofrece tambien versiones de 16 GB y 32 GB en la misma cuenta de Hugging Face.
- Almacenamiento: 26.1 GB de descarga, con la tabla de n-gramas (11.5 GB) y los expertos enrutados residiendo en SSD, no en RAM.
- GPU: no aplica; el diseno es para Snapdragon X con CPU + NPU Hexagon.
- Cabe en hardware de consumo: si, en dispositivos Snapdragon X de 8 GB; no se documenta soporte para GPUs NVIDIA/AMD ni para Apple Silicon.
- Opciones de despliegue: motor propio HexaDragon-8GB v1.1 incluido en `engine-omarchy-v1` (Rust, Linux/Omarchy). No es GGUF de llama.cpp y no sirve para vLLM, Ollama ni TGI de forma directa.
- Portabilidad: el autor pide en la pestana Community ayuda para portar el motor a Windows.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| HexaDragon-8GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon | ~35B / ~3B (20 480 458 752 segun Hub) | no disponible | Apache 2.0 | Snapdragon X 8 GB (Linux) |
| Spellbreak-Qwen4-35B-A3B-uncensored (base) | ~35B / ~3B | no disponible | no disponible | GPU/servidor tipico |
| HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon | ~35B / ~3B | no disponible | Apache 2.0 | Snapdragon X 16 GB |
| HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon | ~35B / ~3B | no disponible | no disponible | Snapdragon X 8 GB |

## Limitaciones y advertencias

- Modelo "uncensored" sin salvaguardas: la propia model card advierte que las respuestas pueden ser incorrectas, ofensivas o daninas.
- Solo ingles: no hay soporte documentado de castellano ni otros idiomas.
- Formato `.hd16` propietario: no es interoperable con llama.cpp ni con los motores habituales (vLLM, Ollama, TGI).
- Motor propietario incluido (`engine-omarchy-v1`) pero sin port a Windows; la model card indica que este motor "no se recomienda para produccion".
- Necesita SSD rapido para la tabla de n-gramas y los expertos enrutados: el rendimiento dependeria de la velocidad de lectura del disco.
- Riesgo de alucinacion propio del modelo de ~35B activando ~3B por token, agravado por la cuantizacion agresiva.
- No se detallan datos de entrenamiento, sesgos conocidos ni metodologia de ablacion.
- Repo con 0 descargas y 0 likes en el momento de esta ficha: proyecto muy reciente y sin validacion de la comunidad.
- Relacion de parametros: el nombre indica 35B-A3B, pero los metadatos del Hub reportan 20 480 458 752 parametros; conviene verificar la discrepancia.
- La licencia Apache 2.0 permite uso comercial sin restriccion expresa conocida, pero el autor pide respetar los creditos de NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon
- Modelo base: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Variante Chiseled (fuente de la receta RSI): https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Variante 16 GB: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon
- Cuenta del autor: https://huggingface.co/RagingGirlAI
- Motor alternativo ToRc: https://github.com/Rendeverance/ToRc
- Omarchy (Linux ARM64 referenciado): https://omarchy.org
- Carpeta del motor incluido: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/tree/main/engine-omarchy-v1
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/blob/main/LICENSE
- Creditos: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/blob/main/NOTICE
- Discusiones de la community (port a Windows): https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Spellbreak-Qwen4-35B-A3B-uncensored-v2-Snapdragon/discussions
