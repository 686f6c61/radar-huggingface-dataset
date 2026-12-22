# Xylolabs/gemma-4-12B-MLX-4bit

## Resumen

Xylolabs/gemma-4-12B-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo google/gemma-4-12B, desarrollado originalmente por Google DeepMind como parte de la familia Gemma 4. Esta version, publicada por Xylolabs, convierte los pesos del modelo base a MLX (el framework de Apple para aprendizaje automatico en silicio Apple) y los cuantiza a 4 bits, reduciendo el tamano del repositorio a 6,9 GB para facilitar su ejecucion en equipos con memoria unificada limitada, como portatiles Mac con Apple Silicon.

El modelo base Gemma 4 12B es un modelo multimodal de arquitectura densa (no MoE) que procesa texto, imagen, video y audio de forma nativa sin codificadores separados, con una ventana de contexto de hasta 256K tokens y soporte para mas de 140 idiomas. Esta cuantizacion concreta esta orientada a inferencia de solo texto mediante la libreria `mlx-lm` y se posiciona como una opcion para entornos con restricciones de memoria, a costa de una perdida de precision medible frente a los pesos BF16 originales.

La relevancia de esta ficha radica en que permite evaluar rapidamente el compromiso entre tamano y fidelidad de la cuantizacion: el autor publica metricas de divergencia KL y acuerdo top-1 frente a los pesos BF16, lo que facilita decidir si la version 4-bit es adecuada para un caso de uso concreto o si conviene subir a 6 u 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (familia Gemma 4, variante "unified" sin codificadores separados) |
| Parametros totales | 12B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | Hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | 4-bit (menos de 4,5 bits por peso); el autor ofrece tambien versiones de 3, 6 y 8 bits |
| Idiomas soportados | Mas de 140 idiomas (modelo base); no se detallan por esta cuantizacion |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B pertenece a la familia Gemma 4 de Google DeepMind, que combina variantes densas y Mixture-of-Experts (MoE). La variante 12B es densa y multimodal de forma nativa: procesa texto, imagen, video y audio sin codificadores externos, lo que Google denomina enfoque "encoder-free". El modelo soporta un modo de razonamiento configurable (etiquetas think) y dispone de soporte nativo para el rol `system` en las conversaciones. La ventana de contexto alcanza los 256K tokens en los modelos de tamano medio de la familia.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO para el modelo base en la informacion proporcionada. La cuantizacion realizada por Xylolabs convierte los pesos a MLX y los comprime a 4 bits, con un tamano resultante de 6,896 GB. El autor publica metricas de fidelidad frente a los pesos MLX BF16: divergencia KL de 0,054240 en WikiText-2 con un acuerdo top-1 del 91,54%, y KL de 0,075444 en un conjunto held-out con top-1 del 88,82%.

## Capacidades

- Generacion de texto en mas de 140 idiomas (heredada del modelo base).
- Razonamiento con modo de pensamiento configurable (etiquetas think).
- Capacidades multimodales nativas en el modelo base (texto, imagen, video y audio), aunque esta cuantizacion MLX se distribuye como pesos de solo texto para `mlx-lm`.
- Soporte nativo de function calling y capacidades agenticas, segun la documentacion de Gemma 4.
- Soporte del rol `system` nativo para conversaciones estructuradas.
- Generacion de codigo y matematicas (el modelo base esta orientado a tareas de codigo y razonamiento).
- Ejecucion local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente local en portatiles Mac: el modelo cuantizado a 4 bits ocupa 6,9 GB, lo que permite ejecutarlo en equipos Apple Silicon con 16 GB de memoria unificada mediante `mlx-lm`, ofreciendo un asistente de texto sin conexion a la nube.
- Generacion de codigo en entornos de desarrollo local: con soporte de function calling y un contexto de hasta 256K tokens en el modelo base, puede integrarse en flujos de autocompletado o revision de codigo en el propio portatil del desarrollador.
- Prototipado rapido de aplicaciones de razonamiento: el modo de pensamiento configurable permite experimentar con cadenas de razonamiento en local antes de escalar a infraestructura mayor.
- Procesamiento de documentos largos: la ventana de contexto extendida del modelo base facilita resumir o consultar documentos extensos, siempre que la cuantizacion 4-bit mantenga calidad suficiente para la tarea.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar esta version junto a las de 3, 6 y 8 bits del mismo autor para medir el impacto de la precision en sus propios conjuntos de datos, apoyandose en las metricas KL y top-1 publicadas.
- Chat multi-turno con rol de sistema: el soporte nativo del rol `system` permite construir asistentes con instrucciones persistentes y comportamiento controlado.
- Educacion e investigacion sin GPU dedicada: al ejecutarse en silicio Apple, democratiza el acceso a un modelo de 12B en entornos academicos sin acceso a GPUs NVIDIA.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a los pesos MLX BF16 del modelo base, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (esta) | 6,896 | 0,054240 | 91,54% | 0,036347 | 92,49% | 0,075444 | 88,82% | - |
| MLX 3-bit | 5,978 | 0,179380 | 85,35% | 0,119189 | 87,04% | 0,208921 | 83,25% | 7/7 |
| MLX 6-bit | 10,107 | 0,005160 | 96,69% | 0,003740 | 97,55% | 0,008998 | 96,33% | 7/7 |
| MLX 8-bit | 12,652 | 0,004251 | 97,52% | 0,002580 | 98,00% | 0,006829 | 97,16% | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 6,9 GB solo para los pesos en 4 bits; con overhead de contexto y KV cache, se recomienda al menos 10-12 GB de memoria unificada para contextos moderados.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no esta pensado para GPUs NVIDIA con CUDA.
- Cabe en consumer hardware: si, en Mac con 16 GB o mas de memoria unificada; en equipos con 8 GB puede ser ajustado segun la longitud de contexto.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card), con el comando `mlx_lm.generate`. No es compatible directamente con vLLM, llama.cpp ni Ollama, que usan otros formatos (GGUF, safetensors CUDA).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-MLX-4bit | 12B (sin verificar) | 256K (base) | 4-bit, 6,896 GB | Apache 2.0 | Hugging Face, `mlx-lm` |
| Xylolabs/gemma-4-12B-MLX-8bit | 12B (sin verificar) | 256K (base) | 8-bit, 12,652 GB | Apache 2.0 | Hugging Face, `mlx-lm` |
| Xylolabs/gemma-4-12B-MLX-6bit | 12B (sin verificar) | 256K (base) | 6-bit, 10,107 GB | Apache 2.0 | Hugging Face, `mlx-lm` |
| Xylolabs/gemma-4-12B-MLX-3bit | 12B (sin verificar) | 256K (base) | 3-bit, 5,978 GB | Apache 2.0 | Hugging Face, `mlx-lm` |
| google/gemma-4-12B (BF16) | 12B (sin verificar) | 256K | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque no se dispone de datos de rendimiento de modelos alternativos de la misma categoria en la informacion proporcionada. La eleccion entre 4, 6 y 8 bits depende del presupuesto de memoria y de la tolerancia a la perdida de fidelidad: el 4-bit pierde aproximadamente 6 puntos de acuerdo top-1 en WikiText-2 respecto al 8-bit, mientras que el 3-bit cae a 85,35%.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una perdida de fidelidad medible: acuerdo top-1 del 91,54% en WikiText-2 y 88,82% en held-out frente a los pesos BF16.
- Aunque el modelo base es multimodal (texto, imagen, video, audio), esta cuantizacion se distribuye como pesos de solo texto para `mlx-lm`; las capacidades multimodales no estan garantizadas en este formato.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir del nombre.
- No se dispone de informacion sobre sesgos conocidos ni sobre el riesgo de alucinacion especifico de esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la licencia de Gemma 4 enlazada por Google para el modelo base.
- Compatibilidad limitada a Apple Silicon y `mlx-lm`; no es desplegable en infraestructura NVIDIA sin reconvertir los pesos.
- No se han publicado datos de latencia, throughput ni benchmarks de tareas para esta version.
- La model card indica que esta cuantizacion esta pensada para configuraciones con memoria limitada; para produccion con requisitos de calidad alta se recomienda evaluar las versiones de 6 u 8 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Version 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Version 6-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-6bit
- Version 3-bit: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-12b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- GitHub de Google Gemma: https://github.com/google-gemma
- Pagina de Google DeepMind Gemma: https://deepmind.google/models/gemma/
