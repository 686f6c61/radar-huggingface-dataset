# random-long-int/vjepa2-vitl-surprise-web

## Resumen

V-JEPA 2 ViT-L surprise score es una conversión no oficial del modelo de visión auto-supervisada V-JEPA 2 ViT-L de Meta (checkpoint base `facebook/vjepa2-vitl-fpc64-256`) empaquetada para ejecutarse en el navegador con `onnxruntime-web` sobre WebGPU. El autor, `random-long-int`, no ha reentrenado los pesos: los almacena en float16 y los exporta a ONNX con formas fijas y atención implementada mediante el operador `com.microsoft.MultiHeadAttention`.

El grafo recibe 16 fotogramas de vídeo (`[1, 16, 3, 256, 256]`, muestreados a 6 fps) y devuelve una puntuación de "sorpresa" según el método de Garrido et al. 2025: el codificador ve los 16 fotogramas como objetivo, el predictor estima los tokens de los últimos 8 a partir de los primeros 8, y la salida es la diferencia absoluta media entre predicción y objetivo normalizado con LayerNorm. La relevancia práctica es que permite ejecutar un codificador de vídeo de escala ViT-L completamente en cliente (navegador con WebGPU) sin servidor, con un consumo de GPU en torno a 1 GB en float16.

El repositorio ocupa 0,7 GB e incluye un manifiesto `surprise.json`, dos variantes de grafo (fp16 y fp32) y pesos troceados en ficheros de 64 MB. No incluye cabecera de clasificación ni funcionalidad de detección de vídeos falsos: la propia model card advierte de que la salida es una brecha de predicción, no un veredicto de autenticidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L (Vision Transformer con codificador y predictor V-JEPA 2), grafo ONNX con formas fijas y atención vía `com.microsoft.MultiHeadAttention` |
| Parametros totales | No disponible (el checkpoint base es ViT-L; el repo ocupa 0,7 GB en fp16 con pesos troceados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: entrada fija de 16 fotogramas a 6 fps, 256x256, más 8 fotogramas de predicción |
| Tipos de cuantizacion | float16 nativo (requiere `shader-f16` en WebGPU) y float32 (conversión al cargar); no se documentan GGUF, INT8 ni INT4 |
| Idiomas soportados | No disponibles (modelo de vídeo, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (`surprise_fp16-*.onnx`, `surprise_fp32-*.onnx`) con datos externos `surprise.onnx.data` troceado en 64 MB |

## Arquitectura y entrenamiento

No hay entrenamiento en esta conversión: los pesos proceden del checkpoint `facebook/vjepa2-vitl-fpc64-256` de Meta y se conservan en float16. El grafo ONNX lo escribió el autor a mano, con atención implementada mediante el operador `com.microsoft.MultiHeadAttention`, tablas de posición rotatoria (RoPE) precalculadas y todas las formas fijadas, lo que reduce la sobrecarga de ejecución dinámica en el navegador.

El cómputo se organiza en dos pasadas sobre la misma instantánea: una en la que el codificador observa los 16 fotogramas (objetivo) y otra en la que el predictor infiere los tokens de los 8 últimos a partir de los 8 primeros. La salida `per_slice` tiene forma `[4]`, un valor por pareja de fotogramas predichos, y la sorpresa final es la media de esos cuatro valores. El preprocesamiento es el estándar de V-JEPA 2: muestreo a 6 fps, redimensionado del lado corto a 292, recorte central de 256 y normalización con media y desviación típica de ImageNet.

## Capacidades

- Estimación de sorpresa temporal sobre vídeo: cuantifica la discrepancia entre la predicción del modelo y lo que realmente ocurre en los últimos 8 de 16 fotogramas.
- Inferencia local en navegador con `onnxruntime-web` sobre WebGPU, sin servidor ni subida de vídeo a la nube.
- Ejecución con dos variantes de precisión: float16 (requiere `shader-f16`) y float32 (compatible con más GPU).
- Despliegue con formas fijas y pesos externos troceados, pensado para carga progresiva en cliente.
- No soporta: generación de texto, tool calling, agentes, razonamiento multi-paso, visión generalista (clasificación, VQA, OCR) ni audio. No tiene modo "think" ni etiquetas think.
- No soporta idiomas: es un modelo exclusivamente visual.

## Casos de uso

- Detección de anomalías en vídeo de vigilancia: comparar la sorpresa de una secuencia con una línea base por escena para marcar eventos inesperados; la entrada fija de 16 fotogramas a 6 fps equivale a 2,67 s de vídeo por ventana.
- Filtrado en cliente de vídeo subido por el usuario: al ejecutarse en el navegador con WebGPU, se puede prefiltrar contenido antes de enviarlo al servidor, reduciendo coste de ancho de banda y cumplimiento de privacidad.
- Análisis de contenido generado por IA: la sorpresa puede señalar inconsistencias temporales en vídeos sintéticos, siempre como señal auxiliar y no como veredicto (la model card lo advierte explícitamente).
- Investigación sobre modelos predictivos de mundo: permite reproducir la métrica de Garrido et al. 2025 sin infraestructura de servidor, con la misma línea base del checkpoint oficial.
- Prototipado de demos interactivas: el manifiesto `surprise.json` y los grafos fp16/fp32 permiten integrar la métrica en aplicaciones web con tiempos de 1,9–2,9 s por ventana en un M1 Pro.
- Control de calidad en pipelines de vídeo: monitorizar la coherencia temporal de clips antes de codificar o publicar, con un pico de memoria GPU de aproximadamente 1 GB en fp16.
- Recorte de costes en producción: al ejecutar el codificador ViT-L en el cliente, el backend solo recibe los cuatro valores de `per_slice` y su media, no el vídeo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor sí reporta mediciones de ejecución (no de precisión frente a benchmarks públicos) sobre 25 ventanas de un mismo clip en Chrome sobre Apple M1 Pro, comparando contra PyTorch en float32:

| Grafo | Tiempo por ventana | Memoria GPU | Diferencia de puntuación |
|---|---|---|---|
| float16 | 1,9 s | aproximadamente 1,0 GB | 0,3 % inferior de media, correlación 0,9992, mismos picos |
| float32 | 2,9 s | aproximadamente 1,75 GB | dentro de 2e-5 |

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 1,0 GB en float16 y 1,75 GB en float32, según las mediciones del autor en Chrome sobre Apple M1 Pro.
- GPU compatibles: cualquier GPU con WebGPU y soporte de `shader-f16` para la variante float16; para GPUs sin esa extensión, la variante float32 convierte los pesos al cargar.
- Uso en GPU de consumo: sí, cabe en GPU integradas y dedicadas de gama media; el autor lo ha probado en un Apple M1 Pro (GPU integrada).
- Opciones de despliegue: `onnxruntime-web` sobre WebGPU en navegador. No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: 1,9 s por ventana (16 fotogramas, fp16) y 2,9 s (fp32) en M1 Pro; el equivalente es de aproximadamente 0,53 ventanas/s y 0,34 ventanas/s, respectivamente.
- Almacenamiento: 0,7 GB en el repositorio, repartidos entre los grafos y los ficheros de datos `surprise-*.data.NN` de 64 MB que deben concatenarse en orden para formar `surprise.onnx.data`.

## Comparativa con modelos similares

| Modelo | Framework | Precisión | Ejecución en cliente | Licencia | Notas |
|---|---|---|---|---|---|
| `random-long-int/vjepa2-vitl-surprise-web` | ONNX Runtime Web (WebGPU) | fp16 / fp32 | Sí, navegador | MIT | Conversión no oficial, formas fijas, 0,7 GB |
| `facebook/vjepa2-vitl-fpc64-256` | PyTorch | fp32 (original) | No, requiere servidor o entorno local con PyTorch | MIT | Modelo base; no incluye la métrica de sorpresa empaquetada |
| Otras conversiones de V-JEPA 2 a ONNX | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- No es un detector de vídeo falso: la model card indica que la puntuación mide una brecha de predicción y no determina si un vídeo es sintético.
- Conversión no oficial: no cuenta con respaldo de Meta y puede divergir del comportamiento del checkpoint original en casos límite.
- Formas fijas y preprocesamiento estricto: 16 fotogramas exactos, 6 fps, redimensionado a 292 y recorte central de 256 con normalización de ImageNet; cualquier desviación exige preprocesado propio.
- Requisitos de WebGPU: la variante fp16 necesita la extensión `shader-f16`; sin ella, el rendimiento cae a 2,9 s por ventana en la variante fp32.
- Contexto temporal corto: cada ventana cubre 16 fotogramas (unos 2,67 s a 6 fps); los eventos de mayor duración requieren agregación manual.
- Sesgos del dominio de entrenamiento: V-JEPA 2 se entrena con vídeo natural de conjuntos públicos; el rendimiento en dominios muy distintos (microscopía, radiología, vídeo comprimido agresivamente) no está documentado.
- Sin datos de idiomas ni texto: no aplicable a tareas multilingües.
- Licencia MIT, permisiva para uso comercial; el aviso de copyright del autor original debe conservarse.
- Repositorio recién creado (0 descargas, 0 likes en el momento de la consulta): sin validación comunitaria ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/random-long-int/vjepa2-vitl-surprise-web
- Modelo base: https://huggingface.co/facebook/vjepa2-vitl-fpc64-256
- Documentación de onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
- Paper de la métrica de sorpresa (Garrido et al. 2025): https://arxiv.org/abs/2502.11831
- Paper de V-JEPA 2: https://arxiv.org/abs/2506.09985
- Código de V-JEPA 2: https://github.com/facebookresearch/vjepa2
