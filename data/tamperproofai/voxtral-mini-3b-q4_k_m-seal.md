# tamperproofai/Voxtral-Mini-3B-Q4_K_M-seal

## Resumen

Voxtral-Mini-3B-Q4_K_M-seal es un paquete cifrado en formato `SEALPKG1` creado por el usuario tamperproofai a partir del modelo base `mistralai/Voxtral-Mini-3B-2507`, un modelo de lenguaje de audio y voz de 3.000 millones de parámetros desarrollado por Mistral AI. El paquete se compila desde la versión GGUF Q4_K_M publicada por ggml-org (2.403,10 MiB, SHA-256 `8e1a9f4ed358988f43d3a29eb5baf929bbfee20bdb0ca3152fea7f680571c4e7`) y se distribuye con la librería `mlx` como formato de carga.

El modelo resuelve tareas de reconocimiento automático del habla (pipeline `automatic-speech-recognition`) y de comprensión de audio en local, añadiendo una capa de protección de integridad de los pesos mediante cifrado y verificación tipo "tamperproof". Su relevancia radica en que permite desplegar un modelo de audio de 3B en entornos locales con control de integridad de los artefactos, algo poco habitual en los repositorios públicos de modelos ASR.

La ficha se centra en el paquete publicado; los datos de arquitectura y entrenamiento del modelo subyacente se indican como no disponibles cuando no aparecen en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: mistralai/Voxtral-Mini-3B-2507) |
| Parametros totales | 3B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF cifrado en contenedor SEALPKG1 (2403.10 MiB); libreria mlx |
| Modelo base | mistralai/Voxtral-Mini-3B-2507 |
| Tarea (pipeline) | automatic-speech-recognition |
| Tamaño del repositorio | 2.5 GB |
| Checksum del GGUF origen | SHA-256 8e1a9f4ed358988f43d3a29eb5baf929bbfee20bdb0ca3152fea7f680571c4e7 |
| Fecha de creacion | 2026-12-29 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación (RLHF, DPO) en la información proporcionada. El paquete deriva de `mistralai/Voxtral-Mini-3B-2507`, un modelo de audio y lenguaje de 3.000 millones de parámetros de Mistral AI, y se compila a partir del GGUF Q4_K_M de ggml-org, lo que implica una cuantización de 4 bits con el esquema K-quants Mixto (Q4_K_M).

La innovación técnica diferencial del paquete es el formato `SEALPKG1`: un contenedor cifrado con verificación de integridad ("seal" / "tamperproof") que envuelve los pesos GGUF. El paquete se sirve mediante el comando `seal serve` sobre el puerto 11434, compatible con el puerto por defecto de Ollama, lo que sugiere una capa de servicio local que expone el modelo cifrado a clientes habituales de inferencia local.

## Capacidades

- Reconocimiento automático del habla (ASR) en local, según el pipeline declarado.
- Comprensión de audio y voz como modelo de lenguaje multimodal de audio (herencia del modelo base Voxtral-Mini-3B-2507).
- Generación de texto y razonamiento sobre contenido de audio, en la medida en que lo permita el modelo base.
- Inferencia local mediante el servidor `seal serve` en el puerto 11434.
- Ejecución de pesos cifrados con verificación de integridad del artefacto.
- Compatibilidad declarada con el ecosistema Ollama (tag `ollama`) y con la librería `mlx`.
- Soporte de tool calling, agentes, modo thinking o visión: no disponible en la información proporcionada.

## Casos de uso

- Transcripción local de reuniones y llamadas: el paquete permite ejecutar un modelo ASR de 3B en la máquina del usuario sin enviar audio a servicios externos, con verificación de integridad de los pesos antes de servir.
- Subtitulado de vídeo y audio en pipelines de edición: se puede desplegar `seal serve` en un servidor interno y consumir la API local desde herramientas de postproducción para generar transcripciones sincronizadas.
- Procesamiento de audio confidencial en entornos regulados: el cifrado SEALPKG1 y la comprobación de integridad facilitan la distribución controlada de pesos en equipos de trabajo con requisitos de cadena de custodia.
- Asistentes de voz en local para aplicaciones de escritorio: el modelo se integra en clientes compatibles con Ollama apuntando al puerto 11434, lo que simplifica la integración con interfaces de chat de voz.
- Análisis de grabaciones en entornos sin conectividad: al ser un paquete GGUF cuantizado de 2.5 GB, puede transportarse en medios extraíbles y ejecutarse en equipos aislados.
- Evaluación y auditoría de modelos: el hash SHA-256 documentado del GGUF origen permite reproducir y verificar la correspondencia entre el paquete cifrado y el artefacto público de ggml-org.
- Prototipado de aplicaciones de comprensión de audio en Apple Silicon: la librería `mlx` indica soporte para el stack de aceleración de Apple, útil para desarrollo local en Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este paquete ni para el modelo base en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para el archivo cuantizado Q4_K_M de 2.403,10 MiB, más overhead de contexto y del servidor `seal`.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo cabe en GPUs de consumo con 8 GB o más (por ejemplo, RTX 3060/4060/4090) y en aceleradores de Apple Silicon vía MLX.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM libre, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: `seal serve --seal-file hf://tamperproofai/Voxtral-Mini-3B-Q4_K_M-seal --port 11434`; compatibilidad declarada con Ollama y con la librería `mlx`; vLLM, llama.cpp o TGI no se mencionan para este paquete cifrado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tamperproofai/Voxtral-Mini-3B-Q4_K_M-seal | 3B | no disponible | GGUF cifrado SEALPKG1 | apache-2.0 | Repositorio HF; 0 descargas |
| mistralai/Voxtral-Mini-3B-2507 | 3B | no disponible | no disponible | apache-2.0 | Repositorio HF oficial de Mistral AI |
| ggml-org/Voxtral-Mini-3B-2507-GGUF (Q4_K_M) | 3B | no disponible | GGUF sin cifrar | apache-2.0 | Repositorio HF de ggml-org |

El paquete `seal` aporta cifrado e integridad respecto al GGUF estándar de ggml-org, que es la fuente directa de la compilación. Frente al modelo base de Mistral AI, no se aportan mejoras de calidad ni de contexto; la diferencia es de empaquetado y distribución.

## Limitaciones y advertencias

- El modelo base es de 3B parámetros en cuantización Q4_K_M; cabe esperar una pérdida de precisión frente a pesos en punto flotante, mayor en tareas de transcripción con ruido o acentos marcados.
- No se especifican idiomas soportados, por lo que el rendimiento en castellano u otras lenguas no puede garantizarse.
- No se documenta la longitud de contexto, lo que impide planificar transcripciones de audio largo sin segmentación previa.
- Riesgo de alucinación inherente a los modelos de lenguaje aplicados a audio: pueden generarse transcripciones plausibles pero incorrectas en pasajes ininteligibles.
- Licencia apache-2.0 en el paquete, pero conviene verificar las condiciones del modelo base de Mistral AI antes de uso comercial en producción.
- El cifrado SEALPKG1 exige la herramienta `seal` para servir el modelo; no es un GGUF directamente consumible por llama.cpp u Ollama sin pasar por ese servidor.
- El repositorio tiene 0 descargas y 0 likes y se creó el 2026-12-29: es un artefacto reciente y sin validación comunitaria.
- No se publican benchmarks ni comparativas de rendimiento que respalden la calidad de la transcripción.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/tamperproofai/Voxtral-Mini-3B-Q4_K_M-seal
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-3B-2507
- GGUF origen: https://huggingface.co/ggml-org/Voxtral-Mini-3B-2507-GGUF
