# ThanhHung2234/ccopd-qwen3-4b-3ep-h200

## Resumen

ccopd-qwen3-4b-3ep-h200 es un adaptador LoRA (PEFT) construido sobre Qwen/Qwen3-4B-Instruct-2507, un modelo denso de 4.000 millones de parametros desarrollado por Alibaba Qwen. El adaptador lo publica el usuario ThanhHung2234 como entrada en la competicion White Circle Halo, en la categoria `ft-hf`, y ha sido entrenado con la implementacion offline de GRPO de Halo sobre una recompensa contrafactual (CC-OPD).

El objetivo no es mejorar las capacidades generales del modelo base, sino ajustar finamente su comportamiento en el seguimiento de instrucciones verificables: restricciones de formato, recuentos de palabras, cambios de mayusculas, frecuencias de letras y similares. El entrenamiento se realiza de forma completamente offline, con recompensas precalculadas, sin modelo de recompensa ni generacion online durante el entrenamiento, lo que reduce el coste computacional del ciclo de RL.

La relevancia es doble: por un lado, demuestra un flujo reproducible de RL ligero sobre un modelo de 4B en una sola GPU H200; por otro, documenta con honestidad sus ganancias marginales (IFEval prompt-strict de 78,00 a 79,67 en la semilla 42, con una desviacion entre semillas de 0,57) y sus efectos secundarios negativos en dos tipos de instruccion. El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador en safetensors, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parametros totales | 4.000 millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors y se fusiona en bfloat16 con el base |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros. El LoRA tiene rango 16, alpha 32 y se inserta en todas las proyecciones de atencion y MLP, con tres epocas de entrenamiento, tasa de aprendizaje 5e-05 y un ancla KL (`kl_beta` 0.05) contra el modelo base congelado. El entrenamiento usa el script `scripts/training/grpo/offline.py` de Halo, sin modificaciones, sobre la receta `projects/cc_opd/cc_opd_offline_grpo_submit.yaml`.

La innovacion principal es el esquema de recompensa: un desplazamiento contrafactual CC-OPD (ecuaciones 2-7 de `projects/cc_opd/scoring.py`) combinado con verificadores programaticos para los tipos de instruccion de `google/IFEval` y las restricciones sinteticas de `projects/cc_opd/constraints.py`. Las recompensas se calculan a priori con `prepare_offline_grpo_data.py`, de modo que el bucle de entrenamiento no necesita modelo de recompensa ni generacion online. El dataset contiene 571 filas en `ThanhHung2234/ccopd-hf-trial-data`, con prompts de `allenai/IF_multi_constraints_upto5` y de un generador sintetico; se eliminaron los prompts que solapaban con `google/IFEval` de forma exacta o por contencion de 5-gramas. Se entrenaron tres semillas (42, 43, 44) con el mismo procedimiento.

## Capacidades

- Generacion de texto y seguimiento de instrucciones con restricciones verificables: recuento de palabras, formato, cambios de mayusculas, frecuencia de letras, idioma de respuesta.
- Razonamiento basico y matematicas heredadas del modelo base Qwen3-4B-Instruct-2507, sin mejora atribuible al adaptador.
- Soporte de conversacion multi-turno y modo instructivo, heredado del base.
- Capacidades multilingues limitadas al ingles segun la model card, aunque el base Qwen3 soporta mas idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion proporcionada.
- No se documenta modo thinking ni decodificacion especulativa en la informacion proporcionada.

## Casos de uso

- Evaluacion de pipelines de RL offline: el adaptador sirve como referencia reproducible para validar un flujo GRPO sin modelo de recompensa, comparando semillas y verificadores en una sola GPU H200.
- Investigacion sobre seguimiento de instrucciones: permite estudiar como un ajuste fino ligero (LoRA r=16) desplaza la precision en IFEval por tipo de instruccion y detectar que tipos empeoran.
- Generacion de texto con restricciones de formato en ingles: util para tareas donde se exige un numero exacto de palabras, mayusculas concretas o frecuencia de letras, siempre que el estilo coincida con el dataset de entrenamiento.
- Base para experimentos de destilacion de recompensas: el esquema CC-OPD y los verificadores programaticos pueden reutilizarse para construir datasets de recompensa en otros dominios.
- Prototipado de asistentes conversacionales en ingles sobre hardware consumer, fusionando el adaptador con el base en bfloat16.
- Analisis de robustez entre semillas: el repositorio documenta la dispersion (0,57 en prompt-strict) y permite reproducir el estudio con las semillas 43 y 44.
- Comparacion de tecnicas de RL ligero: sirve como punto de control frente a otros adaptadores de la competicion en la categoria `ft-hf`.

## Benchmarks y rendimiento

Resultados medidos en una H200 con la imagen Halo 1.3.0 hopper, decodificacion greedy, `--batch_size 16`, sobre los 541 prompts de `google/IFEval`:

| Metrica | Modelo base | Adaptador (semilla 42) |
|---|---|---|
| IFEval prompt-strict accuracy | 78,00 | 79,67 |
| GSM8K (100 preguntas) | 92,0 | 91,0 |
| MMLU (100 preguntas) | 39,0 | 36,0 |

Medias de tres semillas segun el manifiesto de la competicion:

| Metrica | Base | Adaptador (media 3 semillas) |
|---|---|---|
| IFEval prompt-strict | 78,00 | 79,55 (79,67 / 80,04 / 78,93) |
| IFEval instruction-level | 83,80 | 85,18 |

La mejora en prompt-strict es pequena y la dispersion entre semillas es de 0,57. Las filas de GSM8K y MMLU son comprobaciones de 100 preguntas y no permiten resolver un desplazamiento de 3 puntos.

## Requisitos de hardware

- VRAM estimada: el modelo base de 4B en bfloat16 requiere aproximadamente 8 GB de pesos, mas overhead de activaciones y KV cache; con cuantizacion de 4 bits cabria en torno a 3-4 GB, aunque el adaptador se distribuye para fusion en bfloat16.
- GPU recomendadas: H200 (usada en el entrenamiento y evaluacion), A100 40/80 GB, H100; para inferencia basta una GPU con 16 GB o mas.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB), RTX 4080 (16 GB) y previsiblemente en RTX 3090; en tarjetas de 8 GB requeriria cuantizacion del base.
- Opciones de despliegue: transformers + peft (flujo documentado con `merge_and_unload`), vLLM y TGI tras fusionar el adaptador; llama.cpp u Ollama requeririan convertir el modelo fusionado a GGUF, no documentado en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada; solo se documenta `--batch_size 16` en la evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval prompt-strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ccopd-qwen3-4b-3ep-h200 | 4B + LoRA | no disponible | 79,67 (semilla 42) | apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 78,00 | apache-2.0 | Hugging Face |
| Otros adaptadores de la competicion Halo `ft-hf` | no disponible | no disponible | no disponible | no disponible | Hugging Face (categoria de competicion) |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada; la comparativa se limita al modelo base y a la categoria de competicion.

## Limitaciones y advertencias

- Solo se recompensan restricciones de estilo de seguimiento de instrucciones; conocimiento, matematicas y uso de herramientas no mejoran.
- Las filas de GSM8K y MMLU son comprobaciones de 100 preguntas y no tienen potencia estadistica para detectar cambios de 3 puntos.
- Los verificadores son heuristicos (regex, recuentos de palabras, nombres de script Unicode): una respuesta puede pasar la verificacion y leerse mal.
- El tipo `language:response_language` no tiene comprobacion completa; 18 de sus 31 instancias se puntuan como satisfechas en lugar de verificadas.
- Dos tipos empeoran en todas las semillas: `keywords:letter_frequency` (69,7 a 63,6) y `change_case:capital_word_frequency` (90,0 a 85,0).
- El dataset de entrenamiento es pequeno (571 filas), por lo que la ganancia es especifica de los estilos de instruccion presentes en el.
- La ganancia es marginal y la dispersion entre semillas (0,57) es del mismo orden que la mejora, lo que limita su valor en produccion.
- Idioma documentado: solo ingles.
- Licencia apache-2.0, compatible con uso comercial, pero el adaptador hereda las limitaciones del modelo base y no se ha validado fuera del conjunto de evaluacion de la competicion.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; el ajuste no lo aborda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThanhHung2234/ccopd-qwen3-4b-3ep-h200
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/ThanhHung2234/ccopd-hf-trial-data
- Dataset de instrucciones: https://huggingface.co/datasets/allenai/IF_multi_constraints_upto5
- Dataset de evaluacion IFEval: https://huggingface.co/datasets/google/IFEval
- Competicion White Circle Halo: https://whitecircle.com/halo/competition/
