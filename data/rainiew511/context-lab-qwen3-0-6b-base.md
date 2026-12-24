# rainiew511/context-lab-qwen3-0.6b-base

## Resumen
Este repositorio contiene una exportación a ONNX de Qwen3-0.6B-Base, un modelo de lenguaje de 0,6 mil millones de parámetros desarrollado originalmente por Alibaba/Qwen. La exportación la mantiene el usuario rainiew511 y no modifica los pesos entrenados: los convierte de bfloat16 a float16, los integra en un grafo ONNX y añade mecanismos de conmutación (interruptores por cabeza de atención, por capa de atención y por capa feed-forward) y una lectura de logit lens capa a capa.

El propósito no es la inferencia generativa convencional, sino la interpretabilidad y la docencia: el fichero está pensado para Context Lab, una aplicación web que ejecuta el modelo en el navegador (ONNX Runtime Web sobre WebGPU o WebAssembly) y muestra cómo el contexto altera predicciones, pesos de atención y estados ocultos. La relevancia actual reside en que demuestra que se puede ejecutar un transformer de 0,6B íntegro en un navegador con precisión float32 efectiva y exponer todas las activaciones intermedias sin reentrenar.

El modelo conserva la ventana de contexto original de Qwen3-0.6B-Base, aunque el grafo exportado limita la longitud de entrada a entre 2 y 1.024 tokens en una única pasada sin caché KV, lo que lo hace adecuado para experimentos de análisis y no para generación interactiva de larga duración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) exportado a ONNX; 28 capas, 16 cabezas de atención |
| Parámetros totales | 0,6 mil millones (modelo base Qwen3-0.6B-Base); fichero `model.onnx` de 1.192.524.798 bytes |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | T de 2 a 1.024 tokens en una única pasada sin caché KV (límite del grafo exportado) |
| Tipos de cuantización | No disponible; pesos almacenados en float16, cálculo en float32 mediante Cast interno |
| Idiomas soportados | No disponibles en la información del repositorio (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`), más `tokenizer.json` y `tokenizer_config.json` |
| Vocabulario | 151.936 tokens (dimensión de la salida `lens_logits` [29, 151.936]) |
| Tamaño del repositorio | 4,8 GB |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen3-0.6B-Base, un transformer decoder-only de 28 capas con 16 cabezas de atención por capa. La exportación no reentrena ni ajusta los pesos: únicamente convierte bfloat16 a float16, los pasa a un grafo ONNX y fuerza que cada peso pase por un Cast a float32 dentro del grafo, de modo que toda la aritmética se ejecuta en float32. Se cargó en modo de atención eager para poder devolver las matrices de atención de cada capa. El autor indica que con aritmética float16 en ONNX Runtime Web 1.31.1 sobre WebGPU las probabilidades del siguiente token se desviaban hasta 0,045 respecto a PyTorch float32, motivo por el que se eligió el cálculo en float32.

La innovación técnica de esta exportación son los mecanismos de ablación y lectura. Los `head_switches` [28, 16] multiplican la salida de cada cabeza antes de la proyección de salida de su capa (0 equivale a ablación a cero). Los `attention_switches` [28] y `feed_forward_switches` [28] multiplican lo que esas subcapas añaden al flujo residual, de modo que una capa con ambos a 0 devuelve su entrada sin cambios. La salida `lens_logits` [29, 151.936] implementa un logit lens: lee el estado oculto en `lens_position` tras los embeddings (fila 0) y tras cada capa (fila r tras la capa r-1, hasta la fila 28), lo pasa por la normalización final y el unembedding y devuelve las predicciones intermedias. Las salidas restantes son `logits`, `attn.0` a `attn.27` con forma [1, 16, T, T] y `hidden.0` a `hidden.28`.

## Capacidades
- Inferencia de un único pase hacia delante sobre secuencias de 2 a 1.024 tokens, sin caché KV.
- Exposición de los pesos de atención de las 28 capas (forma [1, 16, T, T]).
- Exposición de los estados ocultos por capa, desde los embeddings hasta la salida de la capa 27.
- Ablación selectiva por cabeza de atención, por subcapa de atención y por subcapa feed-forward.
- Lectura de logit lens en una posición arbitraria del contexto (`lens_position`).
- Predicción del siguiente token mediante `logits` (modelo base, sin ajuste de instrucciones).
- Ejecución en navegador con ONNX Runtime Web (WebGPU o WebAssembly) mediante la configuración `optimization.disable_specified_optimizers` = `ConstantFolding;FuseFp16InitializerToFp32NodeTransformer`.
- Capacidades de generación de texto, razonamiento o código heredadas del modelo base: el repositorio no documenta evaluación de estas tareas.

## Casos de uso
- Docencia de mecanismos de atención: cargar el fichero en un entorno con ONNX Runtime y visualizar las matrices `attn.0` a `attn.27` para mostrar cómo cambia la distribución de atención con el contexto; el rango T de hasta 1.024 tokens permite comparar secuencias largas de forma reproducible.
- Ablación sistemática de cabezas: usar los `head_switches` para desactivar cabezas concretas y medir el cambio en `logits` o en `lens_logits`, identificando cabezas relevantes para una tarea o un token dado sin modificar pesos.
- Estudio del logit lens: comparar las 29 filas de `lens_logits` en distintas posiciones del contexto para observar en qué capa cristaliza la predicción de un token, con la advertencia de que las capas intermedias nunca se entrenaron para producir respuestas.
- Análisis de circuito por subcapas: con `attention_switches` y `feed_forward_switches`, anular la contribución de una capa entera al flujo residual y comprobar el efecto sobre la salida posterior, útil para construir experimentos de análisis de circuitos y de superposición.
- Demo interactiva en navegador: integrar el ONNX en Context Lab o en una aplicación similar para mostrar a la audiencia cómo cambia la predicción al editar el prompt, sin servidor ni GPU dedicada.
- Verificación de fidelidad de exportaciones ONNX: usar `check.json` y el autodiagnóstico de carga para comparar la salida del grafo con PyTorch float32 como referencia en pipelines de validación de conversiones.
- Investigación de metodologías de interpretabilidad: reutilizar el patrón de interruptores y logit lens en otros modelos exportados para construir una infraestructura común de análisis.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El repositorio solo documenta métricas de fidelidad de la exportación:

| Comprobación | Resultado |
|---|---|
| Diferencia máxima en pesos de atención (ONNX Runtime CPU frente a PyTorch float32, todos los interruptores a 1, 64 y 256 tokens aleatorios y 16 prompts) | 1,3e-5 |
| Diferencia máxima en probabilidades del siguiente token (mismo experimento) | 9,2e-6 |
| Diferencia máxima con partes desactivadas (referencia PyTorch equivalente) | 1,3e-5 en atención y 1,5e-5 en probabilidades |
| Coincidencia del top 10 de siguientes tokens | Coincide en todos los casos |
| Diferencia máxima del logit lens (primero, medio y último token de 64 y 256 tokens aleatorios y de un prompt de comprobación, todos los interruptores a 1 y con cuatro cabezas desactivadas) | 1,9e-5 |
| Consistencia interna de los interruptores a 1 frente a la versión anterior sin interruptores (commit `aa2ddc2`) | Salidas idénticas en 64, 128 y 256 tokens aleatorios |
| Desviación con aritmética float16 en ONNX Runtime Web 1.31.1 sobre WebGPU frente a PyTorch float32 (Apple M5 Pro, 2 de diciembre) | Hasta 0,045 en probabilidades del siguiente token |

## Requisitos de hardware
- VRAM o memoria para inferencia: el fichero ONNX ocupa 1.192.524.798 bytes; con los pesos convertidos a float32 en tiempo de carga (tamaño efectivo rondando los 2,4 GB si no se fusionan) se debe prever ese margen, más los tensores intermedios de atención de forma [1, 16, T, T] por cada una de las 28 capas devueltas simultáneamente.
- Memoria en navegador: el autor advierte que, si no se desactivan los optimizadores `ConstantFolding` y `FuseFp16InitializerToFp32NodeTransformer`, ONNX Runtime Web necesita más de 4 GiB de memoria WebAssembly durante la carga.
- GPU recomendadas: no disponibles en la información del repositorio; por tamaño, el modelo es ejecutable en CPU y en GPU de gama consumer, aunque el repositorio no publica mediciones.
- Opciones de despliegue: ONNX Runtime (CPU, y WebGPU/WebAssembly a través de ONNX Runtime Web 1.31.1 o posterior). El repositorio no menciona vLLM, llama.cpp, Ollama ni TGI, y el grafo carece de caché KV, por lo que no encaja en servidores de generación estándar.
- Latencia y throughput estimados: no disponibles. No se publican tiempos de inferencia en la información suministrada.
- Versiones verificadas por el autor: PyTorch 2.15.0, transformers 5.24.1 y ONNX Runtime 1.32.0.

## Comparativa con modelos similares
Los datos de rendimiento de los modelos comparables no están en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

| Modelo | Parámetros | Contexto en el artefacto | Formato principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rainiew511/context-lab-qwen3-0.6b-base (este) | 0,6B | T de 2 a 1.024 en una pasada sin caché KV | ONNX con interruptores y logit lens | Apache 2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| Qwen/Qwen3-0.6B-Base (modelo base) | 0,6B | Contexto nativo del modelo base (no detallado en la información) | safetensors bfloat16 | Apache 2.0 | Hugging Face, referencia oficial del autor original |
| Versión previa sin interruptores (commit `aa2ddc2`) | 0,6B | Igual que este artefacto | ONNX float16 con cálculo float32 | Apache 2.0 | Repositorio del autor en GitHub |
| Otras exportaciones ONNX de Qwen3-0.6B | 0,6B | No disponible | ONNX | No disponible | No disponible en la información |

## Limitaciones y advertencias
- No es un modelo ajustado por instrucciones: Qwen3-0.6B-Base genera continuaciones de texto, no respuestas conversacionales, y no se documenta soporte de tool calling, agentes ni thinking mode.
- Ventana de entrada limitada por el grafo: T debe estar entre 2 y 1.024 tokens; no se admite caché KV, por lo que chaque nueva extensión exige recalcular toda la secuencia.
- Riesgo de alucinación: el repositorio no evalúa calidad de generación; con 0,6B de parámetros el modelo base presenta las limitaciones típicas de modelos pequeños en razonamiento y en conocimiento factual.
- Los estados intermedios del logit lens no son predicciones entrenadas: el propio autor advierte que las capas intermedias nunca se entrenaron para dar respuestas y que su lectura es funcional para análisis, no para producción.
- Idiomas y sesgos: el repositorio no documenta los idiomas soportados ni los datos de entrenamiento, por lo que no se puede evaluar sesgo ni cobertura lingüística más allá de los atributos heredados del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero se mantiene la obligación de atribución de la licencia original y se recomienda verificar la licencia del modelo base.
- Rendimiento en navegador fuertemente dependiente de la configuración: sin aplicar `optimization.disable_specified_optimizers`, la carga puede exceder los 4 GiB de memoria WebAssembly y fallar.
- Repositorio sin tracción pública: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de soporte de la comunidad y de pruebas independientes.
- Fidelidad numérica sensible al backend: las diferencias documentadas son pequeñas en ONNX Runtime CPU, pero en WebGPU con float16 el autor midió desviaciones de hasta 0,045 en probabilidades; conviene fijar el cálculo en float32 en cualquier análisis reproducible.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/rainiew511/context-lab-qwen3-0.6b-base
- Modelo base Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Aplicación Context Lab: https://github.com/rainiew511/context-lab
- Script de exportación: https://github.com/rainiew511/context-lab/blob/6feb608/tools/export.py
- Script de verificación: https://github.com/rainiew511/context-lab/blob/6feb608/tools/check.py
- Commit del modelo base citado: `da87bfb`
- Commit de la versión previa sin interruptores: `aa2ddc2`
- SHA-256 de `model.onnx`: `d240948519a25ec44fad804644a71bd542ba5fd1e8edd1e046e32ab8b5f6201a`
