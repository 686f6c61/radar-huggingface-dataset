# oreriano/qwen3.5-9b-terminalbench21-rsi-public

## Resumen
El modelo oreriano/qwen3.5-9b-terminalbench21-rsi-public es un ajuste fino (fine-tune) de Qwen/Qwen3.5-9B, publicado por el usuario oreriano bajo licencia Apache 2.0. Se trata de una variante orientada a tareas de agentes de terminal y evaluación en Terminal-Bench 2.1, derivada de un proceso de investigación iterativo (denominado "test5 research run", versión round2) en el que se han utilizado trayectorias de práctica exitosas, incluidas correcciones verificadas por GLM-5.3.

El modelo conserva la arquitectura multimodal image-text-to-text del Qwen3.5-9B base, con 9.409.813.744 parámetros totales, y está pensado para el razonamiento agéntico multi-paso, la ejecución de comandos de shell y la resolución de tareas de ingeniería en entornos aislados. Su relevancia radica en que demuestra un experimento de reciclaje de trayectorias propias (RSI, por las siglas en inglés de "recursive self-improvement") sobre un benchmark estandarizado, con métricas de éxito publicadas (14 tareas superadas de 75 puntuadas en el subconjunto combinado).

El repositorio incluye pesos BF16 fusionados, un runtime de Pi 1.4.0 para Linux x86-64, ficheros de protocolo, avisos de terceros y un fichero scoring detallado. El tamaño del repositorio es de 54,2 GB, y la ficha de modelo advierte de que el ámbito evaluado cubre 79 de las 89 tareas originales de Terminal-Bench 2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen/Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3.5 del checkpoint base Qwen/Qwen3.5-9B, de aproximadamente 9,4 mil millones de parámetros, y soporta la modalidad image-text-to-text. No se ha publicado información detallada en la model card sobre la arquitectura interna (número de capas, cabezas, tipo de atención ni ventana de contexto), por lo que estos datos figuran como no disponibles.

El entrenamiento se ha realizado a partir de trayectorias de práctica exitosas, incluidas correcciones verificadas por GLM-5.3, utilizando únicamente el split de evolución para el entrenamiento y las pruebas de guiado. La evaluación se ha ejecutado con Harbor 0.25, Docker y la extensión de Pi incluida en el propio repositorio. El autor indica que no se proporcionan respuestas oráculo, servicio docente ni realimentación del verificador durante el episodio de evaluación, y remite a training_method.json para los recuentos de trayectorias y diagnósticos. Los pesos publicados corresponden a la fusión en BF16.

## Capacidades
- Generación de texto y razonamiento multimodal (image-text-to-text) en el formato estándar de Qwen3.5.
- Razonamiento agéntico multi-paso, tal y como refleja la etiqueta "agents" y las trayectorias de entrenamiento.
- Ejecución de comandos de shell en entornos aislados mediante el runtime de Pi incluido (Linux x86-64, versión 1.4.0).
- Soporte de tool calling en formato qwen3_coder, según las instrucciones de ejecución de la model card.
- Modo de razonamiento Qwen3 con etiquetas think, según las instrucciones de servicio del modelo.
- Evaluación y resolución de tareas de Terminal-Bench 2.1 (subconjunto de 79 de 89 tareas).
- Capacidades multilingües: no disponibles de forma explícita en la metainformación.

## Casos de uso
- Resolución de tareas de Terminal-Bench 2.1 en investigación: el modelo se evalúa con Harbor 0.25, Docker y la extensión Pi incluida, y sirve como línea base para estudiar reciclaje de trayectorias (RSI) sobre tareas de terminal estandarizadas.
- Automatización de operaciones de línea de comandos en entornos aislados: el runtime de Pi ejecuta órdenes de shell sobre la máquina que aloja al agente, lo que permite reproducir flujos de diagnóstico y mantenimiento en contenedores efímeros sin secretos ni ficheros sensibles.
- Agente de depuración y análisis de repositorios: el modelo puede listar ficheros, inspeccionar directorios y proponer pasos correctivos dentro de un entorno controlado, aprovechando la ventana multimodal para interpretar capturas y texto.
- Generación asistida de scripts de automatización: con soporte de tool calling en formato qwen3_coder, el modelo puede invocar herramientas y construir secuencias de comandos encadenadas.
- Validación de pipelines de agentes: el repositorio incluye scores.csv con resultados por tarea, lo que facilita reproducir y comparar configuraciones de agentes sobre el mismo subconjunto del benchmark.
- Investigación sobre auto-mejora iterativa: los splits de evolución y validación, separados del entrenamiento, permiten estudiar la generalización del modelo a tareas no vistas durante el ajuste.
- Interacción multimodal en tareas de terminal: al conservar la modalidad image-text-to-text, el modelo puede recibir capturas de pantalla o diagramas junto con instrucciones textuales dentro del entorno de evaluación.

## Benchmarks y rendimiento

| Split | Superadas (Passed) | Puntuadas (Scored) | Planificadas (Planned) |
|---|---:|---:|---:|
| Evolution | 10 | 51 | 53 |
| Validation | 4 | 24 | 26 |
| Combined | 14 | 75 | 79 |

El ámbito evaluado cubre 79 de las 89 tareas originales de Terminal-Bench 2.1. La asignación original se estratificó con información de línea base, y la parte de validación queda fuera del entrenamiento. Los resultados combinados incluyen tareas de entrenamiento. El autor advierte de que los resultados son estocásticos y pueden variar según el hardware, las condiciones de red y los límites de tiempo por tarea. La ronda R0 empleó un backend de ejecución distinto al de R1–R3. Las puntuaciones y los resultados ausentes se registran individualmente en scores.csv.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: en torno a 19–20 GB solo para pesos (9,41 mil millones de parámetros a 2 bytes por parámetro), más la memoria de activaciones, caché KV y buffers del runtime; no se publica una cifra oficial.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para BF16 sin cuantizar; no se indican recomendaciones explícitas del autor.
- GPU de consumo: el modelo en BF16 no cabe en GPUs de consumo de 24 GB (RTX 4090/3090) salvo con cuantización de 4 bits; la información disponible no incluye soporte confirmado de cuantización.
- Opciones de despliegue: servidor compatible con la API OpenAI en http://127.0.0.1:8000/v1 con nombre de modelo Qwen/Qwen3.5-9B, razonamiento Qwen3 y tool calling qwen3_coder; runtime Pi 1.4.0 para Linux x86-64 incluido en harness/runtime/pi-runtime-linux-x86_64.tar.gz. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oreriano/qwen3.5-9b-terminalbench21-rsi-public | 9,41 B | No disponible | Fine-tune multimodal para agentes de terminal | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-9B (base) | ~9 B | No disponible | Modelo multimodal generalista | Apache 2.0 | Hugging Face, oficial de Qwen |
| Alternativas específicas de terminal/agentes | No disponible | No disponible | No disponible | No disponible | no disponible |

Como referencia, el modelo se posiciona frente a su base Qwen/Qwen3.5-9B por estar especializado en tareas de Terminal-Bench 2.1; no se dispone en la información proporcionada de otros modelos comparables con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; la model card no documenta análisis de sesgo.
- Riesgo de alucinación: inherente al modelo, agravado en tareas de ejecución real de comandos; el autor recomienda ejecutar solo en entornos aislados y sin secretos.
- Ámbito limitado al subconjunto de 79 de las 89 tareas de Terminal-Bench 2.1, con resultados estocásticos y sensibles al hardware, la red y los límites de tiempo.
- Las puntuaciones combinadas incluyen tareas de entrenamiento, por lo que no representan únicamente rendimiento en tareas no vistas.
- La ronda R0 utilizó un backend de ejecución distinto al de las rondas R1–R3, lo que limita la comparabilidad directa entre rondas.
- El modelo sigue instrucciones de servicio (nombre de modelo, modo de razonamiento Qwen3, formato de tool calling qwen3_coder) que deben respetarse para reproducir la evaluación.
- Los entornos oficiales del benchmark, sus tareas y el verificador se distribuyen por separado.
- Restricciones de licencia: Apache 2.0, sin restricción de uso comercial conocida.
- El autor no documenta análisis de contexto, idiomas ni cuantizaciones soportadas.
- El runtime Pi ejecuta comandos de shell; su uso fuera de un entorno aislado y sin secretos expone riesgos operativos.

## Enlaces
- Hugging Face: https://huggingface.co/oreriano/qwen3.5-9b-terminalbench21-rsi-public
- Rama round2: https://huggingface.co/oreriano/qwen3.5-9b-terminalbench21-rsi-public/tree/round2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Ficheros citados en la model card (referenciados dentro del repositorio): training_method.json, scores.csv, protocol.json, THIRD_PARTY_NOTICES.md, SHA256SUMS, harness/runtime/pi-runtime-linux-x86_64.tar.gz, harness/run.sh.
