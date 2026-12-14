# rezraf/Qwen4-REAP192-Cyber-MLX-4bit

## Resumen

Qwen4-REAP192-Cyber-MLX-4bit es una conversión de pesos a formato MLX con cuantización de 4 bits del modelo Qwen4, publicada por el usuario rezraf en Hugging Face. El nombre sugiere que se ha aplicado una técnica de poda tipo REAP (Router-weighted Expert Activation Pruning) que reduce el número de expertos a 192, y que se ha añadido un ajuste orientado a ciberseguridad ("Cyber"). El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal (procesa imagen y texto), y la arquitectura etiquetada es qwen4_moe, es decir, un transformer con mezcla de expertos (MoE).

La relevancia de esta ficha es limitada: el repositorio no incluye model card descriptiva, no declara licencia y no aporta información sobre el proceso de entrenamiento, los datos utilizados ni los benchmarks. Se trata de una publicación derivada de un modelo de terceros, no de un lanzamiento oficial, y cuenta con cero descargas y cero likes en el momento de la consulta. Cualquier evaluación de producción debería contrastarse con el modelo base original y con la documentación oficial de Qwen.

La información disponible permite describir el formato de despliegue (MLX, safetensors, 4 bits) y el pipeline multimodal, pero no permite verificar parámetros, contexto, idiomas reales ni rendimiento. Todo dato no confirmado se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer con mezcla de expertos, segun tag del repo) |
| Parametros totales | no disponible (el recuento del Hub no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | en (declarado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Tamano del repo | 38.1 GB |
| Fecha de creacion | 2026-12-14 |

## Arquitectura y entrenamiento

La etiqueta qwen4_moe indica una arquitectura de mezcla de expertos, en la que cada token se enruta a un subconjunto de expertos en lugar de activar todos los parámetros. El sufijo REAP192 apunta a una poda de expertos basada en la activación del router: se conservarían 192 expertos de un total superior, lo que reduce el tamaño del modelo a costa de una posible pérdida de capacidad. El sufijo "Cyber" sugiere un ajuste fino adicional orientado a tareas de ciberseguridad, aunque no se documenta el dataset ni el método (SFT, DPO u otro).

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineación ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). La cuantización a 4 bits en MLX está pensada para ejecución en Apple Silicon, no para GPUs NVIDIA. Tampoco se detalla si el ajuste "Cyber" se aplicó antes o después de la poda, lo que afecta a la interpretación de los resultados.

## Capacidades

- Generación de texto conversacional, según el tag "conversational".
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), lo que permite entrada multimodal.
- Razonamiento y generación de código: no confirmado en la documentación disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo se declara inglés; el resto no está confirmado.
- Modo de pensamiento (thinking): no disponible.
- Ajuste específico para ciberseguridad: inferido del nombre, sin documentación que lo respalde.

## Casos de uso

- Análisis de capturas de pantalla y documentos técnicos: al ser image-text-to-text, puede recibir una imagen (por ejemplo, una captura de un panel de administración) y generar una descripción o extraer texto, útil en triaje de incidencias.
- Asistencia en tareas de ciberseguridad sobre imágenes: revisión de configuraciones mostradas en pantalla o de diagramas de red, siempre que el ajuste "Cyber" esté realmente presente y validado.
- Prototipado local en Apple Silicon: gracias al formato MLX 4-bit, permite experimentar con un modelo MoE multimodal en un Mac sin depender de GPUs NVIDIA.
- Chat multimodal de uso interno: conversaciones multi-turno con soporte de imágenes para equipos que trabajan en localización o soporte técnico.
- Evaluación comparativa de poda de expertos: útil para investigadores que quieran medir el impacto de REAP192 frente al modelo base sin podar.
- Generación de descripciones de imágenes en inglés: tareas de alt-text o catalogación, limitadas al idioma declarado.

En todos los casos, la falta de benchmarks y de licencia clara obliga a validar el modelo antes de cualquier uso en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el repo ocupa 38.1 GB en 4 bits; se necesita al menos esa cantidad de memoria unificada más overhead, por lo que un Mac con 48 GB o más es el mínimo razonable.
- GPUs recomendadas: no aplica de forma nativa, ya que MLX está diseñado para Apple Silicon (series M1 a M4). Para GPUs NVIDIA habría que reconvertir los pesos a otro formato.
- Cabe en GPU de consumo: no confirmado; el tamaño del repo (38.1 GB) supera la VRAM de la mayoría de GPUs de consumo de 24 GB.
- Opciones de despliegue: MLX (mlx-lm / mlx-vlm) en macOS; otras opciones como vLLM, llama.cpp, Ollama o TGI no están confirmadas para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de datos verificables del modelo base Qwen4 ni de conversiones comparables con información suficiente (parámetros, contexto, licencia) para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribución; hay que consultar la licencia del modelo base Qwen4.
- Sin model card: no hay información sobre entrenamiento, datos, sesgos ni alineación.
- La poda REAP192 puede degradar capacidades respecto al modelo original; no hay evaluación que lo cuantifique.
- El ajuste "Cyber" no está documentado y podría introducir sesgos o comportamientos no deseados.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la falta de evaluación.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está verificado.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por la comunidad.
- El recuento de parámetros del Hub no está verificado; no debe usarse para inferir tamaño ni VRAM.
- Formato MLX: no es directamente portable a ecosistemas NVIDIA sin conversión.

## Enlaces

- Hugging Face: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-MLX-4bit
- Modelo base Qwen4: no disponible en la información proporcionada.
- Paper de REAP: no disponible en la información proporcionada.
- Documentación de MLX: no disponible en la información proporcionada.
