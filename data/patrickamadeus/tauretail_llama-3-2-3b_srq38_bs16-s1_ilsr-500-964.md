# patrickamadeus/tauretail_Llama-3.2-3B_SRq38_bs16-s1_ILSR.500.964

## Resumen

tauretail_Llama-3.2-3B_SRq38_bs16-s1_ILSR.500.964 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint intermedio de un proceso de entrenamiento supervisado (SFT) orientado a tareas de agente conversacional en el dominio del comercio minorista (retail), evaluado sobre el benchmark tau-bench retail.

El checkpoint corresponde al paso 500 de un schedule de 964 pasos, es decir, una instantanea tomada a mitad del entrenamiento (aproximadamente 1,04 epocas sobre 7.698 filas). El nombre codifica toda la metadata del experimento: benchmark (tauretail), modelo base (Llama-3.2-3B), brazo experimental (SRq38), batch efectivo (16 filas por paso) y la etapa de entrenamiento (ILSR.500.964). Los pesos se distribuyen en formato safetensors y el repositorio ocupa 7,2 GB.

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible (vinculado al repositorio github.com/patrickamadeus/imagined-experience) mas que de un modelo listo para produccion. Resulta util para quienes estudian el ajuste fino de Llama-3.2-3B para agentes con tool calling en dominios especificos, y para reproducir los resultados reportados en tau-bench retail.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo del base Llama-3.2-3B: 131.072 tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (heredados del base Llama-3.2-3B-Instruct, pero no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.606 millones de parametros. El entrenamiento se realizo con LlamaFactory en modo SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 1. El batch efectivo fue de 16 filas por paso, donde un paso equivale a una actualizacion del optimizador.

Los datos de la etapa 1 (ILSR) combinan dos fuentes mezcladas y barajadas: 4.838 trayectorias de retail de APIGen-MT-5k (semilla 0), limpiadas y reproducidas en tau-bench, con una fila por respuesta del agente; y 2.860 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del modelo base y sus resultados reales, filtradas con el propio modelo base. En total, 7.698 filas. El checkpoint publicado corresponde al paso 500 de 964, es decir, a mitad del schedule. El estado del optimizador no se publica; solo los pesos. El directorio `resume/` del repo contiene la configuracion exacta, los hashes del dataset y el commit de git.

## Capacidades

- Generacion de texto y conversacion multi-turno en el dominio del comercio minorista (retail), heredadas del base Llama-3.2-3B-Instruct.
- Razonamiento de agente con tool calling: el entrenamiento se realizo sobre trayectorias de tau-bench, que implican llamadas a herramientas y ejecucion de acciones en un entorno simulado.
- Razonamiento multi-paso: las trayectorias de entrenamiento incluyen hasta 30 pasos de agente por tarea.
- Capacidades de reflexion: parte de los datos de entrenamiento son filas de reflexion sobre alternativas y resultados reales.
- Capacidades multilingues: no declaradas en la model card; se asume herencia del base, pero no hay confirmacion.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre ajuste fino de agentes: el checkpoint sirve para estudiar como evoluciona el rendimiento de un agente de retail a lo largo del schedule de SFT (paso 500 de 964), comparando con el base y con checkpoints posteriores.
- Reproduccion de experimentos en tau-bench retail: permite replicar el resultado reportado de 24,8 de exito (pass^1) sobre las 115 tareas de test con 4 ensayos y 30 pasos de agente.
- Desarrollo de agentes de atencion al cliente en retail: el modelo esta entrenado sobre trayectorias de comercio minorista con tool calling, lo que lo hace adecuado como punto de partida para prototipos de gestion de pedidos, devoluciones o consultas de inventario en un entorno simulado.
- Estudio de destilacion y reflexion sintetica: las filas de reflexion generadas por Qwen3.8-27B-FP8 y filtradas con el base permiten analizar el impacto de datos sinteticos de reflexion en el rendimiento del agente.
- Base para ajustes posteriores: al ser un full fine-tune en safetensors, puede servir como inicializacion para etapas adicionales de SFT o DPO en dominios relacionados.
- Evaluacion de robustez de agentes de 3B: util para medir el techo de rendimiento de un modelo de 3.000 millones de parametros en tareas de agente con tool calling frente a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| tau-bench retail (115 tareas de test, 4 ensayos, 30 pasos de agente, temperatura 0) | exito pass^1 | 24,8 (checkpoint en la actualizacion 500 de 964) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. El unico dato reportado es el de tau-bench retail. No se dispone de la comparacion con el modelo base ni con otros checkpoints del mismo schedule.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB. No se publican versiones cuantizadas en el repo.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), transformers con accelerate.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| tauretail_Llama-3.2-3B_SRq38 (este) | 3.606 M | 4.096 (entrenamiento) | llama3.2 | Ajuste fino de agente retail, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3.210 M | 131.072 | llama3.2 | Instruccion general, sin especializacion en retail |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 | Apache 2.0 | Instruccion general, tool calling |
| Phi-3.5-mini-instruct | 3.820 M | 128.000 | MIT | Instruccion general, contexto largo |

La comparacion de rendimiento en tau-bench retail con estos modelos no esta disponible en la informacion proporcionada. El modelo base Llama-3.2-3B-Instruct tiene un contexto nativo mucho mayor (131.072 tokens) que la longitud de entrenamiento de este checkpoint (4.096 tokens), lo que puede limitar su uso en conversaciones largas si no se gestiona adecuadamente.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 964, por lo que el entrenamiento no esta completado y el rendimiento puede no ser el final del schedule.
- Dominio muy especifico: entrenado exclusivamente sobre trayectorias de retail de tau-bench, por lo que su rendimiento fuera de ese dominio no esta validado.
- Contexto de entrenamiento limitado a 4.096 tokens, muy por debajo del contexto nativo del base; puede degradarse en conversaciones largas.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad ni de tasa de alucinacion; al ser un modelo de 3B ajustado sobre datos sinteticos, el riesgo persiste.
- Sesgos: no se documentan analisis de sesgo; los sesgos del base Llama-3.2-3B-Instruct se heredan y pueden amplificarse con los datos de ajuste.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de la licencia Llama 3.2 antes de cualquier despliegue en produccion.
- Estado del optimizador no publicado: no es posible reanudar el entrenamiento desde este checkpoint sin la configuracion y el estado originales.
- Un solo resultado de evaluacion (pass^1) con 4 ensayos y 30 pasos de agente; no se reportan intervalos de confianza ni pass^4.
- Sin cuantizaciones publicadas ni versiones GGUF; requiere conversion manual para despliegue en llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_SRq38_bs16-s1_ILSR.500.964
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- tau-bench (benchmark): no disponible en la informacion proporcionada
- APIGen-MT-5k (dataset): no disponible en la informacion proporcionada
- LlamaFactory: no disponible en la informacion proporcionada
