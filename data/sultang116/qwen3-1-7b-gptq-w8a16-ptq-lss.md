# Sultang116/Qwen3-1.7B-GPTQ-W8A16-PTQ-LSS

## Resumen
Qwen3-1.7B-GPTQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-1.7B, desarrollado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) con GPTQ en modo weight-only (W8A16): los pesos se almacenan en enteros de 8 bits y las activaciones se mantienen en bfloat16. El objetivo declarado no es ofrecer un modelo listo para produccion, sino servir como una celda de un diseno experimental controlado para estudiar como la cuantizacion afecta al comportamiento de LLMs empleados en simulacion social (por ejemplo, prediccion de respuestas a encuestas y de efectos de tratamiento).

El modelo hereda la arquitectura y capacidades del Qwen3-1.7B original de Alibaba, un transformer decoder-only de 1.720 millones de parametros, pero con los pesos comprimidos a 8 bits y el `lm_head` excluido de la cuantizacion (se mantiene en bfloat16). El repo ocupa 2,1 GB y esta pensado para cargarse con vLLM y el kernel Marlin. Su relevancia es fundamentalmente metodologica: forma parte de una coleccion de checkpoints generados con la misma receta, mismos datos de calibracion y mismas versiones de herramientas, variando solo el metodo (RTN, GPTQ, AWQ) y el ancho de bits.

La calidad medida es muy cercana a la del modelo base en bfloat16: la perplejidad de tokens en WikiText-2 raw aumenta solo un 0,07 % (de 16,696 a 16,707). Es, por tanto, un artefacto de investigacion reproducible y verificable, no un modelo afinado para tareas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | GPTQ weight-only W8A16: pesos int8, grupo de 128, simetrico, observer `memoryless_minmax`, activaciones bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | Safetensors con `compressed-tensors` en formato `pack-quantized` |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen3-1.7B en la revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`. No se ha reentrenado ni afinado: se parte de los pesos en bfloat16 y se aplica GPTQ con los siguientes hiperparametros: `actorder: static`, `block_size: 128`, `dampening_frac: 0.01`, grupo de 128 y esquema simetrico. La capa `lm_head` queda excluida y se conserva en bfloat16. Los datos de calibracion son C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens muestreadas como ventanas aleatorias, siguiendo el cargador C4 del paper de GPTQ.

Las herramientas empleadas son llm-compressor 0.14.0.1 y compressed-tensors 0.19.0 (segun `config.json`). El checkpoint se ha verificado para cargar y generar con vLLM 0.25.0 usando el kernel Marlin. La receta exacta esta en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`. El checkpoint incluye una huella de integridad (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS`, lo que facilita la reproducibilidad del experimento.

## Capacidades
- Generacion de texto y razonamiento general, heredados del modelo base Qwen3-1.7B.
- Generacion de codigo y resolucion de problemas matematicos basicos, segun las capacidades del modelo original.
- Soporte de tool calling y function calling, siempre que el modelo base lo soporte (no verificado de forma independiente en este checkpoint).
- Razonamiento multi-paso y uso en agentes, sujeto a las capacidades del Qwen3-1.7B original.
- Capacidades multilingues heredadas del modelo base (los idiomas concretos no se detallan en la informacion disponible).
- Modo de razonamiento con etiquetas think, si el modelo base lo incorpora.
- No se documentan capacidades de vision ni audio en este checkpoint.

## Casos de uso
- Investigacion sobre cuantizacion: usar este checkpoint como una celda del grid experimental para medir el impacto de GPTQ W8A16 frente a bf16, RTN y AWQ en tareas de simulacion social.
- Simulacion social y prediccion de encuestas: el modelo puede generar respuestas sinteticas a cuestionarios y estimar efectos de tratamiento, que es el proposito declarado del checkpoint.
- Reproduccion de experimentos: gracias a la receta, los hashes y la huella `ckpt_sha`, permite replicar resultados de forma verificable en entornos de investigacion.
- Evaluacion de perplejidad y calidad: util como referencia para comparar la degradacion de PPL en WikiText-2 entre metodos de cuantizacion.
- Despliegue ligero en vLLM: con 2,1 GB de pesos, sirve para probar pipelines de inferencia con kernel Marlin en GPUs modestas.
- Prototipado de agentes conversacionales de bajo coste: al mantener las activaciones en bfloat16 y los pesos en int8, ofrece un equilibrio entre calidad y huella de memoria para pruebas internas.
- Docencia y formacion: ejemplo practico de flujo completo de PTQ con llm-compressor y compressed-tensors.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw) | Incremento de PPL |
|---|---|---|
| Qwen3-1.7B (bf16) | 16,696 | — |
| Este modelo (GPTQ W8A16) | 16,707 | +0,07 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,1 GB para los pesos en int8 mas la memoria de activaciones y cache KV en bfloat16; en la practica, unos 4-6 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con soporte de kernel Marlin en vLLM, como A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, etc.), dependiendo de la longitud de contexto.
- Opciones de despliegue: vLLM 0.25.0 (verificado), con soporte de compressed-tensors y kernel Marlin. No se documenta soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GPTQ W8A16) | 1,72 B | No disponible | 16,707 | Apache-2.0 | Hugging Face |
| Qwen3-1.7B (bf16) | 1,72 B | No disponible | 16,696 | Apache-2.0 | Hugging Face |
| Otras celdas del grid PTQ-LSS (RTN/AWQ, 8 y 4 bits) | 1,72 B | No disponible | No disponible en esta ficha | Apache-2.0 | Coleccion PTQ-LSS en Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias
- Checkpoint de investigacion: el autor indica explicitamente que no esta afinado ni evaluado para usos distintos de la simulacion social y el estudio de cuantizacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, no mitigado por la cuantizacion.
- Sesgos conocidos: no documentados en la informacion disponible; los datos de calibracion son C4 en ingles, lo que puede introducir sesgo linguistico en la cuantizacion.
- Limitaciones de contexto e idioma: no se detallan en la informacion proporcionada; dependen del modelo base Qwen3-1.7B.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se hereda del modelo base y debe verificarse el cumplimiento de la licencia original de Qwen.
- Caveat de produccion: el modelo solo se ha verificado con vLLM 0.25.0 y kernel Marlin; otros backends pueden no cargar el formato `pack-quantized`.
- Trazabilidad: conviene verificar los hashes de `SHA256SUMS` y la huella `ckpt_sha` antes de usar el checkpoint en experimentos.

## Enlaces
- Hugging Face: https://huggingface.co/Sultang116/Qwen3-1.7B-GPTQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del proyecto: https://anonymous.4open.science/r/ptq-lss-6112
