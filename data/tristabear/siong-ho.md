# tristabear/siong-ho

## Resumen

`tristabear/siong-ho` es un paquete de modelos Core ML para iOS que da soporte a la aplicación 上好 siōng-hó, una app de iPhone que genera subtítulos en mandarín de Taiwán con marcas de tiempo por carácter. El repositorio no contiene un modelo único, sino tres conversiones a Core ML de modelos ya existentes: un modelo de alineación forzada CTC basado en wav2vec2, un modelo de segmentación de palabras basado en BERT y un etiquetador de categorías gramaticales también basado en BERT.

La relevancia de este paquete es de despliegue, no de investigación: demuestra cómo llevar un pipeline completo de subtitulado (alineación temporal, segmentación y puntuación de cortes de línea) a ejecución local en un iPhone sin servidor, con paridad de salida verificada frente al pipeline original en PyTorch. El repositorio ocupa 1,7 GB y está publicado bajo GPL-3.0, con una parte del contenido bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres modelos: wav2vec2-large-xlsr-53 (alineación forzada CTC) + BERT-base-chinese (segmentación de palabras) + BERT-base-chinese (POS tagging), convertidos a Core ML |
| Parametros totales | No disponible (no se indica el recuento; los modelos originales son wav2vec2-large y BERT-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo BERT subyacente; no se especifica en la información) |
| Tipos de cuantizacion | float32 para el modelo de alineación; float16 para los modelos de segmentación y POS |
| Idiomas soportados | Chino (zh), en concreto mandarín de Taiwán |
| Licencia | GPL-3.0 para el paquete y los modelos CKIP; Apache-2.0 para el modelo de alineación |
| Formato de pesos | Core ML (.mlpackage) |
| Tamano del repositorio | 1,7 GB |
| Plataforma objetivo | iOS (Core ML, ejecución en CPU del dispositivo) |

## Arquitectura y entrenamiento

El paquete agrupa tres modelos preentrenados convertidos con `coremltools`, sin reentrenamiento ni ajuste fino. El primero es `jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn`, un modelo wav2vec2 de gran tamaño preentrenado en XLSR-53 y ajustado para reconocimiento de voz en chino, que aquí se usa para alineación forzada CTC: asignar una marca temporal a cada carácter del texto frente al audio. Los otros dos son `ckiplab/bert-base-chinese-ws` (segmentación de palabras) y `ckiplab/bert-base-chinese-pos` (etiquetado de categorías gramaticales), ambos BERT-base en chino de CKIP Lab (Academia Sinica), usados para evitar que un salto de línea parta una palabra y para elegir puntos de corte naturales.

La conversión se realizó a partir de revisiones concretas de los repositorios originales (`99ccb2737b`, `60c22ced1c` y `c3f173670d`), y el repositorio incluye scripts de conversión y de comparación (`tools/parity/convert_models.py` y `tools/parity/compare.py`) para verificar la paridad de salida. Según la model card, en un iPhone 17 Pro Max ejecutando en CPU, una grabación de dos minutos produjo marcas de tiempo y saltos de línea idénticos al pipeline original en Python. El paquete incluye además ficheros de vocabulario y etiquetas (`align-vocab.json`, `ckip-vocab.txt`, `ws-meta.json`, `pos-meta.json`) y un `v1/manifest.json` con tamaños y hashes SHA-256 que la app comprueba tras la descarga.

## Capacidades

- Alineación forzada CTC: asigna tiempos por carácter a una transcripción dada frente a audio en mandarín.
- Segmentación de palabras en chino: identifica límites de palabra para evitar cortes incorrectos.
- Etiquetado de categorías gramaticales (POS): permite seleccionar puntos de corte de línea naturales.
- Generación de subtítulos con marcas de tiempo por carácter (combinando los tres modelos).
- Ejecución completamente local en iPhone, sin servidor ni conexión permanente.
- Verificación de integridad de los ficheros descargados mediante SHA-256.
- No es un modelo generativo: no produce texto libre, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Subtitulado automático en apps de vídeo para iOS: el pipeline alinea una transcripción con el audio y produce tiempos por carácter, lo que permite resaltado tipo karaoke o subtítulos sincronizados con precisión de carácter.
- Segmentación de líneas de subtítulo: los modelos BERT de segmentación y POS permiten dividir el texto en líneas sin partir palabras y en puntos gramaticalmente naturales, útil para subtítulos legibles en pantallas pequeñas.
- Procesamiento offline en dispositivos: al ejecutarse en Core ML sobre la CPU del iPhone, encaja en apps que deben funcionar sin red, por privacidad o en entornos sin conectividad.
- Herramientas de edición de vídeo en móvil: integración en editores que necesitan generar o corregir subtítulos localmente antes de exportar.
- Transcripción alineada para búsqueda y navegación: los timestamps por carácter permiten indexar y saltar a fragmentos concretos dentro de grabaciones en mandarín.
- Evaluación de pipelines de conversión Core ML: los scripts de paridad del repositorio sirven como referencia para validar conversiones de modelos PyTorch a Core ML en proyectos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de rendimiento reportada es cualitativa: paridad de salida idéntica al pipeline original en Python para una grabación de dos minutos en un iPhone 17 Pro Max ejecutando en CPU.

## Requisitos de hardware

- VRAM: no aplica; el despliegue es en dispositivo iOS con Core ML, no en GPU de servidor.
- GPU recomendadas: no aplica para el caso de uso previsto (iPhone). No se documenta ejecución en GPU de escritorio.
- Cabe en consumer GPU: no disponible; no se proporcionan datos de despliegue fuera de iOS.
- Opciones de despliegue: Core ML en iOS (formato `.mlpackage`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles; solo se indica que una grabación de dos minutos se procesó con salida idéntica en un iPhone 17 Pro Max en CPU, sin cifras de tiempo.

## Comparativa con modelos similares

No disponible. El paquete es una conversión a Core ML de modelos concretos y no se ofrecen comparativas con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0 para el paquete y los modelos CKIP: impone obligaciones de copyleft que pueden afectar a su integración en productos propietarios; el modelo de alineación es Apache-2.0.
- Solo soporta chino (mandarín de Taiwán); no hay soporte multilingüe documentado.
- No es un modelo generativo: no sirve para generación de texto, código, razonamiento ni agentes.
- Depende de una transcripción previa para la alineación forzada; no transcribe audio por sí solo en este paquete.
- Formato exclusivo Core ML/iOS: no es directamente utilizable en servidores Linux ni en pipelines Python sin reconvertir.
- Riesgo de alucinación: no aplica en el sentido habitual, pero la alineación puede degradarse con audio ruidoso o transcripciones incorrectas (no se documentan tasas de error).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema y soporte limitados.
- El tamaño del repositorio (1,7 GB) implica descargas considerables para apps móviles.

## Enlaces

- Hugging Face: https://huggingface.co/tristabear/siong-ho
- Repositorio GitHub: https://github.com/tristabear/siong-ho
- Modelo original de alineación: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn
- Modelo original de segmentación: https://huggingface.co/ckiplab/bert-base-chinese-ws
- Modelo original de POS: https://huggingface.co/ckiplab/bert-base-chinese-pos
- CKIP Transformers: https://github.com/ckiplab/ckip-transformers
- Licencia GPL-3.0: https://huggingface.co/tristabear/siong-ho/blob/main/LICENSE-GPL-3.0.txt
- Licencia Apache-2.0: https://huggingface.co/tristabear/siong-ho/blob/main/LICENSE-Apache-2.0.txt
