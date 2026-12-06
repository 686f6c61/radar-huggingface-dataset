# ryzrAI/Iris_9B

## Resumen

Iris 9B es un modelo de lenguaje denso desarrollado por Virtual Eyes (publicado en Hugging Face bajo la cuenta ryzrAI) y especializado en ciberseguridad, con un enfoque declarado en flujos de trabajo agénticos de largo horizonte. Se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, e incluye además un proyector multimodal en BF16, lo que sugiere capacidad de procesamiento de imágenes junto con texto. El modelo cuenta con 9.197.093.888 parámetros totales (aproximadamente 9,2 mil millones) y una ventana de contexto nativa de 262.144 tokens, cifra notable para su tamaño.

La arquitectura declarada es Qwen 3.5, de tipo denso, con 33 capas. La combinación de un contexto de 256K tokens, un proyector multimodal y una orientación explícita a tareas de seguridad y agentes lo sitúan en un nicho concreto: automatización de análisis de seguridad, triaje de incidentes y razonamiento multi-paso sobre grandes volúmenes de evidencia (logs, trazas, código). El repositorio ocupa 6,7 GB, coherente con una cuantización Q4_K_M del modelo base más el proyector.

El modelo se publicó el 24 de noviembre de 2026 y se actualizó al día siguiente. En el momento de redactar esta ficha acumula 94 descargas y ningún "like", y la model card no especifica licencia, idiomas ni pipeline. La información disponible es escasa fuera de la propia model card, por lo que muchos apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 (transformer denso) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Iris-9B-Q4_K_M.gguf`, `mmproj-Iris-9B-BF16.gguf`) |
| Capas | 33 |
| Tamano del repositorio | 6,7 GB |
| Desarrollador | Virtual Eyes (cuenta HF: ryzrAI) |
| Fecha de publicacion | 2026-11-24 |

## Arquitectura y entrenamiento

Iris 9B es un transformer denso de 33 capas basado en la arquitectura Qwen 3.5, con 9,2 mil millones de parametros y una ventana de contexto nativa de 262.144 tokens. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se especifica la innovacion concreta que permite el contexto de 256K (atencion lineal, RoPE escalado u otra), mas alla de que la configuracion recomendada activa Flash Attention y cuantiza la cache KV a q8_0.

El modelo se distribuye con un proyector multimodal en BF16 (`mmproj-Iris-9B-BF16.gguf`), lo que indica que el modelo base incorpora o admite entrada de imagenes ademas de texto. La model card menciona que para uso multimodal debe consultarse la opcion `--mmproj` de la build de llama.cpp empleada. La especializacion declarada en ciberseguridad y flujos agenticos de largo horizonte sugiere un ajuste fino orientado a tareas de seguridad, aunque no se aportan detalles sobre el corpus de especializacion.

## Capacidades

- Generacion de texto conversacional multi-turno, con decodificacion greedy (`temperature: 0.0`) como configuracion probada por el autor.
- Razonamiento multi-paso orientado a flujos agenticos de largo horizonte, segun la descripcion del autor.
- Especializacion declarada en ciberseguridad (analisis, triaje, asistencia en tareas de seguridad).
- Procesamiento multimodal texto-imagen mediante el proyector BF16 incluido en el repositorio.
- Servido mediante API compatible con OpenAI (`POST /v1/chat/completions`) a traves de `llama-server`.
- Soporte de plantillas de chat Jinja (`--jinja`) y endpoint de metricas Prometheus (`/metrics`) y de salud (`/health`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Triaje de alertas de seguridad: el modelo puede procesar ventanas de hasta 262.144 tokens para correlacionar logs, trazas y eventos de un incidente en una sola pasada, reduciendo la perdida de contexto entre fragmentos.
- Analisis de codigo en busca de vulnerabilidades: con 9,2 B de parametros y contexto largo, puede revisar modulos completos o diffs extensos y razonar sobre flujos de datos entre funciones.
- Asistente agéntico de respuesta a incidentes: su orientacion a workflows de largo horizonte permite encadenar pasos (recoleccion de evidencia, hipotesis, verificacion) manteniendo el estado en el contexto.
- Analisis de documentos tecnicos y politicas de seguridad: el proyector multimodal permite extraer informacion de capturas de paneles, diagramas de red o interfaces de herramientas de seguridad junto con texto.
- Servicio local de asistencia conversacional con privacidad: al ejecutarse con llama.cpp en local y servir una API compatible con OpenAI, encaja en entornos donde los datos no pueden salir de la infraestructura.
- Automatizacion de tareas de SOC en laboratorio: integracion con `llama-server` y su endpoint `/metrics` para monitorizar latencia y salud en pipelines de evaluacion o demos internas.
- Generacion de informes tecnicos a partir de evidencia larga: la ventana de 256K permite resumir y estructurar hallazgos de auditorias sin truncar el material de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente describe los parametros de inferencia probados (contexto 262.144, `gpu-layers 999`, Flash Attention activado, cache KV en q8_0, `temperature 0.0`, `max_tokens 1024`) con la build `llama.cpp-upstream-20261114`, sin reportar puntuaciones en MMLU, HumanEval, GSM8K ni otras pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 6,7 GB junto con el proyector BF16; a ello hay que sumar la cache KV. Con contexto completo de 262.144 tokens y cache KV cuantizada a q8_0, el consumo de memoria de la cache es elevado y puede superar con creces el de los pesos; para contextos completos se recomienda GPU con 24 GB o mas, y para contextos moderados (8K-32K) puede bastar con 12-16 GB.
- GPU recomendadas: para contexto largo completo, A100 (40/80 GB) o H100; para contextos moderados, RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en GPU de consumo: si, en tarjetas con 12-24 GB de VRAM, siempre que se reduzca el contexto o se ajuste la cuantizacion de la cache KV.
- Opciones de despliegue: llama.cpp (`llama-server`) es la via documentada por el autor; tambien Ollama u otros frontends compatibles con GGUF. vLLM y TGI no estan documentados para este repositorio en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo confirma que la configuracion indicada fue probada con `llama-server`, sin cifras de rendimiento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas (licencia, idiomas) que permitan una comparacion rigurosa. A continuacion se ofrece una comparacion estructural limitada con alternativas densas de tamano similar en formato GGUF, marcando como no disponible lo que no se conoce.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Iris 9B | 9,2 B | 262.144 | no disponible | GGUF | Especializado en ciberseguridad y agentes; proyector multimodal |
| Qwen 2.5 7B Instruct | ~7,6 B | 131.072 | Apache 2.0 (segun publicacion original de Qwen) | safetensors, GGUF | Base generalista ampliamente desplegada |
| Llama 3.1 8B Instruct | ~8 B | 131.072 | Llama 3.1 Community License | safetensors, GGUF | Base generalista con tool calling documentado |
| Mistral 7B Instruct | ~7,2 B | 32.768 | Apache 2.0 | safetensors, GGUF | Base generalista ligera |

La comparacion de rendimiento real no esta disponible: no hay benchmarks publicados de Iris 9B que permitan contrastarlo con estas alternativas.

## Limitaciones y advertencias

- La model card no especifica licencia, lo que impide confirmar si el uso comercial esta permitido; debe consultarse al autor antes de cualquier despliegue en produccion.
- No se documentan los idiomas soportados; el comportamiento multilingue es desconocido y no debe asumirse.
- No hay benchmarks publicados ni evaluaciones independientes; el rendimiento real en tareas de ciberseguridad o agenticas no esta verificado.
- La especializacion en ciberseguridad implica un riesgo elevado de respuestas plausibles pero incorrectas en un dominio donde los errores tienen consecuencias graves; requiere validacion humana.
- Riesgo de alucinacion inherente a modelos de 9 B, especialmente con contexto muy largo donde la informacion relevante puede quedar diluida.
- El contexto nativo de 262.144 tokens exige una gestion cuidadosa de la cache KV; sin cuantizacion y GPU suficiente, el consumo de memoria puede hacer inviable el despliegue.
- El modelo se distribuye solo en GGUF Q4_K_M; no hay pesos en safetensors ni otras cuantizaciones publicadas en el repositorio, lo que limita el ajuste fino y la evaluacion de precision completa.
- La fecha de publicacion (noviembre de 2026) y el escaso historial (94 descargas, 0 likes) indican que es un modelo muy reciente y sin validacion comunitaria.
- No se documenta soporte de tool calling ni de modo de razonamiento explicito; no deben asumirse capacidades agenticas mas alla de lo declarado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryzrAI/Iris_9B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
