# Xylolabs/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Inkling-2-Mini, desarrollado por Thinking Machines y convertido por Xylolabs. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 26.070 millones de parámetros totales, pensado para tareas de imagen-texto-a-texto (image-text-to-text) y conversación, que puede ejecutarse localmente mediante llama.cpp con un proyector de visión independiente.

La relevancia de esta ficha radica en que ofrece una familia completa de cuantizaciones (desde NVFP4 de 22,92 GB hasta IQ2_XXS de 8,49 GB) con métricas de degradación medidas frente a F32, lo que permite desplegar un modelo MoE multimodal de gran tamaño en GPUs de consumo de 24 GB o incluso en configuraciones más modestas, manteniendo una fidelidad alta (top-1 superior al 97 % en las cuantizaciones de 4 bits).

El repositorio ocupa 118,1 GB e incluye múltiples archivos GGUF, matrices de importancia (imatrix) y sidecars para el proyector de visión. La licencia es Apache 2.0, sujeta a la política de uso aceptable de Thinking Machines.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal con proyector de visión |
| Parámetros totales | 26.070.390.272 (aproximadamente 26,07 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32K (con 24 GB de memoria) / 64K (con 32 GB de memoria) según la tabla de hardware de la model card |
| Tipos de cuantización | NVFP4, NVFP4-Lite, NVFP4-XL, IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K, IQ2_XXS (mezcla de tipos por tensor con imatrix; block GPTQ en IQ3_XXS) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (llama.cpp), con proyector de visión separado en GGUF (mmproj) |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini de Thinking Machines, una arquitectura Mixture of Experts (MoE) con capacidades multimodales de imagen-texto-a-texto. La versión GGUF mantiene la arquitectura MoE y se ejecuta en llama.cpp con un proyector de visión separado; el drafter MTP (multi-token prediction) se omite en esta conversión. Los archivos IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K e IQ2_XXS se cuantizan a partir del archivo NVFP4 con tipos mixtos por tensor y una matriz de importancia (imatrix) propia de Xylolabs, aplicando además block GPTQ en IQ3_XXS.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card indica que es necesario llama.cpp release `b12611` o posterior, ya que las builds anteriores omiten las escalas NVFP4 por experto y producen salidas incorrectas con estos archivos.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text y tag `conversational`).
- Comprensión de imágenes mediante el proyector de visión (`mmproj-Inkling-2-Mini-BF16.gguf` o `mmproj-Inkling-2-Mini-Q8_0.gguf`).
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están listados en los metadatos del Hub).
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Ejecución local en llama.cpp con soporte de plantilla de chat (`--jinja`).

## Casos de uso

- Asistente multimodal local en estación de trabajo: con la cuantización NVFP4-XL (17,6 GB) y 24 GB de VRAM se puede servir un modelo MoE de 26 mil millones de parámetros con contexto de 32K, suficiente para analizar capturas de pantalla, documentos escaneados o fotografías junto con texto de acompañamiento.
- Análisis de documentos con imágenes en entorno privado: el despliegue con llama-server y `--mmproj` permite procesar facturas, formularios o diagramas sin enviar datos a servicios externos, algo relevante en sectores con requisitos de confidencialidad.
- Generación de descripciones y etiquetado de imágenes a escala: la cuantización IQ4_XS (15,73 GB) mantiene un top-1 del 97,4 % frente a F32 en WikiText-2, lo que la hace adecuada para pipelines de etiquetado automático con buena relación calidad/tamaño.
- Despliegue en GPU de consumo de 24 GB: la tabla de hardware de la model card recomienda explícitamente el archivo NVFP4-XL para 24 GB con contexto de 32K, lo que habilita prototipado e investigación en una RTX 4090 o similar.
- Servidor de chat multimodal con contexto extendido: con 32 GB de memoria (por ejemplo, A6000 o dos GPUs de 24 GB) se puede usar NVFP4 (22,9 GB) con 64K de contexto para conversaciones largas con múltiples imágenes intercaladas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de KL y top-1 frente a F32 para cada cuantización, útil para investigadores que necesiten elegir el punto de compromiso entre tamaño y fidelidad en sus propios benchmarks.
- Integración en aplicaciones de escritorio con llama.cpp: al ser GGUF y funcionar con llama-server, se puede incrustar en herramientas locales que ya usen la librería, aprovechando el soporte de plantilla de chat con `--jinja`.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cada cuantización frente a F32 (KL divergence y top-1 agreement) en WikiText-2, un conjunto de chat y un conjunto held-out:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 22,92 GB | 0,0023 | 98,0 % | 0,0219 | 97,4 % | 0,0021 | 98,1 % |
| Xylolabs NVFP4-Lite | 17,63 GB | 0,0030 | 97,6 % | 0,0194 | 97,3 % | 0,0027 | 97,9 % |
| Xylolabs NVFP4-XL | 17,61 GB | 0,0026 | 97,8 % | 0,0214 | 97,2 % | 0,0024 | 97,9 % |
| Xylolabs IQ4_XS | 15,73 GB | 0,0037 | 97,4 % | 0,0232 | 96,9 % | 0,0035 | 97,5 % |
| Xylolabs Q3_K_M | 13,63 GB | 0,0153 | 94,9 % | 0,0450 | 95,1 % | 0,0134 | 95,3 % |
| Xylolabs IQ3_XXS | 11,66 GB | 0,0232 | 93,5 % | 0,0473 | 94,7 % | 0,0172 | 94,5 % |
| Xylolabs Q2_K | 9,14 GB | 0,0857 | 87,9 % | 0,1470 | 88,8 % | 0,0733 | 89,1 % |
| Xylolabs IQ2_XXS | 8,49 GB | 0,1086 | 86,2 % | 0,1962 | 87,9 % | 0,0900 | 87,8 % |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para las cuantizaciones. La model card remite a `BENCHMARKS.md` del repositorio para ver todos los archivos y rivales.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,49 GB (IQ2_XXS) y 22,92 GB (NVFP4) solo para los pesos de texto, más el proyector de visión (BF16 o Q8_0, este último de 345,91 MB) y el espacio de contexto/KV cache.
- GPU recomendadas: la model card indica 24 GB para NVFP4-XL con contexto de 32K y 32 GB para NVFP4 con contexto de 64K. No se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: sí, la cuantización NVFP4-XL (17,6 GB) está pensada para GPUs de 24 GB como la RTX 4090; las cuantizaciones IQ3_XXS (11,66 GB) y Q2_K (9,14 GB) caben en GPUs de 12 GB o 16 GB.
- Opciones de despliegue: llama.cpp (llama-server con `--mmproj` y `--jinja`), con soporte de descarga vía `hf download`. El tag `endpoints_compatible` sugiere compatibilidad con endpoints estándar, aunque no se detalla en la model card.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Requisito de versión: llama.cpp release `b12611` o posterior; builds anteriores omiten las escalas NVFP4 por experto y producen salidas incorrectas.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (MoE multimodal de ~26B parámetros) con los que establecer una comparativa cuantitativa. La model card menciona la existencia de "rivals" en `BENCHMARKS.md`, pero no se incluyen sus cifras en el material disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini (base) | ~26,07B (MoE) | 32K/64K según memoria | Apache 2.0 | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Inkling-2-Mini-GGUF | ~26,07B (MoE) | 32K/64K según memoria | Apache 2.0 | Hugging Face (Xylolabs/Inkling-2-Mini-GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al tratarse de un modelo base multimodal, es esperable que herede los sesgos de sus datos de entrenamiento, pero no hay datos concretos.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación en la información disponible. Las cuantizaciones de 2 bits (Q2_K, IQ2_XXS) muestran una degradación notable (top-1 del 86-89 % frente a F32), lo que puede aumentar errores y alucinaciones en comparación con las versiones de 4 bits.
- Limitaciones de contexto o idioma: el contexto máximo depende de la memoria disponible (32K con 24 GB, 64K con 32 GB). Los idiomas soportados no están listados en los metadatos, por lo que no se puede confirmar el soporte multilingüe.
- Restricciones de licencia: Apache 2.0, pero el uso está sujeto a la Model Acceptable Use Policy de Thinking Machines, que puede imponer restricciones adicionales al uso comercial.
- Caveats para producción: es obligatorio usar llama.cpp `b12611` o posterior; versiones anteriores producen salidas incorrectas con estos archivos. El drafter MTP se omite en la conversión GGUF, por lo que no se dispone de decodificación especulativa con MTP en esta versión. El proyector de visión debe cargarse por separado (`--mmproj`) para uso multimodal; para uso solo de texto hay que omitirlo.
- La cuantización IQ3_XXS aplica block GPTQ además de la imatrix, lo que puede introducir diferencias de comportamiento respecto a las demás cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Repositorio de herramientas de cuantización de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): `BENCHMARKS.md` dentro del repositorio de Hugging Face.
