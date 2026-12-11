# strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage

## Resumen

Pix2Text MFR 1.5 ONNX cache FP16 storage es una conversión a ONNX del modelo Pix2Text MFR 1.5, desarrollado originalmente por BreezeDeus y reempaquetado por Strange Lab. Su función es el reconocimiento de fórmulas matemáticas en imágenes (MFR, math formula recognition): recibe un recorte de una ecuación y devuelve su representación en LaTeX. El modelo base emplea una arquitectura vision-encoder-decoder de tipo transformer, entrenada específicamente sobre pares imagen-formula, y este paquete la exporta a ONNX con decodificador cacheado para ejecución en CPU.

La relevancia de esta variante es de empaquetado y despliegue, no de capacidades: reduce la descarga de 119,83 MB (versión FP32 cacheada) a 76,22 MB manteniendo el encoder en FP32 para inferencia y almacenando los pesos en FP16. Según el autor, produce LaTeX idéntico al paquete FP32 en 12 ejemplos de Pix2Text, 32 recortes de UniMER-Test y las 94 fórmulas de cuatro páginas PDF, con tiempos medianos por página de 9,26 s frente a 9,49 s en un Apple M4.

No es un modelo de propósito general: no genera texto libre ni razona; es un OCR especializado de fórmulas que se integra en el ecosistema Pix2Text (junto con cnstd y cnocr para detección de layout y texto). Está pensado para pipelines de digitalización de documentos científicos y técnicos en los que se necesita extraer ecuaciones en LaTeX de forma local y sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (transformer) exportado a ONNX con decodificador cacheado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del recorte de imagen de entrada) |
| Tipos de cuantizacion | Pesos almacenados en FP16; encoder convertido a FP32 para inferencia; decodificador cacheado |
| Idiomas soportados | no disponible (la salida es LaTeX, independiente del idioma natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (repo de 0,1 GB; descarga del paquete 76,22 MB) |

## Arquitectura y entrenamiento

El modelo base breezedeus/pix2text-mfr-1.5 es un vision-encoder-decoder: un encoder visual procesa la imagen del recorte de la fórmula y un decoder autorregresivo genera la secuencia LaTeX token a token. Esta variante ONNX mantiene el decodificador con caché de claves y valores (use_cache) para acelerar la generación, y convierte los pesos del encoder a FP32 en tiempo de inferencia aunque se almacenen en FP16, de modo que el resultado numérico coincide con el paquete FP32 de referencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; la model card de esta conversión no los detalla y se remite al modelo original de BreezeDeus. La innovación técnica de este paquete es exclusivamente de despliegue: exportación ONNX con decodificador cacheado y almacenamiento FP16 para reducir el tamaño de descarga, validada por equivalencia de salida frente al paquete FP32 en los conjuntos de prueba citados.

## Capacidades

- Reconocimiento de fórmulas matemáticas en imágenes y conversión a LaTeX.
- Procesamiento de recortes individuales de ecuaciones mediante la API LatexOCR de Pix2Text.
- Integración en el flujo de página completa de Pix2Text, combinado con detección de layout y OCR de texto (cnstd, cnocr).
- Ejecución en CPU mediante ONNX Runtime con CPUExecutionProvider.
- Decodificador cacheado para acelerar la generación autorregresiva.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta visión general, audio ni generación de texto libre.
- Capacidades multilingües: no disponibles; la salida es código LaTeX.

## Casos de uso

- Digitalización de artículos científicos: extraer las ecuaciones de PDFs o imágenes de páginas y convertirlas a LaTeX para reutilizarlas en un manuscrito o en un repositorio de documentación técnica, usando el flujo de página completa de Pix2Text con el modelo pasado vía total_configs["text_formula"]["formula"].
- Conversión de apuntes y pizarras manuscritas: procesar fotos de fórmulas escritas a mano (el ejemplo de la model card usa hw-formula1.png) y obtener LaTeX editable para notas en Markdown o Jupyter.
- Construcción de bases de conocimiento matemático: indexar corpus de libros de texto extrayendo cada fórmula como LaTeX para búsqueda semántica o entrenamiento posterior de otros modelos.
- Accesibilidad de material docente: transcribir fórmulas de imágenes a LaTeX para que un lector de pantalla o un sistema de renderizado matemático pueda presentarlas de forma accesible.
- Automatización editorial: integrar el modelo en un pipeline de prepublicación que detecte y normalice ecuaciones en documentos enviados por autores, ejecutándose en CPU en servidores sin GPU.
- Herramientas de escritorio y entornos con recursos limitados: al ocupar 76,22 MB y ejecutarse con ONNX Runtime en CPU, encaja en aplicaciones locales (por ejemplo, plugins de editores) donde no es viable desplegar un modelo grande.
- Extracción de fórmulas en lotes nocturnos: procesar grandes volúmenes de páginas escaneadas con un throughput medido de aproximadamente 9,26 s por página en un Apple M4, suficiente para trabajos por lotes no interactivos.

## Benchmarks y rendimiento

La model card no publica métricas de precisión estándar (por ejemplo, exact match en UniMER-Test) sino pruebas de equivalencia frente al paquete FP32 cacheado, junto con un dato de latencia.

| Prueba | Paquete FP32 cacheado | Este paquete (FP16 storage) |
|---|---|---|
| Tamano de descarga | 119,83 MB | 76,22 MB |
| Tiempo mediano por pagina (PDF en caliente, Apple M4 CPU) | 9,49 s | 9,26 s |
| Coincidencia de LaTeX en 12 ejemplos de Pix2Text | referencia | identica |
| Coincidencia de LaTeX en 32 recortes de UniMER-Test | referencia | identica |
| Coincidencia en 94 formulas de cuatro paginas PDF (Markdown y assets) | referencia | identica |

No se han publicado resultados de benchmarks de precision absoluta (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y ninguno de ellos seria aplicable a un modelo de OCR de formulas.

## Requisitos de hardware

- VRAM estimada: no aplica en el escenario probado; el modelo está pensado para CPU. Para GPU no se han publicado mediciones de memoria.
- GPU recomendadas: no disponibles; el autor indica que el comportamiento en GPU no se ha medido.
- CPU: probado con Python 3.12, Pix2Text 1.1.7 y ONNX Runtime 1.32.0 en un Apple M4, con CPUExecutionProvider.
- Cabe en cualquier equipo de consumo: el paquete descargado ocupa 76,22 MB y el repo completo 0,1 GB.
- Opciones de despliegue: ONNX Runtime a través del cargador nativo de Pix2Text (LatexOCR con model_dir y more_model_configs={"provider": "CPUExecutionProvider", "use_cache": True}); no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este formato.
- Latencia: mediana de 9,26 s por página PDF en caliente en Apple M4 CPU; no se han publicado datos de throughput en otros equipos ni en GPU.
- Dependencias del entorno probado: pix2text 1.1.7, cnstd 1.2.7.1, cnocr 2.3.2.3, torch 2.7.1, torchvision 0.22.1, transformers 4.52.3, optimum 1.27.0, onnxruntime 1.32.0, huggingface-hub 0.36.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage (este) | no disponible | no disponible | OCR de formulas a LaTeX, ONNX cacheado, 76,22 MB | MIT | ONNX, CPU via Pix2Text |
| strangelab/pix2text-mfr-1.5-onnx-cache (FP32) | no disponible | no disponible | Misma tarea, paquete de referencia de 119,83 MB | MIT | ONNX, CPU via Pix2Text |
| breezedeus/pix2text-mfr-1.5 (modelo base) | no disponible | no disponible | Misma tarea, pesos originales para transformers | MIT | safetensors / transformers |

No se dispone de datos de benchmarks comparativos frente a otros sistemas de OCR de fórmulas (por ejemplo, modelos especializados de LaTeX-OCR de otros autores) en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: solo transcribe fórmulas a LaTeX; no debe emplearse para texto general, razonamiento ni tareas de visión fuera de su dominio.
- Validación limitada: la equivalencia con el paquete FP32 se comprobó en 12 ejemplos, 32 recortes de UniMER-Test y 94 fórmulas de cuatro páginas; la precisión en otros documentos no se ha medido.
- Sin mediciones en GPU: el comportamiento y el consumo de memoria en GPU no están documentados.
- Sin mediciones de memoria en tiempo de ejecución: el autor indica que el uso de memoria en ejecución no se ha medido.
- Riesgo de error en fórmulas complejas o imágenes de baja calidad: no hay datos publicados sobre tasas de error por tipo de fórmula, por lo que conviene validar la salida en producción.
- Sesgos: no documentados; al ser un OCR de fórmulas, el riesgo principal es de exactitud de transcripción, no de sesgo social, aunque el modelo base podría reflejar la distribución de su dataset de entrenamiento.
- Idiomas: no disponibles; la salida es LaTeX, pero no se documenta el soporte de anotaciones o texto natural dentro de las fórmulas.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el aviso de copyright y verificar la licencia del modelo base breezedeus/pix2text-mfr-1.5, también MIT según la model card.
- Dependencia del ecosistema Pix2Text: el uso previsto requiere instalar Pix2Text y sus dependencias (cnstd, cnocr, onnxruntime), lo que añade superficie de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage
- Modelo base: https://huggingface.co/breezedeus/pix2text-mfr-1.5
- Paquete FP32 cacheado de referencia: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache
- Repositorio de Pix2Text: https://github.com/breezedeus/Pix2Text
- Dataset UniMER-Test: https://huggingface.co/datasets/wanderkid/UniMER_Dataset
- Imagen de ejemplo usada en la model card: https://raw.githubusercontent.com/breezedeus/Pix2Text/f52e671247c14a29aa59b44e99849e00aee984cd/docs/examples/hw-formula1.png
