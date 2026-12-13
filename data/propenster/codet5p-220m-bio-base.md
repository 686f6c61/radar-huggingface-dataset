# propenster/codet5p-220m-bio-base

## Resumen

codet5p-220m-bio-base es un modelo de lenguaje especializado en código bioinformático, desarrollado por el usuario propenster. Se trata de un ajuste fino por preentrenamiento continuado (continued pretraining) del modelo Salesforce/codet5p-220m, un transformer encoder-decoder de arquitectura T5 con 222,8 millones de parámetros. El modelo parte del checkpoint original de CodeT5+ y se ha entrenado adicionalmente sobre aproximadamente 1.120 millones de tokens de código bioinformático extraído de bigcode/the-stack-dedup, con un filtro específico para retener ficheros que importan librerías como Biopython, pysam o scanpy, o que invocan herramientas de línea de comandos como samtools, bwa o GATK.

El objetivo del modelo es servir como punto de partida para ajuste fino en tareas de código bioinformático: no está instruido ni alineado con preferencias humanas, y no genera respuestas listas para usar sin un ajuste posterior. Su relevancia radica en que mejora la pérdida de span-corruption (fill-in-the-blank) un 24% respecto al CodeT5+ original en bloques de código bio, lo que sugiere una mejor comprensión del dominio. Sin embargo, el propio autor advierte que tras un ajuste fino con datos suficientes, las diferencias con el modelo base se diluyen, por lo que su ventaja principal aparece cuando los datos de ajuste son escasos.

El modelo tiene una longitud de contexto de 512 tokens de entrada, lo que limita su uso a fragmentos de código cortos y funciones individuales, no a ficheros completos ni a razonamiento multi-turno. Se distribuye bajo licencia BSD-3-Clause, la misma del modelo base, y está disponible únicamente en formato safetensors a través de Hugging Face, con un tamaño de repositorio de 0,9 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5 (CodeT5+) |
| Parámetros totales | 222.882.048 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada |
| Tipos de cuantización | no disponible (solo safetensors publicado; cuantizaciones GGUF/ONNX no documentadas) |
| Idiomas soportados | code (14 lenguajes de programación: Python, R, R Markdown, Cython, C, C++, CUDA, Rust, Shell, Java, C#, Perl, MATLAB, Stan) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un T5 (encoder-decoder) de 222,8 millones de parámetros, la arquitectura subyacente de CodeT5+ 220M. El preentrenamiento continuado utiliza el objetivo de span corruption de T5: se corrompe el 15% de los tokens con una longitud media de span de 3, se empaquetan bloques de 568 tokens que se corrompen a entradas de 512 tokens, y se entrena durante 600 millones de tokens (8.252 pasos con 128 secuencias por paso). Se usa AdamW con una tasa de aprendizaje máxima de 1e-4 y decaimiento coseno, en precisión bf16 sobre una única GPU NVIDIA L4.

Los datos de entrenamiento provienen de bigcode/the-stack-dedup, filtrando únicamente ficheros con licencias permisivas. El filtro bio retiene ficheros que importan paquetes bioinformáticos (Biopython, pysam, scanpy, htslib, BioPerl, Bioconductor, rust-bio), que invocan herramientas CLI bio (samtools, bwa, GATK) o que usan vocabulario bio de forma intensiva. El código exclusivamente de machine learning se limita al 25% del corpus bio y se mezcla un 15% de código general. Se eliminaron ficheros con avisos de copyleft (GPL, AGPL, LGPL, MPL, EPL, CC BY-SA) incluso cuando el repositorio tenía licencia permisiva, se eliminaron las cabeceras de licencia y se aplicó descontaminación eliminando ficheros solapados con problemas de BioCoder y repositorios de soluciones de Rosalind. El corpus final es de aproximadamente 1.120 millones de tokens, con partición train/validación/test por repositorio. El código de entrenamiento conserva repositorio, ruta y licencia de cada fichero para trazabilidad.

## Capacidades

- Relleno de huecos (fill-in-the-blank) en código bioinformático mediante tokens centinela (sentinel tokens) al estilo T5.
- Comprensión de código bioinformático: identifica APIs de Biopython, pysam, scanpy, htslib, BioPerl, Bioconductor y rust-bio, así como invocaciones de herramientas CLI como samtools, bwa y GATK.
- Generación de fragmentos de código corto condicionada por contexto (hasta 512 tokens de entrada).
- Soporte de 14 lenguajes de programación, con especial énfasis en Python, R y Shell, que son los más representados en el corpus bio.
- No soporta tool calling ni function calling: no es un modelo instruido ni alineado con preferencias.
- No soporta agentes ni razonamiento multi-paso: es un modelo de relleno de huecos, no un modelo conversacional.
- Capacidades multilingües limitadas al código; no se documenta soporte de lenguaje natural más allá de comentarios y docstrings en código.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Punto de partida para ajuste fino en tareas de código bioinformático: el modelo se puede ajustar con datos propios (por ejemplo, pares de descripción-función o de código-test) para tareas de generación, resumen o completado. Es adecuado cuando el volumen de datos de ajuste es pequeño, ya que el preentrenamiento bio actúa como regularizador.
- Completado de pipelines de análisis genómico: dado un fragmento de script Shell o Python que invoca samtools, bwa o GATK, el modelo puede rellenar el hueco con el subcomando o la opción correcta (por ejemplo, `samtools <extra_id_0> -o sorted.bam`).
- Asistencia en la escritura de scripts de análisis con Biopython o pysam: el modelo puede completar llamadas a funciones de estas librerías en fragmentos cortos, útil como borrador que el desarrollador revisa y corrige.
- Generación de fragmentos de código R para análisis bioinformático con Bioconductor: aunque R está infrarrepresentado (menos del 1% del corpus bio), el modelo puede completar expresiones cortas en scripts de análisis diferencial o anotación.
- Tareas de relleno de huecos en documentación técnica de bioinformática: dado un docstring o comentario con un hueco, el modelo puede predecir el término o la llamada que falta, útil para herramientas de documentación asistida.
- Filtrado y clasificación de fragmentos de código bio: las representaciones internas del encoder pueden emplearse para tareas de clasificación (por ejemplo, detectar si un fragmento usa APIs bio), aunque no se documenta un uso específico para ello.
- Evaluación comparativa de modelos de código en dominio bio: sirve como referencia base para medir la mejora que aporta el preentrenamiento de dominio frente a CodeT5+ original en tareas de span-corruption y en ajuste fino posterior.

## Benchmarks y rendimiento

| Modelo | Span-corruption loss (1.024 bloques de código bio) |
|---|---|
| Salesforce/codet5p-220m | 0,662 |
| codet5p-220m-bio-base | 0,501 (24% menor) |

En la resolución de problemas algorítmicos de Rosalind (BioCoder) el modelo resolvió 1 de 253 problemas, con un pass@10 aproximado del 0,4%. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB para los pesos (222,8 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 2 GB.
- VRAM estimada en bf16/fp16: aproximadamente 0,45 GB para los pesos, más overhead; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM, incluidas NVIDIA RTX 3060, RTX 4060, RTX 4090, así como GPUs de datacenter A100 y H100 (sobredimensionadas para este modelo). El autor entrenó con una única NVIDIA L4.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (AutoTokenizer + T5ForConditionalGeneration), text-generation-inference (etiqueta endpoints_compatible), y potencialmente llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas). vLLM no documentado para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| codet5p-220m-bio-base | 222,8 M | 512 tokens | CodeT5+ con preentrenamiento bio | BSD-3-Clause | Hugging Face (safetensors) |
| Salesforce/codet5p-220m | 222,8 M | 512 tokens | CodeT5+ general | BSD-3-Clause | Hugging Face |
| propenster/codet5p-220m-bio | 222,8 M | 512 tokens | CodeT5+ bio ajustado para instrucciones | BSD-3-Clause (según modelo base) | Hugging Face |

El modelo se compara directamente con Salesforce/codet5p-220m, del que deriva, y con propenster/codet5p-220m-bio, la versión ajustada para generación lista para usar. No se dispone de datos de benchmarks comparativos con otros modelos de código bioinformático en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño y de contexto corto: 222,8 M de parámetros y 512 tokens de entrada; los docstrings largos se recortan conservando inicio y final.
- Sin contexto de proyecto: no conoce las clases y métodos propios de un repositorio, por lo que genera llamadas a APIs plausibles pero inexistentes.
- Débil en resolución de problemas algorítmicos: resolvió 1 de 253 problemas de Rosalind (pass@10 ≈ 0,4%); la mayoría de intentos entran en bucle, omiten imports o no abordan el problema.
- R está infrarrepresentado: menos del 1% de los datos bio, por lo que su rendimiento en R es limitado.
- El código generado no está revisado: debe probarse antes de usarse en producción.
- No es un modelo instruido: no responde a instrucciones en lenguaje natural ni mantiene conversaciones multi-turno; requiere ajuste fino para tareas concretas.
- Riesgo de alucinación de APIs: puede inventar funciones o parámetros que no existen en las librerías bio.
- Restricciones de licencia: BSD-3-Clause permite uso comercial, pero los datos de entrenamiento provienen de The Stack y están sujetos a sus términos de uso; el autor eliminó ficheros con copyleft, pero la trazabilidad y el cumplimiento final recaen en el usuario.
- Sin datos de sesgos documentados: no se han publicado evaluaciones de sesgo en la información disponible.
- Fecha de creación del repositorio (2026-12-12) posterior a la fecha actual de la ficha; verificar la vigencia del checkpoint antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/propenster/codet5p-220m-bio-base
- Modelo base: https://huggingface.co/Salesforce/codet5p-220m
- Versión ajustada para instrucciones: https://huggingface.co/propenster/codet5p-220m-bio
- Dataset de entrenamiento: https://huggingface.co/datasets/bigcode/the-stack-dedup
- Herramienta de opt-out de The Stack: https://huggingface.co/spaces/bigcode/in-the-stack
- Paper de CodeT5+: Wang et al., 2023, "CodeT5+: Open Code Large Language Models for Code Understanding and Generation" (referenciado en la model card; no se proporciona URL directa en la información disponible)
