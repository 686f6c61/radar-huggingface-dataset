# Sultang116/Llama-3.1-8B-Instruct-RTN-W8A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-RTN-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo pesos en 8 bits (W8A16) mediante el metodo RTN (round-to-nearest, sin calibracion), empaquetada en formato compressed-tensors y pensada para cargarse con vLLM. El modelo base es el transformer decoder-only denso de Meta con 8.030.261.248 parametros y una ventana de contexto nativa de 128.000 tokens.

El checkpoint no introduce ninguna innovacion arquitectonica: es un artefacto de investigacion generado para un estudio sobre como la cuantizacion post-entrenamiento afecta al comportamiento de LLMs empleados en simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento). El autor compara variantes RTN, GPTQ y AWQ a 8 y 4 bits frente al modelo base en bfloat16.

Su relevancia practica es limitada pero concreta: sirve como referencia reproducible de una receta RTN W8A16 con grupo de 128 y simetria, con hashes de integridad publicados y una perdida de calidad medida muy baja (perplejidad +0,02 % y MMLU 5-shot practicamente identico al base). No es un modelo afinado ni evaluado para otros usos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta 128.000 tokens) |
| Tipos de cuantizacion | W8A16: pesos int8, grupo de 128, simetrico, observer memoryless_minmax; activaciones en bfloat16; lm_head excluido en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (compressed-tensors, pack-quantized) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El checkpoint conserva el modelo base completo y solo modifica la representacion de los pesos de las capas lineales, que se almacenan como enteros de 8 bits con cuantizacion por grupos de 128 elementos y escala simetrica calculada con minimo y maximo por grupo (memoryless_minmax). La capa de salida lm_head se mantiene en bfloat16 para preservar la fidelidad del vocabulario.

No hay entrenamiento adicional ni calibracion: RTN redondea directamente cada peso al nivel de cuantizacion mas cercano. La receta exacta esta en recipe.yaml del repositorio y los metadatos de construccion en agent30_build.json. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el autor verifico la carga y generacion con vLLM 0.25.0. El checkpoint parte de la revision 0e9e39f249a16976918f6564b8830bc894c89659 del modelo base. No se documenta RLHF, DPO ni datos de entrenamiento propios, ya que el proceso es puramente de compresion.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama 3.1 8B Instruct, con la misma calidad practica que el modelo en bfloat16 segun las metricas publicadas.
- Generacion de codigo y matematicas basicas, propias de un instruct de 8B.
- Soporte de instrucciones multi-turno y formato chat de Llama 3.1.
- Capacidades multilingues del modelo base (no verificadas de forma independiente en este checkpoint).
- No se documenta soporte explicito de tool calling ni de function calling en la model card.
- No se documenta modo thinking ni capacidades de vision o audio.
- Uso previsto: simulacion social basada en LLM (prediccion de respuestas a encuestas y de efectos de tratamiento).

## Casos de uso

- Estudio de cuantizacion en simulacion social: replicar el experimento del autor comparando este checkpoint RTN W8A16 con las variantes GPTQ y AWQ frente al base en bfloat16 en tareas de prediccion de encuestas.
- Despliegue de bajo coste en vLLM: servir el modelo con `vllm serve Sultang116/Llama-3.1-8B-Instruct-RTN-W8A16-PTQ-LSS` para obtener una reduccion de memoria de pesos frente al bfloat16 sin perdida medible de calidad.
- Generacion de texto asistida por lotes: procesar grandes volumenes de documentos con un instruct de 8B cuantizado, donde la fidelidad medida en perplejidad (+0,02 %) es suficiente.
- Evaluacion comparativa de pipelines de cuantizacion: usar el checkpoint como referencia reproducible para validar herramientas como compressed-tensors o llm-compressor en un entorno de investigacion.
- Prototipado de asistentes conversacionales: construir un chatbot multi-turno basado en el formato chat de Llama 3.1 con coste de inferencia reducido en GPU de gama media.
- Verificacion de integridad de artefactos: emplear los hashes SHA-256 y el ckpt_sha publicados para auditar la cadena de custodia del checkpoint en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Modelo | Perplejidad por token (WikiText-2 raw) | Incremento de PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo | 7,218 | +0,02 % | 0,6831 | 100,06 % |

La perplejidad se calcula sobre ventanas no solapadas de 2048 tokens del test raw de WikiText-2, siguiendo la metodologia de los articulos de GPTQ y AWQ. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,2 GB, por lo que se necesita aproximadamente 10-11 GB de VRAM para pesos mas overhead de activaciones y cache KV en vLLM.
- GPU recomendadas: A100, H100 o L40S para produccion con contexto largo; RTX 4090 (24 GB) para inferencia holgada.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y tarjetas con al menos 12 GB, siempre que se limite la longitud de contexto.
- Opciones de despliegue: vLLM 0.25.0 es el backend verificado por el autor; no se documenta compatibilidad con llama.cpp, Ollama o TGI para este formato compressed-tensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RTN W8A16) | 8,03 B | no disponible | W8A16 int8, grupo 128 | Llama 3.1 Community | Hugging Face, 19 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 tokens | bf16 | Llama 3.1 Community | Hugging Face, oficial de Meta |
| Variantes GPTQ/AWQ de Llama 3.1 8B | 8,03 B | 128.000 tokens (segun variante) | 4 u 8 bits | Llama 3.1 Community | Hugging Face, multiples autores |

La comparativa se limita al mismo modelo base y a sus variantes cuantizadas; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta afinado ni evaluado para usos distintos de la simulacion social.
- Riesgo de alucinacion heredado del modelo base de 8B, no mitigado por la cuantizacion.
- Sesgos conocidos del modelo base de Meta, no reevaluados en esta version cuantizada.
- Idiomas soportados no documentados en la model card.
- Longitud de contexto no verificada para este checkpoint, aunque el modelo base soporta 128.000 tokens.
- Licencia Llama 3.1 Community: uso comercial permitido bajo condiciones, con obligacion de cumplir la Acceptable Use Policy y de conservar los avisos de licencia.
- Solo se ha verificado la carga con vLLM 0.25.0; otros backends pueden no soportar el formato compressed-tensors pack-quantized.
- El autor no documenta evaluaciones de robustez, seguridad ni comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-RTN-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
