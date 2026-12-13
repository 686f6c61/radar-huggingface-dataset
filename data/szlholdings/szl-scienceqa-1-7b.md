# SZLHOLDINGS/SZL-ScienceQA-1.7B

## Resumen

SZL-ScienceQA-1.7B es un adaptador PEFT (QLoRA con rsLoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. No se trata de un modelo entrenado desde cero, sino de un ajuste fino de bajo rango pensado para tareas de pregunta-respuesta de caracter cientifico, entrenado sobre el dataset propietario SZLHOLDINGS/world-science-sft-v1. El repositorio se presenta bajo la campana interna "W28T9 resurrection lane" de la organizacion, con licencia Apache 2.0 y formato de pesos safetensors compatible con la libreria peft.

El modelo hereda del base Qwen3-1.7B una arquitectura transformer densa de aproximadamente 1.700 millones de parametros, aunque la model card no detalla la longitud de contexto efectiva ni la composicion exacta del corpus de entrenamiento. El ajuste se realizo con r=8, alpha=16, aplicado sobre las proyecciones q/k/v/o y gate/up/down, con 120 pasos, learning rate 1e-4, batch 2x4 y longitud maxima de secuencia de 1536 tokens, todo ello sobre una unica GPU NVIDIA RTX A6000.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un adaptador de muy bajo coste computacional (menos de 90 segundos de entrenamiento segun los receipts del autor) que ejemplifica el patron de publicaciones "receipts-first" donde cada metrica se acompana de un fichero JSON verificable. Conviene advertir que el propio autor marca el estado como "MEASURED" y "NOT DEPLOYED", es decir, que el entrenamiento se completo pero no existe aprobacion para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B) + adaptador QLoRA rsLoRA |
| Parametros totales | ~1.700 millones (modelo base); adaptador r=8 sobre q/k/v/o y gate/up/down |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con max_seq 1536) |
| Tipos de cuantizacion | carga del base en 4-bit durante el entrenamiento; cuantizaciones de inferencia no documentadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer denso decoder-only. El ajuste emplea QLoRA con rsLoRA de rango 8 y alpha 16, inyectado en las proyecciones de atencion (q, k, v, o) y en las proyecciones del bloque feed-forward (gate, up, down). La semilla declarada es 20260721. El modelo base se carga en 4 bits para reducir el consumo de memoria durante el entrenamiento.

El entrenamiento se realizo sobre el dataset SZLHOLDINGS/world-science-sft-v1 (train.jsonl, sha256 6bbd7341b2ae3ded...), con un total de 9 filas, 120 pasos, learning rate 1e-4, batch efectivo 2x4, longitud maxima de secuencia 1536 y 60 epocas. El runtime registrado fue de 87,99 segundos en una NVIDIA RTX A6000 (49.140 MiB, driver 595.91.07). La perdida de entrenamiento final medida fue 1,0363. No se documenta uso de RLHF, DPO ni ninguna innovacion de decodificacion.

## Capacidades

- Generacion de texto conversacional en el pipeline `text-generation`, heredada del base Qwen3-1.7B.
- Respuesta a preguntas de tematica cientifica, segun el dataset de ajuste (world-science-sft-v1).
- Soporte de etiquetas think (modo de razonamiento) heredado del base Qwen3, aunque no se verifica en la model card del adaptador.
- Capacidades multilingues: no disponibles de forma explicita; dependen del base Qwen3-1.7B.
- Tool calling / function calling: no documentado en el adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado; el ajuste es de una sola etapa SFT con 9 filas.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido de asistentes de divulgacion cientifica: el adaptador puede desplegarse sobre Qwen3-1.7B para responder preguntas de ciencia en entornos de demo, dado su bajo coste de inferencia y su licencia permisiva.
- Experimentacion academica con QLoRA y rsLoRA: sirve como ejemplo reproducible de ajuste de bajo rango con receipts verificables (training_receipt.json, training_receipt.unsloth.json), util para ensenar el flujo completo de entrenamiento y auditoria.
- Evaluacion de pipelines de QA cientifico: puede integrarse en un banco de pruebas junto con el base sin ajustar para medir la ganancia marginal del adaptador en preguntas answerable frente a unanswerable.
- Fines educativos en cursos de IA: el repositorio ilustra el patron de publicacion "receipts-first" con hashes sha256 y ficheros de evaluacion, adecuado para ensenar trazabilidad de experimentos.
- Base para ajustes posteriores: al ser un adaptador PEFT ligero, puede combinarse o continuar entrenandose en dominios cientificos especificos sin reentrenar el modelo completo.
- Despliegue en entornos con GPU de gama media: al heredar el tamano de 1.7B del base, cabe en tarjetas consumer con cuantizacion, lo que permite demos locales de bajo coste.

## Benchmarks y rendimiento

| Conjunto de prueba | Resultado | Perdida (medida) | Filas | Runtime |
|---|---|---|---|---|
| Estate battery: 3 answerable + 3 unanswerable | 3/6 (3 pasan) | 1,0363 | 9 | 87,99 s |

El unico dato de evaluacion publicado es el "estate battery" de 6 sondas, con 3 aciertos sobre 6. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 3,4 GB solo para pesos del base de 1.7B, mas overhead de activaciones y KV cache; en 4-bit, en torno a 1-1,5 GB.
- GPU recomendadas: NVIDIA RTX A6000 (usada en entrenamiento), A100, H100 para despliegue a escala; RTX 4090, RTX 3090, RTX 4080 para inferencia local.
- Cabe en GPU consumer: si, en tarjetas con al menos 6-8 GB de VRAM en cuantizacion 4-bit (RTX 3060 12 GB, RTX 4060 Ti 16 GB, etc.).
- Opciones de despliegue: vLLM, llama.cpp (tras conversion a GGUF), Ollama, TGI, transformers + peft. El adaptador requiere cargar el base Qwen3-1.7B y fusionar o aplicar el adaptador en runtime.
- Latencia y throughput: no disponibles. El unico dato de runtime es el de entrenamiento (87,99 s para 120 pasos en A6000).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZL-ScienceQA-1.7B | ~1.7B + adaptador r=8 | no disponible (entrenado a 1536) | apache-2.0 | safetensors (PEFT) | Adaptador QLoRA sobre Qwen3-1.7B |
| Qwen/Qwen3-1.7B | ~1.7B | no disponible en esta ficha | apache-2.0 | safetensors | Modelo base sin ajuste |
| Otros adaptadores QLoRA cientificos | variable | variable | variable | PEFT | No disponible comparativa directa |

No se dispone de datos de rendimiento comparables con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento con solo 9 filas y 120 pasos: riesgo elevado de sobreajuste y de comportamiento degenerado fuera del dominio del dataset.
- Estado declarado "NOT DEPLOYED": el autor no aprueba su uso en produccion; el entrenamiento completado no equivale a validacion.
- Puntuacion de 3/6 en el estate battery: rendimiento limitado incluso en el conjunto de prueba interno del autor.
- Riesgo de alucinacion alto por el tamano reducido del base (1.7B) y el escaso volumen de datos de ajuste.
- Idiomas soportados no documentados: el comportamiento multilingue depende del base Qwen3-1.7B y no ha sido verificado en el adaptador.
- Longitud de contexto efectiva no documentada; el entrenamiento se realizo a 1536 tokens, lo que puede degradar el rendimiento en contextos mas largos.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantias explicitas del autor sobre calidad o idoneidad.
- Ausencia de benchmarks estandar (MMLU, HumanEval, GSM8K): imposible comparar objetivamente con alternativas.
- Model card con elementos promocionales (banner holografico, nombres en quechua, insignias) que no aportan informacion tecnica verificable mas alla de los receipts.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-ScienceQA-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de ajuste: https://huggingface.co/datasets/SZLHOLDINGS/world-science-sft-v1
- Organizacion: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub del autor: https://github.com/szl-holdings
- Receipt de evaluacion: https://huggingface.co/SZLHOLDINGS/SZL-ScienceQA-1.7B/blob/bc77fd90210371f77d6175518ec2762b1c0d21d3/evaluations/estate-battery-6probe.json
- Receipt de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-ScienceQA-1.7B/blob/bc77fd90210371f77d6175518ec2762b1c0d21d3/training_receipt.json
- Receipt de entrenamiento (unsloth): https://huggingface.co/SZLHOLDINGS/SZL-ScienceQA-1.7B/blob/bc77fd90210371f77d6175518ec2762b1c0d21d3/training_receipt.unsloth.json
