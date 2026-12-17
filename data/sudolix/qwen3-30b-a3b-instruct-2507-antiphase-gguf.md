# sudolix/Qwen3-30B-A3B-Instruct-2507-Antiphase-GGUF

## Resumen

Qwen3-30B-A3B-Instruct-2507-Antiphase-GGUF es una cuantización del modelo Qwen3-30B-A3B-Instruct-2507 de Alibaba Qwen, publicada por el usuario sudolix. Se trata de una arquitectura Mixture-of-Experts (MoE) con 30.532.122.624 parámetros totales, de los cuales solo unos 3B se activan por token, lo que permite ejecutar un modelo de 30B en hardware de gama media. El archivo GGUF resultante ocupa 10,25 GB frente a los 32,5 GB del modelo original en precisión completa.

La relevancia de esta ficha radica en la técnica de compresión aplicada: Antiphase, un método desarrollado por Sudolix que, según las mediciones del autor, reduce la deriva (KL divergence) respecto al modelo original a 0,099, frente a 0,161 de la cuantización UD-IQ2_XXS de Unsloth o 0,214 de IQ2_M estándar de llama.cpp. El modelo conserva la plantilla de chat, el comportamiento y la licencia Apache 2.0 del original, y es compatible con el ecosistema llama.cpp (LM Studio, Ollama, llama-server).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (según modelo base Qwen3) |
| Parametros totales | 30.532.122.624 (~30,5B) |
| Parametros activos | ~3B por token (según model card) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | GGUF cuantizado con método Antiphase (10,25 GB, ~2,69 bpw equivalentes según comparativa del autor) |
| Idiomas soportados | Inglés (`en`, según metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo de 10,25 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-30B-A3B-Instruct-2507, un transformer con arquitectura Mixture-of-Experts de 30,5B parámetros totales y aproximadamente 3B activos por token. Esta dispersión permite que, aunque el modelo completo no quepa en una GPU de 8 GB, la inferencia sea rápida manteniendo los expertos en memoria del sistema mediante la opción `--cpu-moe` de llama.cpp. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica de esta publicación es la compresión Antiphase, que reduce el modelo de 32,5 GB a 10,25 GB. Según las mediciones del autor en una RTX 5060 Ti (16 de diciembre de 2026), el archivo mantiene una deriva de 0,099 (KL divergence) frente al original, con un 90,2% de coincidencia en la siguiente palabra y un 95,0% en GSM8K (primeras 200 preguntas). No es un fine-tune: conserva el comportamiento, la plantilla de chat y la licencia del modelo original.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat compatible con el modelo base.
- Razonamiento y matemáticas: 95,0% en GSM8K (200 preguntas) según el autor.
- Conocimiento general: 81,5% en MMLU y 93,9% en ARC (opción múltiple) según el autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (heredado del modelo base, pero no confirmado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos (`language: en`).
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en GPU de 8 GB: el modelo puede ejecutarse en una RTX 5060 Ti con 8 GB de VRAM y 32 GB de RAM del sistema usando `--cpu-moe`, respondiendo a unos 21 tokens por segundo. Adecuado para prototipos de chatbots privados sin depender de la nube.
- Razonamiento matemático y resolución de problemas: con un 95,0% en GSM8K (200 preguntas), es apto para asistentes de resolución de problemas aritméticos y explicación paso a paso en entornos educativos o de validación interna.
- Generación de texto en pipelines de CI/CD: al ser un GGUF estándar compatible con llama.cpp, puede integrarse en scripts de generación de documentación, resúmenes de commits o mensajes de release sin requerir GPUs de datacenter.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir el impacto de distintas técnicas de compresión (Antiphase, Unsloth UD-IQ2_XXS, IQ2_M) sobre el mismo modelo base en tareas de matemáticas y opción múltiple.
- Despliegue en estaciones de trabajo con RAM abundante: con 32 GB de memoria del sistema, el modelo completo cabe en RAM y puede servirse vía `llama-server` para uso personal o de equipo pequeño.
- Chat multi-turno en inglés: la plantilla de chat del modelo base y la naturaleza conversacional del pipeline (`text-generation`, tag `conversational`) lo hacen adecuado para asistentes en inglés con contexto moderado (el ejemplo usa 8192 tokens).

## Benchmarks y rendimiento

Datos publicados por el autor (Sudolix, 16 de diciembre de 2026, RTX 5060 Ti) comparando archivos de ~10,2-10,3 GB:

| Archivo | Tamano | Drift (KL, menor es mejor) | Misma siguiente palabra | GSM8K (200) |
|---|---|---|---|---|
| Antiphase (este archivo) | 10,25 GB | 0,099 | 90,2% | 95,0% |
| Unsloth UD-IQ2_XXS | 10,34 GB | 0,161 | 87,9% | 93,0% |
| llama.cpp IQ2_M | 10,17 GB | 0,214 | 86,0% | 93,5% |
| ByteShape IQ3_S (2,69 bpw) | 10,26 GB | 0,246 | 84,5% | 93,0% |
| llama.cpp automatic | 10,25 GB | 0,308 | 82,7% | 91,0% |

Resultados en opción múltiple (según el autor):

| Prueba | Antiphase | Original |
|---|---|---|
| ARC | 93,9% | 95,0% |
| MMLU | 81,5% | 83,7% |

El propio autor advierte que una ventaja de 1,5 a 4 puntos en 200 preguntas de GSM8K es demasiado pequeña para declararla una victoria. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~8 GB para el archivo GGUF de 10,25 GB con expertos en memoria del sistema (`--cpu-moe`); el archivo completo en VRAM requeriría ~10-11 GB.
- GPU recomendadas: RTX 5060 Ti de 8 GB (probada por el autor, ~21 tokens/s con 32 GB de RAM del sistema); GPUs con 12 GB o más pueden cargar el archivo completo en VRAM.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 8 GB y superiores con la configuración `--cpu-moe`; en GPUs de 12 GB o más, carga completa.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama (`ollama run hf.co/sudolix/Qwen3-30B-A3B-Instruct-2507-Antiphase-GGUF`), y cualquier aplicación basada en llama.cpp.
- Latencia y throughput estimados: ~21 tokens/s en RTX 5060 Ti 8 GB + 32 GB RAM del sistema (dato del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GSM8K 200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Antiphase (este archivo) | 30,5B totales / ~3B activos | No disponible | 95,0% | Apache 2.0 | GGUF 10,25 GB |
| Unsloth UD-IQ2_XXS | 30,5B totales / ~3B activos | No disponible | 93,0% | Apache 2.0 | GGUF 10,34 GB |
| llama.cpp IQ2_M | 30,5B totales / ~3B activos | No disponible | 93,5% | Apache 2.0 | GGUF 10,17 GB |
| ByteShape IQ3_S (2,69 bpw) | 30,5B totales / ~3B activos | No disponible | 93,0% | Apache 2.0 | GGUF 10,26 GB |

Todas las alternativas son cuantizaciones del mismo modelo base Qwen3-30B-A3B-Instruct-2507; la diferencia principal es la técnica de compresión y la deriva resultante respecto al original.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; heredados del modelo base Qwen3.
- Riesgo de alucinación: no cuantificado en la model card; el drift de 0,099 indica desviación respecto al original, no ausencia de alucinaciones.
- Limitaciones de idioma: los metadatos del Hub indican solo inglés (`en`); no se confirma soporte multilingüe.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; el autor indica que la única modificación es la compresión de pesos.
- Caveats para producción: la cuantización a ~2,69 bpw puede degradar tareas sensibles a precisión numérica; las mediciones del autor son en una sola GPU (RTX 5060 Ti) y con 200 preguntas de GSM8K, muestra pequeña. No hay datos de contexto máximo, tool calling ni rendimiento en agentes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de las cifras del autor.

## Enlaces

- Hugging Face: https://huggingface.co/sudolix/Qwen3-30B-A3B-Instruct-2507-Antiphase-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507/blob/main/LICENSE
- Discord de Sudolix: https://discord.gg/sudolix
- Contacto de Sudolix: contact@sudolix.com
