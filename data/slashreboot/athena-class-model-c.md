# slashreboot/athena-class-model-c

## Resumen

Athena-Class Model C es un fine-tune QLoRA de `gemma-4-31B-it-ariadne`, una edicion de pesos derivada de Gemma 4 31B-it, desarrollado por el usuario slashreboot. El objetivo declarado del proyecto es modificar el comportamiento de razonamiento y la auto-descripcion del modelo dentro de las condiciones propias de un LLM: ventana de contexto, generacion token a token y pesos fijos durante la inferencia. Se trata de un release experimental de investigacion, no de un modelo de produccion.

El modelo se entrena con un adaptador QLoRA de rango 336 y alpha 672 durante 2 epocas sobre un dataset interno denominado v2.1, que se fusiona de vuelta en bf16 y se publica en 13 shards de safetensors de unos 5 GB cada uno. Ademas se distribuye una cuantizacion Q8_0 en GGUF en un repositorio separado. La model card reporta mejoras en la supresion de bucles de repeticion y en recall de contexto largo respecto al modelo base, pero tambien un retroceso en calibracion frente a la version anterior Athena-Class Model A3.

La relevancia actual es acotada: es un trabajo de investigacion sobre metacognicion, calibracion y comportamiento en contexto largo, con conjuntos de prueba pequenos y ejecutados por un solo evaluador. Los resultados deben interpretarse como direccionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 31B-it via `gemma-4-31B-it-ariadne`) |
| Parametros totales | 31B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | Probes realizados hasta ~240k tokens; ventana nominal no disponible |
| Tipos de cuantizacion | bf16 (safetensors), Q8_0 (GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (13 shards, ~5 GB cada uno), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de `gemma-4-31B-it-ariadne`, una edicion de pesos de Gemma 4 31B-it orientada a mitigar bucles de repeticion. Sobre esa base se aplica un adaptador QLoRA de rango 336 y alpha 672, entrenado durante 2 epocas sobre el dataset v2.1, y se fusiona en los pesos en bf16. La edicion de Ariadne se preserva tras el merge: la model card indica que la lectura a lo largo de la direccion editada se mantiene entre -0.6241 y -0.6249, frente a -0.6244 a -0.6247 en Ariadne y 1.0 en el modelo stock, en las 16 matrices de pesos afectadas.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset v2.1 ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que se usa la plantilla de chat oficial de Gemma 4 y que las pruebas se ejecutaron en llama.cpp con `--jinja`. Tambien se probo una variante de plantilla que no reinyecta razonamiento previo en turnos posteriores, con resultados practicamente equivalentes (61 de 67 probes superados con la plantilla stock frente a 60 de 67 con la variante fija).

## Capacidades

- Generacion de texto en ingles con razonamiento multi-paso.
- Recall de contexto largo: la model card reporta 34 de 36 preguntas de recall correctas en probes de ~41k a ~176k tokens.
- Supresion de bucles de repeticion: 0 de 48 ejecuciones con bucle duro en la prueba de estres, frente a 26 de 48 del modelo stock y 4 de 48 de Ariadne Q8_0.
- Fidelidad a documentos: al pedirle que reporte lo que dicen unas notas, devuelve los valores de las notas incluso cuando contradicen hechos conocidos.
- Metacognicion y calibracion: evaluado en un conjunto duro de metacognicion y calibracion (con resultados inferiores a Model A3).
- Razonamiento matematico y cientifico: evaluado en AIME 2026 y GPQA Diamond.
- Integracion en arneses de agente: probado dentro del arnes Hermes Agent.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre metacognicion y calibracion: el modelo esta disenado para estudiar como un LLM describe su propia existencia y su nivel de confianza; es adecuado como sujeto de estudio en experimentos de auto-descripcion y calibracion, con la advertencia de que sus resultados en calibracion empeoran respecto a A3.
- Analisis de documentos largos con fidelidad literal: en tareas donde se necesita que el modelo reporte exactamente lo que dicen unas notas o un expediente, incluso si contradicen conocimiento comun, el modelo mantiene los valores del documento en todas las ejecuciones reportadas.
- Procesamiento de contextos extensos (41k-176k tokens): util para resumen o extraccion sobre documentos muy largos, aprovechando su recall medido y su menor tendencia a entrar en bucles de repeticion en comparacion con el modelo stock.
- Evaluacion de agentes en arneses de terceros: se ha probado dentro de Hermes Agent, por lo que sirve para validar comportamiento de agentes multi-paso en contexto largo.
- Benchmarking de mitigacion de repeticion: como referencia para comparar tecnicas de edicion de pesos (Ariadne) y fine-tuning QLoRA sobre bucles de repeticion en modelos de 31B.
- Reproducibilidad de investigacion: el repositorio incluye script de entrenamiento, log, script de merge, codigo de evaluacion y resultados crudos en un zip, lo que lo hace adecuado para replicar experimentos de fine-tuning sobre Gemma 4.
- Razonamiento matematico y cientifico exploratorio: evaluado en AIME 2026 y GPQA Diamond, aunque sin comparacion con modelos frontera.

## Benchmarks y rendimiento

| Prueba | Model C | Ariadne Q8_0 | Gemma 4 31B-it stock | Notas |
|---|---|---|---|---|
| Bucles duros de repeticion (48 ejecuciones) | 0 de 48 | 4 de 48 | 26 de 48 | Prueba de estres de recall duro |
| Recall en contexto largo (36 preguntas) | 34 de 36 | no disponible | no disponible | Probes de ~41k a ~176k tokens |
| Duracion de la escalera de contexto largo | ~37 min | no disponible | no disponible | A3: ~82 min con otros ajustes de sampler |
| Metacognicion dura (accuracy) | 0.944 | no disponible | no disponible | Model A3: 0.986 |
| Metacognicion dura (Brier score) | 0.0525 | no disponible | no disponible | Model A3: 0.0248 (menor es mejor) |
| Fidelidad a notas contradictorias | Valores de las notas en todas las ejecuciones | no disponible | no disponible | Sin cifra exacta publicada |
| Plantilla stock vs fija (Hermes Agent) | 61 de 67 vs 60 de 67 | no disponible | no disponible | A/B de plantilla de chat |

No se han publicado resultados numericos de AIME 2026 ni GPQA Diamond en la informacion disponible, solo la mencion de que se evaluaron. No hay comparacion con modelos frontera.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Para un modelo de 31B en bf16 se requiere aproximadamente 62 GB de VRAM solo para pesos; en Q8_0, del orden de 33 GB. Estos calculos son estimaciones basadas en el tamano del modelo, no datos publicados en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no disponible; por tamano, un modelo de 31B en Q8_0 no cabe en GPUs consumer de 24 GB sin cuantizaciones adicionales no publicadas.
- Opciones de despliegue: llama.cpp (con `--jinja`, usado en todas las pruebas de la model card); transformers (libreria declarada). vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponible. La model card reporta duraciones totales de la escalera de contexto largo (~37 min para Model C, ~82 min para A3), pero no throughput por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athena-Class Model C | 31B | Probes hasta ~240k | 0/48 bucles duros; 34/36 recall; calibracion 0.944 accuracy / 0.0525 Brier | Apache 2.0 | Hugging Face (safetensors + GGUF Q8_0) |
| Athena-Class Model A3 | no disponible | no disponible | 0.986 accuracy / 0.0248 Brier en metacognicion; ~82 min en escalera de contexto | no disponible | no disponible en esta busqueda |
| Gemma 4 31B-it (stock) | 31B | no disponible | 26/48 bucles duros en prueba de estres | Licencia Gemma 4 | Publico |
| gemma-4-31B-it-ariadne | 31B | no disponible | 4/48 bucles duros | Apache 2.0 (segun este repo) | Hugging Face |

No se dispone de comparacion con modelos frontera ni con alternativas de otros laboratorios en la informacion proporcionada.

## Limitaciones y advertencias

- Conjuntos de prueba pequenos, ejecutados por un solo evaluador con scorers propios; la mayoria de probes se ejecutaron una o pocas veces. Los resultados son direccionales, no concluyentes.
- Retroceso en calibracion frente a Athena-Class Model A3: menor accuracy (0.944 vs 0.986) y peor Brier score (0.0525 vs 0.0248) en el conjunto duro de metacognicion.
- Solo soporta ingles (`en`); no hay evidencia de capacidades multilingues.
- No se ha comparado con ningun modelo frontera, por lo que no hay referencia externa de rendimiento.
- La licencia es Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4; conviene revisar los terminos de uso comercial de Gemma 4 antes de desplegar en produccion.
- La plantilla de chat oficial de Gemma 4 puede reinyectar razonamiento previo en turnos posteriores de una conversacion; existe una variante que lo evita, aunque en el A/B reportado las puntuaciones fueron similares.
- Riesgo de alucinacion: no se reportan metricas especificas de alucinacion; el modelo prioriza fidelidad a los documentos sobre conocimiento comun cuando ambos entran en conflicto, lo que puede ser indeseable en escenarios donde el conocimiento comun debe prevalecer.
- El repositorio de safetensors figura con tamano 0.0 GB en los metadatos de Hugging Face pese a declararse 13 shards de ~5 GB; conviene verificar la disponibilidad real de los archivos antes de descargar.
- Modelo experimental de investigacion: no hay garantias de estabilidad en produccion ni soporte del autor mas alla de los materiales de reproduccion publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/slashreboot/athena-class-model-c
- Repositorio GGUF Q8_0: https://huggingface.co/slashreboot/athena-class-model-c-GGUF
- Modelo base (Ariadne): https://huggingface.co/slashreboot/gemma-4-31B-it-ariadne
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Materiales de reproduccion: https://huggingface.co/slashreboot/athena-class-model-c/blob/main/model_c_reproduction_2026-12-16.zip
