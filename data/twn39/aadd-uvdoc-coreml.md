# twn39/AADD-UVDoc-CoreML

## Resumen

AADD-UVDoc-CoreML es una conversión precompilada a Apple CoreML del modelo AADD (Axis-Aligned Document Dewarping, presentado en AAAI 2026 Oral), construido sobre la arquitectura de rejilla de retroproyección 2D de UVDoc. Lo desarrolla el usuario twn39 y resuelve un problema muy concreto de visión por computador: rectificar páginas de documento fotografiadas con curvatura, pliegues o distorsión de perspectiva, devolviendo una rejilla densa de muestreo que permite enderezar la imagen a resolución completa sin pérdida.

El modelo no genera texto ni imágenes nuevas: es un predictor de rejilla que, dada una imagen de entrada de 488 × 712 píxeles, produce una rejilla normalizada de 45 × 31 coordenadas en el rango [-1, 1]. Esa rejilla se interpola bilinealmente y se aplica sobre la imagen original a plena resolución mediante shaders Metal o `grid_sample`, lo que permite obtener documentos enderezados nítidos en iOS y macOS.

Su relevancia actual radica en el despliegue: es un paquete CoreML `MLProgram` (spec v7) de apenas 7,65 MB con cuantización selectiva INT8 por canal (W8A16), que infiere en unos 10 ms en CPU de Apple Silicon. Está pensado para captura interactiva de documentos en dispositivos Apple, donde la latencia y el tamaño del binario son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AADD / UVDoc Grid Predictor (`AADD_SelectiveINT8`), red convolucional de predicción de rejilla |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 488 × 712) |
| Tipos de cuantizacion | INT8 selectivo por canal en 43 capas convolucionales (W8A16), capas de E/S en FP16; almacenamiento mixto Float16/Int8 |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | CoreML `MLProgram` compilado (`uvdoc_grid.mlmodelc`, spec v7); `weights/weight.bin` de 7,92 MB |

## Arquitectura y entrenamiento

El modelo sigue la formulación de UVDoc: una red convolucional que predice una rejilla de mapeo inverso (backward mapping) densa de 45 × 31 coordenadas normalizadas en [-1, 1]. Cada celda de la rejilla indica, para una posición de la imagen de salida enderezada, de qué píxel de la imagen de entrada debe muestrearse. La variante AADD añade un preprocesamiento de alineación de ejes (Axis-Alignment Preprocessing, AP) con pasos iterativos de refinamiento: se extrae el contorno del documento a partir del anillo exterior de la rejilla, se calcula su caja delimitadora rotada de área mínima, se endereza y recorta con márgenes pequeños (1 % y luego 3 %) y se vuelve a ejecutar el modelo para refinar coordenadas antes de un único remapeo final a resolución completa.

La conversión se realizó con `coremltools 9.0` a partir de `torch 2.7.0` (TorchScript), aplicando cuantización afín INT8 por canal solo a las 43 capas convolucionales, manteniendo las capas de entrada y salida en FP16. La normalización de entrada (escalado 1/255 a [0, 1]) está fusionada en el grafo MIL, de modo que se pueden pasar búferes de píxeles RGB/BGRA de 8 bits directamente. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni si hubo etapas de RLHF o DPO, ya que la model card solo documenta la conversión y el uso en inferencia.

## Capacidades

- Predicción de rejilla de deformación para rectificación de documentos curvados, doblados o con distorsión de perspectiva.
- Salida de rejilla normalizada de 45 × 31 coordenadas en [-1, 1] lista para interpolación bilineal y remapeo a resolución completa.
- Preprocesamiento de alineación de ejes (AP) con refinamiento iterativo para mejorar la rectificación en pasadas sucesivas.
- Inferencia en iOS, macOS, macCatalyst, tvOS, visionOS y watchOS (mínimo iOS 16.0, macOS 13.0).
- Ejecución en CPU de Apple Silicon con latencia de aproximadamente 10 ms por pasada en caliente.
- Entrada de imagen RGB/BGRA de 8 bits con normalización fusionada en el grafo.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión image-to-image.

## Casos de uso

- Escaneo de documentos en apps iOS: capturar una página con la cámara, ejecutar el modelo en CPU (unos 10 ms) y aplicar la rejilla con un shader Metal para obtener un documento enderezado a resolución nativa dentro del flujo de captura.
- Digitalización de libros y archivos: rectificar páginas curvadas por la encuadernación antes de pasarlas por OCR, mejorando la tasa de reconocimiento en escaneos de biblioteca.
- Procesamiento por lotes en macOS: integrar el `.mlmodelc` en una herramienta de escritorio que enderece lotes de fotografías de documentos usando Core ML y Metal para el remapeo final.
- Preprocesamiento para pipelines de OCR y extracción de datos: colocar el modelo como paso previo a motores de reconocimiento de texto, de modo que las líneas queden alineadas y el OCR opere sobre imágenes rectificadas.
- Apps de productividad y notas: permitir al usuario fotografiar un documento torcido y obtener una vista previa corregida en tiempo real, aprovechando la baja latencia y el tamaño reducido del binario (7,65 MB).
- Captura interactiva en movilidad: usar el modo `.cpuOnly` para evitar el arranque de compilación en la ANE (unos 3,6 s en frío) y mantener la respuesta por debajo de 100 ms combinando una pasada gruesa y una o dos pasadas de refinamiento AP.
- Visión por computador en el dispositivo con privacidad: procesar documentos localmente sin enviar imágenes a la nube, algo viable por el reducido consumo de recursos del modelo.

## Benchmarks y rendimiento

La model card solo publica mediciones de latencia en iPhone 17 Pro con iOS 26.2:

| Configuracion de computo | Carga en frio | Inferencia en caliente | Recomendacion |
|---|---:|---:|---|
| `.cpuOnly` | ~46 ms | ~10 ms | Recomendado; evita el bloqueo de compilacion en la ANE |
| `.all` | ~3.590 ms | no disponible | Evitar en captura interactiva por la latencia de `ANECCompile` |

No se han publicado resultados de benchmarks de calidad (por ejemplo, métricas de rectificación como MS-SSIM o LD) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el paquete pesa aproximadamente 7,65 MB, por lo que cabe holgadamente en cualquier dispositivo Apple moderno.
- GPU/dispositivos recomendados: Apple Silicon (iPhone, iPad, Mac con chip M); el modelo está compilado para CoreML y no se distribuye en formato para GPU NVIDIA.
- Cabe en hardware de consumo: sí, en cualquier dispositivo Apple con iOS 16.0 o macOS 13.0 o superior.
- Opciones de despliegue: Core ML de forma nativa en Xcode (el `.mlmodelc` se carga directamente sin `MLModel.compileModel(at:)`); el remapeo final requiere Metal compute shaders o `CIImageProcessorKernel`.
- Latencia y throughput: aproximadamente 10 ms por pasada en CPU de iPhone 17 Pro; una pasada gruesa más una o dos de refinamiento AP completan en menos de 100 ms en total.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Contexto o rejilla | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AADD-UVDoc-CoreML | CNN de predicción de rejilla, CoreML | Imagen 488 × 712 → rejilla 45 × 31 | no aplica | MIT | Hugging Face, formato CoreML |
| UVDoc (original) | CNN de predicción de rejilla, PyTorch | Imagen → rejilla densa | no disponible | no disponible en la información | Repositorio académico |
| DocTr / DocTr++ | Transformer para rectificación de documentos | Imagen → imagen rectificada | no disponible | no disponible en la información | Repositorio académico |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada, por lo que la comparación se limita a tipo de arquitectura, formato y licencia.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en rectificación de documentos; no sirve para generación de texto, código, matemáticas ni tareas multimodales generales.
- Entrada de tamaño fijo 488 × 712 en orientación vertical; las páginas apaisadas deben rotarse 90° antes de la inferencia y rotarse de vuelta después del remapeo.
- La rejilla de salida es de baja resolución (45 × 31) y requiere interpolación bilineal y remapeo con shaders para obtener resultados a resolución completa; un remapeo mal implementado puede introducir artefactos.
- El uso de `.all` como configuración de cómputo provoca una compilación en la ANE de varios segundos en el primer arranque, lo que desaconseja su uso en captura interactiva.
- No hay información publicada sobre sesgos, tasas de alucinación (no aplica en sentido estricto) ni robustez ante tipos de documento no representados en el entrenamiento.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del trabajo original AADD y de UVDoc citadas en los agradecimientos.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria; conviene probar el modelo en el dominio concreto antes de llevarlo a producción.

## Enlaces

- Hugging Face: https://huggingface.co/twn39/AADD-UVDoc-CoreML
- Repositorio de UVDoc (referencia arquitectónica): no disponible en la información proporcionada
- Paper de AADD (AAAI 2026 Oral): no disponible en la información proporcionada
- Documentación de coremltools: no disponible en la información proporcionada
