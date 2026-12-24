# rpatel622/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-Q6_K-GGUF

## Resumen

Uni-Merge-Qwen3.5-2B-DomainMix-16in1-Q6_K-GGUF es una cuantizacion en formato GGUF (Q6_K) del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1, un modelo de 2B parametros obtenido mediante tecnicas de fusion de modelos (model merging) a partir de la familia Qwen3.5. Lo publica el usuario rpatel622 en Hugging Face, y el proceso de conversion a GGUF se ha realizado con llama.cpp a traves del espacio GGUF-my-repo de ggml.ai.

El modelo esta orientado a tareas de vision-lenguaje (pipeline image-text-to-text): incluye capacidades de OCR, analisis de documentos, comprension de interfaces graficas (GUI), generacion de SQL, matematicas, razonamiento, dominios medicos, comercio electronico, traduccion y despliegues en entornos embodied-ai. Su tamano de 2B parametros lo hace especialmente interesante para inferencia local en hardware de consumo, y la cuantizacion Q6_K reduce el peso del repositorio a 1,6 GB.

La relevancia actual reside en la combinacion de multimodalidad, fusion de dominios especializados (16 en 1) y un formato listo para ejecutar con llama.cpp/llama-server, lo que facilita prototipado rapido en portatiles y GPUs consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), fusion de modelos (model merging) |
| Parametros totales | 1.942.653.248 (aprox. 1,94B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (GGUF); otros formatos no disponibles |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El checkpoint subyacente es un modelo multimodal de la familia Qwen3.5 con aproximadamente 1,94B de parametros totales. Segun las etiquetas del repositorio, se ha construido mediante Uni-Merge/ModuleFit, una tecnica de fusion de modelos que combina 16 dominios distintos (DomainMix-16in1) en un unico modelo. Los dominios cubiertos incluyen OCR y document parsing, GUI, SQL, matematicas, razonamiento, salud, embodied-ai, comercio electronico y traduccion multilingue.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla la innovacion concreta del metodo Uni-Merge mas alla de las etiquetas y la referencia al articulo arXiv:2612.38977.

## Capacidades

- Generacion de texto y razonamiento conversacional.
- Comprension de imagenes y texto (image-text-to-text): vision-lenguaje, OCR y document parsing.
- Comprension de interfaces graficas (GUI), orientada a agentes que operan interfaces.
- Generacion de SQL.
- Razonamiento matematico.
- Conocimiento especializado en dominios medicos/sanitarios y comercio electronico.
- Capacidades orientadas a embodied-ai.
- Traduccion y manejo multilingue (en, zh y multilingual en sentido amplio).
- Compatibilidad con endpoints e integracion conversacional (tag conversational).
- Soporte de tool calling / function calling: no disponible (no documentado en la informacion).
- Modo thinking explicito: no disponible (no documentado).

## Casos de uso

- Procesamiento de documentos y OCR: el modelo, por su pipeline image-text-to-text, permite extraer texto y estructura de facturas, formularios o capturas, adecuado para pipelines de digitalizacion local sin enviar datos a la nube.
- Analisis de capturas de GUI para agentes de automatizacion: con la capacidad GUI, puede interpretar pantallas y asistir en tareas de RPA o testing de interfaz en entornos locales.
- Generacion de consultas SQL en asistentes de datos: la fusion de dominios incluye SQL, por lo que puede traducir preguntas en linguaje natural a consultas para herramientas de BI o back-office.
- Asistente multilingue de atencion al cliente: soporte en y zh y multilingue, con 2B parametros para desplegar en servidores modestos; adecuado para respuestas en varios idiomas.
- Triage de informacion sanitaria: dominio medico/healthcare etiquetado, util para primera clasificacion de sintomas o resumen de notas clinicamente relevantes siempre con supervision profesional.
- Comercio electronico: generacion de descripciones de producto, clasificacion de fichas y traduccion de catalogos aprovechando el dominio ecommerce y multilingue.
- Prototipado de modelos de vision-lenguaje en portatil: al estar en GGUF Q6_K (1,6 GB), permite probar capacidades VLM en equipos consumer con llama.cpp.
- Traduccion de contenidos: traduccion en-zh y multilingue en pipelines de localizacion de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q6_K: en torno a 2-3 GB de VRAM/ram dependiendo de la longitud de contexto y del componente de vision (estimacion basada en 1,94B parametros y peso GGUF de ~1,6 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 6-8 GB o superior, RTX 4090) es suficiente; en entornos server tambien A10G, L4, A100 y H100 quedan sobrados.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 4 GB o mas; con llama.cpp puede ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server documentados en la model card), compatible con el ecosistema GGUF; vLLM, TGI y Ollama no estan documentados en la informacion, aunque el formato GGUF encaja con Ollama.
- Latencia y throughput estimados: no disponible (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 (GGUF Q6_K) | 1,94B | no disponible | texto + imagen | apache-2.0 | Hugging Face (GGUF) |
| Modelo base inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | 1,94B | no disponible | texto + imagen | apache-2.0 | Hugging Face |
| Qwen3.5 2B (familia) | ~2B | no disponible | texto + imagen | apache-2.0 (segun familia) | Hugging Face |
| Otros VLM 2B GGUF de la comunidad | ~2B | no disponible | texto + imagen | variable | Hugging Face |

Rendimiento comparado: no disponible (no hay benchmarks publicados en la informacion).

## Limitaciones y advertencias

- Al ser un modelo de fusion (merge) de 16 dominios, el rendimiento puede degradarse en tareas fuera de esos dominios o sufrir interferencias entre especializaciones.
- Riesgo de alucinacion tipico de modelos de 2B, especialmente en tareas de razonamiento complejo, matematicas y datos medicos.
- La model card no documenta la longitud de contexto, por lo que no se garantizan ventanas largas; llama-server se lanza con -c 2048 en el ejemplo, indicativo de un contexto modesto practico.
- Idiomas oficialmente declarados: en, zh; el soporte real de otros idiomas es incierto pese a la etiqueta "multilingual".
- En dominios medicos/sanitarios no debe usarse como sustituto de criterio clinico profesional.
- Licencia apache-2.0: permite uso comercial y modificacion, pero conviene verificar la licencia del modelo base (inclusionAI/Qwen3.5) para obligaciones adicionales.
- El repositorio es una cuantizacion de terceros (rpatel622), no la publicacion oficial del autor original; sin garantias de mantenimiento (0 descargas, 0 likes en el momento de la consulta).
- La cuantizacion Q6_K puede introducir pequenas perdidas de calidad frente a los pesos originales en BF16/FP16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rpatel622/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-Q6_K-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Espacio de conversion GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Referencia arXiv citada en tags: arXiv:2612.38977 (no verificable en la informacion proporcionada)
