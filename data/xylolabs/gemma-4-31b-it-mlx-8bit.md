# Xylolabs/gemma-4-31B-it-MLX-8bit

## Resumen

Gemma 4 31B IT MLX 8-bit es una conversión cuantizada a 8 bits del modelo instructivo google/gemma-4-31B-it, publicada por Xylolabs para su uso con la librería mlx-lm en hardware Apple Silicon. El modelo original lo desarrolla Google DeepMind dentro de la familia Gemma 4, una colección de modelos abiertos multimodales que cubre tamaños desde E2B hasta 31B, con arquitecturas densas y Mixture-of-Experts y una ventana de contexto de hasta 256K tokens.

Esta variante concreta resuelve el problema de desplegar un modelo de 30.697 millones de parámetros en equipos con memoria unificada limitada: los pesos BF16 originales no caben en la mayoría de configuraciones de Mac Studio, mientras que la cuantización de 8 bits ocupa 32,617 GB y mantiene una divergencia KL media de 0,003032 y un 98,360% de acuerdo top-1 respecto a los pesos BF16, según las mediciones del propio autor. La conversión omite la torre de visión, por lo que el resultado es un modelo exclusivamente de texto.

La relevancia actual reside en que permite ejecutar localmente un modelo de razonamiento de 31B con contexto de hasta 256K tokens en un único Mac Studio, sin GPU dedicada ni servicios en la nube, manteniendo la licencia Apache 2.0 del modelo base. El repositorio acumula 279 descargas desde su publicación el 27 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, variante 31B); pesos convertidos a MLX |
| Parametros totales | 30.697.345.280 (30,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256K tokens en el modelo base; en esta conversión, entre 73K y 256K según memoria unificada disponible |
| Tipos de cuantizacion | 8 bits (esta variante); el autor publica también 6-bit, 4-bit y 3-bit |
| Idiomas soportados | Más de 140 idiomas en el modelo base; el autor no detalla la lista para esta conversión |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx-lm) |
| Tamano del repositorio | 32,6 GB |
| Tamano de pesos 8-bit | 32,617 GB |
| Modelo base | google/gemma-4-31B-it |
| Modalidad | Solo texto (torre de visión omitida en la conversión) |
| Libreria | mlx-lm 0.32.2 |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina variantes densas y Mixture-of-Experts. La variante 31B es densa, con 30,7 mil millones de parámetros, y está diseñada como modelo razonador con modos de pensamiento configurables. El modelo base es multimodal (texto, imagen y, en los tamaños E2B, E4B y 12B, audio), pero esta conversión de Xylolabs elimina explícitamente la torre de visión y conserva únicamente los pesos de texto para mlx-lm.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF, DPO) del modelo original; la model card enlaza al informe técnico arXiv:2607.02770 para esos datos. La innovación técnica de esta ficha es la propia cuantización: Xylolabs convirtió los pesos a formato MLX y los cuantizó a 8 bits, documentando la pérdida de precisión mediante divergencia KL y acuerdo top-1 frente a BF16 sobre conversaciones en inglés y coreano usando la plantilla de chat del modelo. El autor mantiene una comparativa completa en su archivo BENCHMARKS.md, que incluye también resultados de competidores como Unsloth.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think), heredados del modelo base.
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores de Gemma, según la model card del modelo base.
- Soporte nativo de function calling y de prompts de sistema.
- Capacidades multilingües en más de 140 idiomas.
- Conversación multi-turno mediante la plantilla de chat del modelo, validada en inglés y coreano por el autor de la cuantización.
- Contexto largo de hasta 256K tokens, sujeto a la memoria unificada del equipo.
- Sin capacidades de visión ni audio en esta conversión, al haberse omitido la torre de visión.

## Casos de uso

- Asistente de desarrollo local en Mac: con mlx-lm y 32,6 GB de pesos, un Mac Studio de 64 GB o más puede ejecutar el modelo para autocompletar, explicar y refactorizar código sin conexión a servicios externos.
- Análisis de documentos largos: la ventana de hasta 256K tokens permite procesar informes, expedientes o bases de código completas en una sola pasada en equipos con 96 GB o más de memoria unificada.
- Atención al cliente automatizada: la plantilla de chat y el soporte multilingüe en más de 140 idiomas permiten gestionar conversaciones multi-turno en distintos idiomas desde una única instancia local.
- Agentes con tool calling: el soporte nativo de function calling y prompts de sistema facilita orquestar agentes que consultan APIs o bases de datos en flujos de varios pasos.
- Procesamiento por lotes con privacidad: al ejecutarse íntegramente en local, es adecuado para clasificar o resumir datos sensibles que no pueden enviarse a la nube.
- Prototipado e investigación: sirve para evaluar el comportamiento del modelo 31B de Gemma 4 con una fidelidad del 98,36% top-1 respecto a BF16, con un coste de memoria un 50% menor aproximadamente.
- Generación asistida en entornos con memoria limitada: las variantes 4-bit y 3-bit del mismo autor permiten desplegar el modelo en Mac de 36 GB, ampliando el rango de hardware compatible.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a los pesos BF16 del modelo base, medidas sobre conversaciones en inglés y coreano con la plantilla de chat:

| Variante | Tamano | Divergencia KL media | Acuerdo top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 8-bit | 32,617 GB | 0,003032 | 98,360% |
| Xylolabs MLX 6-bit | 24,943 GB | 0,007726 | 97,676% |
| Xylolabs MLX 4-bit | 17,974 GB | 0,061549 | 92,135% |
| Xylolabs MLX 3-bit | 14,726 GB | 0,215754 | 84,779% |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para esta conversión concreta; el autor remite a su archivo BENCHMARKS.md y al informe técnico del modelo base.

## Requisitos de hardware

- Memoria unificada mínima para la variante 8-bit: 48 GB según la tabla del autor, que asigna a un Mac Studio M5 Max de 40 núcleos GPU con 48 GB un contexto de 181K tokens; con 64 GB el contexto sube a 149K y con 96 GB o más alcanza los 256K.
- Configuración recomendada: Mac Studio M5 Ultra con 96 GB o más para aprovechar la ventana completa de 256K tokens.
- Para equipos de 36 GB: el autor recomienda la variante 4-bit (17,97 GB), que permite 73K tokens de contexto en un M5 Max de 32 núcleos GPU.
- GPU dedicadas: no se documenta soporte para CUDA; el formato MLX está orientado a Apple Silicon.
- Despliegue: mlx-lm 0.32.2 mediante los comandos `mlx_lm.generate` y `mlx_lm.chat`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---:|---|---|---|
| Xylolabs gemma-4-31B-it MLX 8-bit | 30,7B | hasta 256K | 8-bit (también 6/4/3-bit) | Apache 2.0 | MLX safetensors |
| Xylolabs gemma-4-31B-it MLX 4-bit | 30,7B | hasta 181K según memoria | 4-bit | Apache 2.0 | MLX safetensors |
| google/gemma-4-31B-it (original) | 30,7B | 256K | BF16 | Apache 2.0 | safetensors |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada. Frente al modelo original, la variante 8-bit reduce el espacio en disco y memoria aproximadamente a la mitad con una fidelidad top-1 del 98,36%, a costa de perder la entrada de imagen.

## Limitaciones y advertencias

- Solo texto: la torre de visión fue omitida, por lo que no procesa imágenes pese a que el modelo base es multimodal.
- Requiere hardware Apple Silicon y la librería mlx-lm; no es portable a CUDA ni a otros runtimes sin reconversión.
- La pérdida de precisión es pequeña pero no nula: 0,003032 de divergencia KL y 98,36% de acuerdo top-1 frente a BF16, medida solo en inglés y coreano.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de veracidad para esta conversión.
- Sesgos: la información disponible no detalla sesgos conocidos del modelo base; deben consultarse el informe técnico y la model card de Google.
- El contexto efectivo depende de la memoria unificada: con 48 GB se limita a 181K tokens y con 36 GB la variante 8-bit no es viable.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar el archivo NOTICE y los términos del modelo base de Google para obligaciones adicionales.
- Repositorio con pocas descargas (279) y un solo like en el momento de la consulta; la validación comunitaria es limitada.
- El autor ha reemplazado pesos en varias actualizaciones (por ejemplo, los de 4-bit el 2 de diciembre de 2026), por lo que conviene fijar una revisión concreta en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Model card del modelo base (revisión enlazada): https://huggingface.co/google/gemma-4-31B-it/blob/842da3794eaa0b77d5f08bae87a17459d91ff475/README.md
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
