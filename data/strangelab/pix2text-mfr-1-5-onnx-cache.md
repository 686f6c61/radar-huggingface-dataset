# strangelab/pix2text-mfr-1.5-onnx-cache

## Resumen

Pix2Text MFR 1.5 ONNX Cache es una exportación optimizada del modelo de reconocimiento de fórmulas matemáticas Pix2Text MFR 1.5, desarrollado originalmente por BreezeDeus. Strange Lab ha reconstruido el decodificador del checkpoint original y ha exportado su ruta de inferencia con caché KV a formato ONNX, manteniendo intactos los pesos del codificador y del decodificador en FP32. El resultado es un artefacto de 0,1 GB que convierte imágenes de fórmulas matemáticas en código LaTeX mediante la librería Pix2Text.

La relevancia de esta ficha no reside en un nuevo modelo base, sino en la mejora de eficiencia de inferencia sobre CPU. Según las mediciones del autor, el tiempo mediano por fórmula recortada en un Apple M4 con dos hilos de ONNX Runtime baja de 177 ms a 107 ms (una reducción del 39,4%), y el procesamiento de cuatro páginas PDF con alta densidad de ecuaciones pasa de 15,10 s a 11,77 s. La salida LaTeX postprocesada es idéntica a la del modelo original en las 32 imágenes de UniMER-Test y en los 12 ejemplos públicos de Pix2Text empleados en la comparación.

El modelo resuelve el problema del reconocimiento óptico de fórmulas matemáticas (math OCR) en pipelines de digitalización documental, con un enfoque práctico: reutilizar el estado de atención del decodificador entre tokens generados sin alterar la calidad de la transcripción. La licencia MIT facilita su integración en productos comerciales, y el formato ONNX permite desplegarlo sin depender de PyTorch en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (transformer) exportado a ONNX con caché KV en el decodificador |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del decodificador se mantienen en FP32) |
| Idiomas soportados | no disponible (la salida es LaTeX, independiente del idioma natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (exportado con Optimum); modelo base en safetensors |
| Tamano de los ficheros | 119,83 MB (frente a 119,65 MB del original) |
| Pipeline | image-to-text |
| Runtime | ONNX Runtime (CPUExecutionProvider probado) |
| Version de Pix2Text requerida | 1.1.7 |

## Arquitectura y entrenamiento

La arquitectura es un vision-encoder-decoder de tipo transformer para image-to-text: un codificador visual procesa la imagen de la fórmula y un decodificador autorregresivo genera la secuencia de tokens LaTeX. Strange Lab no ha reentrenado el modelo; ha reconstruido el decodificador a partir del checkpoint publicado por BreezeDeus y ha exportado la ruta de inferencia con caché KV mediante Optimum, que fusiona las rutas de decodificador inicial y decodificador con caché para que compartan pesos. El codificador y los pesos del decodificador se preservan en FP32.

La innovación técnica es la reutilización del estado de atención del decodificador entre tokens generados, lo que elimina el recálculo de las claves y valores ya computados. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. El modelo base fue entrenado y publicado por BreezeDeus bajo licencia MIT.

## Capacidades

- Reconocimiento de fórmulas matemáticas en imágenes y conversión a LaTeX.
- Procesamiento de páginas completas y PDF mediante la integración con Pix2Text (componentes de página, texto y tabla).
- Exportación de resultados a Markdown con `to_markdown`.
- Inferencia en CPU con ONNX Runtime, sin requerir GPU.
- Caché KV activable con `use_cache=True` para acelerar la decodificación.
- Preservación exacta de la salida del modelo original en los conjuntos de prueba medidos.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de artículos científicos: extraer las ecuaciones de PDFs de investigación y convertirlas a LaTeX para su reutilización en editores como Overleaf, aprovechando el procesamiento por páginas de Pix2Text.
- Construcción de bases de conocimiento matemáticas: indexar fórmulas de libros de texto y apuntes en formato LaTeX para motores de búsqueda semántica o sistemas de recuperación.
- Generación automática de documentación técnica: convertir capturas de fórmulas de manuales de ingeniería en Markdown con bloques LaTeX, integrándolo en pipelines de publicación.
- Herramientas de accesibilidad: transcribir fórmulas de materiales educativos a texto LaTeX que pueda ser leído por lectores de pantalla o procesado por sintetizadores.
- Preprocesado para LLMs matemáticos: normalizar fórmulas extraídas de exámenes o ejercicios a LaTeX antes de pasarlas a un modelo de razonamiento simbólico.
- Despliegue en entornos sin GPU: al ejecutarse con ONNX Runtime en CPU, es adecuado para servidores modestos, portátiles o dispositivos edge donde no hay acelerador disponible.
- Automatización de corrección de ejercicios: extraer las fórmulas de las respuestas de alumnos y compararlas con soluciones de referencia en formato LaTeX.

## Benchmarks y rendimiento

Los datos disponibles miden latencia en CPU, no precisión matemática frente a otros modelos.

| Tarea nativa | Entradas distintas | Mediana original | Mediana con caché |
|---|---:|---:|---:|
| Fórmulas recortadas | 32 | 177 ms | 107 ms |
| Páginas PDF con muchas ecuaciones | 4 | 15,10 s | 11,77 s |

Condiciones de la medición: Apple M4, CPU, dos hilos de ONNX Runtime, 32 imágenes de UniMER-Test seleccionadas por hash (ocho por categoría), dos rondas en orden inverso. La reducción por fórmula es del 39,4%. Los tiempos excluyen la inicialización del modelo. La salida LaTeX postprocesada fue idéntica en las 32 imágenes y en los 12 ejemplos públicos de Pix2Text. No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni mediciones de velocidad o memoria en GPU.

## Requisitos de hardware

- VRAM estimada: no aplica para el modo probado (CPU); no se han publicado mediciones de memoria en GPU.
- GPU recomendadas: no disponibles; el autor indica que la velocidad y el uso de memoria en GPU no se han medido.
- CPU: probado en Apple M4 con dos hilos de ONNX Runtime; el modelo es de tamaño reducido (119,83 MB) y cabe en cualquier equipo convencional.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero no hay datos de rendimiento que lo confirmen.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` a través de Pix2Text 1.1.7; el ecosistema de Pix2Text también permite otros proveedores de ejecución, aunque solo el de CPU está validado en la model card.
- Latencia: 107 ms medianos por fórmula recortada y 11,77 s medianos por página PDF con alta densidad de ecuaciones en el entorno medido.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Pix2Text MFR 1.5 ONNX Cache (este) | no disponible | no disponible | 107 ms/fórmula en CPU (M4) | MIT | ONNX |
| Pix2Text MFR 1.5 (original) | no disponible | no disponible | 177 ms/fórmula en CPU (M4) | MIT | safetensors |
| Otros modelos de math OCR | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos en la información proporcionada es frente al checkpoint original de BreezeDeus, del que este artefacto es una exportación optimizada. No se dispone de datos de benchmarks frente a alternativas de la misma categoría como Nougat, LaTeX-OCR u otros modelos de reconocimiento de fórmulas.

## Limitaciones y advertencias

- La comparación de rendimiento mide preservación de la salida del modelo original en un conjunto concreto de imágenes; no establece precisión matemática para cualquier fórmula.
- No se han medido velocidad ni memoria en GPU; el rendimiento en aceleradores es desconocido.
- La velocidad en PDF depende de la densidad de fórmulas y del tiempo dedicado a los demás componentes de Pix2Text.
- Requiere la versión 1.1.7 de Pix2Text y `use_cache=True` en el constructor; otras versiones o configuraciones pueden no funcionar.
- El entorno probado fue Python 3.12 en Apple Silicon; no se documenta compatibilidad con otras plataformas.
- No hay información sobre sesgos, riesgo de alucinación en la transcripción ni cobertura de idiomas.
- La licencia MIT permite uso comercial, pero conviene verificar las dependencias (Pix2Text, cnstd, cnocr) y sus respectivas licencias.
- El modelo está especializado en fórmulas matemáticas; no debe emplearse como OCR general de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache
- Modelo base: https://huggingface.co/breezedeus/pix2text-mfr-1.5
- Checkpoint original referenciado: https://huggingface.co/breezedeus/pix2text-mfr-1.5/tree/1cef9f0bdcd6a4c63df7de1311fb0894593340cc
- Issue de Pix2Text con el informe de usuario: https://github.com/breezedeus/Pix2Text/issues/202
- Dataset UniMER-Test: https://huggingface.co/datasets/wanderkid/UniMER_Dataset/tree/2343ddd963290469da36ca83e3a56c66e068add9
- Pix2Text en PyPI (versión 1.1.7): https://pypi.org/project/pix2text/1.1.7/
- Datos de benchmark del autor: benchmark.json (en el repositorio del modelo)
- Licencia MIT: LICENSE (en el repositorio del modelo)
