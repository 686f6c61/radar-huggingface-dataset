# willyb23/GLM-5.4-MXFP4-FP8-Dense

## Resumen

GLM-5.4-MXFP4-FP8-Dense es una cuantización del modelo GLM-5.4 de Z.ai, publicada por el usuario willyb23 en Hugging Face. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 386.766.156.802 parámetros en pesos totales (el autor lo describe como "754B" en el título del README), que mantiene el modelo completo sin podar y lo comprime hasta 414 GB frente a los aproximadamente 780 GB de la versión original, una reducción de 366 GB.

La relevancia de esta versión radica en su método de cuantización: los expertos MoE se almacenan en MXFP4 (4 bits) mediante un proceso de calibración sobre 368.000 tokens de código, llamadas a herramientas, documentación, matemáticas y prosa, mientras que las capas densas se mantienen en FP8 con los valores originales de Z.ai (99,99% sin cambios). El autor reporta una divergencia KL de 0,047 nats respecto al modelo original, frente a 0,078 nats de la build NVFP4 de RadixArk.

El checkpoint está diseñado específicamente para despliegues en cuatro DGX Spark, donde el autor reporta 32-33 tokens por segundo en un agente de código con contexto de hasta 500.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con capas densas; transformador (etiqueta `glm_loop`) |
| Parametros totales | 386.766.156.802 (según metadatos del Hub; el autor menciona 754B en el título) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 500.000 tokens por petición medidos en DGX Spark; 507.000 tokens de caché KV en total |
| Tipos de cuantizacion | MXFP4 (expertos, 4 bits) y FP8 (capas densas, 8 bits); formato compressed-tensors |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | `other` (licencia `glm-5.4`, archivo LICENSE en el repo) |
| Formato de pesos | safetensors (compressed-tensors), librería vllm |

## Arquitectura y entrenamiento

El modelo base es zai-org/GLM-5.4, una arquitectura MoE de tipo transformador con 19.200 expertos según el detalle del proceso de calibración descrito en la model card. La versión cuantizada conserva todos los parámetros sin poda: los expertos se comprimen a 4 bits con cuantización MXFP4 y las capas densas permanecen en 8 bits FP8.

La innovación técnica principal es el método de calibración de expertos. A diferencia de la cuantización por redondeo al valor más cercano, cada uno de los 19.200 expertos se ajustó al texto que realmente procesa: el autor ejecutó 368.000 tokens de código en varios lenguajes, llamadas a herramientas, documentación, matemáticas y prosa a través de GLM-5.4 y registró las activaciones que entran en cada capa de expertos. Después, los pesos de cada experto se redondearon secuencialmente compensando cada error con los pesos aún libres (enfoque tipo GPTQ), usando los tokens que el modelo original envía realmente a ese experto y ya redondeados a 8 bits. El resultado reportado es una desviación del 11,9% en la salida de los expertos respecto a los originales de Z.ai, frente al 16,4% de la build MXFP4 de RadixArk. No se detallan datos de entrenamiento ni procesos de RLHF/DPO del modelo base en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo `reasoning_effort` configurable (el autor usa el nivel "high" en sus pruebas).
- Programación y tareas de código: HumanEval (164 tareas) resuelto con 160 aciertos a la primera.
- Matemáticas: GSM8K con 198 aciertos de 200 preguntas en cinco ejecuciones (196-199).
- Llamada a herramientas (tool calling) y uso en agentes: los benchmarks del autor ejecutan agentes que leen código, corrigen errores mediante tool calls y lanzan tests.
- Razonamiento multi-paso y conversaciones de largo alcance (hasta 500.000 tokens).
- Decodificación especulativa con el mecanismo "dflash" (etiqueta `speculative-decoding`), que el autor reporta como responsable de parte del rendimiento en generación.
- Compatible con compressed-tensors y el ecosistema vLLM/transformers.

## Casos de uso

- **Agente de código en producción sobre DGX Spark**: el autor demuestra un agente que lee un proyecto de 36.000 tokens, corrige dos errores mediante tool calls y ejecuta los tests en 14 segundos con 32-33 tokens por segundo. Es adecuado porque el modelo mantiene contexto largo en caché (500.000 tokens) y automatiza ciclos de depuración completos.
- **Dos agentes concurrentes en un mismo nodo**: en sus pruebas, dos agentes trabajan simultáneamente a 18-19 tokens por segundo cada uno con 26 tokens por segundo al escribir archivos, demostrando viabilidad para equipos pequeños sobre cuatro DGX Spark.
- **Revisión de repositorios extensos**: con 507.000 tokens de caché KV agregada y lectura de prompts de 247.000 tokens en 324 segundos, permite analizar bases de código grandes sin trocear el contexto.
- **Recuperación de conversaciones largas**: el autor reporta que una conversación de 104.000 tokens se reanuda en 2,3 segundos tras reiniciar el motor (opción de caché persistente), útil para asistentes con historiales extensos.
- **Inferencia en hardware de gama DGX Spark / GB10**: al ocupar 414 GB, cabe en cuatro DGX Spark y evita GPUs de centro de datos, lo que reduce coste para despliegues locales con licencia propia.
- **Evaluación de cuantizaciones en investigación**: la metodología de calibración de expertos basada en tokens reales (368.000 tokens de código y documentación) sirve como referencia para replicar o comparar técnicas de cuantización MoE.
- **Tareas de matemáticas y razonamiento estructurado**: con 198/200 en GSM8K y soporte de JSON en los ejemplos de throughput del autor (35,8 tokens por segundo en JSON), es viable para pipelines que generan salida estructurada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (primeras 200 preguntas) | 198 correctas (196-199 en cinco ejecuciones) | Igual que la build NVFP4 de RadixArk |
| HumanEval (164 tareas) | 160 resueltas a la primera (160-161 en cuatro ejecuciones) | — |
| Divergencia KL (próximo token) | 0,047 nats | Frente a 0,078 nats de la build NVFP4 de RadixArk |
| Desviación de salida de expertos | 11,9% | Frente a 16,4% de la build MXFP4 de RadixArk |

Rendimiento medido por el autor en cuatro DGX Spark (según su model card):

| Métrica | Valor |
|---|---|
| Tokens por segundo por agente | 32-33 general; 36-40 al escribir archivo |
| Dos agentes simultáneos | 18-19 tokens/s cada uno; 21 con proyectos cargados; 26 al escribir archivo |
| Lectura de prompts nuevos | 6,4 s / 24 s / 119 s / 324 s para 5.900 / 24.000 / 104.000 / 247.000 tokens |
| Tokens por petición | 500.000; 507.000 en caché |
| Latencia primer token (siguiente paso) | 0,7 s con un agente; 1,1 s con dos |
| Escritura en prosa / código / matemáticas / JSON | 26,6 / 26,1 / 34,9 / 35,8 tokens/s |

No se han publicado resultados de MMLU u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- **VRAM/tamaño**: 414 GB en disco para esta cuantización (frente a los ~780 GB del original; reducción de 366 GB).
- **GPU recomendadas**: cuatro DGX Spark (GB10) para la receta objetivo del autor; para máquinas con RTX PRO 6000 el autor remite a su build NVFP4-FP8-Dense. En otras GPUs funciona como checkpoint compressed-tensors estándar con la imagen de vLLM para GLM-5.4.
- **GPU de consumo**: no cabe en GPUs de consumo individuales como RTX 4090 por el volumen de pesos (414 GB).
- **Opciones de despliegue**: vLLM (imagen oficial GLM-5.4); el directorio `serve/` proporciona Dockerfile con parches, configuraciones y script de arranque porque la imagen de vLLM no arranca el modelo en DGX Spark sin cambios. También compatible con transformers.
- **Latencia y throughput**: 32-33 tokens/s por agente en cuatro DGX Spark; primer token tras 0,7 s; lectura de 24.000 tokens en 24 s.

## Comparativa con modelos similares

| Modelo / receta | Tamaño | Contexto | Rendimiento reportado | Licencia |
|---|---|---|---|---|
| **Esta build** | 414 GB | 500.000 tokens por petición | 26,6-35,8 tokens/s; ~1.000 tokens/s en lectura de prompts | glm-5.4 |
| Int4-Int8 mix, vLLM | no disponible | 262.144 (1M en modo lento) | 21,7-28,2 tokens/s; 547-633 tokens/s en lectura | no disponible |
| NVFP4, vLLM (DevQuasar) | no disponible | 262.144 | 17,8-25,2 tokens/s; 257.000 tokens en ~13 min | no disponible |
| Mismos pesos en Flare | no disponible | hasta 300.000 | 26-34 tokens/s; 999 t/s a 8.000 tokens | no disponible |
| Build NVFP4 de RadixArk | no disponible | no disponible | KL 0,078 nats; GSM8K y HumanEval equivalentes | no disponible |

El propio autor señala que para muchas peticiones cortas simultáneas las recetas intermedias (Int4-Int8 y NVFP4 con vLLM) son mejores opciones por su mayor concurrencia (16 y 32 peticiones frente a 4 de esta build); esta versión está optimizada para uno o dos agentes de código con contextos largos.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se declaran otros idiomas.
- Licencia `other` (archivo LICENSE `glm-5.4`): es necesario revisar los términos específicos antes de uso comercial; no se detallan restricciones en la información disponible.
- La receta de arranque en DGX Spark requiere parches propios (`serve/`) porque la imagen oficial de vLLM no funciona directamente; en otras GPUs el soporte es el estándar de compressed-tensors, sin garantías de rendimiento equivalente.
- Concurrencia limitada a 4 peticiones simultáneas; no es adecuado para cargas de muchas peticiones cortas en paralelo.
- Riesgo de alucinación inherente a los modelos de lenguaje; los benchmarks del autor (GSM8K, HumanEval) son de muestra pequeña y con prompts propios, no comparables directamente con otros informes.
- Las métricas de rendimiento (tokens/s, contextos de 500.000 tokens) provienen de una única configuración de hardware (cuatro DGX Spark) y de pruebas del autor; pueden variar en otros entornos.
- La cuantización a 4 bits introduce degradación medible: KL de 0,047 nats y 11,9% de desviación en expertos respecto al modelo original.
- La discrepancia entre el título del README ("754B") y los metadatos del Hub (386.766.156.802 parámetros) no está explicada en la información disponible; conviene verificarla antes de dimensionar despliegues.
- El directorio `serve/` y los parches no están auditados externamente según la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willyb23/GLM-5.4-MXFP4-FP8-Dense
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Build NVFP4 del autor: https://huggingface.co/willyb23/GLM-5.4-NVFP4-FP8-Dense
- Build NVFP4 de RadixArk: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Receta Int4-Int8 para DGX Spark: https://github.com/tonyd2wild/GLM-5.4-Int4-Int8Mix-4x-DGX-Spark
- Build NVFP4 de DevQuasar: https://huggingface.co/DevQuasar/zai-org.GLM-5.4-NVFP4
- Mismos pesos en Flare: https://huggingface.co/kil0rk/GLM-5.4-MXFP4-FP8-Dense-FLARE
