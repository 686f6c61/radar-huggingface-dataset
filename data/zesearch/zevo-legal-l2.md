# Zesearch/Zevo-Legal-L2

## Resumen

Zevo-Legal-L2 es un adaptador LoRA de tipo SFT (supervised fine-tuning) especializado en dominio legal, desarrollado por Zesearch sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. Se enmarca dentro del programa "Zevo" de evolucion autonoma de modelos, en el que el sistema Zevo selecciona de forma autonoma los datos de entrenamiento y los detalles de ejecucion, mientras que el metodo de entrenamiento y el modelo base los especifica el usuario. El checkpoint liberado corresponde a la iteracion 10, seleccionada por validacion y no necesariamente la ultima entrenada.

El modelo resuelve tareas de razonamiento juridico en ingles, fundamentalmente preguntas de opcion multiple sobre principios legales (MMLU-Law, MMLU-Pro-Law) y clasificacion de casos (CaseHOLD). Su relevancia radica en que documenta un flujo de "evolucion autonoma" reproducible: la run publica expone el diario del experimento y el historial de entrenamiento, y el adaptador se distribuye como pesos PEFT separados del modelo base.

Arquitectonicamente hereda todo del Llama-3.1-8B-Instruct subyacente (transformer decoder-only de 8B parametros, contexto de 128k tokens, licencia Llama 3.1), y el adaptador anade una capa ligera de especializacion legal. El repositorio ocupa 0,7 GB y solo contiene el adaptador, no los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (PEFT) sobre transformer decoder-only (Llama-3.1-8B-Instruct) |
| Parametros totales | 8B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama-3.1) |
| Tipos de cuantizacion | no disponible en la model card; el adaptador puede combinarse con cuantizaciones del base (4-bit, 8-bit) segun el stack PEFT, pero no se documenta |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Iteracion seleccionada | 10 |
| Metodo de entrenamiento | SFT |
| Run ID | a691a4f9-3a17-4a74-9519-b56da9ff1f03 |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante SFT sobre meta-llama/Llama-3.1-Instruct-8B. No se introducen cambios arquitectonicos propios: la innovacion esta en el proceso de generacion, en el que Zevo elige de forma autonoma los datos de entrenamiento y los detalles de ejecucion a nivel de autonomia L2, mientras que el metodo (SFT) y el modelo base los fija el usuario. El checkpoint retenido es el seleccionado por validacion, no necesariamente el ultimo de la iteracion.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo RLHF o DPO. Tampoco se describen innovaciones de inferencia como decodificacion especulativa o atencion lineal. La evaluacion se realizo de forma independiente y los resultados de test no se usaron para seleccionar el checkpoint, lo que reduce el riesgo de sobreajuste a la metrica de seleccion. El repositorio incluye pesos de inferencia, tokenizer, configuracion y metadatos de evaluacion, pero excluye el estado del optimizador y los logs internos de ejecucion.

## Capacidades

- Generacion de texto y razonamiento juridico en ingles, orientado a preguntas de opcion multiple sobre principios legales.
- Clasificacion y retencion de casos (evaluado en CaseHOLD).
- Razonamiento multi-paso guiado por prompt: el ejemplo de la model card pide identificar el principio aplicable, aplicarlo a los hechos y elegir la opcion, terminando con una linea "Final Answer: X".
- Conversacion multi-turno mediante el chat template de Llama-3.1 incluido en el repositorio.
- Capacidad de tool calling y function calling: no documentada especificamente para el adaptador; disponible de forma generica en el modelo base.
- Soporte de agentes: no documentado.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistencia en resolucion de examenes y tests de opcion multiple juridicos: el adaptador esta afinado para identificar el principio legal aplicable y emitir una respuesta final con formato controlado, lo que lo hace adecuado para prototipos de evaluacion formativa en derecho.
- Clasificacion automatica de casos judiciales: el rendimiento en CaseHOLD (en torno al 88 %) lo hace util para tareas de etiquetado y recuperacion de precedentes en corpus legales en ingles.
- Investigacion sobre evolucion autonoma de modelos: el adaptador y su run publica permiten reproducir y auditar el proceso de seleccion de datos y checkpoints por parte de Zevo.
- Generacion de borradores de analisis juridico con estructura fija: el formato de respuesta con "Final Answer" facilita el parseo en pipelines automatizados.
- Filtrado y triaje de consultas legales en ingles: puede clasificar consultas por area y principio aplicable antes de derivarlas a un especialista humano.
- Evaluacion comparativa de adaptadores legales: sirve como referencia para medir el efecto del SFT sobre Llama-3.1-8B en benchmarks juridicos estandar.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes (porcentajes; las medias de suite ponderan por igual cada benchmark dentro del split):

| Metrica | Valor (%) |
|---|---:|
| Media suite validacion | 59,08 |
| Media suite test | 60,26 |
| Baseline inicial test (comparacion del paper) | 51,27 |
| Human Ref. test (comparacion del paper) | 48,63 |

Benchmarks de validacion:

| Benchmark | Valor (%) |
|---|---:|
| MMLU-Law | 58,24 |
| MMLU-Pro-Law | 31,15 |
| CaseHOLD | 87,84 |

Benchmarks de test:

| Benchmark | Valor (%) |
|---|---:|
| MMLU-Law | 61,35 |
| MMLU-Pro-Law | 31,50 |
| CaseHOLD | 87,93 |

Nota: validacion y test usan conjuntos distintos y no deben compararse como intercambiables. Las comparaciones con baseline y Human Ref. pueden implicar modelos base diferentes; "Human Ref." designa un checkpoint de referencia disenado por humanos, no la precision humana.

## Requisitos de hardware

- VRAM estimada: el adaptador es ligero (repo de 0,7 GB), pero requiere cargar el modelo base de 8B. En FP16 se estiman en torno a 16 GB de VRAM; en cuantizacion 4-bit, aproximadamente 5-6 GB (estimacion orientativa, no documentada por el autor).
- GPU recomendadas: A100 o H100 para FP16 y mayor throughput; RTX 4090 (24 GB) suficiente para FP16; RTX 3090/4080 para cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB usando cuantizacion 4-bit del base y el adaptador PEFT.
- Opciones de despliegue: transformers + peft (flujo documentado), vLLM y TGI mediante fusion del adaptador en el base, llama.cpp/Ollama tras conversion a GGUF con merge previo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Legal-L2 | 8B (base) + LoRA | 128k | SFT legal en ingles | llama3.1 | Hugging Face (adaptador) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Instruccion general | llama3.1 | Hugging Face |
| Modelos legales especializados de 7-8B | ~7-8B | variable | SFT legal | variable | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada para una comparacion numerica directa; los unicos valores comparativos publicados son el baseline inicial (51,27 %) y Human Ref. (48,63 %) del paper de referencia.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara cobertura multilingue.
- Los scores describen la suite de evaluacion reportada y no garantizan fiabilidad en entradas arbitrarias; el autor advierte explicitamente de posibles salidas incorrectas o sesgadas.
- No sustituye el juicio legal profesional; no debe usarse como asesoramiento juridico en produccion.
- Riesgo de alucinacion en razonamiento juridico, especialmente en preguntas abiertas fuera del formato de opcion multiple.
- Licencia llama3.1: el uso comercial esta sujeto a los terminos del modelo base de Meta, y el acceso requiere aceptar las condiciones upstream en Hugging Face.
- El repositorio contiene solo el adaptador; es imprescindible cargar exactamente meta-llama/Llama-3.1-8B-Instruct y usar el tokenizer y chat template incluidos.
- Liberado para investigacion sobre evolucion autonoma; su idoneidad para produccion no esta validada.
- No se documentan sesgos especificos ni composicion del dataset de entrenamiento, lo que dificulta la auditoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Legal-L2
- Run publica: https://console.zevoai.dev/runs/a691a4f9-3a17-4a74-9519-b56da9ff1f03?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Law: https://huggingface.co/collections/Zesearch/zevo-law-6b14a9ed55c6efc2c72165ff
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
