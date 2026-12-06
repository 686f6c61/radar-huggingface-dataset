# SZLHOLDINGS/SZL-ScienceQA-1.7B

## Resumen

SZL-ScienceQA-1.7B es un adaptador PEFT (QLoRA con rsLoRA) entrenado sobre el modelo base Qwen/Qwen3-1.7B, publicado por la organizacion SZLHOLDINGS dentro de su campana interna "W28T9 resurrection". No se trata de un modelo completo, sino de un adaptador de bajo rango que debe cargarse junto al checkpoint base de Qwen3-1.7B para funcionar. Su objetivo declarado es el ajuste conversacional orientado a preguntas de ciencia, usando el dataset propio SZLHOLDINGS/world-science-sft-v1.

El modelo resulta relevante unicamente como ejemplo de flujo de trabajo "receipts-first": la model card prioriza artefactos verificables (ficheros JSON con hashes sha256, metricas de entrenamiento y resultados de evaluacion) por encima de afirmaciones de rendimiento. El entrenamiento registrado es extremadamente ligero: 9 filas de datos, 120 pasos, 60 epocas y 88 segundos en una RTX A6000, con una perdida final de 1,036.

Por su tamano (1.700 millones de parametros en el base) y su naturaleza de adaptador, encaja en escenarios de prototipado y experimentacion en hardware de consumo, no en produccion. La licencia declarada es Apache 2.0, pero la ausencia de datos sobre idiomas, benchmarks estandar y calidad del dataset limita seriamente cualquier evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador PEFT QLoRA rsLoRA |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B); el adaptador anade un subconjunto de bajo rango |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1536 tokens (max_seq usado en entrenamiento); contexto nativo de Qwen3-1.7B no disponible en la informacion |
| Tipos de cuantizacion | Carga del base en 4 bits durante entrenamiento (QLoRA); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only, mediante QLoRA con rsLoRA de rango r=8 y alpha=16, con seed 20260721. Los modulos adaptados son las proyecciones q/k/v/o de atencion y gate/up/down del MLP. El base se carga en 4 bits durante el entrenamiento. La configuracion de entrenamiento registrada es de 120 pasos, learning rate 1e-4, batch efectivo 2x4 y longitud maxima de secuencia de 1536 tokens, ejecutada en una NVIDIA RTX A6000 (49.140 MiB) en Massed Compute.

El dataset de entrenamiento es SZLHOLDINGS/world-science-sft-v1 (train.jsonl, sha256 6bbd7341b2ae3ded...), del que solo se registran 9 filas. El receipt de entrenamiento indica 60 epocas completas sobre esas 9 filas, con una perdida de entrenamiento de 1,0363 y un tiempo de ejecucion de 88 segundos. No se documenta composicion del dataset, tokenizacion, uso de RLHF/DPO ni innovaciones tecnicas adicionales. El estado declarado es "MEASURED, not deployed": la finalizacion del entrenamiento no equivale a aprobacion de despliegue.

## Capacidades

- Generacion de texto conversacional sobre el base Qwen3-1.7B, con el sesgo introducido por el adaptador hacia el dominio de ciencia.
- Respuesta a preguntas de ciencia segun el dataset world-science-sft-v1 (contenido y cobertura no documentados).
- Herencia de las capacidades del base Qwen3-1.7B (generacion de texto, razonamiento basico, codigo), aunque el adaptador no las valida ni las preserva explicitamente.
- Soporte de tool calling / function calling: no documentado en la informacion disponible; depende del base y no se ha evaluado tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; no se especifican idiomas.
- Capacidad especial: ninguna declarada (sin vision, audio ni modo de razonamiento explicito).

## Casos de uso

- Prototipado de asistentes de preguntas cientificas: el adaptador puede cargarse sobre Qwen3-1.7B con PEFT para experimentar con respuestas de dominio cientifico en entornos de desarrollo, sin coste de entrenamiento desde cero.
- Investigacion sobre flujos QLoRA reproducibles: los receipts con hashes sha256 y las metricas registradas permiten reproducir el pipeline de entrenamiento (120 pasos, 88 segundos en A6000) como referencia metodologica.
- Evaluacion de tecnicas rsLoRA en modelos pequenos: util para comparar rango, alpha y modulos objetivo en un base de 1,7B con recursos minimos.
- Generacion de datos sinteticos de ciencia para aumento de dataset: el modelo puede producir borradores de preguntas y respuestas que luego se filtran manualmente, dado su bajo coste de inferencia.
- Docencia y demostraciones de ajuste fino: sirve para ilustrar en clase o talleres como un adaptador de 9 filas y 120 pasos modifica el comportamiento de un LLM pequeno.
- Pruebas de integracion con PEFT y transformers: validar pipelines de carga de adaptadores, mezcla de pesos y despliegue en entornos de CI antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la bateria interna "estate-battery-6probe", no estandar:

| Conjunto de prueba | Resultado | Perdida | Filas | Tiempo |
|---|---|---|---|---|
| Estate battery (3 answerable + 3 unanswerable) | 3/6 (a1 PASS, a2 PASS, a3 PASS, u1 FAIL, u2 FAIL, u3 FAIL) | 1,0363 | 9 | 88,0 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El resultado 3/6 indica que el modelo responde correctamente a las tres preguntas answerable pero falla las tres unanswerable, es decir, no detecta correctamente cuando no debe responder.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en 4 bits para el base de 1,7B, mas el adaptador (unos pocos MB); en fp16 en torno a 3,5-4 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090); el entrenamiento registrado uso una RTX A6000 con 49 GB, sobredimensionada para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6-8 GB de VRAM en cuantizacion de 4 bits.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF, vLLM o TGI tras fusion y exportacion.
- Latencia y throughput: no disponibles; el unico dato medido es el tiempo de entrenamiento (88 s para 120 pasos), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-ScienceQA-1.7B | 1,7B (base) + adaptador | 1536 (entrenamiento) | Adaptador PEFT QLoRA | Apache 2.0 | Hugging Face, 99 descargas |
| Qwen/Qwen3-1.7B | 1,7B | No disponible en la informacion | Modelo completo | No disponible en la informacion | Hugging Face (base) |
| Adaptadores cientificos de 1-3B en el Hub | Variable | Variable | Adaptadores PEFT | Variable | No disponible |

La comparacion con alternativas concretas no esta disponible: no se han identificado en la informacion proporcionada otros adaptadores de ciencia sobre Qwen3-1.7B ni resultados de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenamiento con solo 9 filas y 60 epocas: riesgo alto de sobreajuste severo y de degradacion de las capacidades generales del base.
- El resultado 3/6 en la bateria interna incluye fallo en las tres preguntas no answerable: el modelo tiende a responder cuando deberia abstenerse, lo que aumenta el riesgo de alucinacion en produccion.
- No hay datos sobre composicion, calidad o procedencia del dataset world-science-sft-v1, ni sobre sesgos.
- Idiomas no especificados: no se puede garantizar un comportamiento correcto fuera del idioma de entrenamiento, presumiblemente ingles.
- Contexto de entrenamiento limitado a 1536 tokens; no se documenta el contexto nativo del base ni su preservacion tras el ajuste.
- Estado "not deployed" declarado por el autor: no hay validacion de despliegue ni evaluacion externa.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y de evaluacion hace desaconsejable su uso en produccion sin auditoria propia.
- Es un adaptador, no un modelo autonomo: requiere descargar y cargar Qwen/Qwen3-1.7B, con las obligaciones de licencia de ese base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-ScienceQA-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/world-science-sft-v1
- Organizacion: https://huggingface.co/SZLHOLDINGS
- Receipt de evaluacion: https://huggingface.co/SZLHOLDINGS/SZL-ScienceQA-1.7B/blob/bc77fd90210371f77d6175518ec2762b1c0d21d3/evaluations/estate-battery-6probe.json
- Receipt de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-ScienceQA-1.7B/blob/bc77fd90210371f77d6175518ec2762b1c0d21d3/training_receipt.json
- Repositorio GitHub de la organizacion: https://github.com/szl-holdings
