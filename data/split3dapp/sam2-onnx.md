# split3dapp/sam2-onnx

## Resumen

split3dapp/sam2-onnx es un espejo de los ficheros ONNX de SAM 2 (Segment Anything 2) en su variante de backbone Hiera, publicados por el autor split3dapp para su uso en el navegador a través de ONNX Runtime Web (con WebGPU y fallback a WebAssembly). El modelo original es Segment Anything 2 de Meta, distribuido bajo licencia Apache 2.0, y la conversión a ONNX proviene de los repositorios de SharpAI, también bajo Apache 2.0. No se ha reentrenado ni modificado ningún peso: los SHA-256 de cada fichero coinciden con los de origen.

El repositorio incluye cuatro variantes de tamaño (tiny, small, base-plus y large), cada una con un `encoder.onnx`, un `decoder.onnx` y el `config.json` original. El propósito declarado es servir segmentación de imágenes para detectar partes de modelos 3D dentro de la aplicación web split3d.app, evitando depender de un repositorio de terceros que pueda desaparecer. Es relevante para desarrolladores que necesiten ejecutar segmentación de imágenes de alta calidad íntegramente en el cliente, sin backend GPU, usando WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2 con backbone Hiera (vision transformer jerárquico) + decoder de máscaras; exportado como dos grafos ONNX separados (encoder y decoder) |
| Parametros totales | no disponible (cuatro variantes: tiny, small, base-plus y large; el tamaño del repo es de 1,6 GB en total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; no procesa texto) |
| Tipos de cuantizacion | no disponible (los ficheros son ONNX sin cuantizar según la model card; no se indica cuantización) |
| Idiomas soportados | no disponible (modelo de segmentación de imágenes, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 (copyright del modelo: Meta Platforms, Inc.; conversión ONNX: SharpAI) |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`) con `config.json` por variante |

## Arquitectura y entrenamiento

SAM 2 es un modelo de segmentación de imágenes y vídeo desarrollado por Meta. En esta variante utiliza un backbone Hiera (un vision transformer jerárquico) como encoder de imagen, y un decoder que, a partir de los embeddings del encoder y de las indicaciones del usuario (puntos, cajas o máscaras), produce máscaras de segmentación. La exportación a ONNX separa el pipeline en dos grafos: `encoder.onnx`, que procesa la imagen una sola vez, y `decoder.onnx`, que se ejecuta repetidamente para refinar la máscara a partir de las indicaciones.

No se ha realizado ningún reentrenamiento ni ajuste: los ficheros son copias sin cambios de las conversiones de SharpAI, con SHA-256 verificados contra los repositorios de origen. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens de imagen, ni sobre si hubo fases de RLHF o DPO (en un modelo de segmentación no aplican habitualmente). La innovación técnica destacable es la disponibilidad de los grafos ONNX para ejecución en navegador con ONNX Runtime Web sobre WebGPU, con fallback a WebAssembly.

## Capacidades

- Segmentación de imágenes a partir de indicaciones: puntos, cajas delimitadoras y máscaras previas.
- Segmentación de objetos con múltiples máscaras candidatas por indicación.
- Seguimiento de objetos en vídeo (capacidad propia de SAM 2, aunque la model card se centra en segmentación de imágenes).
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU y fallback a WebAssembly.
- Cuatro variantes de tamaño (tiny, small, base-plus, large) para ajustar calidad frente a coste computacional.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Segmentación interactiva en aplicaciones web: el usuario hace clic sobre una imagen y el modelo devuelve la máscara del objeto seleccionado, ejecutándose en el cliente con WebGPU sin enviar datos a un servidor.
- Detección de partes de modelos 3D en split3d.app: el caso de uso declarado por el autor, donde el modelo segmenta regiones de una imagen renderizada para identificar componentes de una malla.
- Herramientas de edición de imagen en el navegador: recorte y eliminación de fondos o de objetos concretos dentro de una aplicación web, con la ventaja de que la imagen no sale del dispositivo.
- Anotación asistida de datasets: generación de máscaras iniciales a partir de cajas o puntos que un anotador humano revisa y corrige, acelerando el etiquetado de conjuntos de datos de segmentación.
- Segmentación por lotes en entornos sin GPU dedicada: al disponer de variantes tiny y small en ONNX, se puede ejecutar en CPU o con WebAssembly en máquinas modestas.
- Aplicaciones de privacidad en el borde: procesamiento de imágenes médicas o documentos sensibles en el cliente, donde el requisito es no transmitir la imagen a un servidor.
- Integración en pipelines de visión por computador: los grafos ONNX son consumibles por ONNX Runtime en Python o C++, no solo en el navegador, lo que permite usarlos como componente de segmentación en servicios backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad de segmentación (por ejemplo, mIoU o IoU en SA-1B o SA-V) ni datos de latencia o throughput para las variantes ONNX.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 1,6 GB e incluye las cuatro variantes; cada variante se carga por separado, por lo que el consumo real de memoria es una fracción de ese total (las variantes tiny y small son las más ligeras).
- GPU recomendadas: no disponible. Al estar orientado a ONNX Runtime Web con WebGPU, funciona en cualquier GPU con soporte WebGPU en el navegador; en servidor, cualquier GPU compatible con ONNX Runtime (CUDA, ROCm) o incluso CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo actual gracias a las variantes tiny y small y a la ejecución vía WebGPU o WebAssembly; no se proporcionan cifras concretas de memoria por variante.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WebAssembly), ONNX Runtime en Python/C++ con los proveedores de ejecución disponibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| split3dapp/sam2-onnx (SAM 2 Hiera en ONNX) | no disponible (4 variantes: tiny, small, base-plus, large) | no aplica | Segmentación de imágenes | Apache 2.0 | Hugging Face, ONNX |
| SAM 2 original (Meta) | no disponible en la información | no aplica | Segmentación de imágenes y vídeo | Apache 2.0 | GitHub de facebookresearch/sam2, pesos PyTorch |
| SharpAI/sam2-hiera-*-onnx | no disponible | no aplica | Segmentación de imágenes | Apache 2.0 | Hugging Face, ONNX (origen de esta copia) |
| SAM 1 (Segment Anything, Meta) | no disponible en la información | no aplica | Segmentación de imágenes | Apache 2.0 | GitHub de facebookresearch/segment-anything |

La diferencia principal de split3dapp/sam2-onnx frente a los repositorios de SharpAI es que agrupa las cuatro variantes en un único repositorio; frente al SAM 2 original, que los pesos están en formato ONNX listos para ONNX Runtime Web y WebGPU en lugar de PyTorch. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: no se ha reentrenado ni ajustado, por lo que hereda todas las limitaciones de SAM 2 original.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de segmentación imprecisa en objetos con bordes ambiguos, texturas repetitivas o indicaciones pobres (un solo punto en objetos complejos); no se documentan métricas de error en esta ficha.
- La model card no documenta sesgos conocidos ni el comportamiento del modelo en dominios distintos de los datos de entrenamiento de SAM 2.
- No se indica cuantización ni requisitos de memoria por variante, lo que dificulta planificar el despliegue en dispositivos con poca VRAM.
- La licencia Apache 2.0 permite uso comercial, pero el copyright del modelo pertenece a Meta Platforms, Inc. y el de la conversión ONNX a SharpAI; conviene conservar los avisos de licencia al redistribuir.
- Al ejecutarse en el navegador con WebGPU, el rendimiento depende del soporte del navegador y de la GPU del cliente; el fallback a WebAssembly puede ser sensiblemente más lento (no se proporcionan cifras).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (21 de diciembre de 2026): es un artefacto reciente y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/split3dapp/sam2-onnx
- Aplicación del autor: https://split3d.app
- SAM 2 original (Meta): https://github.com/facebookresearch/sam2
- Conversión ONNX de origen (SharpAI), variante tiny: https://huggingface.co/SharpAI/sam2-hiera-tiny-onnx
- Conversión ONNX de origen (SharpAI), variante small: https://huggingface.co/SharpAI/sam2-hiera-small-onnx
- Conversión ONNX de origen (SharpAI), variante base-plus: https://huggingface.co/SharpAI/sam2-hiera-base-plus-onnx
- Conversión ONNX de origen (SharpAI), variante large: https://huggingface.co/SharpAI/sam2-hiera-large-onnx
