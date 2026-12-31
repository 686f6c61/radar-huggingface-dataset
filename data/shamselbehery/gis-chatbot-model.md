# ShamsELbehery/gis-chatbot-model

## Resumen

`ShamsELbehery/gis-chatbot-model` es una redistribución del modelo Qwen3.5-4B de Qwen (Alibaba Cloud) en formato GGUF con cuantización Q4_K_M, publicado por el usuario ShamsELbehery para alimentar su chatbot GIS offline, alojado en un Space de Hugging Face. No se trata de un entrenamiento nuevo ni de un fine-tuning: la model card indica explícitamente que es el modelo base "sin ninguna modificación".

El paquete contiene un único archivo `qwen3.5-4b-q4_k_m.gguf` de 2.648.593.216 bytes (unos 2,6 GB), pensado para ejecutarse con llama.cpp en entornos sin conexión. El modelo base tiene 4.205.751.296 parámetros según los metadatos del Hub y soporta inglés y árabe.

Su relevancia es logística más que técnica: ofrece un artefacto listo para descargar, con hash SHA-256 verificado, que permite desplegar un asistente conversacional sobre Sistemas de Información Geográfica en local y sin dependencias de API, bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la información proporcionada |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | árabe (ar), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivo `qwen3.5-4b-q4_k_m.gguf`, 2.648.593.216 bytes |
| SHA-256 | `a9d0a3e1d8c91732a3812becd31f8d4a8ff57414903f226306069f0437e2ac50` |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en los datos proporcionados: no consta el tipo de transformer, el número de capas, las dimensiones ocultas, el mecanismo de atención ni la longitud de contexto nativa. Tampoco se documentan el volumen de tokens de entrenamiento, la composición del corpus, la fase de preentrenamiento, el ajuste supervisado ni si se aplicó RLHF o DPO.

Lo único acreditado es que Qwen3.5-4B pertenece a la familia Qwen3.5 desarrollada por el equipo Qwen de Alibaba Cloud y que esta publicación es una copia cuantizada a Q4_K_M mediante las herramientas estándar de llama.cpp, sin edición posterior. Cualquier afirmación sobre mejoras técnicas (atención lineal, decodificación especulativa, thinking mode) correspondería a la documentación oficial del modelo base, no a este repositorio.

## Capacidades

- Generación de texto conversacional en inglés y árabe, tal como declara la etiqueta `conversational` del Hub.
- Integración con llama.cpp sin conexión, gracias al formato GGUF y al tamaño reducido del artefacto.
- Compatibilidad con APIs tipo OpenAI para endpoints, según la etiqueta `endpoints_compatible`.
- Ejecución en local (offline) para asistentes temáticos, como el chatbot GIS al que da servicio.
- Tool calling, function calling, agentes, razonamiento multi-paso, visión o modo thinking: no disponible en la información proporcionada (dependerían del modelo base, que no está documentado aquí).

## Casos de uso

- Asistente GIS offline en campo: el GGUF de 2,6 GB cabe en portátiles con 8 GB de VRAM y permite consultar documentación y metadatos de capas sin conexión a internet, algo crítico en trabajo de campo o entornos aislados.
- Chatbot de consulta sobre catálogos de datos espaciales: integrado mediante llama.cpp dentro de un Space de Hugging Face o de una API local, el modelo responde preguntas sobre el contenido y la estructura de un catálogo GIS.
- Traducción técnica inglés-árabe en documentación geoespacial: los dos idiomas declarados cubren la mayor parte de la literatura de estándares (OGC, EPSG, GeoJSON).
- Empleo como base para fine-tuning ligero: el repositorio sirve de punto de partida cuantizado y listo para descargar; puede tomarse como referencia para entrenar adaptadores LoRA específicos sobre Qwen3.5-4B.
- Evaluación y prototipado de chatbots con llama.cpp: por su tamaño y hash verificable, es útil como artefacto reproducible en pruebas de pipelines de inferencia local.
- Educación y demostraciones sin cloud: el paquete permite montar talleres donde se ejecuta el modelo en CPU o GPU de consumo sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia con Q4_K_M: aproximadamente 2,6 GB de pesos; con overhead de contexto y kv-cache, planificar en torno a 3,5-4 GB de memoria.
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y RTX 4090; en el ámbito profesional puede ejecutarse en A100/H100 aunque no es necesario.
- Ejecución en CPU: viable con llama.cpp (por ejemplo, con escenarios de 4-8 hilos), habituales en portátiles sin GPU dedicada.
- Despliegue: llama.cpp y servidores derivados (llama-server, Ollama, LM Studio); vLLM y TGI no consumen directamente GGUF sin conversión a safetensors.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de cuantización, GPU y longitud de contexto.

## Comparativa con modelos similares

No hay datos de benchmarks del modelo base en la información proporcionada, por lo que la comparación se limita a características verificables del repositorio.

| Modelo | Parámetros | Contexto | Cuantización/Soporte | Licencia | Observaciones |
|---|---|---|---|---|---|
| ShamsELbehery/gis-chatbot-model | 4,2 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Distribución cuantizada del base sin fine-tuning |
| Qwen3.5-4B (base oficial) | 4,2 B | no disponible | Safetensors (original) | Apache 2.0 | Referencia directa; requiere cuantizar para llama.cpp |
| Otros GGUF de la familia Qwen3.5-4B | 4,2 B | no disponible | GGUF Q4_K_M / Q5 / Q8 | Apache 2.0 | Repositorios de terceros con cuantizaciones alternativas; rendimiento no comparado |

## Limitaciones y advertencias

- No es un modelo específicamente entrenado para GIS: es Qwen3.5-4B sin modificar, por lo que su conocimiento geoespacial procede del entrenamiento general del base.
- Al usar Q4_K_M se pierde precisión frente a FP16; el rendimiento real de la cuantización de 4 bits no está documentado.
- Riesgo de alucinación no evaluado: no hay benchmarks ni eval específica sobre el dominio de destino.
- Cobertura lingüística limitada a árabe e inglés; no declara castellano, lo cual penaliza su uso directo en entornos hispanohablantes.
- La licencia Apache 2.0 permite uso comercial, pero la atribución corresponde al equipo Qwen/Alibaba; debe conservarse el aviso.
- Sin datos de contexto máximo: planificar prompts breves hasta verificar el límite real.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria del artefacto.
- El SHA-256 publicado permite verificar integridad al descargar; conviene comprobarlo antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShamsELbehery/gis-chatbot-model
- Space del chatbot GIS: https://huggingface.co/spaces/ShamsELbehery/gis-chatbot
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
