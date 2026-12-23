# strangelab/Waraqa-Arabic-Book-OCR-Compact-ONNX

## Resumen

Waraqa Arabic Book OCR Compact ONNX es una variante optimizada del paquete de OCR documental Waraqa, publicada por el usuario strangelab y derivada del modelo base `ieasybooks-org/waraqa`. Su objetivo es convertir libros árabes escaneados en PDF a texto, Markdown o EPUB ejecutándose íntegramente en CPU mediante ONNX Runtime, sin necesidad de GPU. La aportación principal es sustituir el modelo de análisis de maquetación de página por una versión más pequeña: el conjunto de pesos por defecto pasa de 224,12 MB a 138,66 MB, y en modo INT8 de 214,29 MB a 128,83 MB.

El modelo mantiene el lector de líneas original (no se modifica) y solo reduce el modelo de layout, de modo que el texto extraído coincide con el flujo upstream en 380 de 383 páginas evaluadas. Está orientado a digitalización de patrimonio bibliográfico árabe (colección Turath) y a pipelines de OCR de bajo coste en servidores sin aceleración gráfica. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos etapas: modelo de análisis de maquetación de página (reducido) y lector de líneas de texto, exportados a ONNX |
| Parametros totales | No disponible (el autor reporta tamaños en bytes, no número de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 por defecto (138,66 MB) e INT8 opcional (128,83 MB) para el lector de líneas |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecución con ONNX Runtime; seis archivos ONNX seleccionados) |

## Arquitectura y entrenamiento

El sistema es un pipeline de OCR documental compuesto por dos modelos ONNX: un modelo de layout que detecta y recorta regiones de la página (bloques de texto, tablas, etc.) y un lector de líneas que transcribe cada recorte a texto. Esta variante compacta reduce únicamente el modelo de layout, manteniendo intacto el lector de líneas del proyecto upstream `ieasybooks-org/waraqa`. El paquete incluye seis archivos ONNX, de los cuales cinco son compartidos entre los modos por defecto e INT8, más un pequeño archivo de configuración.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El modelo base pertenece a ieasybooks y está asociado a la colección Turath de libros árabes digitalizados. La innovación técnica de esta variante es exclusivamente de empaquetado y compresión: reduce el tamaño de descarga y de caché en disco sin alterar el lector, con una penalización mínima en tiempo de ejecución (4,92 s upstream frente a 4,97 s en la versión compacta para cuatro páginas, dos ejecuciones en CPU).

## Capacidades

- Conversión de PDF escaneados en árabe a texto plano, Markdown y EPUB.
- Análisis de maquetación de página: detección y recorte de bloques de texto y tablas.
- OCR de líneas de texto árabe impreso, con soporte secundario de inglés.
- Ejecución completa en CPU mediante ONNX Runtime, sin dependencia de GPU.
- Procesamiento por rangos de páginas (`--pages`) para extracción parcial.
- Salida estructurada en JSON Lines además de Markdown y texto.
- Modo de cuantización INT8 seleccionable mediante la opción `--version v1-int8`.
- Integración con la herramienta de línea de comandos `waraqa` (versión 0.1.2) mediante la variable de entorno `WARAQA_HUB_REPO`.

## Casos de uso

- Digitalización masiva de libros árabes escaneados: el pipeline convierte lotes de PDF a Markdown o EPUB en servidores CPU, lo que reduce el coste frente a soluciones que requieren GPU y permite procesar colecciones completas de bibliotecas digitales.
- Extracción de texto para motores de búsqueda y archivos digitales: la salida JSON Lines con registros por página facilita la indexación posterior en sistemas de recuperación documental.
- Publicación de ediciones electrónicas: la generación directa de EPUB a partir del PDF escaneado permite producir versiones reflowables de libros árabes de dominio público.
- Pipelines de bajo consumo en entornos sin GPU: al ejecutarse con ONNX Runtime en CPU y ocupar 138,66 MB de pesos, encaja en contenedores pequeños o máquinas virtuales modestas.
- Procesamiento por lotes en CI/CD documental: la interfaz de línea de comandos con selección de páginas permite automatizar la conversión de anexos PDF dentro de flujos de ingestión.
- Verificación y comparación de versiones de OCR: el repositorio incluye un archivo `benchmark.json` y comandos para comparar la salida de la versión compacta con la upstream mediante `cmp`, útil para validar actualizaciones del pipeline.
- Extracción de tablas con revisión humana: en documentos con tablas numéricas, el modelo sirve como primera pasada de transcripción, aunque requiere comprobación manual de las cifras.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Pesos upstream por defecto (bytes) | 224.123.345 |
| Pesos compactos por defecto (bytes) | 138.663.290 |
| Pesos compactos con lector INT8 (bytes) | 128.831.190 |
| Pesos upstream con lector INT8 (bytes) | 214.291.245 |
| Paginas con texto identico al upstream (de 63) | 63 |
| Caracteres de texto sin cambios en 63 paginas | 62.636 |
| Ediciones de caracteres respecto al upstream (63 paginas) | 0 |
| Paginas con texto identico en modo INT8 (de 23) | 23 |
| Imagenes exportadas identicas (de 27, lector por defecto) | 25 |
| Mayor diferencia de frontera de recorte (27 imagenes, pixeles) | 1 |
| Segundos medios por cuatro paginas, upstream (dos ejecuciones CPU) | 4,92 |
| Segundos medios por cuatro paginas, compacto (dos ejecuciones CPU) | 4,97 |
| Paginas con texto identico en 320 paginas adicionales de Misraj-DocOCR | 317 |
| Registros JSON Lines identicos (de 320) | 316 |
| Paginas con orden de digitos alterado (de 320) | 1 |
| Imagenes exportadas identicas byte a byte (de 184) | 171 |
| Ediciones de caracteres upstream frente a Markdown normalizado | 110.139 |
| Ediciones de caracteres compacto frente a Markdown normalizado | 110.168 |
| Caracteres de referencia normalizados | 467.389 |

En conjunto, el texto de página coincide con upstream en 380 de 383 páginas evaluadas (63 del cuadernillo de 23 páginas más 320 páginas adicionales de Misraj-DocOCR). El autor indica que no midió ventajas de velocidad ni de memoria.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no se requiere GPU. No se documenta soporte ni rendimiento en GPU.
- Ejecución en hardware de consumo: sí, en cualquier CPU moderna; el tamaño del repositorio es de 0,2 GB y los pesos por defecto suman 138,66 MB.
- Despliegue: el paquete `waraqa` 0.1.2 vía pip, con ONNX Runtime como motor de inferencia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de pipeline.
- Latencia: 4,92 s (upstream) y 4,97 s (compacto) de media por cada cuatro páginas, con dos ejecuciones en un Mac de prueba, excluyendo el tiempo de instalación.
- Memoria: no se publican mediciones de consumo de RAM.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| strangelab/Waraqa-Arabic-Book-OCR-Compact-ONNX | OCR documental árabe, ONNX, CPU | 138,66 MB (por defecto) / 128,83 MB (INT8) | No disponible | Apache 2.0 | Layout reducido, lector original |
| ieasybooks-org/waraqa (upstream) | OCR documental árabe, ONNX, CPU | 224,12 MB (por defecto) / 214,29 MB (INT8) | No disponible | Apache 2.0 | Referencia oficial del pipeline |
| Otros modelos OCR árabe | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

La única alternativa directamente comparable documentada es el modelo upstream del que deriva esta variante. El autor no aporta comparaciones con otros sistemas de OCR árabe.

## Limitaciones y advertencias

- El cambio de una sola frontera de recorte (hasta 1 píxel) puede alterar el orden de los dígitos entre celdas de tabla; el autor recomienda reproducir tablas con el layout original y verificar las cifras importantes contra el escaneo.
- En las 320 páginas adicionales de Misraj-DocOCR se detectaron 3 páginas con texto distinto al upstream, 4 registros JSON Lines distintos y 1 página con orden de dígitos alterado.
- El modo INT8 puede cambiar las palabras del texto extraído respecto al modo por defecto; solo se validó la equivalencia INT8 en el cuadernillo de 23 páginas.
- La evaluación de equivalencia se limita a 383 páginas; no hay garantía de comportamiento idéntico en otros dominios documentales.
- El modelo está orientado a árabe e inglés; no se documenta soporte para otras lenguas.
- Riesgo de alucinación y errores de transcripción inherente a todo sistema OCR, especialmente en escaneos de baja calidad; no se publican tasas de error por carácter.
- Una instalación existente puede almacenar dos copias de los pesos compartidos en caché entre repositorios, duplicando el espacio en disco.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud del texto generado.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/strangelab/Waraqa-Arabic-Book-OCR-Compact-ONNX
- Modelo base: https://huggingface.co/ieasybooks-org/waraqa
- Paquete Waraqa 0.1.2 en PyPI: https://pypi.org/project/waraqa/0.1.2/
- Cuadernillo de ejemplo (issue del proyecto): https://github.com/ieasybooks/waraqa/issues/10
- Dataset Misraj-DocOCR: https://huggingface.co/datasets/Misraj/Misraj-DocOCR/tree/46fa01beac2c8d912434e8c9144a1aa7ec9d6132
- Archivo de mediciones: benchmark.json (incluido en el repositorio de Hugging Face)
