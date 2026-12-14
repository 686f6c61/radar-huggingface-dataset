# Xylolabs/gemma-4-31B-MLX-6bit

## Resumen

Gemma 4 31B MLX 6-bit es una versión cuantizada a 6 bits del modelo multimodal google/gemma-4-31B, publicada por Xylolabs. Se distribuye en formato MLX, la librería de Apple para ejecución eficiente de modelos en silicio de la serie M (M1/M2/M3/M4), lo que permite desplegar un modelo de 31 mil millones de parámetros en equipos Mac con memoria unificada. El modelo base forma parte de la familia Gemma 4 de Google DeepMind, que cubre variantes densas y Mixture-of-Experts (E2B, E4B, 12B, 26B A4B y 31B), con soporte multimodal de texto e imagen y una ventana de contexto de hasta 256K tokens en los modelos medianos.

La relevancia de esta ficha concreta radica en que ofrece un empaquetado listo para MLX con una pérdida de precisión medida y documentada: el autor reporta una divergencia KL de 0,004053 en WikiText-2 y un 97,15 % de coincidencia top-1 frente a BF16, con un tamaño de repo de 25,9 GB. Esto lo sitúa como una opción práctica para inferencia local en Mac con una degradación de calidad muy contenida en comparación con las variantes de 4 y 3 bits del mismo autor.

El modelo conserva las capacidades del Gemma 4 original: razonamiento con modos de pensamiento configurables, generación de código, soporte nativo de function calling, comprensión de imágenes con resolución y relación de aspecto variables, y soporte multilingüe en más de 140 idiomas. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window local + atención global), p-RoPE y claves/valores unificados en capas globales |
| Parametros totales | 31B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (variante densa, no MoE) |
| Longitud de contexto | hasta 256K tokens (modelos medianos de la familia Gemma 4) |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica también variantes de 8, 4 y 3 bits |
| Idiomas soportados | más de 140 idiomas (según model card del modelo base); lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-31B es un transformer denso de 31B parámetros que emplea un mecanismo de atención híbrido: intercala capas de atención local con ventana deslizante y capas de atención global, garantizando que la última capa sea siempre global. Para optimizar el consumo de memoria en contextos largos, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE). Esta combinación busca el coste computacional y de memoria de un modelo ligero sin renunciar a la capacidad de modelar dependencias de largo alcance.

La familia Gemma 4 se distribuye en variantes preentrenadas y ajustadas por instrucciones, con modos de pensamiento configurables y soporte nativo del rol `system`. La model card del modelo base menciona un informe técnico (arXiv:2607.02770) pero no detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas específicas de RLHF o DPO. La versión que nos ocupa es una conversión y cuantización a 6 bits realizada por Xylolabs mediante su pipeline tensix-bfp-gptq, sin reentrenamiento adicional.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables (pipeline image-text-to-text).
- Generación de código y tareas de programación, con mejoras reportadas en benchmarks de coding por el autor del modelo base.
- Razonamiento matemático y resolución de problemas multi-paso.
- Soporte nativo de function calling / tool calling.
- Capacidades agénticas para flujos autónomos y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingüe en más de 140 idiomas.
- Procesamiento de vídeo (según la model card del modelo base); audio solo en las variantes E2B, E4B y 12B, no en el 31B.

## Casos de uso

- Inferencia local en Mac: el formato MLX y los 25,9 GB del repo permiten ejecutar el modelo en equipos Apple Silicon con memoria unificada suficiente, sin depender de GPU dedicadas ni de la nube.
- Asistente de código en el escritorio: con soporte de function calling y contexto de hasta 256K tokens, puede integrarse en editores o terminales para autocompletar, refactorizar y explicar código manteniendo el contexto de un repositorio extenso.
- Análisis de documentos e imágenes: al aceptar entrada image-text-to-text, sirve para extraer información de capturas, diagramas o PDFs escaneados combinados con texto largo en una sola ventana de contexto.
- Agentes autónomos multi-paso: el soporte nativo de tool calling y del rol `system` permite orquestar pipelines donde el modelo decide qué herramientas invocar y mantiene el estado de la tarea.
- Atención al cliente multilingüe: los más de 140 idiomas y la ventana de 256K tokens permiten gestionar conversaciones multi-turno con historial largo y clientes en distintos idiomas.
- Prototipado e investigación en local: la licencia Apache 2.0 y la disponibilidad de variantes de 3, 4, 6 y 8 bits facilitan experimentar con distintos equilibrios de calidad y memoria en una misma máquina.
- Razonamiento sobre bases de código o corpus largos: la atención híbrida con capas globales está diseñada para tareas de contexto largo sin el coste de memoria de una atención global completa.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a BF16, medidas en NVIDIA H200 con mlx-lm sobre WikiText-2, chat y texto reservado (held-out):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (esta ficha) | 25,88 GB | 0,004053 | 97,15 % | 0,002018 | 98,24 % | 0,003243 | 97,22 % | 7/7 |
| MLX 8-bit | 32,60 GB | 0,002090 | 97,67 % | 0,001199 | 98,45 % | 0,001777 | 97,94 % | no disponible |
| MLX 4-bit | 17,73 GB | 0,031661 | 93,23 % | 0,021049 | 94,20 % | 0,032489 | 92,84 % | no disponible |
| MLX 3-bit | 15,194 GB | 0,104080 | 87,33 % | 0,056169 | 90,75 % | 0,114637 | 87,53 % | 7/7 |

No se han publicado en la información disponible resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) para esta versión cuantizada ni para el modelo base.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 25,9 GB; en MLX se requiere memoria unificada suficiente para los pesos más el espacio de trabajo del contexto, por lo que se recomienda un Mac con 32 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon de la serie M (M1/M2/M3/M4) con memoria unificada amplia; el formato MLX no está pensado para GPU NVIDIA, aunque las métricas del autor se midieron en H200 con mlx-lm.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama alta; en GPU dedicadas de consumo (RTX 4090 con 24 GB) los pesos de 25,9 GB no caben sin cuantización adicional.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), con el ecosistema MLX de Apple; otras variantes del mismo autor en 4 y 3 bits reducen el requisito a 17,73 GB y 15,194 GB respectivamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-MLX-6bit | 31B (no verificado) | 256K | MLX safetensors | Apache 2.0 | 25,88 GB; top-1 97,15 % frente a BF16 |
| Xylolabs gemma-4-31B-MLX-4bit | 31B (no verificado) | 256K | MLX safetensors | Apache 2.0 | 17,73 GB; top-1 93,23 % |
| Xylolabs gemma-4-31B-MLX-8bit | 31B (no verificado) | 256K | MLX safetensors | Apache 2.0 | 32,60 GB; top-1 97,67 % |
| google/gemma-4-31B (base) | 31B | 256K | safetensors | Apache 2.0 | Referencia BF16 sin cuantizar |

Las alternativas comparables dentro de la información disponible son las otras variantes de cuantización del mismo autor y el modelo base. No se dispone de datos de benchmarks de capacidad para comparar con modelos de otras familias.

## Limitaciones y advertencias

- La cuantización a 6 bits introduce una divergencia medible frente a BF16 (KL de 0,004 en WikiText-2); aunque pequeña, puede afectar a tareas sensibles a la precisión numérica.
- El recuento de parámetros (31B) procede del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación en la información disponible.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento del modelo base en la información proporcionada.
- El soporte de audio no está incluido en la variante 31B (solo en E2B, E4B y 12B).
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base google/gemma-4-31B y del informe técnico asociado.
- El formato MLX limita el despliegue a entornos Apple; para servidores con GPU NVIDIA u otras plataformas habría que recurrir a otras conversiones del modelo base.
- El modelo tiene 53 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- [Hugging Face: Xylolabs/gemma-4-31B-MLX-6bit](https://huggingface.co/Xylolabs/gemma-4-31B-MLX-6bit)
- [Modelo base: google/gemma-4-31B](https://huggingface.co/google/gemma-4-31B)
- [Variante MLX 8-bit](https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit)
- [Variante MLX 4-bit](https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit)
- [Variante MLX 3-bit](https://huggingface.co/Xylolabs/gemma-4-31B-MLX-3bit)
- [BENCHMARKS.md del autor](https://huggingface.co/Xylolabs/gemma-4-31B-MLX-6bit/blob/main/BENCHMARKS.md)
- [Colección Gemma 4 en Hugging Face](https://huggingface.co/collections/google/gemma-4)
- [GitHub de Google Gemma](https://github.com/google-gemma)
- [Blog de lanzamiento de Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/)
- [Documentación de Gemma](https://ai.google.dev/gemma/docs/core)
- [Informe técnico (arXiv:2607.02770)](https://arxiv.org/abs/2607.02770)
- [Licencia Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
