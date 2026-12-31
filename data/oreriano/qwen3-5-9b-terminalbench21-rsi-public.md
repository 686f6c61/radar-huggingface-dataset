# oreriano/qwen3.5-9b-terminalbench21-rsi-public

## Resumen

Modelo de la familia Qwen3.5 (base Qwen/Qwen3.5-9B) ajustado por el usuario oreriano para tareas de agentes en terminal, publicado con el identificador oreriano/qwen3.5-9b-terminalbench21-rsi-public. Es un fine-tune multimodal image-text-to-text orientado a Terminal-Bench 2.1, un benchmark de agentes que ejecutan comandos en entornos Linux aislados. El modelo integra pesos BF16 ya fusionados (merged) y se distribuye junto con un harness de ejecución (Pi 1.4.0) para Linux x86-64.

El ajuste se apoya en trayectorias de práctica exitosas, incluidas correcciones verificadas de GLM-5.3, y solo emplea el split de "evolution" para entrenamiento y pruebas de guía. Su relevancia radica en que ejemplifica el patrón de modelos especializados en uso de herramientas de terminal y razonamiento multi-paso sobre un backbone de 9.4 mil millones de parámetros con licencia Apache 2.0, lo que facilita su adopción en pipelines de agentes autoalojados.

La información pública disponible es limitada: no se detallan la longitud de contexto, los idiomas soportados ni metodologías de cuantización, y los resultados del benchmark corresponden a un subconjunto personalizado de 79 de las 89 tareas de Terminal-Bench 2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 9.409.813.744 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados son BF16 fusionados) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers); repositorio de 70.2 GB |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-9B, de la familia Qwen3.5, y se publica como fine-tune con pesos BF16 ya fusionados. La pipeline declarada es image-text-to-text, por lo que conserva capacidades de entrada multimodal (imagen y texto) heredadas del modelo base. La model card indica soporte de razonamiento Qwen3 y de tool calling con el formato qwen3_coder, lo que sugiere que el ajuste mantiene los mecanismos nativos de razonamiento y llamada a herramientas del backbone.

El entrenamiento se construyó a partir de trayectorias de práctica exitosas, incluyendo correcciones de GLM-5.3 que fueron verificadas. Únicamente el split de "evolution" fue elegible para entrenamiento y pruebas de guía, mientras que la porción de validación se mantuvo fuera del entrenamiento. La evaluación se realizó con Harbor 0.25 y Docker, usando la extensión Pi incluida en el repositorio. Los recuentos de trayectorias y diagnósticos se documentan en training_method.json. No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Ejecución de agentes de terminal: el modelo está ajustado para resolver tareas de Terminal-Bench 2.1, que implican emitir comandos de shell y operar sobre entornos Linux aislados.
- Razonamiento multi-paso: soporta razonamiento Qwen3 (etiquetas think) necesario para descomponer tareas de agentes.
- Tool calling / function calling: compatible con el formato qwen3_coder, orientado a la invocación estructurada de herramientas.
- Entrada multimodal: la pipeline image-text-to-text indica capacidad para procesar imágenes junto con texto, heredada del backbone.
- Generación conversacional: etiquetado como conversational en el Hub.
- Integración con harness de agentes: incluye un runtime Pi 1.4.0 para Linux x86-64 que ejecuta comandos de shell contra un endpoint compatible con OpenAI en http://127.0.0.1:8000/v1.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Automatización de operaciones en servidores: el modelo puede actuar como agente que interpreta una tarea en lenguaje natural y emite secuencias de comandos en un entorno Linux aislado, guiado por el harness Pi incluido.
- Evaluación reproducible de agentes: al distribuirse con protocol.json, scores.csv y el runtime Pi, permite reproducir la metodología de evaluación sobre subconjuntos personalizados de Terminal-Bench.
- Integración en pipelines de CI/CD de agentes: el endpoint compatible con OpenAI expuesto por vLLM (http://127.0.0.1:8000/v1) permite conectar el modelo a orquestadores existentes que usen tool calling en formato qwen3_coder.
- Investigación en ajuste fino por trayectorias (RSI): el repositorio documenta el proceso de derivar entrenamiento de trayectorias exitosas, útil como caso de estudio metodológico para desarrolladores que diseñan loops de mejora iterativa.
- Asistencia en tareas de administración de sistemas con pasos encadenados: el razonamiento Qwen3 y las capacidades de tool calling permiten encadenar comandos con verificación intermedia dentro de un entorno controlado.
- Pruebas de robustez de agentes bajo restricciones de tiempo y aislamiento: los resultados del benchmark documentan que la evaluación es estocástica y sensible a hardware, red y límites de tiempo, lo que sirve para calibrar riesgos en producción.

## Benchmarks y rendimiento

Resultados en el subconjunto personalizado de Terminal-Bench 2.1 (79 de las 89 tareas), según scores.csv:

| Split | Passed | Scored | Planned |
| --- | ---: | ---: | ---: |
| Evolution | 10 | 49 | 53 |
| Validation | 3 | 24 | 26 |
| Combined | 13 | 73 | 79 |

Notas del autor: el split es estratificado con información de línea base; el combined incluye tareas de entrenamiento; R0 usó un backend de ejecución distinto al de R1–R3; la recompensa oficial válida se conserva incluso tras un timeout del agente; durante la evaluación no se suministran respuestas oráculo, servicio de profesor ni retroalimentación del verificador. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.409.813.744 parámetros en BF16, los pesos ocupan aproximadamente 18,8 GB; en cuantización FP8 serían unos 9,4 GB y en 4-bit unos 4,7 GB (estimaciones derivadas del número de parámetros, no datos publicados).
- GPU recomendadas: para BF16 sin cuantizar, una A100 40GB, H100 o L40S con margen para KV cache; el repositorio completo ocupa 70.2 GB, superior al peso de inferencia por incluir runtime, revisiones y ficheros auxiliares.
- GPU de consumo: el modelo cabe en GPUs consumer de 24 GB (RTX 4090) en BF16 con cuantización 8-bit o en GPUs de 16-24 GB usando 4-bit, según las estimaciones anteriores.
- Opciones de despliegue: transformers; el harness Pi asume un servidor compatible con OpenAI en http://127.0.0.1:8000/v1 con nombre de modelo Qwen/Qwen3.5-9B, lo que encaja con vLLM o TGI. No se documentan soportes específicos de llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oreriano/qwen3.5-9b-terminalbench21-rsi-public | 9,41 B | no disponible | Agentes de terminal (Terminal-Bench 2.1) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9 B aprox. | no disponible | Uso general multimodal | no disponible | Hugging Face |
| Otros fine-tunes de agentes de terminal | no disponible | no disponible | Agentes de terminal | no disponible | no disponible |

La comparativa directa con modelos de igual tamaño o tarea no está disponible en la información proporcionada: solo se confirma el modelo base Qwen/Qwen3.5-9B, sin especificaciones propias de ese backbone publicadas en este documento.

## Limitaciones y advertencias

- Alcance del benchmark: los resultados cubren 79 de las 89 tareas de Terminal-Bench 2.1 y el split combinado incluye tareas de entrenamiento, por lo que no son directamente comparables con puntuaciones oficiales del benchmark completo.
- Evaluación estocástica: los resultados pueden variar con el hardware, las condiciones de red y los límites de tiempo; R0 y R1–R3 usaron backends de ejecución distintos.
- Riesgo de seguridad del harness: Pi ejecuta comandos de shell; la model card advierte de ejecutarlo solo en un entorno de tarea nuevo y aislado, sin secretos ni ficheros sensibles.
- Integridad de la distribución: se recomienda verificar los ficheros con SHA256SUMS y usar la misma revisión para todos los ficheros.
- Limitaciones de idioma y contexto: no disponibles.
- Sesgos y alucinaciones: no hay documentación pública específica; el modelo parte de un backbone multimodal de uso general y puede heredar sesgos del modelo base.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el software de terceros incluido se rige por THIRD_PARTY_NOTICES.md, que debe revisarse.
- Reproducibilidad: los entornos, tareas y verificador oficiales del benchmark se distribuyen por separado; sin ellos no se pueden repetir las puntuaciones oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/oreriano/qwen3.5-9b-terminalbench21-rsi-public
- Revisión round3: https://huggingface.co/oreriano/qwen3.5-9b-terminalbench21-rsi-public/tree/round3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Ficheros de referencia en el repositorio: training_method.json, scores.csv, protocol.json, SHA256SUMS, THIRD_PARTY_NOTICES.md, harness/run.sh (disponibles en la raíz del repositorio de Hugging Face)
