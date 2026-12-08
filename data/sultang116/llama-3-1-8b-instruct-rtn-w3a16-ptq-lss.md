# Sultang116/Llama-3.1-8B-Instruct-RTN-W3A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-RTN-W3A16-PTQ-LSS es un checkpoint de investigación publicado por el usuario Sultang116 en Hugging Face. Se trata de una cuantización post-entrenamiento (PTQ) del modelo Meta Llama-3.1-8B-Instruct mediante el método RTN (round-to-nearest, sin calibración), con pesos cuantizados a 3 bits y activaciones mantenidas en 16 bits (esquema W3A16). El objetivo declarado es estudiar cómo la cuantización afecta al comportamiento de los LLM en tareas de simulación social (predicción de respuestas a encuestas y de efectos de tratamiento), dentro de un paper en revisión.

El checkpoint forma parte de una extensión de anchos de bit (W6A16, W3A16, W2A16) sobre unos checkpoints principales W8A16 y W4A16. No es un modelo afinado ni evaluado para usos generales: es un artefacto de investigación con una degradación de calidad muy acusada respecto al modelo base en bfloat16. Su interés radica precisamente en documentar el coste de bajar a 3 bits con RTN sin calibración, no en ofrecer una alternativa práctica de despliegue.

La arquitectura subyacente es la de Llama-3.1-8B-Instruct: un transformer decoder-only denso de 8.030.261.248 parámetros con 128K tokens de contexto, licencia Llama 3.1 Community License y formato de pesos compressed-tensors empaquetado, pensado para ejecutarse con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1; no revalidada en este checkpoint) |
| Tipos de cuantizacion | Solo pesos a 3 bits (int, grupo de 128, simetrico, observer memoryless_minmax); activaciones en bfloat16; `lm_head` excluido y mantenido en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (los del modelo base: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes, segun Meta) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` (repo de 4,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de tipo Llama 3.1, con atención por grupos (GQA) y 128K tokens de contexto, entrenado por Meta con un pipeline que incluye preentrenamiento sobre del orden de 15 billones de tokens, ajuste supervisado y optimización por preferencias. Este checkpoint no reentrena ni afina nada: aplica cuantización post-entrenamiento de solo pesos.

La receta concreta es RTN (round-to-nearest) sin calibración, con pesos enteros de 3 bits, cuantización por grupos de tamaño 128, simétrica, y observer `memoryless_minmax`. La capa `lm_head` queda excluida y en bfloat16. El artefacto se generó con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y está pensado para ejecutarse con vLLM 0.25.0, que para este ancho de bit selecciona el kernel `HummingLinearKernel` (el kernel Marlin usado en W8A16 y W4A16 solo soporta 4 y 8 bits). El repositorio incluye `recipe.yaml` con la receta exacta, `agent38_build.json` con metadatos de construcción y `SHA256SUMS` con hashes por fichero, además de una huella del checkpoint (`ckpt_sha`).

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama-3.1-8B-Instruct, aunque severamente degradados por la cuantización a 3 bits.
- Respuesta a instrucciones en formato chat de Llama 3.1 (roles system/user/assistant).
- Capacidad multilingüe teórica heredada del modelo base; no evaluada en este checkpoint.
- Soporte de tool calling y function calling heredado del formato del modelo base; no verificado tras la cuantización.
- Razonamiento multi-paso y uso como agente: no evaluado y, dado el deterioro medido, no recomendable.
- Capacidad especial: ninguna propia; el checkpoint existe como artefacto de medición de degradación por PTQ.

## Casos de uso

- Estudio de robustez de PTQ: medir cómo varía la perplexity y la precisión en MMLU al bajar de 8 a 6, 4, 3 y 2 bits con RTN, GPTQ y AWQ sobre el mismo modelo base. Es el propósito declarado del checkpoint.
- Simulación social en investigación: replicar tareas de predicción de respuestas a encuestas y de efectos de tratamiento comparando el modelo bf16 con sus versiones cuantizadas, tal como describe la model card.
- Análisis de kernels de cuantización en vLLM: comparar el rendimiento y la corrección de `HummingLinearKernel` frente a Marlin en escenarios WNA16 de 3 bits.
- Validación de pipelines de compresión: usar el repo como caso de prueba para verificar que llm-compressor y compressed-tensors producen artefactos con hashes reproducibles (`SHA256SUMS`, `ckpt_sha`).
- Docencia sobre cuantización: ilustrar con cifras concretas el coste de aplicar RTN sin calibración a 3 bits frente a esquemas con calibración o mayor ancho de bit.
- Pruebas de integración de vLLM: validar el arranque de `vllm serve` con checkpoints compressed-tensors empaquetados de 3 bits en entornos de CI.

## Benchmarks y rendimiento

Datos publicados en la model card (perplexity de tokens sobre WikiText-2 raw test, ventanas no solapadas de 2048 tokens, y MMLU 5-shot):

| Modelo | Token PPL | Incremento de PPL | MMLU | Recuperacion de MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (W3A16) | 15,858 | +119,76 % | 0,4391 | 64,32 % |

La perplexity se más que duplica y la precisión en MMLU cae unos 24 puntos absolutos. No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 4,8 GB en pesos empaquetados de 3 bits; en ejecución hay que sumar el `lm_head` en bfloat16, las activaciones en bfloat16 y la caché KV, por lo que conviene reservar del orden de 8-12 GB según longitud de contexto y lote.
- GPU recomendadas: cualquier GPU con al menos 16 GB para contextos moderados; A100, H100 o L40S para contextos largos y mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en RTX 4080 (16 GB) con contexto y lote reducidos; no verificado por el autor.
- Opciones de despliegue: vLLM 0.25.0 es el runtime indicado por el autor; llama.cpp, Ollama y TGI no están soportados de forma nativa para este formato compressed-tensors `pack-quantized`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RTN W3A16) | 8,03 B | 128K (heredado) | PPL 15,858; MMLU 0,4391 | Llama 3.1 Community | Hugging Face, vLLM |
| Llama-3.1-8B-Instruct (bf16) | 8,03 B | 128K | PPL 7,216; MMLU 0,6827 | Llama 3.1 Community | Hugging Face, amplio soporte |
| Llama-3.1-8B-Instruct W4A16 (GPTQ/AWQ, referencia) | 8,03 B | 128K | No disponible en la informacion proporcionada | Llama 3.1 Community | Hugging Face, vLLM (Marlin) |
| Llama-3.1-8B-Instruct W8A16 (referencia) | 8,03 B | 128K | No disponible en la informacion proporcionada | Llama 3.1 Community | Hugging Face, vLLM (Marlin) |

## Limitaciones y advertencias

- Degradación de calidad severa: perplexity +119,76 % y MMLU 0,4391 frente a 0,6827 en bf16. No es apto para producción ni para tareas sensibles a la precisión.
- Es un checkpoint de investigación asociado a un paper en revisión; el autor declara explícitamente que no está afinado ni evaluado para otros usos.
- RTN sin calibración es el método de cuantización más agresivo; los resultados no son extrapolables a GPTQ o AWQ a 3 bits.
- Riesgo elevado de alucinación y de degradación del razonamiento multi-paso y del tool calling tras la cuantización; no medido en la model card.
- Idiomas: no se han evaluado las capacidades multilingües tras la cuantización; se desconoce el impacto por idioma.
- Restricciones de licencia: Llama 3.1 Community License, con obligaciones de atribución ("Built with Llama"), política de uso aceptable y cláusulas de uso comercial que deben revisarse antes de cualquier despliegue.
- Soporte de runtime limitado: requiere vLLM 0.25.0 con `HummingLinearKernel`; otros motores de inferencia no están soportados para este formato.
- Sin descargas ni likes en el momento de la consulta: no hay validación comunitaria independiente del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-RTN-W3A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Codigo del estudio (anonimo, en revision): https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
