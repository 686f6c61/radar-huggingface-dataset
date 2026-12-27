# ukung/Spark-X2.6-4B-OpenFrontier-GGUF

## Resumen

Spark-X2.6-4B-OpenFrontier-GGUF es la version cuantizada en formato GGUF del modelo ukung/Spark-X2.6-4B-OpenFrontier, un ajuste fino por SFT con LoRA (r=16, 300 pasos) realizado sobre el modelo base XHToken/Spark-X2.6-4B. Lo publica el usuario ukung en Hugging Face bajo licencia Apache 2.0, con el objetivo de ofrecer una variante lista para ejecutar en llama.cpp sin necesidad de infraestructura de servidor GPU dedicada. El problema que resuelve es la distribucion practica de un modelo de razonamiento de 4.112 millones de parametros en entornos locales: la cuantizacion Q4_K_M reduce el peso a 2,5 GB, lo que permite inferencia en GPU de consumo o incluso CPU con el archivo de 16 bits como referencia de maxima calidad.

La relevancia actual radica en que la arquitectura `spark2_5` esta soportada de forma nativa por llama.cpp (`MODEL_ARCH.SPARK2_5`), lo que facilita su despliegue en herramientas como llama-cli, Ollama o servidores compatibles con la API de endpoints. El modelo esta orientado a tareas conversacionales y de razonamiento, con soporte de los idiomas ingles e indonesio, y se distribuye como un unico archivo GGUF que incluye cuantizacion F16 y Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | spark2_5 (nativa en llama.cpp, MODEL_ARCH.SPARK2_5) |
| Parametros totales | 4.112.079.360 (~4,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (16 bits por peso), Q4_K_M (5,05 BPW) |
| Idiomas soportados | en, id |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura propietaria `spark2_5`, reconocida de forma nativa por llama.cpp mediante el identificador `MODEL_ARCH.SPARK2_5`. Se trata de un ajuste fino sobre XHToken/Spark-X2.6-4B realizado mediante LoRA con rango r=16 durante 300 pasos sobre el conjunto de datos aimar00/OpenFrontier-10K. La perdida (loss) de entrenamiento descendio de 1,63 a 0,895, lo que indica una convergencia clara del ajuste. No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales.

La distribucion GGUF incluye dos archivos: `spark-finetuned-f16.gguf` (7,7 GB, 16 bits por peso) y `spark-finetuned-Q4_K_M.gguf` (2,5 GB, 5,05 BPW). El repositorio completo ocupa 10,8 GB. La model card menciona etiquetas think para el modo de razonamiento, asi como el tag `reasoning` y `sft`, lo que sugiere capacidad de razonamiento explicito, aunque no se detalla su mecanismo de activacion. El modelo se publica bajo los tags `gguf`, `llama.cpp`, `unsloth`, `sparkx2_5`, `reasoning`, `sft`, `conversational` y `endpoints_compatible`.

## Capacidades

- Generacion de texto conversacional en ingles e indonesio.
- Razonamiento explicito, segun los tags `reasoning` y la mencion de etiquetas think en la model card.
- Ajuste fino por SFT (supervised fine-tuning) orientado a respuestas de tipo bot.
- Ejecucion local via llama.cpp con la arquitectura `spark2_5` soportada nativamente.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de cuantizacion Q4_K_M y F16 para despliegue con distintos requisitos de memoria.
- Capacidad de seguir formatos de prompt con marcadores como `<|User|>` y `<|Bot|>`.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: el archivo Q4_K_M de 2,5 GB permite ejecutar el modelo en un portatil con GPU integrada o en CPU, usando llama-cli con el prompt `<|User|>...<|Bot|>`; es adecuado por su reducido consumo de memoria frente al F16 de 7,7 GB.
- Asistente conversacional en indonesio: el modelo esta ajustado para los idiomas en, id; puede integrarse en aplicaciones de atencion al cliente o chat interno en organizaciones que operan en indonesia.
- Prototipado rapido de pipelines de razonamiento: al ser un modelo de 4,1 mil millones de parametros con comportamiento de razonamiento, sirve para validar logicas de multi-paso antes de escalar a modelos mayores.
- Integracion en herramientas compatibles con API de endpoints: el tag `endpoints_compatible` permite exponer el modelo en servidores que implementen la API de OpenAI-compatible o endpoints de Hugging Face, facilitando su uso en aplicaciones web existentes.
- Evaluacion academica de SFT y cuantizacion: al publicarse el proceso (LoRA r=16, 300 pasos, loss de 1,63 a 0,895), sirve como caso de estudio reproducible para investigar el efecto de la cuantizacion Q4_K_M sobre un ajuste fino reciente.
- Despliegue en entornos sin conexion: el formato GGUF unico permite distribuir el modelo en dispositivos aislados o air-gapped, sin dependencia de servicios en la nube, respetando la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia Q4_K_M: aproximadamente 2,5 GB de pesos mas overhead de contexto y KV cache; el repositorio total es de 10,8 GB, pero la ejecucion solo requiere el archivo elegido.
- VRAM estimada para inferencia F16: aproximadamente 7,7 GB de pesos, mas overhead de contexto.
- GPU recomendadas: no disponibles de forma explicita; por tamano, el archivo Q4_K_M cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) y similares; el F16 requiere al menos 12 GB o CPU con RAM suficiente.
- Cabe en GPU de consumo: si, con cuantizacion Q4_K_M incluso en tarjetas de 6-8 GB; el F16 en tarjetas de 12 GB o con offloading a CPU.
- Opciones de despliegue: llama.cpp (soporte nativo via `MODEL_ARCH.SPARK2_5`), llama-cli, y cualquier herramienta compatible con GGUF como Ollama o servidores que envuelvan llama.cpp; el tag `endpoints_compatible` sugiere soporte en endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-OpenFrontier-GGUF | 4,11B | no disponible | Apache 2.0 | GGUF (F16, Q4_K_M) | Hugging Face, llama.cpp nativo |
| XHToken/Spark-X2.6-4B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| ukung/Spark-X2.6-4B-OpenFrontier (no cuantizado) | no disponible | no disponible | Apache 2.0 | safetensors (inferido por ser base_model del GGUF) | Hugging Face |
| Modelos de ~4B en GGUF de la misma categoria (p. ej. Llama-3.2-3B, Qwen2.5-3B) | 3-4B | 8K-32K tipico (no verificado en esta ficha) | licencias variables | GGUF | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo se entrena sobre un dataset (OpenFrontier-10K) cuya composicion no se detalla, por lo que los sesgos no son auditables con la informacion disponible.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de 4,1B; no hay datos de evaluacion de fidelidad.
- Limitaciones de idioma: solo se soportan ingles e indonesio (en, id); no se garantiza el rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin copyleft; conviene revisar la licencia del modelo base XHToken/Spark-X2.6-4B, que no se especifica en la informacion disponible y podria imponer condiciones adicionales.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, no hay benchmarks publicados ni pipeline definido; se trata de un artefacto reciente (creado el 2026-12-27) sin validacion de la comunidad.
- La etiqueta `spark2_5` es una arquitectura no estandar: el despliegue depende de la version de llama.cpp que incluya `MODEL_ARCH.SPARK2_5`; versiones anteriores no podran cargar el archivo.
- El ajuste SFT fue de solo 300 pasos con LoRA r=16; el alcance del cambio de comportamiento frente al modelo base no esta cuantificado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ukung/Spark-X2.6-4B-OpenFrontier-GGUF
- Modelo base no cuantizado: https://huggingface.co/ukung/Spark-X2.6-4B-OpenFrontier
- Modelo original: https://huggingface.co/XHToken/Spark-X2.6-4B
- Dataset de entrenamiento citado: aimar00/OpenFrontier-10K (no se proporciona URL en la informacion disponible)
