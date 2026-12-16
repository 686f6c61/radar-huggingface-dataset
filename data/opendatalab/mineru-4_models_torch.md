# opendatalab/MinerU-4_models_torch

## Resumen

MinerU-4_models_torch es un paquete de modelos auxiliares publicado por opendatalab para el pipeline de parseo de documentos de MinerU 4 con backend PyTorch. No es un modelo generativo unico, sino un conjunto de pesos especializados que cubren deteccion de layout de pagina, OCR de texto, deteccion de texto en sellos, reconocimiento de formulas matematicas y clasificacion y reconstruccion de estructura de tablas. El repositorio ocupa 1,1 GB y se publica bajo licencia Apache 2.0.

El paquete corresponde al nivel de uso "Basic" de MinerU: el nivel "Standard" anade por separado un modelo vision-lenguaje para tareas adicionales. La relevancia practica esta en que permite ejecutar un pipeline completo de extraccion de contenido estructurado desde PDF e imagenes (texto, formulas, tablas) sin depender de APIs externas, combinando pesos en formato safetensors y PyTorch con tres modelos de tablas en ONNX Runtime.

La informacion disponible no incluye datos sobre arquitectura interna de cada submodelo, numero de parametros, contexto ni idiomas soportados mas alla de los nombres de los pesos, que apuntan a modelos PaddleOCR y PP-* de PaddlePaddle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de submodelos: deteccion de layout, deteccion y reconocimiento de texto, reconocimiento de formulas, clasificacion y estructura de tablas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los nombres de pesos indican variantes `ch_` de PaddleOCR, lo que sugiere chino, pero no se detalla) |
| Licencia | Apache 2.0 (los modelos originales conservan sus licencias y atribucion) |
| Formato de pesos | safetensors (layout, OCR), .pth (sello, formulas), ONNX (tablas) |

## Arquitectura y entrenamiento

El repositorio agrupa pesos de cinco tareas distintas. El analisis de layout usa PP-DocLayoutV2 en safetensors. La deteccion y el reconocimiento de texto usan PP-OCRv6 Tiny Det y PP-OCRv6 Small Rec, tambien en safetensors. La deteccion de texto en sellos emplea PP-OCRv4 en formato .pth, reutilizando el reconocedor de texto anterior para leer las regiones detectadas. El reconocimiento de formulas usa PP-FormulaNet plus-M en .pth. Por ultimo, las tablas se resuelven con tres modelos ONNX: PP-LCNet_x1_0_table_cls para clasificacion, unet.onnx para tablas con bordes y slanet-plus.onnx para estructura de tablas sin bordes.

MinerU carga los pesos de layout, OCR y formulas con PyTorch, mientras que los tres modelos de tablas se ejecutan con ONNX Runtime y son identicos byte a byte a las copias del paquete ONNX. No se proporcionan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo ajuste por RLHF o DPO. La unica innovacion documentada es una correccion en slanet-plus.onnx (2026-11-23) que renombra 16 entradas del cuerpo `Loop` de ONNX para que tengan nombres unicos, manteniendo salidas identicas byte a byte en ocho entradas de prueba.

## Capacidades

- Analisis de layout de pagina para documentos PDF e imagenes (PP-DocLayoutV2).
- Deteccion y reconocimiento de texto OCR (PP-OCRv6 Tiny Det y Small Rec).
- Deteccion de texto en sellos (PP-OCRv4) con reconocimiento posterior.
- Reconocimiento de formulas matematicas (PP-FormulaNet plus-M).
- Clasificacion de tablas (PP-LCNet_x1_0_table_cls).
- Reconstruccion de estructura de tablas con bordes (unet.onnx) y sin bordes (slanet-plus.onnx).
- Ejecucion hibrida: PyTorch para layout, OCR y formulas; ONNX Runtime para tablas.
- No se documentan capacidades de generacion de texto, tool calling, razonamiento multi-paso ni agentes.

## Casos de uso

- Digitalizacion de documentos escaneados: el pipeline aplica PP-DocLayoutV2 para segmentar la pagina y PP-OCRv6 para extraer el texto, lo que permite convertir lotes de PDF en texto estructurado sin servicios externos.
- Extraccion de tablas financieras: slanet-plus.onnx reconstruye la estructura de tablas sin bordes y unet.onnx las tablas con bordes, facilitando la conversion a CSV o JSON para analisis posterior.
- Procesamiento de articulos cientificos: PP-FormulaNet plus-M reconoce formulas matematicas y las integra en el texto extraido, util para indexar literatura tecnica.
- Verificacion de documentos oficiales con sellos: PP-OCRv4 detecta las regiones de sello y el reconocedor de texto las transcribe, lo que ayuda a validar autenticidad o extraer datos de sellos.
- Construccion de pipelines RAG sobre PDF: el paquete permite generar bloques de texto, tablas y formulas con estructura, que luego se indexan para busqueda semantica.
- Automatizacion de archivo documental: al ejecutarse en local con PyTorch y ONNX Runtime, permite procesar documentos sensibles sin enviar datos a terceros.
- Clasificacion previa de tablas: PP-LCNet_x1_0_table_cls identifica si una region es una tabla antes de aplicar el modelo de estructura adecuado, reduciendo errores de parseo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma desglosada; el repositorio completo ocupa 1,1 GB, por lo que la inferencia en CPU es viable para los submodelos individuales.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible; por el tamano del paquete es probable que si en GPUs consumer con suficiente VRAM, pero no se confirma.
- Opciones de despliegue: MinerU 4 con backend `torch` (configurando `model.small_backend` a `torch`), descarga y verificacion mediante `mineru-kit models download` y `mineru-kit models verify`; los modelos de tablas usan ONNX Runtime.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni tasas de alucinacion; al ser modelos discriminativos de OCR y estructura, el riesgo principal es de errores de reconocimiento, no de generacion.
- Los nombres de pesos indican variantes `ch_` de PaddleOCR, lo que sugiere un enfoque principal en chino; no se confirma el soporte multilingue.
- Los modelos originales conservan sus propias licencias y atribucion, por lo que conviene revisarlas antes de uso comercial aunque el paquete se publique como Apache 2.0.
- El nivel "Standard" de MinerU requiere un modelo vision-lenguaje adicional seleccionado por separado; este paquete solo cubre el nivel "Basic".
- Los modelos de tablas dependen de ONNX Runtime, lo que anade una dependencia de despliegue distinta a la de PyTorch.
- No se proporcionan datos de contexto, parametros ni benchmarks, lo que dificulta estimar calidad y coste computacional sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/opendatalab/MinerU-4_models_torch
- ModelScope: https://modelscope.cn/models/OpenDataLab/MinerU-4_models_torch
- Configuracion de modelos de MinerU: https://opendatalab.github.io/MinerU/usage/model_source/
- Issue original de SLANet Plus: https://github.com/opendatalab/PDF-Extract-Kit/issues/238
