# Sultang116/Llama-3.1-8B-Instruct-AWQ-W8A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-AWQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario Sultang116 en Hugging Face. Se trata de una cuantización post-entrenamiento (PTQ) con el método AWQ en modo weight-only, es decir, pesos en enteros de 8 bits (W8) y activaciones sin cuantizar en bfloat16 (A16). No es un modelo nuevo ni un fine-tune: la arquitectura, los datos de entrenamiento y las capacidades son las del Llama 3.1 8B Instruct original de Meta, y el único cambio es la representación numérica de los pesos.

El objetivo declarado por el autor es puramente de investigación: medir cómo la cuantización weight-only (RTN, GPTQ y AWQ a 8 y 4 bits) altera el comportamiento de modelos LLM empleados en simulación social, por ejemplo en tareas de predicción de respuestas a encuestas y de efectos de tratamiento. No está ajustado ni evaluado para otros usos, y el autor lo etiqueta explícitamente como "research checkpoint".

Su relevancia práctica es doble. Por un lado, ofrece una receta de cuantización reproducible y verificable (con hashes SHA-256 por fichero y fingerprint del checkpoint) sobre un modelo base muy extendido. Por otro, demuestra que a 8 bits weight-only la degradación es prácticamente nula: la perplejidad en WikiText-2 sube un 0,02 % y la precisión MMLU 5-shot se mantiene en el 100,04 % respecto al bfloat16, con un repositorio de 9,2 GB frente a los aproximadamente 16 GB del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantización AWQ weight-only W8A16 |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | AWQ W8A16: pesos int8, grupo de 128, simétrico, observer memoryless_minmax; activaciones bfloat16; lm_head excluido (bfloat16); formato pack-quantized de compressed-tensors |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only de 8.030 millones de parámetros con atención causal estándar (no se especifica en la información disponible si emplea atención lineal o variantes híbridas; el modelo base es un transformer denso convencional). El checkpoint no introduce cambios estructurales: solo sustituye los pesos en bfloat16 por pesos int8 cuantizados con AWQ.

El proceso de cuantización es el siguiente. Se aplica AWQ con `duo_scaling: true` y `n_grid: 20`, con los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj), tal como se recoge en `recipe.yaml`. La calibración usa C4 en inglés (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraídas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Durante la calibración se aplicó un cambio que solo afecta a memoria (`AWQModifier._run_samples` conserva únicamente `output[0]`, sin alterar los valores devueltos), documentado en `agent30_build.json`. Las herramientas empleadas son llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verificó cargando y generando con vLLM 0.25.0.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del Llama 3.1 8B Instruct base.
- Capacidad de seguir instrucciones y mantener diálogos multi-turno, con el estilo de alineación del modelo original.
- Generación de código y resolución de problemas matemáticos, en la medida en que lo soporta el modelo base.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible para este checkpoint, aunque el modelo base Llama 3.1 Instruct lo incorpora.
- Razonamiento multi-paso y uso en pipelines de agentes: no evaluado en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles; el modelo es solo texto.
- Inferencia eficiente en memoria: pesos int8 con activaciones bfloat16, pensado para servir con vLLM.

## Casos de uso

- Estudio de cuantización en simulación social: es el caso de uso declarado por el autor. Permite comparar el comportamiento del modelo en tareas de predicción de respuestas a encuestas y de efectos de tratamiento frente al bfloat16, aislando el efecto de la cuantización W8A16.
- Servicio de chat de bajo coste en memoria: al ocupar aproximadamente la mitad que el checkpoint bf16, permite desplegar un asistente conversacional en GPUs con menos VRAM manteniendo prácticamente la misma calidad (MMLU 0,6830 frente a 0,6827).
- Despliegue con vLLM en producción: el checkpoint está verificado con vLLM 0.25.0 y el formato compressed-tensors, por lo que se puede servir directamente con `vllm serve` sin conversión adicional.
- Evaluación de pipelines de cuantización: sirve como referencia reproducible para validar recetas AWQ propias, ya que incluye `recipe.yaml`, `agent30_build.json` y hashes SHA-256 por fichero.
- Generación de texto por lotes en investigación: tareas de anotación, resumen o generación sintética donde el ahorro de memoria permite mayor paralelismo por GPU.
- Reproducibilidad de experimentos: el fingerprint del checkpoint (`ckpt_sha`) y los hashes permiten verificar que el modelo cargado es exactamente el publicado, algo útil en estudios académicos.

## Benchmarks y rendimiento

| Modelo | Perplejidad de tokens (WikiText-2) | Incremento de PPL | MMLU 5-shot | Recuperación MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (AWQ W8A16) | 7,217 | +0,02 % | 0,6830 | 100,04 % |

Las métricas se calculan sobre ventanas no solapadas de 2048 tokens en el test raw de WikiText-2, siguiendo el protocolo de los papers de GPTQ y AWQ. No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,2 GB, por lo que se necesita aproximadamente 10-12 GB de VRAM para cargar los pesos más el espacio de activaciones y caché KV; con contexto largo la demanda crece de forma proporcional.
- GPU recomendadas: A100, H100 o L40S para servicio concurrente; también válidas GPUs de 16 GB o más para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (por ejemplo RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090). En GPUs de 12 GB puede requerir reducir el contexto o el tamaño de lote.
- Opciones de despliegue: vLLM (verificado con la versión 0.25.0); el formato compressed-tensors es compatible con el ecosistema vLLM. Otras herramientas como llama.cpp u Ollama requerirían una conversión a GGUF, no documentada en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (MMLU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (AWQ W8A16) | 8,03 B | no disponible | 0,6830 | Llama 3.1 Community | Hugging Face, 20 descargas |
| Llama-3.1-8B-Instruct (bf16) | 8,03 B | no disponible | 0,6827 | Llama 3.1 Community | Hugging Face, oficial de Meta |
| Otras cuantizaciones del mismo base (GPTQ, RTN, AWQ 4 bits) | 8,03 B | no disponible | no disponible | Llama 3.1 Community | Referenciadas en el estudio del autor, sin datos públicos en esta ficha |

La comparación con alternativas de otros fabricantes (por ejemplo, Mistral 7B Instruct o Qwen2.5 7B Instruct) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación: el autor indica explícitamente que no está ajustado ni evaluado para usos distintos de la simulación social, por lo que su uso en producción queda bajo responsabilidad del integrador.
- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos del Llama 3.1 8B Instruct base.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base puede generar contenido factualmente incorrecto.
- La cuantización W8A16 introduce una degradación mínima pero no nula; en tareas sensibles a la precisión numérica conviene validar contra el bfloat16.
- Restricciones de licencia: Llama 3.1 Community License, con obligaciones de atribución ("Built with Llama") y sujeción a la Acceptable Use Policy de Meta; revisar `LICENSE`, `USE_POLICY.md` y `NOTICE` antes de uso comercial.
- Idiomas y contexto: no se especifican en la información disponible; deben tomarse los del modelo base.
- El repositorio tiene muy poca tracción (20 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que no cuenta con validación comunitaria extensa.
- El calibrado se hizo solo con C4 en inglés, lo que puede sesgar el comportamiento en otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-AWQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibración: https://huggingface.co/datasets/allenai/c4
- Política de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
