# strangelab/Waraqa-Arabic-Book-OCR-Compact-ONNX

## Resumen

Waraqa Arabic Book OCR Compact ONNX es una variante optimizada del paquete de modelos Waraqa de iEasyBooks, publicada por Strange Lab, que convierte libros PDF árabes escaneados en texto, Markdown y EPUB ejecutando todo el pipeline en CPU mediante ONNX Runtime. El cambio principal afecta al modelo de layout de pagina: 222 tensores FP32 de al menos 4.096 bytes se almacenan en FP16 (con nodos Cast que restauran FP32 para el calculo), lo que reduce el fichero `book/layout.onnx` de 171.773.250 a 86.313.195 bytes. El resto de ficheros (lector de lineas, configuracion) coincide con la revision upstream.

El resultado es un paquete de 138,66 MB en modo por defecto frente a los 224,12 MB del original, y de 128,83 MB en modo INT8 frente a 214,29 MB, sin reentrenamiento. Segun el autor, en 63 paginas de prueba el texto generado es identico byte a byte al de upstream (62.636 caracteres, 0 ediciones), y en modo INT8 las 23 paginas del cuadernillo tambien coinciden. Es relevante porque permite desplegar OCR de libros arabes en maquinas sin GPU con una huella de disco un 38 % menor y sin cambiar la salida de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos etapas sobre ONNX: modelo de layout de pagina (`book/layout.onnx`) y lector de lineas; arquitectura interna de red no disponible |
| Parametros totales | No disponible (repo de 0,2 GB; el layout en FP16 ocupa 86.313.195 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision image-to-text, no LLM) |
| Tipos de cuantizacion | FP16 para almacenamiento de pesos del layout (computo en FP32 via Cast); modo opcional v1-int8 para el lector de lineas |
| Idiomas soportados | Arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (6 ficheros ONNX seleccionados mas configuracion) |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo nuevo: es una conversion de precision del modelo de layout del proyecto Waraqa 0.1.2. Concretamente, Strange Lab convirtio 222 tensores FP32 de tamano igual o superior a 4.096 bytes en `book/layout.onnx` a almacenamiento FP16 e inserto nodos Cast de ONNX para devolver FP32 antes de las operaciones, de modo que el calculo numerico se mantiene en precision completa. Los otros seis ficheros ONNX y la configuracion son identicos a la revision upstream `e4832897906b6de6fdbe4245653031ddc70ede33` de `ieasybooks-org/waraqa`.

El pipeline completo (segmentacion de pagina, orden de lectura y exportacion de texto) se orquesta con la CLI `waraqa==0.1.2`, que descarga los modelos desde el repositorio configurado en la variable de entorno `WARAQA_HUB_REPO`. No hay datos publicados sobre el dataset de entrenamiento original, el numero de tokens, ni sobre si hubo ajuste por RLHF o DPO; el modelo base es de vision para lectura de lineas y analisis de layout, no un modelo de lenguaje.

## Capacidades

- Conversion de libros PDF arabes escaneados a texto plano, Markdown y EPUB.
- Segmentacion de pagina y analisis de layout documental (deteccion de regiones de texto e imagen).
- Orden de lectura de paginas de libro arabe.
- Exportacion de texto por pagina, con salida en Markdown, `.txt` y JSON Lines.
- Recorte y exportacion de imagenes detectadas en la pagina (27 imagenes en la prueba del autor).
- Ejecucion en CPU con ONNX Runtime, sin GPU.
- Modo opcional `v1-int8` para el lector de lineas, que reduce aun mas el peso descargado.
- Procesado selectivo de paginas mediante `--pages` y `--page`.
- Idiomas: arabe como idioma principal del OCR y etiquetado tambien en ingles.
- No dispone de generacion de texto libre, tool calling, razonamiento multi-paso ni capacidades de agente: es un modelo de image-to-text especializado.

## Casos de uso

- Digitalizacion de patrimonio bibliografico arabe: convertir escaneos de libros antiguos (coleccion Turath, manuscritos impresos) a Markdown y EPUB para su publicacion en bibliotecas digitales, aprovechando que el pipeline corre en CPU y no requiere infraestructura GPU.
- Servicio de OCR autoalojado en servidores modestos: al ocupar 138,66 MB en disco y ejecutarse con ONNX Runtime, cabe en contenedores pequenos y en maquinas virtuales sin acelerador; util para instituciones que no pueden enviar documentos a APIs externas.
- Procesamiento por lotes en pipelines de digitalizacion: la CLI permite pasar rangos de paginas (`--pages 4-7`) y automatizar la conversion de cientos de PDFs en scripts, con salida JSON Lines para indexar en un buscador o en un sistema RAG.
- Extraccion de texto para busqueda y recuperacion: el texto por pagina en JSON Lines se puede ingestar en Elasticsearch u OpenSearch para habilitar busqueda full-text sobre fondos arabes previamente solo en imagen.
- Preservacion con imagenes incrustadas: el pipeline exporta recortes de las regiones de imagen de la pagina, lo que permite reconstruir ediciones con figuras; el autor advierte que para reproduccion exacta de imagenes conviene el layout original, ya que 2 de 27 recortes difirieron en 1 pixel.
- Evaluacion comparativa de calidad OCR: al mantener el texto identico a upstream en las 63 paginas probadas, sirve como sustituto directo en pruebas A/B de pipelines existentes sin recalibrar expectativas de salida.
- Despliegue en entornos con cuota de descarga limitada: la reduccion de 224,12 MB a 138,66 MB (y de 214,29 MB a 128,83 MB en INT8) facilita instalaciones en redes lentas o repositorios espejo internos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente). Prueba sobre un cuadernillo arabe de 23 paginas y 40 paginas de Misraj-DocOCR con Waraqa 0.1.2; el modo INT8 solo se evaluo en el cuadernillo.

| Metrica | Upstream | Compacto |
|---|---|---|
| Peso por defecto (bytes) | 224.123.345 | 138.663.290 |
| Peso con lector INT8 (bytes) | 214.291.245 | 128.831.190 |
| Paginas con texto identico (de 63, lector por defecto) | 63 | 63 |
| Caracteres de texto sin cambios en 63 paginas | 62.636 | 62.636 |
| Ediciones de caracteres frente a upstream | 0 | 0 |
| Paginas con texto identico en modo INT8 (de 23) | 23 | 23 |
| Imagenes exportadas identicas (de 27) | 25 | 25 |
| Mayor diferencia de frontera de recorte | 1 px | 1 px |
| Segundos medios por 4 paginas (CPU, 2 ejecuciones) | 4,92 | 4,97 |

El autor indica explicitamente que no midio ventaja de velocidad ni de memoria, y que el tiempo de instalacion queda excluido. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: es el modo previsto; el pipeline usa ONNX Runtime y no necesita GPU.
- VRAM: no aplica en el modo CPU; no se han publicado requisitos de VRAM para una hipotetica ejecucion en GPU.
- Huella en disco: 138,66 MB en modo por defecto y 128,83 MB en modo INT8, contando los seis ficheros ONNX seleccionados una sola vez mas un fichero de configuracion pequeno. El autor advierte de que una instalacion existente puede cachear dos copias de los pesos compartidos entre repositorios.
- GPU recomendadas: no disponible (no se documenta soporte ni rendimiento en GPU).
- Cabe en GPU consumer: no disponible; el caso de uso declarado es CPU.
- Opciones de despliegue: CLI `waraqa==0.1.2` con la variable `WARAQA_HUB_REPO=strangelab/Waraqa-Arabic-Book-OCR-Compact-ONNX`; ONNX Runtime como motor; el lector de lineas tambien puede usarse por separado desde `ieasybooks-org/waraqa` para texto ya recortado.
- Latencia y throughput: 4,92 s (upstream) y 4,97 s (compacto) de media por cada 4 paginas en dos ejecuciones en CPU sobre un Mac de prueba; no se publica throughput agregado ni latencia por pagina individual.

## Comparativa con modelos similares

| Modelo | Tipo | Peso en disco | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| strangelab/Waraqa-Arabic-Book-OCR-Compact-ONNX | OCR de libros arabes, ONNX, CPU | 138,66 MB (128,83 MB con INT8) | No aplica (image-to-text) | Apache 2.0 | Layout en FP16; texto identico a upstream en 63 paginas |
| ieasybooks-org/waraqa (upstream) | OCR de libros arabes, ONNX, CPU | 224,12 MB (214,29 MB con INT8) | No aplica (image-to-text) | Apache 2.0 | Referencia oficial; layout en FP32 |
| Misraj-DocOCR | Conjunto de datos de OCR de documentos arabes | No disponible | No disponible | No disponible | Usado como parte del conjunto de evaluacion, no es un modelo comparable directo |

No se dispone de datos publicados de otros modelos de OCR arabe comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los errores de OCR pueden persistir en ambas versiones; el autor recomienda verificar citas importantes, figuras y signos diacriticos (vocales) contra la pagina original.
- Para reproduccion exacta de imagenes conviene usar el layout original: 2 de 27 recortes exportados difirieron en 1 pixel y las puntuaciones de confianza tambien cambiaron.
- El modo INT8 puede alterar las palabras reconocidas; en la prueba del autor coincidio en 23 de 23 paginas del cuadernillo, pero el aviso del propio autor es explicito.
- Alcance de la evaluacion limitado: 23 paginas de un cuadernillo arabe y 40 paginas de Misraj-DocOCR; no hay garantia de comportamiento identico en otros dominios, tipografias o calidades de escaneo.
- No se midio ventaja de velocidad ni de memoria; el beneficio es de tamano de descarga y disco.
- Posible duplicacion de pesos en cache entre repositorios si ya hay una instalacion de Waraqa.
- No es un modelo de lenguaje: no genera texto libre, no soporta tool calling ni agentes.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar LICENSE y NOTICE del proyecto; el modelo deriva de iEasyBooks y los contribuidores de Waraqa.
- No se documentan sesgos especificos ni limites de longitud de contexto (no aplica a un modelo image-to-text).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Waraqa-Arabic-Book-OCR-Compact-ONNX
- Modelo base (lector original): https://huggingface.co/ieasybooks-org/waraqa
- Revision upstream referenciada: https://huggingface.co/ieasybooks-org/waraqa/tree/e4832897906b6de6fdbe4245653031ddc70ede33
- Paquete PyPI Waraqa 0.1.2: https://pypi.org/project/waraqa/0.1.2/
- Ejemplo publico (issue 10 de iEasyBooks/Waraqa): https://github.com/ieasybooks/waraqa/issues/10
- Conjunto de datos Misraj-DocOCR: https://huggingface.co/datasets/Misraj/Misraj-DocOCR/tree/46fa01beac2c8d912434e8c9144a1aa7ec9d6132
