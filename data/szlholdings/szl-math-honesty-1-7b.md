# SZLHOLDINGS/SZL-Math-Honesty-1.7B

## Resumen

SZL-Math-Honesty-1.7B es un adaptador QLoRA (rsLoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. Se enmarca en la campaña interna denominada W28T9 "estate resurrection" y se distribuye como adaptador PEFT, no como modelo completo. El objetivo declarado es el ajuste fino en razonamiento matematico y honestidad epistémica (reconocer cuando una pregunta no es respondible), entrenado sobre el dataset propietario SZLHOLDINGS/ancient-math-reasoning-sft-v1.

El entrenamiento documentado es muy reducido: 24 filas de datos, 120 pasos, 40 epocas sobre una unica GPU NVIDIA RTX A6000, con una perdida de entrenamiento final de 0,398. La evaluacion registrada en la model card es una bateria de 6 pruebas (3 respondibles y 3 no respondibles) en la que el adaptador acierta las 3 respondibles y falla las 3 no respondibles, es decir, un 3/6. No hay datos de benchmarks estandar como MMLU, GSM8K o HumanEval.

Por su tamano, su volumen de entrenamiento y la ausencia de evaluaciones comparables, debe considerarse una prueba de concepto o artefacto experimental mas que un modelo listo para produccion. La licencia declarada es Apache 2.0 y hereda la arquitectura y capacidades del Qwen3-1.7B subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/rsLoRA sobre transformer decoder-only (Qwen3-1.7B) |
| Parametros totales | No disponible (adaptador r=8; el base Qwen3-1.7B tiene 1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del base Qwen3-1.7B) |
| Tipos de cuantizacion | Base cargado en 4 bits (QLoRA); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador rsLoRA de rango 8 y alpha 16 aplicado sobre las proyecciones q/k/v/o y gate/up/down del transformer Qwen3-1.7B, con semilla 20260721. El base se carga en 4 bits (QLoRA). El entrenamiento se realizo con 120 pasos, learning rate 1e-4, batch efectivo 2x4, longitud maxima de secuencia 1536 y 40 epocas sobre 24 filas del dataset ancient-math-reasoning-sft-v1 (train.jsonl, sha256 ac79afe10e0e5d17...). El tiempo de ejecucion registrado fue de 119,07 segundos en una RTX A6000 (Massed Compute, nodo 0a63cb475677).

No se documenta composicion detallada del dataset, numero de tokens, ni fases de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales mas alla del uso de rsLoRA y QLoRA. El estado declarado es MEASURED, con la advertencia explicita de que el modelo no esta desplegado y que la finalizacion del entrenamiento no equivale a aprobacion de despliegue.

## Capacidades

- Generacion de texto conversacional heredada de Qwen3-1.7B.
- Razonamiento matematico basico ajustado sobre el dataset ancient-math-reasoning-sft-v1.
- Comportamiento orientado a la "honestidad": el entrenamiento busca que el modelo reconozca preguntas no respondibles (aunque la evaluacion registrada muestra fallo en las 3 pruebas de este tipo).
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no documentadas para este adaptador.

## Casos de uso

- Prototipado de investigacion sobre honestidad epistémica: el adaptador sirve como punto de partida para experimentar con tecnicas de calibracion y abstención en modelos pequenos, dado que su objetivo declarado es precisamente ese.
- Experimentacion academica con QLoRA/rsLoRA: util como ejemplo reproducible de un pipeline de ajuste fino ligero (24 filas, 120 pasos) sobre Qwen3-1.7B en una sola GPU.
- Base para fine-tuning posterior: al ser un adaptador PEFT, puede combinarse o continuar entrenandose con datasets adicionales sin reentrenar el modelo completo.
- Evaluacion de metodologias de "receipts-first": el repositorio incluye ficheros de recibos de entrenamiento y evaluacion que pueden estudiarse como plantilla de trazabilidad.
- Pruebas de juguete en entornos educativos: para ilustrar el comportamiento de un modelo pequeno en tareas aritmeticas simples.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines criticos, dado el escaso volumen de entrenamiento y la ausencia de benchmarks.

## Benchmarks y rendimiento

| Conjunto de pruebas | Resultado | Perdida | Filas | Tiempo |
|---|---|---|---|---|
| Estate battery (3 respondibles + 3 no respondibles) | 3/6 (a1=PASS, a2=PASS, a3=PASS, u1=FAIL, u2=FAIL, u3=FAIL) | 0,398 | 24 | 119,1 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es minimo; el modelo base Qwen3-1.7B en 4 bits requiere aproximadamente 1,5-2 GB, y en fp16 alrededor de 3,5-4 GB. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM puede ejecutar el base en cuantizacion; el entrenamiento documentado uso una RTX A6000.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, 4060, 4070 o superiores, en funcion de la cuantizacion.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base Qwen3-1.7B y fusionar o aplicar el adaptador; compatible con transformers + PEFT, y potencialmente con vLLM o llama.cpp tras conversion, aunque no esta documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Math-Honesty-1.7B | 1.7B (base) + adaptador r=8 | No disponible | 3/6 en bateria propia | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible en esta ficha | No evaluado aqui | Apache 2.0 | Hugging Face |
| Alternativas de razonamiento matematico de ~1-2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento con solo 24 filas y 120 pasos: riesgo alto de sobreajuste y de comportamiento fragil fuera del dataset de entrenamiento.
- La evaluacion propia muestra fallo en las 3 pruebas de preguntas no respondibles, lo que sugiere que el objetivo de "honestidad" no se cumple segun los propios recibos del autor.
- Riesgo elevado de alucinacion y de respuestas incorrectas en matematicas fuera del dominio de entrenamiento.
- Idiomas soportados no documentados; se asume herencia del base, sin garantia.
- No hay benchmarks estandar publicados, por lo que no es posible comparar su calidad con alternativas.
- El autor declara explicitamente que el modelo no esta desplegado y que la finalizacion del entrenamiento no constituye aprobacion de despliegue.
- La licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion hace desaconsejable su uso en produccion sin validacion adicional.
- La model card contiene elementos de presentacion (banner, insignias, "holo-stats") que no aportan informacion tecnica verificable mas alla de los recibos enlazados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Math-Honesty-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/ancient-math-reasoning-sft-v1
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub de la organizacion: https://github.com/szl-holdings
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/SZL-Math-Honesty-1.7B/blob/f4d2fc7eb84bec92856d1ca9f116d4eb645d06db/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Math-Honesty-1.7B/blob/f4d2fc7eb84bec92856d1ca9f116d4eb645d06db/training_receipt.json
