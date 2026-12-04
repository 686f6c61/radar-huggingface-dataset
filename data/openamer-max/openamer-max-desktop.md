# openamer-max/openamer-max-desktop

## Resumen

OpenAmer-Desktop es un ajuste fino (LoRA) del modelo Qwen2.5-14B-Instruct, desarrollado por openamer-max como cuarto escalón de la familia OpenAmer de modelos orientados a ejecución local en dispositivos. El modelo está diseñado para funcionar en ordenadores de sobremesa mediante llama.cpp y Ollama, con un contexto de 32.768 tokens y un peso cuantizado Q4_K_M de aproximadamente 8,4 GB. Su principal propuesta de valor es la especialización en alemán y en las lenguas del espacio bosnio-croata-serbio (bosnio, croata, serbio), manteniendo el inglés como idioma de soporte.

El modelo resuelve el problema de la inferencia local sin GPU en un segmento de parámetros medios, ofreciendo respuestas en unos 0,6-2 segundos para respuestas cortas a ~10 tok/s en CPU con 16 hilos. Según la model card, el ajuste fino sobre la base Qwen2.5-14B-Instruct mejora el rendimiento en un benchmark congelado de 45 casos del 48,9 % (22/45) al 97,8 % (44/45), lo que supone una ganancia de 22 casos. El único fallo se atribuye a un artefacto de puntuación del evaluador, no a un error del modelo.

La relevancia actual del modelo radica en su enfoque en despliegue de escritorio sin dependencia de la nube, con licencia Apache-2.0 y compatibilidad con el ecosistema Ollama. Forma parte de una familia escalonada que va desde 0,6B (smartwatch) hasta 32B (Ultra), lo que permite elegir el tamaño según el hardware disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basada en Qwen2.5-14B-Instruct, ajuste LoRA) |
| Parámetros totales | 14.770.033.664 (14,77B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | alemán (de), bosnio (bs), croata (hr), serbio (sr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors para los pesos base |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer decoder-only de Qwen2.5-14B-Instruct, sobre la que se aplicó un ajuste fino mediante LoRA. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset, más allá de que el objetivo era reforzar el conocimiento de hechos del producto, las negaciones correctas en alemán y bosnio, y las respuestas de rechazo honestas. El entrenamiento se realizó con un consumo de VRAM de 15,82 GB en una GPU A10G de 24 GB, lo que indica un ajuste de tipo LoRA con cuantización o técnicas de ahorro de memoria.

La innovación técnica destacable es el enfoque en la evaluación mediante un benchmark congelado y libre de contaminación de 45 casos, que cubre categorías como hechos, paráfrasis, rechazos, bosnio, respuestas largas y cortas, y casos límite. El modelo base sin ajustar obtiene 22/45 en ese mismo benchmark, mientras que el modelo ajustado alcanza 44/45. No se mencionan técnicas como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Generación de texto conversacional en alemán, bosnio, croata, serbio e inglés.
- Respuestas de rechazo honestas ante preguntas sobre información que no conoce (por ejemplo, "Das weiss ich nicht").
- Manejo correcto de la polaridad de la negación en alemán y bosnio, evitando inversiones erróneas.
- Procesamiento de documentos (Word, Excel, PDF) y código, según la model card.
- Aritmética básica, con la limitación de que no garantiza multiplicaciones de cuatro dígitos.
- Contexto de 32.000 tokens para conversaciones multi-turno y documentos largos.
- Soporte de tool calling y function calling: no se menciona explícitamente en la información disponible, aunque el agente OpenAmer que lo acompaña integra 126 herramientas.
- Capacidades multilingües limitadas a los cinco idiomas entrenados; el agente OpenAmer que lo envuelve puede gestionar cualquier idioma mediante detección y traducción, pero el modelo en sí no.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Asistencia en escritorio sin conexión: el modelo se ejecuta localmente con Ollama y este GGUF, permitiendo un asistente personal en alemán o bosnio sin enviar datos a la nube ni requerir API key, adecuado para entornos con requisitos de privacidad.
- Atención al cliente en alemán y lenguas balcánicas: con 32.000 tokens de contexto, puede gestionar conversaciones multi-turno y consultar documentación de producto, manteniendo respuestas de rechazo cuando no dispone de la información.
- Procesamiento de documentos ofimáticos: la model card indica soporte para Word, Excel y PDF, por lo que puede emplearse para resumir o extraer información de informes y hojas de cálculo en un flujo de trabajo de escritorio.
- Generación y revisión de código en local: integrado en un editor o pipeline mediante llama.cpp, el modelo puede asistir en tareas de programación sin conexión, aunque no se detallan benchmarks de código.
- Despliegue en hardware sin GPU: con ~10 tok/s en CPU de 16 hilos y respuestas cortas en 0,6-2 segundos, es viable en portátiles o equipos de sobremesa sin tarjeta gráfica dedicada para tareas de baja latencia.
- Automatización de agentes de escritorio: a través del agente OpenAmer (126 herramientas, control de navegador, entrada de voz), el modelo actúa como motor de razonamiento local para tareas multi-paso en Windows, sin depender de servicios externos.
- Traducción y adaptación lingüística en el espacio bosnio-croata-serbio: aunque limitado a las formulaciones entrenadas, puede emplearse para respuestas controladas en atención al cliente o formularios en esos idiomas.

## Benchmarks y rendimiento

| Test | Resultado |
|---|---|
| Benchmark congelado de 45 casos (v2, 12.11.2026) | 44/45 — 97,8 % |
| Por categoría | hechos 11/11 · paráfrasis 7/7 · rechazos 8/8 · bosnio 6/6 · rechazos en bosnio 3/3 · largas 3/3 · cortas 3/3 · límite 3/4 |
| Qwen2.5-14B base sin ajustar, mismo benchmark | 22/45 — 48,9 % |
| Ganancia por ajuste fino | +22 casos |
| VRAM durante entrenamiento | 15,82 GB (A10G, 24 GB) |
| Inferencia en CPU | ~10 tok/s en 16 hilos, 0,6-2 s para respuestas cortas |
| Inferencia en GPU moderna | ~60 tok/s (según la model card) |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se especifica para GPU; el peso Q4_K_M ocupa 8,4 GB y la model card indica ~10 GB de RAM para el modelo Desktop.
- RAM estimada: ~10 GB para el modelo cuantizado Q4_K_M.
- GPU recomendadas: una GPU moderna alcanza ~60 tok/s según la model card; el entrenamiento se realizó en una A10G de 24 GB. No se detallan modelos concretos de GPU para inferencia.
- ¿Cabe en GPU de consumo? No se especifica explícitamente, pero con 8,4 GB de pesos Q4_K_M cabría en GPUs de 12 GB o más; la información no confirma modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run amersacirovic/openamer-max-desktop`), GGUF manual, y el agente OpenAmer para Windows (instalador de 8,7 MB).
- Latencia y throughput: ~10 tok/s en CPU de 16 hilos; ~60 tok/s en GPU moderna; 0,6-2 s para respuestas cortas en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark (45 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenAmer-Desktop | 14,7B | 32k | 44/45 (97,8 %) | Apache-2.0 | Hugging Face, Ollama |
| Qwen2.5-14B-Instruct (base) | 14,7B | 32k (no confirmado en la información) | 22/45 (48,9 %) | Apache-2.0 | Hugging Face |
| OpenAmer-Tab | 7,62B | no disponible | 42/45 (93,3 %) | Apache-2.0 | Hugging Face |
| OpenAmer-Pro | 20B (aprox.) | no disponible | 43/45 | Apache-2.0 | Hugging Face |

La comparación se limita a los modelos de la propia familia y a la base Qwen2.5-14B-Instruct, ya que no se proporcionan datos de benchmarks de otros modelos comparables de la misma categoría. No se dispone de resultados de MMLU, HumanEval ni GSM8K para comparar con alternativas externas.

## Limitaciones y advertencias

- No garantiza multiplicaciones de cuatro dígitos; conviene verificar la aritmética antes de confiar en ella.
- El bosnio está limitado a las formulaciones entrenadas: obtiene 6/6 en el benchmark, pero el bosnio libre no es un punto fuerte.
- No es un modelo de 70B: el razonamiento multi-paso largo sigue siendo más débil que el de modelos frontera.
- Sin GPU, la inferencia es lenta (~10 tok/s en CPU); se recomienda GPU para uso interactivo intensivo.
- El soporte multilingüe se limita a de, bs, hr, sr y en; el agente OpenAmer que lo envuelve puede gestionar otros idiomas, pero el modelo en sí no.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card destaca respuestas de rechazo entrenadas, pero no elimina el riesgo en dominios no cubiertos.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución correspondiente.
- El benchmark de 45 casos es propio del proyecto y no equivale a evaluaciones estándar de la industria; los resultados no son directamente comparables con MMLU u otros benchmarks públicos.
- No se detallan sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/openamer-max/openamer-max-desktop
- Ollama: https://ollama.com/amersacirovic/openamer-max-desktop
- Web del proyecto: https://openamer-max.github.io
- Comprobador de dispositivos: https://openamer-max.github.io/geraetepass/
- Demo en el navegador: https://openamer-max-openamer-max-demo.hf.space
- API de traducción (138 idiomas): https://openamer-max-openamer-translate.hf.space/health
- Código fuente: https://github.com/openamer-max/openamer
- Dataset del benchmark: https://huggingface.co/datasets/openamer-max/openamer-max-benchmark
- Instalador del agente OpenAmer para Windows: https://github.com/openamer/openamer/releases/download/v261127/OpenAmer-Setup-261127-win-x64.exe
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
