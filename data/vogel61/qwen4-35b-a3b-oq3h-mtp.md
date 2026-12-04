# vogel61/Qwen4-35B-A3B-oQ3h-mtp

## Resumen

Qwen4-35B-A3B-oQ3h-mtp es una cuantización mixta del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario vogel61 en Hugging Face. El resultado es un checkpoint de 28.149 millones de parámetros reales almacenados en safetensors con un tamaño de repositorio de 30,9 GB, pensado para su ejecución en Apple Silicon mediante la librería MLX. El modelo base es un MoE con capacidades de imagen a texto, y esta versión conserva la cabeza de visión y una cabeza MTP (multi-token prediction) para decodificación especulativa.

La pieza diferencial es la cuantización mixta realizada con oQ (oMLX v0.8.5), que asigna distintos niveles de precisión según la sensibilidad de cada tensor: desde affine 4 bits hasta BF16 y U32. La tabla N-gram del embedding, que concentra 20.480 millones de parámetros lógicos, se almacena en affine 4 bits con grupo 32, mientras que el cuerpo del modelo de lenguaje (6.363 millones) recibe una mezcla de 4, 5, 6 y 8 bits. El resultado declarado es de 18,831 bits por peso excluyendo la tabla N-gram y 8,768 bits por peso sobre el checkpoint completo.

Es relevante ahora porque ejemplifica una tendencia práctica: cuantizaciones de precisión mixta que preservan capas críticas en mayor precisión y comprimen agresivamente las capas redundantes, permitiendo ejecutar un modelo multimodal de escala media en hardware de consumo con memoria unificada. No obstante, el repositorio no incluye model card con datos de entrenamiento, benchmarks ni licencia explícita, lo que limita su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con cabeza MTP; pesos en MLX |
| Parametros totales | 28.149.086.867 (checkpoint cuantizado); modelo base declarado como 35B-A3B |
| Parametros activos | no disponible (el nombre del base sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4/5/6/8 bits (grupo 64 y 128), N-gram affine 4 bits (grupo 32), BF16, U32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad de entrada imagen-texto, según los tags del repositorio. Esta versión cuantizada conserva cuatro componentes diferenciados: el modelo de lenguaje (6.363 millones de parámetros lógicos), el embedding N-gram (20.480 millones), la torre de visión (0.447 millones) y la cabeza MTP (0.859 millones). La presencia de una cabeza MTP indica soporte para decodificación multi-token, una técnica de decodificación especulativa que predice varios tokens por paso para aumentar el throughput.

La cuantización se realizó con oQ de oMLX v0.8.5 en precisión mixta. La distribución de bits es asimétrica: la tabla N-gram (72,757% de los pesos lógicos) se comprime a 4 bits con grupo 32, mientras que el cuerpo del transformer recibe capas en 4, 5, 6 y 8 bits, y algunos tensores permanecen en BF16 o U32 (este último concentra 13,062 GiB de almacenamiento, probablemente tensores de índices o escalas). No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades heredadas, no verificadas en esta cuantización).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión incluida en el checkpoint.
- Decodificación multi-token mediante cabeza MTP, orientada a reducir latencia de generación.
- Ejecución optimizada en Apple Silicon mediante MLX.
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 30,9 GB cabe en equipos con 32 GB o más de RAM unificada, permitiendo ejecutar un modelo multimodal sin GPU dedicada.
- Prototipado de aplicaciones imagen-texto en estación de trabajo: gracias a la torre de visión incluida, se puede construir un pipeline de descripción de imágenes o VQA local sin depender de APIs.
- Evaluación de cuantizaciones mixtas: útil como referencia para comparar la pérdida de calidad de oQ frente a otras técnicas (GPTQ, AWQ) en un mismo modelo base.
- Generación de texto asistida por decodificación especulativa: la cabeza MTP permite experimentar con técnicas de aceleración de inferencia en MLX.
- Investigación en eficiencia de memoria: la distribución de bits por componente sirve para estudiar qué capas toleran mayor compresión sin degradar la salida.
- Despliegue de demostraciones offline: al no requerir red, encaja en entornos con restricciones de privacidad donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~31 GB de almacenamiento; en la práctica se necesita un equipo con al menos 32 GB de memoria unificada para cargar el checkpoint completo, y 36-48 GB para margen de contexto y activaciones.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; MLX está optimizado para Metal en chips Apple. En GPU NVIDIA no es el formato nativo y requeriría conversión.
- ¿Cabe en GPU de consumo? En RTX 4090 (24 GB) no cabe el checkpoint completo; sería necesario un quant adicional o descarga parcial. En Mac Studio/MacBook Pro con 32-64 GB sí es viable.
- Opciones de despliegue: MLX (librería nativa del checkpoint), mlx-lm y mlx-vlm para inferencia; para otros runtimes habría que convertir los pesos (por ejemplo a GGUF para llama.cpp), lo cual no está soportado de forma nativa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3h-mtp | 28,149B (cuantizado) | no disponible | no disponible | safetensors MLX | Cuantización mixta oQ, incluye visión y MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (declarado) | no disponible | no disponible | safetensors | Modelo original sin cuantizar |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas comparables en la información |

No se dispone de información suficiente para comparar con alternativas de otros autores en la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue en producción.
- La cuantización mixta introduce pérdida de precisión no medida: no hay benchmarks que cuantifiquen la degradación respecto al modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-04), por lo que no hay validación comunitaria de su calidad o integridad.
- Autor no verificado (vogel61): no hay garantías sobre el proceso de cuantización ni sobre la reproducibilidad.
- Formato MLX: no es portable directamente a ecosistemas NVIDIA/AMD sin conversión, lo que limita su uso fuera de Apple Silicon.
- Idiomas no declarados: se desconoce el soporte multilingüe real de esta versión.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se heredan los del modelo base, que tampoco se detallan aquí.
- El desglose de bits incluye tensores en U32 (13,062 GiB) cuya función no se explica, lo que dificulta auditar el checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vogel61/Qwen4-35B-A3B-oQ3h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
