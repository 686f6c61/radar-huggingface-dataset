# onnx-community/sam2-hiera-base-plus-ONNX

## Resumen

SAM 2 (Segment Anything Model 2) es un modelo de segmentación de imágenes y vídeo desarrollado por Meta AI. Esta ficha concreta, `onnx-community/sam2-hiera-base-plus-ONNX`, es una conversión a formato ONNX del checkpoint `facebook/sam2-hiera-base-plus`, publicada por la comunidad `onnx-community`. El modelo original combina un codificador de imágenes de tipo Hiera con un módulo de memoria para propagar máscaras a lo largo de fotogramas de vídeo, resolviendo tanto la segmentación de imagen estática como la de vídeo con seguimiento de objetos.

La variante "base plus" es la de mayor tamaño dentro de la familia Hiera-base de SAM 2, con aproximadamente 80 millones de parámetros en el codificador de imágenes. La conversión a ONNX permite ejecutar el modelo fuera del ecosistema PyTorch, en entornos como ONNX Runtime, navegadores web (transformers.js) o dispositivos con aceleración específica, lo que amplía su aplicabilidad en producción.

El interés de esta ficha radica en que la distribución ONNX facilita el despliegue multiplataforma de un modelo de segmentación de referencia, manteniendo la licencia Apache 2.0 del original y sin requerir dependencias de PyTorch en tiempo de inferencia. El repositorio ocupa 0,9 GB y no incluye información sobre benchmarks ni sobre el proceso de conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2 con codificador de imagenes Hiera (transformer jerarquico) y modulo de memoria para video |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

SAM 2 es una arquitectura de segmentación promptable compuesta por un codificador de imágenes (en esta variante, Hiera-base-plus), un codificador de prompts (puntos, cajas, máscaras) y un decodificador de máscaras ligero. Para vídeo, incorpora un módulo de memoria que almacena características de fotogramas previos y las condiciona en la predicción del fotograma actual, permitiendo el seguimiento de objetos a lo largo del tiempo sin recalcular la máscara completa en cada paso.

El modelo original fue entrenado por Meta AI sobre el dataset SA-V (segment anything video), una colección a gran escala de vídeos anotados, junto con datos de imagen. No se dispone en la información proporcionada de detalles sobre el número de tokens, composición exacta del dataset ni técnicas de alineación como RLHF. La conversión a ONNX realizada por onnx-community no modifica los pesos originales, sino que exporta el grafo computacional a un formato intermedio exportable.

## Capacidades

- Segmentación de imágenes a partir de prompts: puntos, cajas delimitadoras y máscaras previas.
- Segmentación de vídeo con propagación de máscaras y seguimiento de objetos a lo largo de fotogramas.
- Segmentación automática de todos los objetos de una imagen (modo "segment everything").
- Refinamiento iterativo de máscaras mediante prompts adicionales.
- Ejecución en entornos ONNX Runtime, incluidos navegadores y dispositivos sin PyTorch.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües, al ser un modelo exclusivamente de visión.

## Casos de uso

- Edición de imagen asistida: el modelo permite aislar objetos concretos a partir de un clic o una caja, integrándose en herramientas de retoque y composición para generar máscaras precisas sin intervención manual.
- Rotoscopia y postproducción de vídeo: gracias al módulo de memoria, se puede seguir a un actor u objeto a lo largo de una secuencia y generar máscaras por fotograma, sustituyendo parte del trabajo manual en pipelines de VFX.
- Anonimización de vídeo: detección y segmentación de personas o matrículas para aplicar desenfoque selectivo en flujos de videovigilancia o publicación de grabaciones.
- Análisis médico o industrial: segmentación de regiones de interés en imágenes (tejidos, defectos, piezas) cuando se dispone de prompts de caja o punto, con despliegue en entornos ONNX sin dependencia de CUDA.
- Aplicaciones web en el navegador: al estar en ONNX, puede ejecutarse con transformers.js u ONNX Runtime Web, habilitando edición de imágenes en cliente sin enviar datos a un servidor.
- Automatización de etiquetado de datasets: generación de máscaras preliminares para anotación semiautomática en proyectos de visión por computador, reduciendo el coste de etiquetado manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 0,9 GB, por lo que en FP32 cabría en GPUs con 2-4 GB, aunque el consumo real depende de la resolución de entrada y del número de fotogramas procesados.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA, DirectML, CoreML, WebGPU). Para vídeo con memoria, se recomienda al menos 8 GB para secuencias largas.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores para imagen; para vídeo conviene 8 GB o más.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML, WebGPU), transformers.js en navegador, integración con servidores de inferencia compatibles con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| sam2-hiera-base-plus-ONNX (esta ficha) | no disponible | no aplica | Segmentacion imagen/video | apache-2.0 | ONNX |
| facebook/sam2-hiera-base-plus | no disponible | no aplica | Segmentacion imagen/video | apache-2.0 | PyTorch (safetensors) |
| SAM 1 (facebook/sam-vit-base) | no disponible | no aplica | Segmentacion de imagen | apache-2.0 | PyTorch |
| SAM 2 tiny (facebook/sam2-hiera-tiny) | no disponible | no aplica | Segmentacion imagen/video | apache-2.0 | PyTorch |

La comparativa se limita a variantes de la propia familia SAM, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo en la documentación facilitada; al ser un modelo de visión, los sesgos dependerán del dataset SA-V y de los datos de imagen usados por Meta AI.
- Riesgo de segmentación inexacta en objetos ocluidos, de pequeño tamaño o con bordes poco definidos, especialmente en vídeo con movimiento rápido.
- El módulo de memoria puede acumular errores a lo largo de secuencias largas, provocando deriva en el seguimiento.
- No procesa texto ni lenguaje natural: los prompts deben ser puntos, cajas o máscaras.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo original de Meta AI y de los datos de entrenamiento.
- Al ser una conversión comunitaria a ONNX, no está garantizada la equivalencia numérica exacta con el checkpoint original; conviene validar resultados antes de usarla en producción.
- No se documenta en la información disponible el proceso de exportación, las versiones de opset ni las posibles limitaciones de operadores en ONNX Runtime.

## Enlaces

- Hugging Face: https://huggingface.co/onnx-community/sam2-hiera-base-plus-ONNX
- Modelo base: https://huggingface.co/facebook/sam2-hiera-base-plus
- Repositorio oficial de SAM 2 (Meta AI): https://github.com/facebookresearch/sam2
- Paper de SAM 2: https://arxiv.org/abs/2408.00714
- ONNX Runtime: https://onnxruntime.ai/
- Transformers.js: https://huggingface.co/docs/transformers.js
