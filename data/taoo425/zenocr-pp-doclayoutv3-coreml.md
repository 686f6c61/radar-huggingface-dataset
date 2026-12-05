# Taoo425/zenocr-pp-doclayoutv3-coreml

## Resumen

zenocr-pp-doclayoutv3-coreml es una conversión a Core ML (formato `mlprogram`) del modelo PaddlePaddle/PP-DocLayoutV3, un detector de layout documental basado en arquitectura transformer con atención deformable multi-escala. Lo publica el usuario Taoo425 como artefacto auxiliar de la aplicación macOS ZenOCR, donde se ejecuta en local para detectar y clasificar regiones estructurales de documentos (párrafos, títulos, tablas, figuras, etc.) antes de pasarlas a un motor OCR. No es un modelo generativo ni un LLM: es un componente de visión por computador especializado en análisis de layout.

El interés práctico del artefacto reside en que empaqueta los pesos originales de PaddlePaddle en un `.mlpackage` listo para Core ML, con precisión float32 y objetivo mínimo macOS 14, de modo que la inferencia puede ejecutarse en CPU, GPU o Neural Engine sin depender de PyTorch. El autor documenta cuatro reescrituras del grafo necesarias para que la conversión sea numéricamente equivalente y funcione correctamente en todos los compute units, incluido un fallo conocido del backend CPU de Core ML con `reduce_min`/`reduce_max` sobre ejes de 40 000 elementos.

El repositorio es pequeño (0,1 GB) y contiene el paquete Core ML comprimido, el script de conversión y la licencia Apache 2.0. No incluye el post-procesado (sigmoid, umbral de score y orden de lectura), que debe implementarse aparte siguiendo `PPDocLayoutV3ImageProcessor.post_process_object_detection` de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención deformable multi-escala (detector de objetos tipo DETR adaptado a layout documental) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 800×800 píxeles) |
| Tipos de cuantizacion | float32 (única precisión publicada) |
| Idiomas soportados | no disponible (el layout es independiente del idioma del texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlpackage` (comprimido en zip); el modelo base original está en safetensors |
| Entrada | `pixel_values` `[1, 3, 800, 800]` float32, RGB, redimensionado sin preservar aspecto, dividido por 255, formato CHW |
| Salidas | `logits` `[1, 300, 25]`, `pred_boxes` `[1, 300, 4]` (cx, cy, w, h normalizados), `order_logits` `[1, 300, 300]` |
| Despliegue mínimo | macOS 14 |
| Compute units verificados | `.cpuOnly`, `.cpuAndGPU`, `.cpuAndNeuralEngine`, `.all` |
| Repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente, PP-DocLayoutV3 de PaddlePaddle, sigue el paradigma de detección de objetos con transformer: un backbone extrae características multi-escala de la imagen de entrada y un decoder con 300 queries produce directamente las cajas y las clases de layout, evitando anchors y supresión no máxima. La atención deformable multi-escala permite muestrear posiciones adaptativas en varios niveles de resolución, lo que resulta adecuado para documentos con elementos de tamaños muy distintos (desde notas al pie hasta tablas grandes). Además de la clasificación y localización, el modelo emite `order_logits`, una matriz de 300×300 que codifica el orden de lectura entre pares de regiones detectadas.

La conversión a Core ML no altera los pesos. Aplica cuatro reescrituras numéricamente equivalentes: precalcular el embedding posicional sinusoidal 2D como constante; generar los anchors sin asignación in-place de slices; reescribir la atención deformable multi-escala para batch size 1 y tensores de rango ≤ 5; y descomponer `mask_to_box_coordinate` en dos reducciones de longitud 200 en lugar de una de 40 000, para esquivar un resultado incorrecto de `reduce_min`/`reduce_max` en el backend CPU de Core ML. El entorno de conversión fue torch 2.15.0, transformers 5.26.0, coremltools 9.0, numpy 2.3.5 y Python 3.12.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes, ni sobre si se aplicaron técnicas de alineación posteriores.

## Capacidades

- Detección de regiones de layout documental: produce hasta 300 cajas con logits por clase (25 clases según la forma de salida), aplicando sigmoid y umbral de score en post-procesado.
- Clasificación de elementos estructurales del documento (categorías concretas no detalladas en la información disponible).
- Predicción de orden de lectura mediante `order_logits`, útil para reconstruir la secuencia lógica de bloques en documentos multicolumna.
- Ejecución on-device en macOS sobre CPU, GPU y Neural Engine, con resultados verificados como equivalentes a PyTorch en los cuatro compute units.
- Integración con pipelines OCR como etapa previa de segmentación y ordenación.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de un LLM.

## Casos de uso

- Digitalización de documentos escaneados en macOS: la app ejecuta el modelo antes del OCR para segmentar párrafos, títulos y tablas, y usa `order_logits` para reconstruir el orden de lectura en páginas multicolumna.
- Extracción de tablas y figuras en informes financieros: las cajas detectadas permiten recortar cada región y enviarla a un extractor especializado, reduciendo errores frente a un OCR de página completa.
- Procesamiento por lotes de facturas y albaranes: el detector localiza cabeceras, líneas de detalle y totales, y el pipeline posterior aplica reglas de negocio por tipo de bloque.
- Archivística y gestión documental: clasificación automática de la estructura de PDFs escaneados para indexación y búsqueda por secciones.
- Aplicaciones de accesibilidad: reordenación del contenido de un documento según su orden de lectura para lectores de pantalla o síntesis de voz.
- Preprocesado para pipelines RAG sobre documentos: la segmentación por bloques permite trocear el texto respetando la estructura semántica del documento en lugar de cortar por longitud fija.
- Distribución en escritorio sin conexión: al ser un `.mlpackage` de 0,1 GB con inferencia en Neural Engine, encaja en aplicaciones macOS que no pueden enviar documentos a la nube por requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo declara equivalencia numérica con la implementación PyTorch en los cuatro compute units, sin métricas de latencia, throughput ni precisión (mAP) sobre datasets de layout.

## Requisitos de hardware

- VRAM/ memoria unificada: no disponible de forma explícita; el repositorio ocupa 0,1 GB y la entrada es una imagen de 800×800 en float32, por lo que la huella es moderada y apta para equipos de consumo Apple Silicon.
- GPU recomendadas: cualquier Mac con Apple Silicon (M1 o posterior) puede ejecutar el modelo en GPU o Neural Engine; también funciona en CPU.
- Compatibilidad con GPU de consumo no Apple: no aplica, el formato es Core ML y requiere macOS 14 o superior.
- Opciones de despliegue: Core ML nativo (`.mlpackage`), coremltools para integración en Python, y el runtime de Core ML en apps macOS (Swift/Objective-C). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zenocr-pp-doclayoutv3-coreml | Detector de layout en Core ML | Imagen 800×800 | Cajas, clases, orden de lectura | Apache 2.0 | Hugging Face (Core ML) |
| PaddlePaddle/PP-DocLayoutV3 | Detector de layout en PyTorch/Paddle | Imagen 800×800 | Cajas, clases, orden de lectura | Apache 2.0 | Hugging Face (safetensors) |
| LayoutLMv3 (Microsoft) | Modelo multimodal texto+layout | Texto + cajas + imagen | Clasificación y QA documental | CC BY-NC-SA 4.0 (no comercial) | Hugging Face |
| DiT (Document Image Transformer) | Detector de layout | Imagen | Cajas y clases | Licencia propia de Microsoft | Hugging Face |

La comparación con LayoutLMv3 y DiT es solo orientativa: el primero requiere texto y coordenadas además de la imagen y tiene licencia no comercial, mientras que el artefacto aquí descrito es un detector puro de layout con licencia Apache 2.0 y ejecución exclusiva en Core ML.

## Limitaciones y advertencias

- El post-procesado no está incluido: hay que aplicar sigmoid, umbral de score y decodificación del orden de lectura por separado, siguiendo la implementación de Transformers.
- La imagen se redimensiona a 800×800 sin preservar la relación de aspecto, lo que puede degradar la detección en documentos con proporciones extremas (por ejemplo, tiras largas o páginas muy apaisadas).
- Solo se publica precisión float32; no hay versiones cuantizadas a float16 o int8, lo que limita la reducción de huella y latencia.
- Dependencia exclusiva de macOS 14 o superior: no es desplegable en Linux, Windows ni en servidores sin Core ML.
- No se documentan sesgos, composición del dataset de entrenamiento ni métricas de precisión, por lo que la calidad en dominios específicos (documentos históricos, formularios manuscritos, idiomas no latinos) es desconocida.
- Riesgo de falsos positivos y negativos en el umbral de score, que debe calibrarse por dominio al no venir incluido en el paquete.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el artefacto es una obra derivada de PP-DocLayoutV3; conviene conservar los avisos de atribución correspondientes.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Taoo425/zenocr-pp-doclayoutv3-coreml
- Modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3_safetensors
- Revisión del modelo base usada en la conversión: `e4f489dc536556fc1be02b973ba06756e0d4a2ac`
- Documentación de Core ML: https://developer.apple.com/documentation/coreml
- coremltools: https://github.com/apple/coremltools
- Transformers (post-procesado `PPDocLayoutV3ImageProcessor.post_process_object_detection`): https://github.com/huggingface/transformers
