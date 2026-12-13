# tphakala/Perch-v2-Models

## Resumen

Perch v2 Models es un paquete de despliegue del clasificador bioacústico Perch v2 de Google Research, convertido a ONNX y publicado por el desarrollador tphakala. El modelo original es una red EfficientNet-B3 entrenada para identificar vocalizaciones de aves entre aproximadamente 15.000 especies, con unos 12 millones de parámetros en el extractor de embeddings y unos 91 millones en la cabeza de clasificación. Este repositorio no reentrena el modelo, sino que ofrece variantes optimizadas para inferencia y un catálogo de "tiles" regionales.

La aportación principal es doble. Por un lado, incluye conversiones ONNX con una optimización que sustituye la DFT por una operación MatMul (`no_dft`), lo que acelera la inferencia en CPU con ONNX Runtime. Por otro, ofrece slices regionales generados con el filtro de rango BirdNET Geomodel v3.0, que recortan el conjunto de clases a las especies plausibles en cada región geográfica, reduciendo drásticamente el coste de memoria y cómputo en dispositivos con recursos limitados.

Es relevante ahora porque permite ejecutar detección de aves en tiempo real en teléfonos, Raspberry Pi y otras placas de una sola placa, donde el modelo completo de 14.795 clases resulta demasiado costoso. Los tiles regionales son numéricamente idénticos (bit-exact) al modelo completo en las especies que conservan, de modo que la única diferencia es que no emiten especies fuera de la región.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B3 (extractor de embeddings + cabeza de clasificación) |
| Parametros totales | ~12 M (embeddings) + ~91 M (clasificación) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | FP32 con DFT, FP32 sin DFT (`no_dft`), INT8 parcial solo MatMul (`int8_arm`, retirada) |
| Idiomas soportados | no disponible (clasificación de audio, sin idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`) con ficheros de etiquetas `.txt` e índices `.txt` |
| Clases (modelo completo) | 14.795 |
| Clases (tiles regionales) | desde ~455 (Azores) hasta ~3.500 (Neotrópico) |
| Tamaño del repo | 9,5 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Perch v2 de Google Research, una CNN EfficientNet-B3 adaptada a clasificación de audio bioacústico. La entrada de audio se transforma en un espectrograma y la red produce un embedding de unos 12 millones de parámetros que alimenta una cabeza de clasificación de unos 91 millones de parámetros; esta cabeza concentra aproximadamente el 88 % del coste del modelo, lo que explica el interés de recortar el número de clases.

Este repositorio no documenta el proceso de entrenamiento original (número de tokens de audio, composición del dataset, uso de RLHF/DPO u otras técnicas). Lo que sí describe es el post-procesado: conversión a ONNX y una optimización que elimina la DFT sustituyéndola por una multiplicación matricial, atribuida a justinchuby. Las etiquetas provienen de cgeorgiaw/Perch con taxonomía de iNaturalist. Los slices regionales se construyen seleccionando especies mediante el filtro de rango BirdNET Geomodel v3.0 y conservando además todas las clases no silvestres (los 198 eventos sonoros de FSD50K, humanos y animales domésticos, de granja y de compañía), que no cuentan para el límite de especies.

## Capacidades

- Clasificación de audio bioacústico: identifica vocalizaciones de aves entre unas 15.000 especies en el modelo completo.
- Detección de eventos sonoros no aviares: 198 clases de FSD50K, humanos y animales domésticos, de granja y de compañía.
- Inferencia en tiempo real sobre flujo de audio continuo, especialmente con los tiles regionales.
- Despliegue en CPU mediante ONNX Runtime con la variante `no_dft`.
- Aceleración en GPU (CUDA, TensorRT) y OpenVINO con las variantes FP32.
- Resultados bit-exact respecto al modelo completo en las clases conservadas por cada tile regional.
- Metadatos por tile (`metadata.json`) con recuento de clases, países cubiertos y grupo continental, aptos para reconstruir catálogos de forma programática.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de audio, no un modelo generativo.

## Casos de uso

- Monitorización de aves siempre activa en Raspberry Pi: usar un tile regional (por ejemplo `iberia`, 868 clases, 70,7 MB) con la variante `no_dft` para que la inferencia siga el flujo de audio en vivo sin agotar CPU ni RAM.
- Estaciones de campo con batería limitada: el tile recorta el coste de la cabeza de clasificación, que es el 88 % del modelo, dejando margen para el resto de la aplicación en placas de una sola placa.
- Aplicaciones móviles de identificación de aves: embeber el tile de la región del usuario en lugar del modelo completo de 409 MB reduce el tamaño y el consumo por inferencia.
- Vigilancia de biodiversidad por país o continente: desplegar el tile correspondiente y agregar detecciones, sabiendo que las especies fuera de rango no se emitirán por diseño.
- Detección de eventos sonoros no aviares: aprovechar las 198 clases de FSD50K y las clases de humanos y animales domésticos incluidas en todos los tiles de build 2 o posterior.
- Investigación acústica en servidor con GPU: usar `perch_v2_fp32.onnx` (con DFT) sobre CUDA o TensorRT cuando se necesita el conjunto completo de 14.795 clases sin restricción geográfica.
- Integración en pipelines ONNX Runtime existentes: la variante `no_dft_fp32` está pensada para ONNX Runtime en cualquier CPU y también para GPU CUDA y OpenVINO; OpenVINO en CPU solo a f32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Modelo completo FP32: 409 MB (con DFT) y 413 MB (`no_dft`); requiere memoria suficiente para cargar la cabeza de 14.795 clases.
- Variante INT8 parcial (`int8_arm`): 131 MB, retirada el 2026-11-15 y conservada solo para instalaciones existentes.
- Tiles regionales: entre 60,5 MB (Azores) y 89,5 MB (Paleártico occidental) en FP32 sin DFT; el Neotrópico, con hasta ~3.500 clases, queda por encima de ese rango.
- GPU recomendadas: CUDA y TensorRT para la variante FP32 con DFT; también CUDA y OpenVINO GPU con `no_dft`.
- CPU: ONNX Runtime con `no_dft_fp32` es la opción recomendada; OpenVINO en CPU solo admite f32.
- Consumer GPU: no se especifican modelos concretos ni VRAM mínima; el tamaño de los ficheros (decenas o cientos de MB) sugiere que cabe en GPUs de consumo, pero el dato no está confirmado en la información disponible.
- Despliegue: ONNX Runtime (principal), TensorRT, OpenVINO. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Clases | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Perch v2 (este repo) | ~103 M (12 M + 91 M) | 14.795 (completo); 455–3.500 por tile | ONNX | Apache 2.0 | Variantes regionales bit-exact; optimización `no_dft` |
| cgeorgiaw/Perch (modelo base de etiquetas) | no disponible | no disponible | no disponible | no disponible | Origen de las etiquetas con taxonomía iNaturalist |
| BirdNET Geomodel v3.0 | no disponible | no disponible | no disponible | no disponible | Usado aquí como filtro de rango, no como clasificador comparable directo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en audio bioacústico: no genera texto ni código y no sirve para tareas de lenguaje.
- Los tiles regionales solo emiten especies plausibles en su región; una especie fuera de rango nunca se detectará aunque esté presente (por ejemplo, un ave exótica o divagante).
- Los tiles de build 1 pueden carecer de las clases de animales domésticos y humanos hasta que se reconstruyan; conviene usar build 2 o posterior.
- La variante `int8_arm` está retirada desde el 2026-11-15; no debe usarse en instalaciones nuevas.
- OpenVINO en CPU solo funciona con precisión f32; no se debe esperar INT8 en esa ruta.
- No se documentan sesgos, tasas de alucinación ni métricas de precisión/recall en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la atribución a Google Research, justinchuby y cgeorgiaw según los términos de cada componente.
- El repositorio ocupa 9,5 GB por la acumulación de variantes y tiles; la descarga selectiva de ficheros es recomendable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tphakala/Perch-v2-Models
- Modelo base de etiquetas: https://huggingface.co/cgeorgiaw/Perch
- Conversión ONNX original: https://huggingface.co/justinchuby/Perch-onnx
- Perch v2 de Google Research (Kaggle): https://www.kaggle.com/models/google/bird-vocalization-classifier/
- BirdNET Geomodel (filtro de rango): https://github.com/birdnet-team/geomodel
