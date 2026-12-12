# Takenoko12345678/i-See-through

## Resumen

i-See-through es un conjunto de cuatro modelos ONNX en FP32 desarrollados por Takenoko12345678 para descomponer ilustraciones de personajes en capas editables y mapas de profundidad relativos, ejecutándose íntegramente en CPU. El paquete incluye cuatro pesos especializados: `body.onnx` (partes del cuerpo y región de la cabeza), `head.onnx` (rasgos faciales), `refiner.onnx` (refinado de color y alfa) y `depth.onnx` (profundidad relativa por parte). El objetivo es producir material listo para rigging o animación 2D a partir de una única ilustración frontal con fondo transparente.

El modelo se distribuye como pesos ONNX para el pipeline `depth-estimation` de Hugging Face, con un total de 191.714.558 bytes entre los cuatro ficheros (aproximadamente 0,4 GB de repositorio). No se trata de un modelo de lenguaje: es un sistema de visión por computador orientado a image-to-image y descomposición por capas, por lo que las métricas de contexto, parámetros y benchmarks de texto no aplican.

Su relevancia radica en la eficiencia: según la model card, procesa el ejemplo "Violet" a 576 × 1024 en 7,96 s frente a los 307,92 s de See-through (el modelo del que deriva), en un Apple M5 con 32 GiB y cuatro hilos de CPU, con el refinador activado. Además, mejora notablemente la fidelidad de color respecto a la entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (cuatro modelos ONNX especializados en descomposición por capas y profundidad) |
| Parametros totales | No disponible (pesos combinados: 191.714.558 bytes en FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible (distribución en FP32; no se documentan otras precisiones) |
| Idiomas soportados | en, ja (según metadatos; el modelo no procesa texto de forma nativa) |
| Licencia | see-through-model-terms (license: other) |
| Formato de pesos | ONNX (FP32) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de los cuatro submodelos en la información disponible. Se sabe que son cuatro redes ONNX en FP32 con funciones separadas: segmentación de cuerpo y cabeza, extracción de rasgos faciales, refinado de color y alfa, y estimación de profundidad relativa por parte. El pipeline declarado en Hugging Face es `depth-estimation`, aunque el uso real abarca image-to-image y layer-decomposition.

En cuanto al entrenamiento, la model card indica que los modelos se entrenaron utilizando salidas de See-through (proyecto de shitagaki-lab). No se especifican el número de ejemplos, la composición del dataset ni si hubo etapas de ajuste fino supervisado o preferencias. La innovación principal es de eficiencia e ingeniería: inferencia en CPU con cuatro hilos, sin necesidad de GPU, y un refinador que preserva los colores visibles de la entrada.

## Capacidades

- Descomposición de una ilustración de personaje en capas editables (cuerpo, cabeza, rasgos faciales y capas refinadas de color/alfa).
- Estimación de profundidad relativa por parte del personaje, exportable como archivos PNG de profundidad.
- Refinado de color y canal alfa para conservar los colores originales visibles de la entrada.
- Exportación a PSD y a un archivo de profundidad mediante la CLI i-See-through.
- Ejecución en CPU sin GPU, con soporte de hilos configurables.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Rigging y animación 2D: separar una ilustración en capas (cuerpo, cabeza, rasgos) permite importar el PSD resultante en herramientas de animación por huesos o Live2D sin recortar manualmente cada parte.
- Pipeline de VTuber o avatar: generar capas y mapas de profundidad a partir de un diseño frontal para construir avatares con parallax o deformación por profundidad.
- Previsualización rápida en estudio: con 7,96 s por ilustración a 576 × 1024 en CPU, un artista puede iterar sobre variantes de un personaje sin esperar minutos por cada prueba.
- Automatización por lotes en servidores sin GPU: al ser ONNX y ejecutarse en CPU con cuatro hilos, se puede integrar en un servicio backend que procese colas de ilustraciones sin coste de GPU.
- Documentación y archivado de assets: la exportación a PSD y archivo de profundidad facilita guardar versiones editables y metadatos de profundidad junto al original.
- Prototipado de herramientas de edición: la CLI y los pesos ONNX permiten integrar la descomposición en aplicaciones de edición gráfica o flujos de trabajo propios.
- Evaluación comparativa de métodos de layer decomposition: sirve como referencia ligera frente a See-through para medir tiempos y fidelidad de color en un mismo hardware.

## Benchmarks y rendimiento

Los únicos datos publicados son la comparación con See-through sobre el ejemplo "Violet" a 576 × 1024, en un Apple M5 con 32 GiB, cuatro hilos de CPU y refinador activado (tiempos con escritura de PNG, sin carga inicial de modelos):

| Metrica | See-through | i-See-through |
|---|---:|---:|
| Tiempo de separación y guardado | 307,92 s | 7,96 s |
| Canales RGB dentro de ±5 (escala 0–255) | 25,89% | 83,62% |
| Coincidencia RGB exacta | 0,08% | 29,18% |

La comparación de color se realizó sobre 309.149 píxeles con alfa de entrada ≥ 128, sobre fondo blanco. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM: no requiere GPU; los cuatro modelos ONNX en FP32 suman 191.714.558 bytes y están pensados para ejecución en CPU.
- GPU recomendadas: no aplica; el diseño es CPU-first. No se documentan requisitos de GPU.
- Cabe en hardware consumer: sí, cualquier equipo con CPU moderna y memoria suficiente para los pesos y la imagen de trabajo; el benchmark se hizo en un Apple M5 con 32 GiB.
- Opciones de despliegue: ONNX Runtime a través de la CLI i-See-through; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este modelo).
- Latencia y throughput: 7,96 s por imagen de 576 × 1024 con cuatro hilos de CPU y refinador activado; el uso de swap aumentó hasta 2,08 GiB en la etapa de profundidad de See-through, no en i-See-through.

## Comparativa con modelos similares

| Modelo | Enfoque | Ejecución | Tiempo (Violet, 576×1024) | Fidelidad de color (±5) | Licencia |
|---|---|---|---:|---:|---|
| i-See-through | Cuatro ONNX especializados, CPU | CPU, 4 hilos | 7,96 s | 83,62% | see-through-model-terms |
| See-through (shitagaki-lab) | Modelo original de descomposición | MPS de bajo consumo en macOS | 307,92 s | 25,89% | Ver licencia upstream |

No se dispone de información sobre otros modelos comparables de descomposición por capas en la documentación proporcionada.

## Limitaciones y advertencias

- Diseñado para una única ilustración frontal con fondo transparente; no se garantiza su funcionamiento con poses complejas, múltiples personajes u oclusiones severas.
- La profundidad es relativa a la imagen, no métrica ni absoluta.
- Los porcentajes de fidelidad de color corresponden únicamente al ejemplo "Violet"; no deben extrapolarse a otras imágenes.
- Los modelos se entrenaron con salidas de See-through, por lo que heredan posibles sesgos y limitaciones del modelo original.
- La licencia es "see-through-model-terms" (license: other): es obligatorio revisar NOTICE, la model card y los ficheros de licencia upstream antes de usar o redistribuir los pesos, especialmente en contextos comerciales.
- No se documentan sesgos demográficos ni riesgos de alucinación específicos, pero al ser un modelo de visión, los errores se manifiestan como capas mal separadas o colores alterados.
- Se recomienda usar un directorio de salida nuevo y revisar solapamientos y colores reconstruidos antes de pasar al rigging.
- No hay métricas publicadas sobre robustez ante estilos de dibujo distintos al del ejemplo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Takenoko12345678/i-See-through
- Repositorio de la CLI: https://github.com/atemoyacode-sudo/i-See-through
- Model card en japonés: https://huggingface.co/Takenoko12345678/i-See-through/blob/main/MODEL_CARD.md
- Términos y aviso legal: https://huggingface.co/Takenoko12345678/i-See-through/blob/main/NOTICE
- Checksums: https://huggingface.co/Takenoko12345678/i-See-through/blob/main/MANIFEST.json
- Descarga del ZIP de modelos: https://huggingface.co/Takenoko12345678/i-See-through/resolve/main/i-See-through-models-v0.1.0.zip?download=true
- Mediciones del benchmark (CSV): https://huggingface.co/Takenoko12345678/i-See-through/resolve/main/benchmarks/violet-comparison-color.csv?download=true
- Comparativa y ejemplos en japonés: https://github.com/atemoyacode-sudo/i-See-through/blob/main/docs/README.ja.md
- Ejemplo Violet: https://github.com/atemoyacode-sudo/i-See-through/blob/main/examples/violet.png
- See-through (modelo upstream): https://github.com/shitagaki-lab/see-through
- Ficheros de licencia upstream: https://huggingface.co/Takenoko12345678/i-See-through/tree/main/third_party
