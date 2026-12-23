# SZLHOLDINGS/SZL-Creative-1.7B

## Resumen

SZL-Creative-1.7B (titulo de visualizacion: Awaq Creative-1.7B) es un adaptador QLoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. Se trata de un LoRA con rango 8 y rsLoRA, entrenado con 120 pasos sobre el dataset SZLHOLDINGS/creativity-sft-v1 (5 filas) en una NVIDIA RTX A6000, con el objetivo declarado de ajustar el comportamiento creativo del modelo base.

El repositorio contiene unicamente los pesos del adaptador en formato safetensors y libreria peft, no un modelo completo. La model card lo etiqueta como "MEASURED" y "NOT DEPLOYED", y el propio autor advierte de que la finalizacion del entrenamiento no equivale a aprobacion para despliegue.

Su relevancia es limitada: el entrenamiento es muy corto (120 pasos, 5 filas, loss final 0,966), la evaluacion interna es de 4 aciertos sobre 6 sondas, y no hay datos publicados de benchmarks estandar ni de idiomas soportados. Es util como ejemplo de pipeline de adaptacion QLoRA con trazabilidad de recibos, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, r=8, alpha=16) sobre transformer Qwen3-1.7B |
| Parametros totales | No disponible (adaptador; el modelo base Qwen3-1.7B tiene 1.700 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; max_seq de entrenamiento 1536 |
| Tipos de cuantizacion | Base cargado en 4 bits durante el entrenamiento (QLoRA); no se detallan cuantizaciones de inferencia |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica rsLoRA con rango 8 y alpha 16 sobre las proyecciones q/k/v/o y gate/up/down del modelo base Qwen/Qwen3-1.7B, cargado en 4 bits. La semilla utilizada es 20260721. El entrenamiento se realizo con un plan de 120 pasos, learning rate 1e-4, batch 2x4 y longitud maxima de secuencia 1536, sobre el dataset SZLHOLDINGS/creativity-sft-v1 (archivo train.jsonl, 5 filas). El entrenamiento duro 103,038 segundos en una NVIDIA RTX A6000 (49140 MiB, driver 595.91.07), con una loss final medida de 0,9657763910169402 y 120 epocas registradas.

No se documenta el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacable es de proceso, no de arquitectura: el repositorio incluye recibos verificables (training_receipt.json, training_receipt.unsloth.json y evaluations/estate-battery-6probe.json) con hashes sha256, y una auditoria de "claim check" que marca como VERIFIED las afirmaciones MEASURED y PASS.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-1.7B.
- Ajuste orientado a creatividad segun el nombre y el dataset de SFT (creativity-sft-v1); el alcance real del ajuste no esta documentado.
- Razonamiento y codigo: no disponible de forma especifica para el adaptador; depende del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas aparece vacio).
- Capacidades especiales (vision, audio, modo pensamiento): no disponibles.

## Casos de uso

- Evaluacion de pipelines QLoRA: el repositorio sirve como referencia reproducible para montar un flujo de adaptacion con recibos y auditoria de resultados, dado que incluye training_receipt.json y evaluaciones con hashes.
- Prototipado de generacion creativa en local: el adaptador se puede cargar sobre Qwen3-1.7B en una GPU de consumo para experimentar con prompts creativos, aunque sin garantias de calidad por el entrenamiento tan corto.
- Docencia y formacion: util para explicar diferencias entre LoRA y rsLoRA, carga en 4 bits y verificacion de artefactos de entrenamiento.
- Pruebas de integracion con PEFT: permite validar el flujo de carga de adaptadores con la libreria peft y el pipeline text-generation en entornos de CI.
- Investigacion sobre trazabilidad de modelos: el esquema de recibos y "claim check" puede reutilizarse como plantilla para auditar otros adaptadores.
- Banco de pruebas de evaluacion: el conjunto de 6 sondas (3 respondibles y 3 no respondibles) puede servir como ejemplo minimo de bateria de evaluacion, aunque su tamano es insuficiente para conclusiones solidas.

## Benchmarks y rendimiento

| Conjunto de prueba | Resultado | Loss medida | Filas | Duracion |
|---|---|---|---|---|
| Estate battery (3 respondibles + 3 no respondibles) | 4/6 | 0,9657763910169402 | 5 | 103,0 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica publicada es la bateria interna de 6 sondas, con 4 aciertos sobre 6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador sobre Qwen3-1.7B, la huella depende del modelo base y de su cuantizacion (un modelo de 1.700 millones en 4 bits ocupa del orden de 1-2 GB de pesos, mas overhead de contexto y activaciones).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA RTX A6000; para inferencia no hay recomendacion publicada.
- GPU de consumo: no hay datos publicados; por tamano del modelo base es plausible que quepa en GPUs de consumo con cuantizacion, pero no esta verificado en la informacion disponible.
- Opciones de despliegue: la libreria declarada es peft; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Creative-1.7B | Adaptador sobre Qwen3-1.7B | No disponible (max_seq entrenamiento 1536) | 4/6 en bateria interna de 6 sondas | Apache 2.0 | Hugging Face (142 descargas) |
| Qwen/Qwen3-1.7B | 1.700 millones | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 (segun el modelo base referenciado) | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3-1.7B | Variable | Variable | No disponible | Variable | Hugging Face |

La comparativa se limita al modelo base y a adaptadores de la misma familia; no se dispone de datos de rendimiento de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento muy corto: 120 pasos sobre 5 filas y loss final de 0,966; el ajuste real sobre el comportamiento del modelo base es cuestionable.
- Evaluacion insuficiente: 4 aciertos sobre 6 sondas no permite extraer conclusiones de calidad.
- Estado declarado "NOT DEPLOYED": el propio autor indica que la finalizacion del entrenamiento no es aprobacion para despliegue.
- Sesgos conocidos: no documentados; al heredar el modelo base, pueden persistir los sesgos de Qwen3-1.7B.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados: no disponibles; no hay garantia de comportamiento multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador depende del modelo base y de sus condiciones.
- Trazabilidad: las afirmaciones MEASURED y PASS estan verificadas por recibos en el repositorio, pero no cubren calidad ni seguridad del modelo.
- Tamano del repositorio declarado como 0.0 GB, coherente con un adaptador pequeno; no incluye pesos completos.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Creative-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/creativity-sft-v1
- Organizacion: https://huggingface.co/SZLHOLDINGS
- GitHub de la organizacion: https://github.com/szl-holdings
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/SZL-Creative-1.7B/blob/0c5133c1e071ec633a0c3b1a4742cdd034d3962a/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Creative-1.7B/blob/0c5133c1e071ec633a0c3b1a4742cdd034d3962a/training_receipt.json
