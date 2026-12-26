# NeuralNotwerk/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-Radiance-IQ4R-IQ8R-DFlash2-R9700

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B Heretic es la versión abliterada (sin mecanismos de rechazo) del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA Labs, publicado por el usuario synthetic0x en Hugging Face. NeuralNotwerk distribuye en este repositorio dos build cuantizados calibrados en formato Radiance (`.rad`), en 4 bits (IQ4R-V4) y 8 bits (IQ8R-V4), orientados específicamente a la AMD Radeon AI PRO R9700 de 32 GB, e integrando el drafter especulativo DFlash2 de leventct.

El modelo base es un MoE híbrido con arquitectura `nemotron_h` que combina capas Mamba-2 y atención, con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (denominación A3B). Está pensado para generación de texto con contexto muy largo (524.288 tokens) y decodificación especulativa, lo que lo hace relevante para cargas de trabajo de extracción de documentos largos y agentes en GPUs de consumo profesional con memoria limitada.

Esta ficha documenta los artefactos cuantizados de NeuralNotwerk, no los pesos originales en BF16. La cuantización reduce el peso en VRAM hasta 8,9 GiB por tarjeta en TP2 para el build de 4 bits, permitiendo servir el modelo en dos R9700 con contexto completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido `nemotron_h` (Mamba-2 + atención), con drafter especulativo DFlash2 |
| Parametros totales | ~30B (30B-A3B, según denominación del modelo base) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | IQ4R-V4 (4-bit trellis GPTQ en expertos enrutados, int8 resto) e IQ8R-V4 (int8 GPTQ en expertos y proyección up del experto compartido, int8 resto); `lm_head` y embeddings en BF16; drafter DFlash2 en int8 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Radiance `.rad` (librería `radiance`), no safetensors ni GGUF |

Detalles adicionales de los ficheros:

| | IQ4R-V4 | IQ8R-V4 |
|---|---:|---:|
| Fichero | `cascade3-30b-a3b-heretic-iq4r-v4-df2.rad` | `cascade3-30b-a3b-heretic-iq8r-v4-df2.rad` |
| Tamano | 19,6 GB (18,2 GiB) | 34,8 GB (32,4 GiB) |
| Pesos en VRAM por tarjeta (TP2) | 8,9 GiB | 16,3 GiB |
| KV cache disponible por tarjeta (TP2) | 20,7 GiB | 13,3 GiB |
| Sesiones completas de 524.288 tokens en cache | 25,2 | 15,4 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `nemotron_h` del modelo base de NVIDIA Labs, un transformer híbrido que mezcla capas Mamba-2 (state space model) con capas de atención y un diseño MoE con expertos enrutados y un experto compartido. La variante Heretic es una versión abliterada, es decir, con las direcciones de activación asociadas al rechazo eliminadas mediante edición de pesos, lo que suprime los mecanismos de negativa del modelo original.

Los artefactos de este repositorio no son un reentrenamiento: son cuantizaciones calibradas con GPTQ del modelo Heretic original, a las que se ha añadido el drafter especulativo DFlash2 de leventct para acelerar la decodificación mediante decodificación especulativa con ventana adaptativa (`draft-window: adaptive`). El proceso de calibración utiliza el contenedor BF16 del propio checkpoint como referencia, evaluado sobre 44 documentos y 4.963 posiciones con vocabulario completo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo chat y completado, con modelo de razonamiento (según la model card, "this is a reasoning model").
- Razonamiento matemático (evaluado con GSM8K) y conocimiento general (evaluado con MMLU).
- Contexto largo de hasta 524.288 tokens, validado en extracción JSON sobre documentos de ~85.400 tokens de entrada.
- Extracción estructurada con gramáticas (grammar-constrained decoding), aplicada a tareas de extracción JSON en documentos largos.
- Decodificación especulativa mediante el drafter DFlash2 integrado en los ficheros `.rad`.
- Soporte de cuantización mixta con GPTQ y trellis en distintos subconjuntos de pesos.
- Es un modelo solo de texto ("The model is text only"), sin visión ni audio.
- Capacidad de tool calling: no verificada en esta versión cuantizada ("Not tested: refusal behaviour after quantization, tool calling, one-card serving, and prompts beyond about 118,000 tokens").
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Extracción estructurada de documentos largos: el modelo procesa entradas de ~85.400 tokens con salidas JSON restringidas por gramática, sirviendo como motor para pipelines de extracción de datos de contratos, informes o expedientes. Aprovecha la ventana de 524.288 tokens y la cache KV disponible para mantener documentos completos en contexto.
- Servicio de chat o razonamiento con contexto muy largo en GPU AMD: desplegado en dos R9700 (32 GB) en TP2 con Radiance 2.12.0, permite hasta 25 sesiones completas de 524.288 tokens en el build de 4 bits o 15,4 en el de 8 bits, adecuado para asistentes con memoria extensa.
- Evaluación de modelos abliterados y estudios de seguridad: al ser una versión sin mecanismos de rechazo, sirve para investigaciones sobre comportamiento de modelos sin alineación de seguridad, siempre respetando las condiciones de la licencia openmdw-1.1.
- Generación de código y matemáticas con presupuesto de memoria reducido: el build de 4 bits ocupa 8,9 GiB de pesos por tarjeta en TP2, dejando 20,7 GiB para cache KV, lo que permite servir el modelo junto a otros procesos en la misma GPU.
- Pipelines de razonamiento con decodificación especulativa: el drafter DFlash2 integrado acelera la generación en textos predecibles, útil para tareas de resumen o extracción repetitiva donde la estructura de salida es estable.
- Despliegue en entornos ROCm/RDNA4: está optimizado para AMD Radeon AI PRO R9700 (RDNA4) con ROCm, descartando GPU NVIDIA, por lo que encaja en infraestructuras de cómputo AMD.

## Benchmarks y rendimiento

Calidad frente a la versión BF16 del propio checkpoint y benchmarks básicos:

| Metrica | IQ4R-V4 | IQ8R-V4 |
|---|---:|---:|
| KL medio vs BF16 | 0,0188 | 0,0101 |
| KL mediano vs BF16 | 0,0087 | 0,0047 |
| Acuerdo top-1 con BF16 | 93,1% | 94,7% |
| Perplejidad vs BF16 | ×1,0033 | ×0,9980 |
| MMLU (14.042 preguntas) | 67,28% | 67,53% |
| GSM8K (primeras 250, flexible / estricto) | 70,8 / 70,4 | 73,6 / 73,6 |

Rendimiento medido en dos Radeon AI PRO R9700 de 32 GB a 210 W cada una, tensor parallel 2, Radiance 2.12.0, KV cache int8, contexto 524.288 y 32 slots:

| Carga | Metrica | IQ4R-V4 | IQ8R-V4 |
|---|---|---:|---:|
| GSM8K, 250 peticiones, 8 en paralelo, ~1.030 tok entrada / 107 salida | Decodificación mediana por stream | 85,6 tok/s | 72,2 tok/s |
| | Salida total estimada | 626 tok/s | 532 tok/s |
| | Tiempo mediano hasta primer token | 0,11 s | 0,13 s |
| MMLU, 14.042 peticiones, 16 en paralelo, ~150 tok entrada / 1 salida | Peticiones por segundo | 89 | 83 |
| | Tokens de prompt por segundo | 13.470 | 12.520 |
| Extracción JSON de documentos largos, 24 documentos, 16 en paralelo, ~85.400 tok entrada, salida restringida por gramática | Decodificación mediana por stream (servidor cargado) | 38,0 tok/s | 32,5 tok/s |
| | Tokens medios de salida por documento | 3.183 | 2.843 |
| | Tiempo total del conjunto | 285 s | 263 s |

Notas de los benchmarks: MMLU es zero-shot puntuado desde el primer token de respuesta (sin razonamiento); GSM8K usa lm-evaluation-harness con 5-shot, sin plantilla de chat, con un margen aproximado de ±2,8 puntos. La velocidad de DFlash2 depende de la predictibilidad del texto, y la model card indica que no hay cifra limpia de un solo stream ni de una sola tarjeta. No se midió el MMLU ni GSM8K sobre los pesos BF16, por lo que los scores no aíslan la pérdida de cuantización.

## Requisitos de hardware

- VRAM estimada: en el build de 4 bits, 8,9 GiB de pesos por tarjeta en TP2; en el de 8 bits, 16,3 GiB por tarjeta. Con una sola tarjeta el modelo completo pesa 18,2 GiB (4 bits) o 32,4 GiB (8 bits), antes de cache KV.
- GPU objetivo: AMD Radeon AI PRO R9700 de 32 GB (RDNA4) es la plataforma validada, con dos tarjetas en tensor parallel 2.
- GPU NVIDIA (A100, H100, RTX 4090): no disponibles ni validadas por el autor; el formato `.rad` y el plugin están orientados a ROCm/RDNA4.
- Compatibilidad con GPU de consumo: no se ha validado en GPU de consumo; el modelo completo en 4 bits (18,2 GiB) podría caber en tarjetas de 24 GB en términos de pesos, pero la cache KV y el software no están probados en ese escenario ("one-card serving" figura como no probado).
- Opciones de despliegue: Radiance 2.12.0 con el plugin `nemotronh` parcheado (`plugin/architectures/nemotronh.so`, apuntando `RADIANCE_HOME` para que preceda al plugin stock). Requiere contenedor `stilldeadcode/radiance:2.12.0` con `docker run` y `--ulimit memlock=-1:-1`. No hay soporte anunciado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 0,11 s (4-bit) y 0,13 s (8-bit) hasta primer token en GSM8K a 8 en paralelo; decodificación por stream de 85,6 tok/s (4-bit) y 72,2 tok/s (8-bit) en GSM8K; 89 peticiones/s (4-bit) y 83 (8-bit) en MMLU, todo con dos R9700 a 210 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Rendimiento conocido |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B Heretic (este repo, IQ4R-V4) | ~30B totales / ~3B activos | 524.288 | 4-bit trellis GPTQ, `.rad` | openmdw-1.1 | KL 0,0188 vs BF16; MMLU 67,28%; GSM8K 70,8% |
| Nemotron-Labs-Cascade-3-30B-A3B Heretic (este repo, IQ8R-V4) | ~30B totales / ~3B activos | 524.288 | int8 GPTQ, `.rad` | openmdw-1.1 | KL 0,0101 vs BF16; MMLU 67,53%; GSM8K 73,6% |
| synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic | ~30B totales / ~3B activos | 524.288 (heredado) | BF16 original | no disponible | Referencia de calibración; sin benchmarks en la información disponible |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | ~30B totales / ~3B activos | 524.288 (heredado) | no disponible | no disponible | Base del modelo Heretic; sin datos en la información disponible |
| leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 | ~30B totales / ~3B activos | no disponible | no disponible | no disponible | Aporta el drafter especulativo DFlash2 |

No se dispone de datos de benchmarks de los modelos base ni de los pesos BF16 publicados en la información proporcionada, por lo que la comparación de rendimiento solo es posible entre los dos builds de este repositorio.

## Limitaciones y advertencias

- El modelo es una versión abliterada (Heretic): el autor indica que los mecanismos de rechazo han sido eliminados, lo que implica riesgo de contenido inapropiado o no filtrado. La model card señala que el comportamiento de rechazo tras la cuantización no se ha probado.
- Riesgo de alucinación: como cualquier modelo de lenguaje de 30B, puede inventar datos, especialmente en contexto largo; los benchmarks MMLU y GSM8K se han medido en modo zero-shot y 5-shot sin plantilla de chat.
- Restricciones de licencia: licencia openmdw-1.1, etiquetada como `other` en Hugging Face. No se especifican en la información disponible las condiciones de uso comercial; debe consultarse el fichero `LICENSE` del repositorio antes de producción.
- Limitaciones de contexto: el contexto máximo validado es de unos 118.000 tokens en las pruebas del autor; la ventana de 524.288 tokens está configurada pero no se ha probado más allá de ese umbral.
- Software específico: el plugin stock de Radiance (hasta 2.12.0) rechaza este modelo; es obligatorio aplicar el plugin `nemotronh` parcheado. El repositorio upstream de Radiance en Codeberg está caído, y los enlaces apuntan a una copia no oficial.
- Plataforma restringida: solo validado en AMD Radeon AI PRO R9700 con ROCm y Radiance; no hay soporte probado en GPU NVIDIA ni en stacks estándar como vLLM o llama.cpp.
- Rendimiento no medido: no hay cifras de un solo stream ni de una sola tarjeta; las mediciones se hicieron con las R9700 limitadas a 210 W, por lo que tarjetas a mayor potencia pueden rendir mejor.
- Idiomas: no se especifican los idiomas soportados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/Nemotron-Labs-Cascade-3-30B-A3B-Heretic-Radiance-IQ4R-IQ8R-DFlash2-R9700
- Modelo base Heretic: https://huggingface.co/synthetic0x/Nemotron-Labs-Cascade-3-30B-A3B-Heretic
- Modelo base DFlash2: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Modelo original NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Copia no oficial de Radiance: https://github.com/NeuralNotwerk/StillDeadcode-Radiance
- Repositorio original de Radiance (inaccesible en la fecha de la model card): https://codeberg.org/StillDeadcode/radiance
