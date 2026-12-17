# Spreadsheet-RL/Spreadsheet-RL-8B

## Resumen

Spreadsheet-RL-8B es un checkpoint de un agente de hoja de calculo de 8.190.735.360 parametros, desarrollado por el equipo Spreadsheet-RL y derivado de `Qwen/Qwen3-8B` mediante post-entrenamiento con aprendizaje por refuerzo (GRPO) con recompensas basadas en resultado. Su objetivo es resolver tareas realistas de Microsoft Excel de varios turnos: interpretar instrucciones en lenguaje natural, manipular libros de calculo mediante herramientas nativas de hoja de calculo y ejecutar codigo en sandbox, con recompensas calculadas por un servicio asincrono de recálculo en Excel.

El checkpoint liberado corresponde al paso 35 del entrenamiento, el mejor observado, y esta pensado para usarse junto con el arnes de agente y el entorno Spreadsheet Gym. Cargarlo como un modelo de chat convencional permite inspeccionarlo, pero no reproduce los resultados publicados sin el conjunto de herramientas y el pipeline de evaluacion. El trabajo ha sido aceptado como poster en ICLR 2027 y se distribuye con licencia Apache-2.0, heredada del modelo base.

Su relevancia actual radica en que demuestra que el RL basado en resultado sobre un entorno de herramientas especifico mejora de forma medible a un modelo de 8B en una tarea de agente poco cubierta: pasa de 16,7 a 22,3 de Pass@1 en SpreadsheetBench con el arnes completo, un incremento de 5,6 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; limites de entrenamiento: 8.192 tokens de prompt y 24.576 de respuesta |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-8B`, un transformer decoder-only de 8.190.735.360 parametros, y se post-entrena con GRPO (Group Relative Policy Optimization) con regularizacion KL frente a un modelo de referencia congelado, 1 epoca PPO y un coeficiente de KL de 0,001 con KL de baja varianza. El entrenamiento se realiza en Spreadsheet Gym, un entorno multi-turno de Microsoft Excel 365 que incluye herramientas nativas de hoja de calculo, ejecucion de codigo en SandboxFusion y un servicio asincrono de recálculo y recompensa basado en Excel.

Los datos de entrenamiento son el split de entrenamiento de Spreadsheet-RL: 5.928 tareas de ExcelForum filtradas. La configuracion usa 128 prompts por paso con 8 rollouts por prompt (1.024 rollouts por paso), muestreo con temperatura 0,6, top-p 0,95 y top-k 20, optimizador AdamW con tasa de aprendizaje 2e-6, weight decay 0,01 y planificador constante, mini-batch de 64 para la actualizacion del actor con tamanos de batch dinamicos. El muestreador de tareas es una mezcla consciente de la dificultad, excluyendo el nivel 5. El entrenamiento se ejecuto en 2 nodos con 4 GPU cada uno. La innovacion principal no es arquitectonica sino de entorno: el diseno de interaccion nativo de hoja de calculo, el acceso completo a herramientas y las recompensas calculadas por recálculo real en Excel.

## Capacidades

- Generacion de texto conversacional en ingles orientada a tareas de hoja de calculo.
- Uso de herramientas (tool calling) especificas de hoja de calculo dentro del arnes Spreadsheet Gym.
- Ejecucion de codigo en sandbox (SandboxFusion) para manipular libros de calculo.
- Razonamiento multi-turno y de varios pasos como agente, con hasta 24.576 tokens de respuesta por turno.
- Manipulacion de libros de Microsoft Excel: formulas, rangos, celdas y recálculo.
- Capacidad de seguir instrucciones en lenguaje natural para transformar hojas de calculo.
- Idiomas: solo ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Automatizacion de tareas de Excel en empresas: el modelo puede recibir una instruccion en lenguaje natural y ejecutar una secuencia de acciones sobre un libro mediante las herramientas de Spreadsheet Gym, con recálculo real para verificar el resultado.
- Limpieza y normalizacion de hojas de calculo: aplicar transformaciones sobre rangos, eliminar duplicados o reformatear columnas ejecutando codigo en el sandbox y comprobando el resultado con el servicio de recálculo.
- Generacion y depuracion de formulas: el agente puede inspeccionar celdas, proponer formulas y verificar su resultado en Excel, lo que resulta adecuado para tareas donde la correccion sintactica no basta.
- Evaluacion de agentes de hoja de calculo: el checkpoint sirve como referencia reproducible para comparar arneses, conjuntos de herramientas y estrategias de RL sobre SpreadsheetBench.
- Investigacion en RL para agentes: al estar entrenado con GRPO sobre un entorno de herramientas con recompensas basadas en resultado, es un punto de partida para estudiar escalado de RL en tareas de agente.
- Asistentes para analisis de datos tabulares: dentro del arnes, el modelo puede combinar lectura de hojas, ejecucion de codigo y recálculo para responder preguntas sobre un libro de calculo.
- Integracion en pipelines de automatizacion de oficina: al exponerse como endpoint compatible con text-generation-inference, puede conectarse a un orquestador que gestione las llamadas a herramientas y el estado del libro.

## Benchmarks y rendimiento

| Benchmark | Base (Qwen3-8B) | + arnes de agente y herramientas completas | Spreadsheet-RL-8B (paso 35) |
|---|---:|---:|---:|
| SpreadsheetBench Pass@1 | 15,9 | 16,7 | 22,3 |

El checkpoint del paso 35 es el mejor observado y mejora en 5,6 puntos porcentuales el resultado previo al RL con el arnes completo. La model card advierte de que la comparacion con la version de 4B no es limpia: el 4B parte de `Qwen/Qwen3-4B-Thinking-2507`, un checkpoint posterior a la serie Qwen3 original, por lo que tamano y antiguedad del modelo base estan confundidos. Bajo el arnes completo, el 8B queda por detras del 4B tanto antes del RL (16,7 frente a 19,3) como despues (22,3 frente a 23,4). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 16,4 GB en safetensors, lo que corresponde a pesos en precision de 16 bits para 8.190.735.360 parametros.
- GPU recomendadas: no se especifican en la model card. El entrenamiento se realizo en 2 nodos con 4 GPU cada uno, sin detallar el modelo de GPU.
- Encaje en GPU de consumo: no disponible; con 8.190.735.360 parametros en 16 bits no cabe en GPU de consumo de gama media sin cuantizacion, y no se publican variantes cuantizadas.
- Opciones de despliegue: transformers (codigo de ejemplo en la model card con `AutoModelForCausalLM` y `trust_remote_code=True`), text-generation-inference y endpoints compatibles segun los tags del Hub. Para reproducir resultados se requiere el arnes Spreadsheet-RL, Spreadsheet Gym y el pipeline de recompensa y evaluacion del repositorio de codigo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SpreadsheetBench Pass@1 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Spreadsheet-RL-8B | 8.190.735.360 | no disponible | 22,3 (arnes completo) | Apache-2.0 | Hugging Face |
| Spreadsheet-RL-4B | no disponible | no disponible | 23,4 (arnes completo) | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3-8B (base) | 8.190.735.360 | no disponible | 15,9 (sin arnes); 16,7 (con arnes completo) | Apache-2.0 (segun modelo base) | Hugging Face |

La comparacion directa con otros agentes de hoja de calculo no esta disponible en la informacion proporcionada. La advertencia sobre la comparacion entre 4B y 8B debe tenerse en cuenta: el 4B parte de un checkpoint base mas reciente.

## Limitaciones y advertencias

- El checkpoint esta disenado para el arnes Spreadsheet-RL; cargarlo como modelo de chat convencional no reproduce los resultados publicados.
- Solo soporta ingles segun los metadatos del modelo.
- La longitud de contexto efectiva no esta documentada; los limites de entrenamiento son 8.192 tokens de prompt y 24.576 de respuesta, lo que puede restringir tareas con prompts largos.
- La evaluacion se limita a SpreadsheetBench; no hay datos publicados sobre generalizacion a otras tareas de agente o de codigo.
- Riesgo de alucinacion en formulas y acciones sobre celdas si el entorno no verifica el resultado; el pipeline de recálculo en Excel mitiga parcialmente este riesgo solo dentro del arnes.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0, lo que permite uso comercial, pero el modelo deriva de Qwen3-8B y su licencia debe respetarse.
- El modelo se entreno con 5.928 tareas filtradas de ExcelForum y un muestreador que excluye el nivel de dificultad 5, lo que puede limitar el rendimiento en tareas de dificultad alta.
- No se publican variantes cuantizadas ni estimaciones de VRAM, lo que complica el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Spreadsheet-RL/Spreadsheet-RL-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo de 4B: https://huggingface.co/Spreadsheet-RL/Spreadsheet-RL-4B
- Dataset: https://huggingface.co/datasets/Spreadsheet-RL/Spreadsheet-RL
- Codigo: https://github.com/Spreadsheet-RL/Spreadsheet-RL
- Pagina del proyecto: https://spreadsheet-rl.github.io/
- arXiv: https://arxiv.org/abs/2605.22642
- OpenReview: https://openreview.net/forum?id=XXce8BsDpV
