# shiwano/lama-gguf

## Resumen

LaMa (Large Mask Inpainting) es un modelo de visión por computador especializado en rellenar (inpainting) regiones enmascaradas de una imagen. Esta ficha corresponde a `shiwano/lama-gguf`, una conversión a formato GGUF del checkpoint `big-lama` (originalmente publicado por Samsung Research y redistribuido en el Hub como `smartywu/big-lama`), preparada para ejecutarse con el motor `imaging.cpp`. El modelo no es un modelo de lenguaje: es una red convolucional de 52.180.099 parámetros orientada a la tarea image-to-image de inpainting.

La relevancia de esta conversión es práctica: permite ejecutar un modelo de inpainting de calidad de investigación en local mediante un CLI ligero (`imaging-cli`) sin depender de frameworks pesados como PyTorch. El único archivo publicado es `big-lama-f16.gguf` (99,7 MiB), con pesos lineales y convolucionales redondeados a F16 y sesgos, parámetros de normalización y embeddings posicionales en F32. La licencia es Apache 2.0, lo que facilita su uso comercial.

Al tratarse de una cuantización de un modelo base ya existente, esta ficha describe tanto las características del modelo LaMa original como los detalles específicos de la conversión GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional con convoluciones de Fourier (LaMa, WACV 2022) |
| Parametros totales | 52.180.099 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | F16 (lineales y convoluciones en F16; sesgos, normalización y embeddings posicionales en F32) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo: `big-lama-f16.gguf`, 99,7 MiB) |

## Arquitectura y entrenamiento

LaMa es una red generativa para inpainting de máscaras grandes basada en convoluciones de Fourier (Fast Fourier Convolutions), que permiten un campo receptivo global desde las primeras capas. El artículo de referencia es "Resolution-robust Large Mask Inpainting with Fourier Convolutions" (Suvorov et al., WACV 2022), publicado por Samsung Research. El diseño es robusto a resolución y está pensado para rellenar huecos grandes de forma coherente con el contexto de la imagen.

Los detalles concretos de entrenamiento (número de tokens o imágenes, composición del dataset, uso de pérdidas adversariales o perceptuales) no están disponibles en la información proporcionada. La conversión a GGUF realizada por `shiwano` no modifica la arquitectura: únicamente serializa los pesos del checkpoint `best.ckpt` de `big-lama` en formato GGUF, redondeando pesos lineales y convolucionales a F16 y manteniendo en F32 los sesgos, parámetros de normalización y embeddings posicionales. El script de conversión es `scripts/convert/lama.py` del repositorio `imaging.cpp`.

## Capacidades

- Inpainting de imágenes: rellena la región indicada por una máscara binaria con contenido coherente con el resto de la imagen.
- Image-to-image: entrada de imagen + máscara, salida de imagen completa con la zona enmascarada reconstruida.
- Robustez a resolución: la arquitectura con convoluciones de Fourier está diseñada para funcionar con distintas resoluciones de entrada.
- Relleno de máscaras grandes: el modelo está específicamente entrenado para huecos amplios, no solo para pequeñas imperfecciones.
- Ejecución local mediante CLI de `imaging.cpp` (`imaging-cli -m big-lama-f16.gguf -i input.png -o output --mask mask.png`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Eliminación de objetos no deseados en fotografías: se marca con una máscara el objeto a borrar y el modelo reconstruye el fondo de forma coherente, aprovechando su entrenamiento específico para máscaras grandes.
- Restauración de fotografías antiguas: relleno de zonas dañadas, manchas o rasgaduras marcadas con máscara, útil en pipelines de digitalización de archivo.
- Limpieza de marcas de agua o logotipos en imágenes propias: al ser un modelo local con licencia Apache 2.0, puede integrarse en flujos internos de procesamiento de imágenes sin depender de servicios externos.
- Edición creativa y retoque: eliminación de personas u objetos de fondo en composiciones fotográficas antes de su publicación.
- Preprocesado para visión por computador: rellenar regiones ocultas o corruptas en datasets de imágenes antes de entrenar o evaluar otros modelos.
- Integración en herramientas de escritorio o CLI: al distribuirse como un único GGUF de ~100 MiB y ejecutarse con `imaging.cpp`, es adecuado para utilidades ligeras de edición de imagen en local sin GPU dedicada obligatoria.
- Prototipado de investigación en inpainting: punto de partida reproducible (con SHA-256 documentado) para comparar resultados frente a otros métodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión no incluye métricas (PSNR, SSIM, FID, LPIPS) ni comparativas cuantitativas con otros modelos de inpainting.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 99,7 MiB en F16; con activaciones y buffers de imagen, el consumo debería ser de unos pocos cientos de MiB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo (52M de parámetros) es razonable esperar que funcione en GPUs consumer, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: previsiblemente sí por tamaño de pesos, sin datos oficiales de VRAM mínima.
- Opciones de despliegue: `imaging.cpp` mediante su CLI `imaging-cli` (única opción documentada en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de otros modelos de inpainting en la información disponible, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el modelo base `big-lama` (Samsung Research) es el punto de comparación natural frente a esta conversión GGUF; la diferencia es exclusivamente de formato y precisión (F16/F32 en GGUF frente a los pesos originales en checkpoint PyTorch), no de arquitectura ni de entrenamiento.

| Modelo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| shiwano/lama-gguf (esta ficha) | 52.180.099 | GGUF (F16) | Apache 2.0 | Hugging Face |
| smartywu/big-lama (base) | 52.180.099 | checkpoint original | Apache 2.0 | Hugging Face |
| Otros modelos de inpainting | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de imagen, no de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.
- Riesgo de artefactos en la región reconstruida: como todo modelo generativo de inpainting, puede producir texturas o estructuras poco realistas, especialmente con máscaras muy grandes o escenas complejas.
- Dependencia de la máscara: la calidad del resultado depende críticamente de que la máscara cubra correctamente la zona a rellenar.
- Sesgos: no hay información sobre sesgos del modelo en la documentación disponible; al estar entrenado con datos de imagen no especificados, puede heredar sesgos de ese corpus.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda conservar la atribución a Samsung Research y a los autores del artículo.
- Caveat de producción: esta conversión solo se distribuye en F16 y solo está documentada para `imaging.cpp`; no hay garantías de compatibilidad con otros motores GGUF (llama.cpp, Ollama) ni de soporte de cuantizaciones más agresivas.
- El repositorio tiene muy poca tracción (31 descargas, 0 likes) y fue creado recientemente; conviene validar el SHA-256 publicado antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/shiwano/lama-gguf
- Modelo base en Hugging Face: https://huggingface.co/smartywu/big-lama
- Repositorio imaging.cpp: https://github.com/shiwano/imaging.cpp
- Repositorio original de LaMa: https://github.com/advimman/lama
- Artículo (arXiv): https://arxiv.org/abs/2109.07161
