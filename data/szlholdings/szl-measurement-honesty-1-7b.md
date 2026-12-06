# SZLHOLDINGS/SZL-Measurement-Honesty-1.7B

## Resumen

SZL-Measurement-Honesty-1.7B (nombre de visualizacion "Tupuq Measurement-Honesty-1.7B") es un adaptador QLoRA desarrollado por SZL Holdings dentro de su campana interna W28T9 de "resurreccion de estate". Se monta sobre el modelo base Qwen/Qwen3-1.7B, un transformer denso de 1.700 millones de parametros de la familia Qwen3, y no modifica la arquitectura subyacente: es un adaptador PEFT que se carga junto al modelo base.

El objetivo declarado del adaptador es mejorar la "honestidad de medicion", es decir, el comportamiento del modelo ante preguntas que no puede responder con la informacion disponible. El dataset de entrenamiento, SZLHOLDINGS/measurement-honesty-v1, contiene 1.000 filas y la evaluacion se realiza con una bateria de seis sondas (tres respondibles y tres no respondibles) que el autor reporta como 4/6.

Es relevante ahora unicamente como artefacto de investigacion reproducible: el repositorio incluye recibos de entrenamiento con hashes verificables, pero el propio autor indica explicitamente que el modelo no esta desplegado ("Not deployed; training completion is not deployment approval"). No hay datos publicados sobre idiomas soportados ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador PEFT rsLoRA |
| Parametros totales | 1.700 millones (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | carga del base en 4 bits (QLoRA); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El adaptador es un rsLoRA con rango r=8 y alpha=16 aplicado sobre las proyecciones q/k/v/o y gate/up/down del transformer Qwen3-1.7B, con semilla 20260721. El modelo base se carga en 4 bits (QLoRA). El entrenamiento se realizo durante 120 pasos con learning rate 1e-4, batch efectivo 2x4 y longitud maxima de secuencia 1536, sobre el dataset SZLHOLDINGS/measurement-honesty-v1 (1.000 filas, sha256 f47438c0cdde8805...). La perdida de entrenamiento final registrada es 0,5565 y el tiempo de ejecucion fue de 108,6 segundos en una NVIDIA RTX A6000 (Massed Compute, nodo 0a63cb475677).

No se documenta composicion detallada del dataset, numero de tokens totales, ni uso de RLHF o DPO. El unico mecanismo de alineacion descrito es el ajuste supervisado sobre el dataset de honestidad de medicion. El repositorio incluye recibos de entrenamiento con hashes sha256 que permiten verificar los valores reportados, aunque el propio autor etiqueta el estado como "MEASURED" y no como "publication eligible" (el badge indica UNKNOWN).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation sobre Qwen3-1.7B).
- Comportamiento de "honestidad de medicion": el adaptador esta entrenado para abstenerse o declarar incertidumbre ante preguntas no respondibles, segun la bateria de seis sondas del autor.
- Hereda las capacidades del base Qwen3-1.7B (razonamiento basico, codigo y matematicas a escala 1.7B), aunque no se documentan evaluaciones especificas.
- Soporte de tool calling y function calling: no documentado para este adaptador; depende del base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no documentado; el base Qwen3-1.7B no es multimodal.

## Casos de uso

- Investigacion sobre calibracion y abnegacion: el adaptador sirve como punto de partida para estudiar como un ajuste pequeno (120 pasos, r=8) modifica la tasa de respuestas "no lo se" en un modelo de 1.7B; util en laboratorios que investigan honestidad de modelos.
- Evaluacion de pipelines de QLoRA reproducibles: los recibos con hashes permiten replicar el entrenamiento en una unica RTX A6000 en menos de dos minutos, lo que lo hace adecuado como caso de prueba de infraestructura de entrenamiento.
- Filtrado de preguntas no respondibles en asistentes de documentacion: si el comportamiento de abnegacion se valida a mayor escala, el adaptador podria usarse para que un asistente declare "no disponible" ante preguntas fuera de su corpus, aunque la evidencia actual (4/6) es insuficiente para produccion.
- Prototipado en hardware de consumo: al ser un adaptador de 1.7B con carga en 4 bits, cabe en GPUs de consumo y permite experimentar con tecnicas de honestidad sin grandes presupuestos de computo.
- Comparacion de tecnicas de alineacion ligera: util como baseline frente a DPO o RLHF a la hora de medir cuanto puede lograr un ajuste supervisado de 120 pasos sobre un modelo pequeno.
- Docencia y formacion: ejemplo didactico de como se estructura un adaptador PEFT con recibos de entrenamiento verificables y evaluacion por sondas.

## Benchmarks y rendimiento

Los unicos datos disponibles son la bateria interna de seis sondas del autor (3 respondibles, 3 no respondibles), no benchmarks estandar.

| Conjunto de sondas | Puntuacion | Perdida | Filas | Tiempo |
|---|---|---|---|---|
| Estate battery (3 respondibles + 3 no respondibles) | 4/6 | 0,5565 | 1000 | 108,6 s |

Desglose por sonda reportado en la model card: a1=PASS, a2=PASS, a3=PASS, u1=FAIL, u2=PASS (la sonda u3 no aparece en el fragmento disponible). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador es minimo (repo de 0,0 GB); el modelo base Qwen3-1.7B en 4 bits ocupa aproximadamente 1-2 GB, y en fp16 alrededor de 3,4 GB. Cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en 4 bits; el entrenamiento se realizo en una NVIDIA RTX A6000 (49 GB), aunque por el tamano del modelo tambien seria viable en una RTX 4090 o RTX 3090.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 o superiores.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con transformers + peft; para servir en produccion puede fusionarse con el base y exportarse a vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF. No se documenta ninguna integracion probada por el autor.
- Latencia y throughput: no disponibles. El unico dato medido es el tiempo de entrenamiento (108,6 s para 120 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Estado |
|---|---|---|---|---|---|
| SZL-Measurement-Honesty-1.7B | 1,7B (base) | no disponible | Adaptador QLoRA rsLoRA | apache-2.0 | Adaptador de investigacion, no desplegado |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | Transformer denso | apache-2.0 | Modelo base publicado por Alibaba |
| Adaptadores de honestidad comparables | no disponible | no disponible | no disponible | no disponible | No se conocen alternativas publicas equivalentes en la informacion disponible |

No se dispone de datos de benchmarks estandar para comparar rendimiento frente a otras alternativas.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no esta desplegado y que la finalizacion del entrenamiento no constituye aprobacion de despliegue.
- La evaluacion se limita a seis sondas internas (4/6); es una muestra demasiado pequena para extraer conclusiones sobre robustez o generalizacion.
- El badge de "publication eligible" figura como UNKNOWN en la model card.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto.
- No hay datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El adaptador depende del base Qwen/Qwen3-1.7B; cualquier limitacion del base (contexto, conocimiento, razonamiento a escala 1.7B) se hereda.
- La licencia apache-2.0 permite uso comercial, pero al ser un adaptador sobre Qwen3 conviene verificar la licencia del base antes de redistribuir.
- El dataset de entrenamiento (1.000 filas) es muy pequeno; el riesgo de sobreajuste a las sondas de evaluacion es alto.
- La nomenclatura del repositorio (campanas internas, nombres en quechua, recibos propietarios) dificulta la auditoria externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Measurement-Honesty-1.7B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/measurement-honesty-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Organizacion: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub de la organizacion: https://github.com/szl-holdings
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/SZL-Measurement-Honesty-1.7B/blob/d8a87c06d11b0f4a2087ef80d4aee061191e49f5/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Measurement-Honesty-1.7B/blob/d8a87c06d11b0f4a2087ef80d4aee061191e49f5/training_receipt.json
