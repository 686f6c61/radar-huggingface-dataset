# strata-engine/Qwen4-35B-A3B-Strata

## Resumen

Qwen4-35B-A3B-Strata es una distribución cuantizada del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y empaquetado por strata-engine para su ejecución local mediante el runtime Strata. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales, de los cuales aproximadamente 3.000 millones se activan por token, lo que permite un equilibrio entre calidad y coste computacional. La versión Strata conserva la arquitectura y los pesos del original, pero los reorganiza en tres "packs" de cuantización (Compact, Balanced y Ultra) pensados para ejecutarse en GPU de consumo.

La propuesta de valor de esta distribución es la ejecución local en hardware modesto: según la model card, todos los packs arrancan en una GPU con 6 GB de VRAM o en un Mac con 16 GB de memoria unificada, y escalan en velocidad a medida que aumenta la memoria disponible. El runtime Strata mantiene las partes activas del modelo en la GPU y el resto en RAM o disco, lo que permite cargar un modelo de este tamaño en equipos que no podrían albergarlo completo en VRAM.

El modelo está pensado para generación de texto con modo de razonamiento (thinking) activado por defecto, y soporta decodificación especulativa mediante un fichero draft opcional (MTP). La licencia es Apache 2.0, lo que facilita su uso comercial. El repositorio tiene 96,9 GB y, en el momento de la consulta, no registra descargas ni likes, lo que sugiere una publicación muy reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 35.000 millones (según model card); 20.480.395.008 según safetensors del repo |
| Parametros activos | ~3.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Tres packs propietarios de Strata (Compact, Balanced, Ultra) más tabla de lookup PLE en Q4 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (packs), `.gguf` (tabla PLE y fichero MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: de los 35.000 millones de parámetros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original y no se reproduce aquí.

La innovación técnica de esta distribución es el runtime Strata, que divide el modelo en tres packs de cuantización con distintos compromisos de tamaño y fidelidad, y externaliza la tabla de lookup (PLE) a un fichero GGUF separado que no consume VRAM. Además, incluye un fichero draft opcional (MTP) para decodificación especulativa, que acelera la generación al proponer tokens candidatos que el modelo principal verifica. La model card reporta métricas de fidelidad frente al original en BF16: Ultra coincide en el siguiente token el 97,622 % de las veces, Balanced el 96,788 % y Compact el 89,288 %, medidas sobre 36 prompts y 5.760 tokens generados.

## Capacidades

- Generación de texto con modo de razonamiento (thinking) activado por defecto y configurable.
- Razonamiento multi-paso y resolución de problemas, según el comportamiento esperado del modelo base Qwen4.
- Generación de código y matemáticas, capacidades heredadas del modelo original.
- Soporte de decodificación especulativa mediante el fichero MTP opcional.
- Ejecución local en GPU de consumo con offloading a RAM y disco.
- Ajuste de parámetros de muestreo recomendados por el autor (temperature, top_p, top_k, presence_penalty) para modo con y sin thinking.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación en local: el modelo puede integrarse en editores y terminales mediante el endpoint compatible con OpenAI (`http://127.0.0.1:8080/v1`) que expone Strata, permitiendo conectar herramientas como Cursor o Claude Code sin enviar código a la nube.
- Procesamiento de documentos confidenciales: al ejecutarse íntegramente en el equipo del usuario, es adecuado para resumir contratos, informes médicos o material legal que no puede salir de la organización.
- Prototipado de agentes con razonamiento: el modo thinking activado por defecto y la posibilidad de ajustar temperature y top_p permiten construir flujos multi-paso para tareas de planificación y análisis.
- Generación de código en pipelines de CI/CD: con el endpoint local es posible automatizar revisiones de código, generación de tests o documentación técnica sin depender de APIs externas.
- Educación e investigación: investigadores pueden reproducir experimentos con un modelo MoE de 35B en una estación de trabajo con GPU de 24-32 GB, gracias a los packs Balanced y Ultra.
- Chat de atención al cliente en entornos air-gapped: organizaciones con requisitos de aislamiento de red pueden desplegar el modelo en local para conversaciones multi-turno, aunque la longitud de contexto no está documentada.
- Evaluación de cuantizaciones: los tres packs permiten estudiar el impacto de la compresión en la calidad de un MoE, comparando la fidelidad reportada (97,6 % vs. 89,3 %) frente al modelo en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas de fidelidad de cuantización frente al modelo original en BF16:

| Pack | Tamaño | Mismo siguiente token | Top 5 del original en top 5 del pack | Deriva (KL) | Cambia palabra segura |
|---|---:|---:|---:|---:|---:|
| Ultra | 28,08 GB | 97,622 % | 100,000 % | 0,013379 | 0,04 % |
| Balanced | 22,64 GB | 96,788 % | 99,983 % | 0,026649 | 0,13 % |
| Compact | 11,49 GB | 89,288 % | 99,514 % | 0,213052 | 3,69 % |

Estas métricas se obtuvieron sobre 36 prompts, 160 tokens por prompt (5.760 tokens en total). El prompt más difícil puntuó 91,87 % en Ultra, 90,62 % en Balanced y 75,62 % en Compact. El autor advierte que un único conjunto de 36 prompts no refleja el comportamiento en todo tipo de tareas.

## Requisitos de hardware

- VRAM mínima: 6 GB para arrancar cualquier pack (con offloading a RAM/disco); la model card indica que funciona en Mac con 16 GB o más.
- GPU recomendada por pack: Compact en 12 GB, Balanced en 24 GB, Ultra en 32 GB.
- Fichero de lookup PLE adicional: 11,52 GB en Q4 (o 21,76 GB en Q8_0 en equipos con RAM abundante); no consume VRAM.
- GPU de consumo compatibles: tarjetas de 12 GB (RTX 3060, 4070), 24 GB (RTX 3090, 4090) y 32 GB (RTX 5090 o profesionales como A100/H100 para mayor holgura).
- Despliegue: exclusivamente mediante el runtime Strata (versión 0.2.26 o superior), disponible para Windows, Linux y Mac; expone un endpoint compatible con OpenAI en el puerto 8080.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles, ya que los packs usan formato propietario `.strata`.
- Latencia y throughput: no disponibles; la model card solo indica que con menos memoria las respuestas son más lentas pero cualitativamente iguales.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strata | 35B (20,48B en safetensors) | ~3B | no disponible | Apache 2.0 | `.strata`, `.gguf` (PLE) vía Strata |
| Qwen4-35B-A3B (original) | 35B | ~3B | no disponible | Apache 2.0 | safetensors, BF16 |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento.

## Limitaciones y advertencias

- El pack Compact pierde calidad de forma apreciable: cambia una palabra "segura" del original en el 3,69 % de los casos, frente al 0,04 % de Ultra.
- Las métricas de fidelidad se basan en un único conjunto de 36 prompts; el autor reconoce que no cubren todo tipo de tareas.
- El modelo base puede alucinar y presentar sesgos heredados de sus datos de entrenamiento; no se documentan mitigaciones específicas.
- La longitud de contexto no está publicada, lo que impide planificar despliegues con requisitos de contexto largo.
- Los idiomas soportados no están documentados; no se puede garantizar calidad en castellano sin evaluación previa.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Los packs usan un formato propietario (`.strata`) y requieren el runtime Strata; no son compatibles con vLLM, llama.cpp u Ollama.
- El repositorio no registra descargas ni likes, y el ecosistema Strata es muy reciente; la madurez y el soporte a largo plazo son inciertos.
- La discrepancia entre los 35B declarados y los 20,48B en safetensors conviene verificarla antes de dimensionar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Repositorio GitHub de Strata: https://github.com/Niko1221/Strata
- Descargas del runtime Strata: https://github.com/Niko1221/Strata/releases/latest
- Sitio web de Strata: https://www.stratat.com/en
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
