# Xinfer/Qwen3.8-27B-5080-Xinfer

## Resumen

Qwen3.8-27B-5080-Xinfer es un artefacto pre-cuantizado y empaquetado en formato nativo `.xinfer` v1 del modelo multimodal Qwen/Qwen3.8-27B, desarrollado por el usuario Xinfer. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión optimizada del modelo base de Qwen para que quepa y funcione con holgura en una única GPU consumer de 16 GB, concretamente la NVIDIA RTX 5080 (arquitectura Blackwell, `sm_120`). El paquete incluye los pesos de texto, visión y decodificación especulativa MTP (multi-token prediction), y emplea una receta mixta de cuantización Q3/Q4/Q5/Q8 con particiones emparejadas para kernels CUDA K128.

El objetivo del artefacto es resolver el problema clásico de desplegar un modelo denso de 27 000 millones de parámetros en hardware de consumo: mediante la cuantización mixta y el empaquetado en shards de menos de 4 GB, el modelo completo ocupa 14,24 GB (13,26 GiB), lo que permite cargarlo en una RTX 5080 junto con una caché KV NVFP4 de hasta aproximadamente 100 000 tokens. El runtime necesario es Xinfer (construido sobre Neroued/ninfer), disponible para Windows 11 x64, con soporte de servidor compatible con la API de OpenAI.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: artefactos de inferencia listos para usar que abstraen la complejidad de la cuantización y el empaquetado, a cambio de atarse a un runtime y una plataforma concretos. La licencia Apache-2.0 se hereda del modelo base Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión) con cabezas MTP para decodificación especulativa; detalles internos del modelo base no disponibles |
| Parametros totales | 27 000 millones (heredados del modelo base Qwen3.8-27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 65 536 tokens configurados (`--max-context 65536`); caché KV NVFP4 de hasta ~100K tokens según la model card |
| Tipos de cuantizacion | Mixta Q3/Q4/Q5/Q8 (receta `qwen3_8_27b_5080`), caché KV en NVFP4, estado lineal en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xinfer` v1 (shards de menos de 4 GB, empaquetado con `xinfer-pack.exe`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto no incluye información sobre el entrenamiento del modelo base; los datos de arquitectura y composición del dataset de Qwen/Qwen3.8-27B no están disponibles en la información proporcionada. Lo que sí se detalla es la receta de conversión: cuantización mixta por capas con precisiones Q3, Q4, Q5 y Q8, particiones emparejadas ("paired splits") diseñadas para los kernels CUDA K128, y empaquetado en tres shards DS14 Zstd más un cuarto shard parcial, sumando 14 235 770 880 bytes.

La innovación técnica destacable es la inclusión de pesos MTP (multi-token prediction) para decodificación especulativa con `--draft-tokens 3`, que acelera la generación al proponer varios tokens por paso y verificarlos en paralelo. Además, el runtime soporta CUDA Graphs, reutilización de prefijo (`--prefix-reuse`), alojamiento de embeddings en memoria anfitriona fijada (`--embedding-host`, ~797 MiB) y caché KV en NVFP4, todo orientado a maximizar el contexto y el throughput dentro de los 16 GB de VRAM.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.8-27B.
- Procesamiento multimodal imagen-texto: el paquete incluye componentes de visión y se activa con `--vision` en el runtime.
- Decodificación especulativa MTP: hasta 3 tokens borrador por paso (`--spec mtp --draft-tokens 3`).
- Servidor compatible con la API de OpenAI mediante `xinfer-serve.exe`, lo que facilita la integración con clientes existentes.
- Reutilización de prefijo para conversaciones multi-turno y prompts repetidos.
- Soporte de contexto largo: hasta 65 536 tokens configurados, con caché KV NVFP4 de hasta ~100K tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y razonamiento multi-paso en agentes: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local multimodal en estación de trabajo: con una RTX 5080 de 16 GB, el modelo cabe completo y permite procesar imágenes junto con texto (capturas, diagramas, documentos escaneados) sin depender de la nube, gracias a los componentes de visión incluidos en el paquete.
- Servidor de inferencia compatible con OpenAI para desarrollo de aplicaciones: `xinfer-serve.exe` expone un endpoint en `127.0.0.1:8080` que cualquier cliente compatible con la API de OpenAI puede consumir, lo que simplifica prototipar chatbots o pipelines sin reescribir código.
- Análisis de documentos largos: con 65 536 tokens de contexto y reutilización de prefijo, resulta adecuado para resumir contratos, informes técnicos o hilos de correo extensos manteniendo el contexto entre turnos.
- Generación asistida de código en local: un modelo denso de 27B con contexto amplio puede emplearse como copiloto en el IDE mediante el servidor local, evitando enviar código propietario a servicios externos.
- Investigación y experimentación con cuantización mixta: el artefacto sirve como caso de estudio reproducible de cómo una receta Q3/Q4/Q5/Q8 afecta a la calidad y al uso de VRAM en un modelo de 27B, útil para quienes evalúan trade-offs de cuantización.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en hardware local con Windows 11 y un runtime de código abierto, encaja en escenarios donde los datos no pueden salir de la máquina.
- Pruebas de decodificación especulativa: la inclusión de pesos MTP permite medir el impacto de `--draft-tokens 3` en latencia y throughput sobre hardware Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16 GB (RTX 5080, `sm_120`); el paquete ocupa 14,24 GB / 13,26 GiB, dejando margen para caché KV NVFP4 y headroom de 256 MiB.
- GPU recomendadas: NVIDIA RTX 5080 (Blackwell, 16 GB) es el objetivo declarado; no se garantiza compatibilidad con otras GPU en la información proporcionada.
- ¿Cabe en GPU consumer? Sí, específicamente en la RTX 5080 de 16 GB. Para otras consumer GPU (RTX 4090, 4080, etc.) no hay datos de compatibilidad.
- RAM del sistema: 16 GB o más, con ~797 MiB de embeddings fijados en host si se activa `--embedding-host`.
- Almacenamiento: ~14,3 GB libres.
- Sistema operativo y runtime: Windows 11 x64 con Xinfer (`xinfer.exe`, `xinfer-serve.exe` o `xinfer-swap.exe`). No se menciona soporte para Linux.
- Opciones de despliegue: Xinfer (CLI y servidor compatible con OpenAI). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-27B-5080-Xinfer | 27B (denso) | 65 536 config. (~100K KV NVFP4) | `.xinfer` v1 | Apache-2.0 | RTX 5080 16 GB |
| Qwen/Qwen3.8-27B (base) | 27B (denso) | No disponible | Safetensors (presumible) | Apache-2.0 | GPU de mayor VRAM |
| Alternativas GGUF de 27B | 27B (denso) | Depende del runtime | GGUF | Según modelo base | GPU consumer con llama.cpp |

No se dispone de datos de rendimiento comparado con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está atado al runtime Xinfer y a la plataforma Windows 11 x64; no es portable a otros motores de inferencia sin reconversión.
- La compatibilidad declarada se limita a la RTX 5080 (Blackwell `sm_120`); su uso en otras GPU no está documentado y podría fallar.
- La cuantización mixta Q3/Q4/Q5/Q8 puede degradar la calidad respecto al modelo base en tareas sensibles a la precisión numérica (matemáticas, código, razonamiento profundo); no se aportan métricas de degradación.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de funcionamiento ni validación independiente.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos conocidos del modelo base: no disponibles.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Aunque la licencia es Apache-2.0, conviene revisar los términos del modelo base Qwen3.8-27B y del runtime Xinfer para uso comercial.
- El uso de `--embedding-host` requiere memoria anfitriona fijada adicional (~797 MiB) y puede afectar a la latencia si el bus PCIe es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xinfer/Qwen3.8-27B-5080-Xinfer
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime Xinfer: https://github.com/Judge-M/Xinfer
- Proyecto ninfer (base del runtime): https://github.com/Neroued/ninfer
