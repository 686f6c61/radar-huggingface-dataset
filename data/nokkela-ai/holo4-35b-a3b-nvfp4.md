# nokkela-ai/Holo4-35B-A3B-NVFP4

## Resumen

Holo4-35B-A3B-NVFP4 es la variante cuantizada en NVFP4 del modelo de visión-lenguaje Holo4-35B-A3B de H Company, orientado específicamente a tareas de "computer use" y automatización de agentes. Está construido sobre la arquitectura MoE Qwen3.6-35B-A3B y se distribuye como una réplica independiente ("fork") publicada por nokkela-ai en Hugging Face bajo licencia Apache 2.0.

El modelo procesa capturas de pantalla y resultados de herramientas para emitir acciones ejecutables (clics, escritura, código, llamadas a herramientas), pensado para funcionar junto al harness hai-agents. Su ventana de contexto configurada alcanza los 262.144 tokens, lo que permite mantener trayectorias largas de agente con historial de pantalla y resultados intermedios.

La relevancia de esta ficha radica en que ofrece una versión de 4 bits (NVFP4) del modelo, con un repositorio de 22,5 GB y aproximadamente 18.938 millones de parámetros almacenados en los metadatos del Hub, lo que reduce los requisitos de memoria frente a las variantes BF16 o FP8 del mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.6 MoE (mixture of experts) |
| Parametros totales | 35B (según nomenclatura del modelo); 18.938.140.036 parámetros en los pesos del Hub |
| Parametros activos | 3B (según nomenclatura "A3B"); no disponible el desglose exacto |
| Longitud de contexto | 262.144 tokens (máximo en configuración) |
| Tipos de cuantizacion | NVFP4 (4 bits), formato compressed-tensors de 8 bits según etiquetas del Hub |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo mixture of experts (MoE) heredada de Qwen3.6-35B-A3B, con 35B parámetros totales y aproximadamente 3B activos por token. El checkpoint se distribuye en formato NVFP4 (cuantización de 4 bits con safetensors y compressed-tensors), lo que reduce el tamaño en disco a 22,5 GB. La ventana de contexto máxima en configuración es de 262.144 tokens.

Holo4 está desarrollado por H Company como un modelo de visión-lenguaje especializado en computer use, obtenido a partir del modelo base Qwen3.6-35B-A3B mediante ajuste adicional. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El modelo se integra con el harness hai-agents, que envía capturas de pantalla y resultados de herramientas al modelo y ejecuta las acciones solicitadas. No se han publicado detalles técnicos sobre innovaciones como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen-texto-a-texto).
- Comprensión de capturas de pantalla y localización de elementos de interfaz (element localization).
- OCR de documentos.
- Computer use: emisión de acciones de ratón, teclado, código y llamadas a herramientas.
- Soporte de function calling / tool calling.
- Soporte de agentes y razonamiento multi-paso mediante el harness hai-agents.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: multimodalidad nativa (visión), integración con herramientas de aplicación y ejecución de código.

## Casos de uso

- Automatización de escritorio y aplicaciones GUI: el modelo recibe capturas de pantalla y emite clics y escritura, integrándose con el harness hai-agents para operar aplicaciones de escritorio como FreeCAD o suites ofimáticas. Es adecuado por su entrenamiento específico en computer use y su contexto de 262.144 tokens para trayectorias largas.
- Agentes de navegador web: gestión de flujos multi-paso en páginas web mediante localización de elementos y llamadas a herramientas, con historial de pantalla mantenido en contexto.
- Atención al cliente automatizada con interfaz visual: el modelo puede interpretar pantallas de CRM o portales de cliente y ejecutar acciones concretas, aprovechando su soporte de tool calling.
- Extracción de información de documentos: OCR y comprensión de documentos escaneados o PDF para alimentar pipelines de datos, usando la capacidad image-text-to-text.
- Ejecución de código en pipelines de automatización: el modelo puede generar y solicitar ejecución de código como parte de una tarea de agente, útil en entornos de CI/CD o scripting asistido.
- Evaluación de flujos de trabajo empresariales: según la model card, se evalúa en Agentic Task Factory con flujos de negocio en web, escritorio y herramientas MCP, lo que lo hace apto para prototipado de automatizaciones internas.
- Asistente de operaciones con coste por tarea bajo: las variantes NVFP4 reducen el coste de inferencia, adecuado para despliegues con muchas tareas cortas de agente.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden principalmente a la variante Holo4-27B y a Holo4-35B-A3B (no específicamente a la NVFP4):

| Benchmark | Holo4-27B | Holo4-35B-A3B | Coste por tarea |
|---|---|---|---|
| OSWorld | 85,2 % | no disponible | 0,08 USD (27B) |
| OSWorld 2.0 | 61,7 % | 30,9 % | 1,22 USD (27B) / 0,61 USD (35B-A3B) |
| AutomationBench | 45,4 % | 34,5 % | 0,05 USD (27B) / 0,02 USD (35B-A3B) |

No se han publicado resultados de benchmarks específicos para la versión NVFP4 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 22,5 GB en NVFP4; se estima un consumo de VRAM en torno a 24-28 GB para pesos más overhead de activaciones y KV cache, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponibles en la información proporcionada; por el formato NVFP4 se asume compatibilidad con GPUs NVIDIA Blackwell (serie RTX 50 y B200) y, con conversión, con generaciones anteriores.
- ¿Cabe en GPU de consumo? No disponible de forma oficial; 22,5 GB de pesos encajan en GPUs de 24 GB o más si el formato NVFP4 es soportado por el runtime.
- Opciones de despliegue: transformers (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante NVFP4.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Holo4-35B-A3B-NVFP4 (este) | 35B MoE (3B activos) | 262.144 | Apache 2.0 | NVFP4 safetensors | Fork de nokkela-ai del modelo de H Company |
| Holo4-35B-A3B (BF16) | 35B MoE (3B activos) | 262.144 | Apache 2.0 | BF16 safetensors | Versión original sin cuantizar |
| Holo4-35B-A3B-FP8 | 35B MoE (3B activos) | 262.144 | Apache 2.0 | FP8 safetensors | Cuantización intermedia |
| Holo4-27B | 27B dense (Qwen3.8) | no disponible | Apache 2.0 | BF16/FP8/NVFP4/GGUF | Mejor rendimiento en OSWorld según la card |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a modelos de lenguaje; no se documenta una evaluación específica de tasas de alucinación.
- Limitaciones de contexto o idioma: el contexto máximo es de 262.144 tokens; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantía; el modelo es un fork independiente de nokkela-ai, no la publicación oficial de H Company.
- Caveats para producción: el formato NVFP4 requiere hardware y runtime compatibles; no hay benchmarks publicados para la variante cuantizada; el modelo está diseñado para operar con el harness hai-agents y puede degradarse fuera de ese entorno; la fecha de creación del repositorio (2026-12-16) y el hecho de que tenga 0 descargas y 0 likes sugieren que no es una versión ampliamente validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokkela-ai/Holo4-35B-A3B-NVFP4
- Modelo base original: https://huggingface.co/Hcompany/Holo4-35B-A3B
- Versión NVFP4 original: https://huggingface.co/Hcompany/Holo4-35B-A3B-NVFP4
- Versión BF16: https://huggingface.co/Hcompany/Holo4-35B-A3B
- Versión FP8: https://huggingface.co/Hcompany/Holo4-35B-A3B-FP8
- Versión Q4 GGUF: https://huggingface.co/Hcompany/Holo4-35B-A3B-GGUF
- Modelo Qwen3.6 base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de H Company: https://hcompany.ai/newsroom/holo4
- Harness hai-agents: https://github.com/hcompai/hai-agents-python
- Documentación de function calling: https://hub.hcompany.ai/models-api/build-an-agent/function-calling
- Documentación de element localization: https://hub.hcompany.ai/models-api/element-localization
- Documentación de OCR: https://hub.hcompany.ai/models-api/document-ocr
- API de H Models: https://hub.hcompany.ai/models-api/introduction
- Trayectorias de agente: https://trajectories.hcompany.ai/
