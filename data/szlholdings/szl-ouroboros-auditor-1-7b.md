# SZLHOLDINGS/SZL-Ouroboros-Auditor-1.7B

## Resumen

SZL-Ouroboros-Auditor-1.7B es un adaptador LoRA (rsLoRA, rango 8, alpha 16) publicado por SZL Holdings sobre el modelo base Qwen/Qwen3-1.7B, entrenado en QLoRA de 4 bits con el conjunto de datos propietario SZLHOLDINGS/verticals-sft-v1. No es un modelo completo, sino un adaptador PEFT que debe cargarse junto al modelo base para su uso; el repositorio tiene un tamano de 0,0 GB, coherente con un artefacto de adaptador y no con pesos completos.

El adaptador se presenta como parte de la campana interna "W28T9 resurrection" de SZL Holdings, con la etiqueta de familia "Taripaq · line F · F-auditor" y el nombre visible "Taripaq Ouroboros-Auditor-1.7B". El entrenamiento se realizo en una NVIDIA RTX A6000 (49140 MiB) durante 120 pasos, con una perdida de entrenamiento medida de 1,5379 y 161 filas de datos, lo que indica un ajuste muy acotado y de nicho.

Su relevancia es limitada y de naturaleza experimental: la propia model card declara el estado como "MEASURED" y aclara explicitamente que no esta desplegado y que la finalizacion del entrenamiento no constituye aprobacion para despliegue. La evaluacion registrada es una bateria interna de 6 sondas con 3 aciertos, sin resultados de benchmarks publicos estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer Qwen/Qwen3-1.7B; rango 8, alpha 16, aplicado a q/k/v/o y gate/up/down |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-1.7B tiene 1,7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; max_seq de entrenamiento 1536 |
| Tipos de cuantizacion | Entrenado con QLoRA de 4 bits; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA en variante rsLoRA, con rango 8 y alpha 16, insertado en las proyecciones de atencion q/k/v/o y en las proyecciones del bloque feed-forward gate/up/down del transformer Qwen3-1.7B. El entrenamiento se realizo con QLoRA (carga del base en 4 bits), semilla 20260721, durante 120 pasos, con tasa de aprendizaje 1e-4, batch efectivo 2x4 y longitud maxima de secuencia 1536.

Los datos provienen de SZLHOLDINGS/verticals-sft-v1 (fichero train.jsonl, sha256 78212631b3c072b3...), con 161 filas y 5,74 epocas completadas. La perdida de entrenamiento medida fue 1,53795 y el tiempo de ejecucion 131,6 segundos en una RTX A6000. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa; el alcance del ajuste es un SFT muy pequeno sobre un dominio vertical no especificado.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (text-generation, conversational).
- Herencia de las capacidades del base Qwen3-1.7B, incluidas etiquetas think del modelo base; el adaptador no documenta cambios sobre ellas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta cumplimentado).
- Capacidades especiales (vision, audio): no disponibles.
- Funcion declarada de "auditor" dentro de la familia Taripaq/F-auditor, sin especificacion tecnica de la tarea.

## Casos de uso

- Evaluacion de adaptadores PEFT: el repositorio sirve como ejemplo reproducible de un flujo QLoRA con recibos de entrenamiento (training_receipt.json) para auditar trazabilidad de experimentos.
- Prototipado de asistentes de dominio vertical: al ser un adaptador sobre Qwen3-1.7B, puede cargarse en entornos de investigacion para probar comportamiento conversacional especializado sin desplegar un modelo completo nuevo.
- Experimentacion academica con rsLoRA: permite estudiar el efecto de rango 8 y alpha 16 en tareas de SFT con pocos datos (161 filas).
- Validacion de pipelines de auditoria de modelos: los ficheros de recibos y la bateria de sondas internas pueden reutilizarse como plantilla para verificar afirmaciones de model cards.
- Integracion en entornos de bajo consumo: al combinarse con el base de 1,7B, puede ejecutarse en GPU de consumo para pruebas de concepto, siempre que se acepte el estado no desplegado.
- Base para ajustes posteriores: el adaptador puede servir como punto de partida para experimentos de continuacion de entrenamiento en el mismo dominio vertical.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Resultado | Notas |
|---|---|---|
| Estate battery (6 sondas internas) | 3/6 (pass=3, n=6) | Medido en NVIDIA RTX A6000; 3 sondas respondibles |
| Perdida de entrenamiento | 1,53795 | 120 pasos, 161 filas, 5,74 epocas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el base Qwen3-1.7B en 4 bits requiere aproximadamente 1-2 GB y en fp16 en torno a 3,5-4 GB, segun estimaciones habituales no confirmadas en la ficha.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA RTX A6000 (49140 MiB); para inferencia no se documentan GPU recomendadas.
- GPU de consumo: por el tamano del base (1,7B), es probable que quepa en GPU de consumo con cuantizacion, pero no hay datos confirmados en la informacion proporcionada.
- Opciones de despliegue: la libreria declarada es peft; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Ouroboros-Auditor-1.7B | Adaptador sobre 1,7B | No disponible (max_seq 1536 en entrenamiento) | 3/6 en bateria interna; sin benchmarks publicos | apache-2.0 | Hugging Face (185 descargas) |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3-1.7B | Variable | Variable | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; los modelos comparables se indican de forma generica.

## Limitaciones y advertencias

- Estado declarado como MEASURED y no desplegado: la propia model card indica que la finalizacion del entrenamiento no constituye aprobacion para despliegue.
- Entrenamiento muy acotado: 161 filas y 120 pasos, con una bateria de evaluacion de solo 6 sondas y 3 aciertos; el riesgo de sobreajuste y de comportamiento fragil fuera del dominio es alto.
- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto de inferencia y los idiomas soportados no estan documentados.
- Restricciones de licencia: apache-2.0, sin restricciones comerciales adicionales documentadas, pero el uso en produccion no esta respaldado por evaluaciones publicas.
- Caveat de produccion: al ser un adaptador PEFT, requiere cargar el base Qwen3-1.7B y la libreria peft; el tamano del repo (0,0 GB) confirma que no contiene pesos completos.
- Nomenclatura y trazabilidad: el nombre visible (Taripaq) es solo de presentacion y el identificador del repositorio no ha cambiado; la campana interna W28T9 no tiene documentacion publica adicional en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Ouroboros-Auditor-1.7B
- Repositorio fuente: https://github.com/szl-holdings/ouroboros
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organizacion: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/verticals-sft-v1
- Recibos de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Ouroboros-Auditor-1.7B/blob/369b01dab90c7285383815284180b67c66845459/training_receipt.json
- Evaluacion interna: https://huggingface.co/SZLHOLDINGS/SZL-Ouroboros-Auditor-1.7B/blob/369b01dab90c7285383815284180b67c66845459/evaluations/estate-battery-6probe.json
