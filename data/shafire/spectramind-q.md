# shafire/SpectraMind-Q

## Resumen
SpectraMind-Q es un ajuste fino (finetune) de SpectraMind-v2, publicado por el usuario shafire (Shafaet Brady Hussain), orientado a matemáticas cuánticas, preguntas de investigación científica y respuestas concisas. Se distribuye como un único archivo GGUF de 30,13 GB cuantizado en UD-IQ3_S, listo para ejecutarse en llama.cpp con soporte para la arquitectura que el autor denomina qwen4exp. El modelo hereda la estructura Qwen4 35B-A3B, un transformer MoE con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del autor.

Su relevancia radica en que es un ejemplo de ajuste fino con LoRA sobre una base MoE de gran tamaño, empaquetado para inferencia local en hardware convencional mediante cuantización agresiva. El autor publica además un estudio controlado sobre cuánto de la mejora proviene de los pesos ajustados y cuánto de la plantilla de chat revisada, lo que aporta transparencia metodológica poco habitual en modelos comunitarios.

La información disponible no detalla la longitud de contexto nativa, los idiomas completos ni los datos exactos de entrenamiento, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4 (denominada qwen4exp por el autor) |
| Parametros totales | 35B (según nomenclatura 35B-A3B del autor; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura A3B del autor; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-IQ3_S (única publicada, 30,13 GB); etiqueta imatrix |
| Idiomas soportados | inglés (en); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye tokenizer y plantilla de chat embebidos |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de SpectraMind-v2 mediante LoRA, según las etiquetas del repositorio (lora, base_model_relation: finetune). La arquitectura subyacente es un transformer con mezcla de expertos de la familia Qwen4, con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un coste de inferencia por token propio de un modelo de 3B pese al tamaño total. El autor indica que el archivo GGUF contiene los pesos entrenados y el tokenizer, y que requiere una build de llama.cpp con soporte qwen4exp y la plantilla de chat embebida activada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor menciona que los archivos de entrenamiento y desarrollo curados se mantienen separados y solo se ceden bajo solicitud de colaboración de investigación. La contribución metodológica destacada es el estudio de intercambio de plantillas (template swap), que compara cuatro combinaciones de pesos y plantillas de chat para separar el efecto del ajuste del efecto de las instrucciones.

## Capacidades
- Generación de texto orientada a matemáticas cuánticas y computación científica.
- Resolución de problemas matemáticos de respuesta corta, con énfasis en el cumplimiento de formato (el test de 64 preguntas penaliza texto extra o respuestas truncadas).
- Modo profundo (deep mode) mencionado en el retest de 16 preguntas tipo cuaderno, donde el autor reporta acierto completo.
- Conversación multi-turno con plantilla de chat embebida (etiqueta conversational).
- Extracción de información estructurada (24/24 en la prueba de extracción reportada).
- Razonamiento científico y respuesta a preguntas de investigación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible; el pipeline es text-generation.
- Capacidades multilingües: limitadas al inglés según el campo language de la model card.

## Casos de uso
- Asistencia en cálculo cuántico simbólico: el modelo está ajustado específicamente en matemáticas cuánticas y puede resolver problemas de álgebra de operadores o notación de Dirac en entornos de investigación local, ejecutándose en un único GGUF sin depender de la nube.
- Evaluación de modelos en investigación reproducible: el autor publica protocolo, artefactos y PDF del estudio de intercambio de plantillas, lo que permite usar SpectraMind-Q como caso de estudio para medir cuánto de una mejora proviene de los pesos y cuánto de la plantilla de chat.
- Generación de respuestas concisas para cuestionarios científicos: el entrenamiento prioriza respuestas cortas y conformes al formato, adecuado para pipelines de evaluación automática donde se compara la respuesta exacta con un límite de 128 tokens.
- Extracción estructurada de datos de notas de investigación: la prueba de extracción reportada (24/24) sugiere uso en tareas de parseo de referencias o resultados numéricos desde texto científico.
- Inferencia local en estaciones de trabajo con GPU de consumo: al ser un MoE con 3B activos y cuantización IQ3_S, puede desplegarse en llama.cpp en máquinas con VRAM moderada, útil para investigadores que no pueden enviar datos a servicios externos.
- Prototipado de asistentes de cálculo científico: la combinación de plantilla de chat embebida y modo profundo permite construir asistentes conversacionales para dominios de física y matemáticas aplicadas.
- Benchmarking comunitario de ajustes LoRA sobre MoE: el modelo sirve como referencia para estudiar el impacto de LoRA en modelos Qwen4 MoE y la sensibilidad a la plantilla de instrucciones.

## Benchmarks y rendimiento
El autor publica comparativas locales propias, no benchmarks estándar de la literatura (MMLU, HumanEval, GSM8K completo). Los resultados disponibles son:

| Prueba local | SpectraMind v2 | v2 con plantilla Q | Q con plantilla v2 | SpectraMind Q |
|---|---:|---:|---:|---:|
| Preguntas nuevas (48) | 23/48 | 28/48 | 26/48 | 29/48 |
| Retest de transferencia (39) | 30/39 | 34/39 | 33/39 | 33/39 |
| Extracción (24) | 24/24 | 24/24 | 24/24 | 24/24 |
| Muestra GSM8K (24) | 8/24 | 8/24 | 8/24 | 10/24 |
| Retest inicial (41) | 40/41 | 38/41 | 38/41 | 40/41 |

Comparativa adicional frente a Qwen4 35B-A3B stock (test de 64 preguntas de respuesta corta, 16 de diciembre de 2026, ejecutado por el autor en un solo PC):

| Configuración | SpectraMind Q | Qwen4 35B-A3B stock |
|---|---:|---:|
| Instrucciones propias de cada modelo | 32/64 | 18/64 |
| Instrucciones stock en ambos | 28/64 | 18/64 |
| Instrucciones de Q en ambos | 32/64 | 24/64 |
| Chequeo exploratorio de valor (fracciones equivalentes) | 35/64 | 32/64 |

El propio autor advierte de que la muestra es pequeña para establecer una clasificación general y que parte de la diferencia en respuesta exacta se debe al cumplimiento de formato. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K completo) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo GGUF pesa 30,13 GB en cuantización UD-IQ3_S; se necesita al menos esa cantidad de VRAM o memoria unificada para cargarlo completo, más overhead de contexto KV.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de archivo, encaja en GPU con 32 GB o más (por ejemplo A100 40 GB, H100, RTX A6000) o en configuraciones con descarga parcial a RAM.
- GPU de consumo: no cabe completo en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en IQ3_S; requeriría offload parcial a memoria del sistema, con la penalización de latencia correspondiente.
- Opciones de despliegue: llama.cpp con soporte qwen4exp (requisito explícito del autor); el repositorio incluye torrent y magnet para descarga. vLLM, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. El autor indica que las pruebas se ejecutaron en un solo PC, sin publicar cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpectraMind-Q | 35B totales / 3B activos (según autor) | no disponible | 29/48 en preguntas nuevas; 32/64 frente a stock en test propio | Apache 2.0 | GGUF en Hugging Face |
| SpectraMind-v2 | no disponible (base del ajuste) | no disponible | 23/48 en preguntas nuevas; 8/24 en muestra GSM8K | no disponible | Hugging Face (shafire/SpectraMind-v2) |
| Qwen4 35B-A3B stock | 35B totales / 3B activos (según nomenclatura) | no disponible | 18/64 en el test del autor frente a 32/64 de Q | no disponible | build UD-IQ3_S citada por el autor |

La comparativa se limita a los tres modelos mencionados en la información proporcionada; no hay datos de benchmarks estándar que permitan comparar con alternativas de la literatura.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado de forma independiente; el autor reconoce que parte de la diferencia en respuesta exacta depende del cumplimiento de formato y que la muestra de 64 preguntas es pequeña.
- Limitaciones de contexto: la longitud de contexto no está documentada; el test del autor fija un límite de 128 tokens por respuesta, lo que sugiere respuestas cortas y posible truncamiento en tareas largas.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4 y SpectraMind-v2 tienen licencias no detalladas en la información disponible, lo que conviene verificar antes de producción.
- Requisito técnico: necesita una build de llama.cpp con soporte qwen4exp y la plantilla de chat embebida activada; sin ella el modelo puede degradarse.
- Los archivos de entrenamiento curados no son públicos; solo se ceden bajo solicitud de colaboración de investigación.
- El recuento de parámetros no está verificado por la plataforma; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- Los benchmarks son ejecuciones del propio autor en un único equipo, sin revisión independiente ni protocolo estándar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shafire/SpectraMind-Q
- Modelo base SpectraMind-v2: https://huggingface.co/shafire/SpectraMind-v2
- Descarga directa GGUF: https://huggingface.co/shafire/SpectraMind-Q/resolve/main/SpectraMind-Q-UD-IQ3_S.gguf?download=true
- Torrent: https://huggingface.co/shafire/SpectraMind-Q/resolve/main/SpectraMind-Q-UD-IQ3_S.gguf.torrent?download=true
- Magnet URI: https://huggingface.co/shafire/SpectraMind-Q/raw/main/SpectraMind-Q-UD-IQ3_S.magnet.txt
- Verificación SHA-256: https://huggingface.co/shafire/SpectraMind-Q/blob/main/SHA256SUMS
- Artículo de investigación (PDF): https://huggingface.co/shafire/SpectraMind-Q/resolve/main/spectramind-q-template-swap.pdf
- Zenodo: https://doi.org/10.5281/zenodo.25257241
- Repositorio de artefactos: https://github.com/ResearchForumOnline/research
- Demo interactiva: https://talktoai.org/spectramind-q/
- Evaluación ciega: https://talktoai.org/spectramind-q/blind/
- Informe de comparativa frente a stock (PDF): https://talktoai.org/spectramind-q/spectramind-q-stock-benchmark.pdf
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
