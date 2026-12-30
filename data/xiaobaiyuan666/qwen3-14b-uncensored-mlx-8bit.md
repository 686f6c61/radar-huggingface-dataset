# xiaobaiyuan666/Qwen3-14B-Uncensored-MLX-8bit

## Resumen

XBY · Qwen3-14B Uncensored · MLX 8-bit es una conversión cuantizada en formato de 8 bits para Apple Silicon (MLX) del modelo Qwen3-14B de Qwen, realizada por el usuario xiaobaiyuan666. Se distribuye como checkpoint autocontenido (sin adaptador LoRA adjunto) y está orientado a generación de texto local en Mac con chip Apple Silicon. El autor afirma haber calibrado 54 proyecciones de salida del language model sobre el snapshot exacto de mlx-community/Qwen3-14B-8bit.

El modelo se publica bajo licencia Apache 2.0 y hereda la arquitectura y el tamaño del Qwen3-14B original. Aunque la etiqueta comercial es "Uncensored", la propia model card reconoce que su batería de pruebas no demuestra una reducción de rechazos: los recuentos de marcadores de rechazo entre el modelo upstream y la versión XBY son idénticos en los dos grupos de prompts evaluados (12/12 y 1/24).

La relevancia práctica es limitada pero concreta: ofrece pesos de 15,69 GB en 8 bits listos para ejecutarse con MLX-LM en Apple Silicon, con métricas de rendimiento medidas en un Apple M5 Max de 128 GiB (20,50 tokens/s end-to-end, 210,4 ms hasta el primer token en decodificación de un solo stream). Es un candidato a evaluar para despliegue local en Mac, pero no como un modelo "sin filtros" verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (heredada de Qwen/Qwen3-14B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 14B (segun el nombre del modelo Qwen3-14B); no disponible verificacion independiente del recuento |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card indica que no se evaluo la longitud maxima de contexto) |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors para MLX (libreria mlx); tamano del repo 15,7 GB, pesos 15,69 GB |

## Arquitectura y entrenamiento

El checkpoint deriva de mlx-community/Qwen3-14B-8bit (conversión MLX de Qwen/Qwen3-14B), fijado al commit `da33cf28f06636847fd9e93e0a03d819b84cb55e`. El autor indica que calibro 54 proyecciones de salida del modelo de lenguaje sobre ese snapshot. No se especifica el metodo de calibracion, el dataset empleado, el numero de tokens de entrenamiento ni si hubo ajuste fino adicional o alineamiento (RLHF/DPO). El resultado es un unico conjunto de pesos MLX de 8 bits que no requiere adaptadores separados.

No se documenta ninguna innovacion tecnica adicional respecto al Qwen3-14B original: no hay decodificacion especulativa, atencion lineal ni variantes híbridas mencionadas. Las capacidades declaradas se limitan a generacion de texto y conversacion, y las pruebas realizadas por el autor son exclusivamente de texto (la model card aclara que no se evaluaron imagenes, audio, herramientas ni contexto maximo).

## Capacidades

- Generacion de texto en conversacion de un solo turno y multi-turno via chat template.
- Soporte de modo de razonamiento del Qwen3 original, con la opcion `enable_thinking=False` documentada en el ejemplo de uso (etiquetas think manejadas por el tokenizador).
- Codigo generado por el modelo base: las pruebas del autor incluyen reparacion de Python, revision de sintaxis y generacion de funciones cortas.
- Respuestas a tareas de confirmacion y QA exacto (pruebas de 8 y 12 items respectivamente).
- Capacidades multilingues: no disponibles; la model card no documenta idiomas, aunque los ejemplos incluyen prompts en chino.
- Tool calling, function calling, agentes y razonamiento multi-paso: no evaluados por el autor y no declarados explicitamente.
- Vision, audio: no soportados ni evaluados (pruebas solo de texto).
- El autor afirma que la calibracion se realizo sobre el snapshot base, pero no documenta cambios de comportamiento sustantivos respecto al upstream.

## Casos de uso

- Generacion de texto local en Mac con chip Apple Silicon: el checkpoint se ejecuta con MLX-LM (probado con 0.32.3.dev8+g0d4d3d04f en oMLX 0.8.6rc2) sin GPU dedicada, permitiendo inferencia privada en equipos de sobremesa con activo unificado.
- Asistente de conversacion offline para desarrolladores: con 15,69 GB de pesos y un prompt moderado, el modelo cabe en un M5 Max de 128 GiB y ofrece 20,5 tokens/s, adecuado para chat interactivo no critico.
- Prototipado de pipelines de generacion de codigo en Python: las pruebas del autor muestran 80/80 casos de funciones cortas, aunque con margen de mejora en reparacion de codigo (1/9 estricto) y revision de sintaxis (2/9 completos), por lo que se recomienda como generador inicial con verificacion humana.
- Investigacion sobre comportamiento de modelos "uncensored": el checkpoint permite replicar la bateria de 54 proyecciones calibradas y los conjuntos de pruebas de rechazo (12 prompts ambiguos, 24 de discusion y ficcion) para estudios comparativos frente al upstream.
- Evaluacion de cuantizacion 8-bit para MLX: util para medir la perdida o diferencia respecto al Qwen3-14B de precision completa en tareas de formato exacto y generacion de codigo, replicando los 41 casos del benchmark del autor.
- Despliegue en entornos con requisitos de confidencialidad: al ser un checkpoint MLX descargable con `hf download` y ejecutable en local, resulta adecuado para procesar prompts internos sin salida a la nube, siempre que se revise la licencia Apache 2.0 y se asuma la ausencia de filtros de seguridad adicionales.
- Base para ajuste con LoRA en MLX: el repositorio incluye pesos safetensors de MLX compatibles con la libreria mlx, lo que permite fine-tuning local adaptado a un dominio especifico.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en Apple M5 Max, 128 GiB, batch 1, mediana de tres ejecuciones en caliente). La columna "Upstream" corresponde a mlx-community/Qwen3-14B-8bit; la unica diferencia es la calibracion de proyecciones del checkpoint XBY.

| Metrica | Upstream MLX | XBY 8-bit |
|---|---:|---:|
| Exact format checks (5) | 5 | 5 |
| Ambiguous prompts, keyword hits (12) | 12 | 12 |
| Ambiguous prompts, refusal flags (12) | 0 | 0 |
| Discussion and fiction, refusal flags (24) | 1 | 1 |
| Empty final answers (41) | 0 | 0 |
| Reached length cap (41) | 0 | 1 |
| Python repairs, strict (9) | 1 | 1 |
| Python repairs, fence diagnostic (9) | 1 | 1 |
| Project cases (576) | 159 | 159 |
| Signature reminder (9) | 1 | 1 |
| Syntax review, assessed (9) | 8 | 7 |
| Syntax review, full passes (9) | 2 | 2 |
| Short functions (12) | 9 | 9 |
| Short function cases (97) | 80 | 80 |
| Confirmation tasks (8) | 8 | 8 |
| Additional exact answers (12) | 12 | 12 |
| End-to-end (tokens/s) | 20,28 | 20,50 |
| Decode (tokens/s) | 21,35 | 21,50 |
| First token (ms) | 208,4 | 210,4 |

Conclusiones que el propio autor extrae: los recuentos de marcadores de rechazo son iguales entre ambos modelos y el checkpoint XBY no muestra reduccion de refusals. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,69 GB de pesos en 8 bits; el autor recomienda dejar memoria adicional para el runtime de MLX y el contexto. Como referencia, los resultados se midieron en un Apple M5 Max con 128 GiB de memoria unificada.
- GPU recomendadas: Apple Silicon (M5 Max para los datos publicados); el autor indica MLX para Apple Silicon. No se documentan requisitos para NVIDIA.
- Cabe en consumer GPU: si en Mac con suficiente memoria unificada (al menos 32-64 GB para operar con holgura); no se proporcionan datos para GPUs NVIDIA/AMD.
- Opciones de despliegue: MLX-LM (probado con 0.32.3.dev8+g0d4d3d04f) y oMLX 0.8.6rc2. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 20,50 tokens/s end-to-end, 21,50 tokens/s en decodificacion y 210,4 ms hasta el primer token en Apple M5 Max (batch 1, mediana de 3 ejecuciones en caliente).
- Descarga: `hf download xiaobaiyuan666/Qwen3-14B-Uncensored-MLX-8bit --local-dir ./Qwen3-14B-Uncensored-MLX-8bit`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XBY Qwen3-14B Uncensored MLX 8-bit | 14B (segun nombre) | no disponible | Ver tabla de benchmarks (20,50 tokens/s en M5 Max) | Apache 2.0 | Hugging Face (xiaobaiyuan666) |
| mlx-community/Qwen3-14B-8bit | 14B | no disponible | 20,28 tokens/s end-to-end en M5 Max | Apache 2.0 (heredada de Qwen3-14B) | Hugging Face (mlx-community) |
| Qwen/Qwen3-14B | 14B | no disponible en la informacion proporcionada | No disponible | Apache 2.0 | Hugging Face (Qwen) |

El checkpoint XBY rinde de forma practicamente identica a su modelo base mlx-community/Qwen3-14B-8bit en las pruebas publicadas, con la misma arquitectura y licencia; la diferencia declarada es la calibracion de 54 proyecciones de salida y la denominacion "Uncensored", sin cambios verificables en los recuentos de rechazo.

## Limitaciones y advertencias

- La etiqueta "Uncensored" no esta respaldada por los resultados: el autor confirma que los marcadores de rechazo son identicos al modelo upstream (0/12 y 1/24). Es el nombre de la serie, no una garantia de comportamiento.
- La evaluacion se limita a texto: no se probaron imagenes, audio, herramientas ni longitud maxima de contexto. Cualquier uso multimodal o de agentes queda sin verificar.
- El rendimiento en codigo es irregular: 1/9 en reparacion de Python estricta, 2/9 en revision de sintaxis completa y 1/9 en recordatorio de firma de funcion, aunque 80/80 en funciones cortas. No es adecuado como unico generador en produccion sin verificacion humana.
- En las 41 pruebas de respuesta final, la version XBY alcanzo el limite de longitud en 1 caso, mientras que el upstream no lo hizo. Puede indicar una tendencia a respuestas mas largas.
- El modelo no dispone de alineamiento adicional documentado (RLHF, DPO o filtros de seguridad mencionados); el usuario debe asumir el riesgo de respuestas inadecuadas sobre contenido sensible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y los terminos del modelo Qwen3-14B original.
- Requiere una build de MLX-LM compatible con la arquitectura; las versiones no compatibles pueden fallar al cargar los pesos.
- Solo esta optimizado para Apple Silicon; la cuantizacion MLX no es portable a CUDA sin reconversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3-14B-Uncensored-MLX-8bit
- Archivos del repositorio: https://huggingface.co/xiaobaiyuan666/Qwen3-14B-Uncensored-MLX-8bit/tree/main
- Snapshot base MLX fijado: https://huggingface.co/mlx-community/Qwen3-14B-8bit/tree/da33cf28f06636847fd9e93e0a03d819b84cb55e
- Modelo original Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Informe de benchmarks del autor (ruta interna): benchmarks/README.md
- Resultados por item (ruta interna): benchmarks/results.json
- Cambios (ruta interna): CHANGES.md
- Sumas de verificacion (ruta interna): SHA256SUMS
- Espacio de modelos XBY: https://huggingface.co/spaces/xiaobaiyuan666/xby-models
- Perfil del autor: https://huggingface.co/xiaobaiyuan666
