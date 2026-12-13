# singletonstudio/RealESRGAN-General-x4v3-CoreML

## Resumen

RealESRGAN-General-x4v3-CoreML es una conversión a Core ML del modelo de superresolución realesr-general-x4v3, perteneciente al proyecto Real-ESRGAN de Xintao Wang y colaboradores (ICCVW 2021). El artefacto lo publica el usuario singletonstudio y su propósito es ejecutar superresolución x4 de imágenes y fotogramas de vídeo del mundo real directamente en dispositivos Apple, aprovechando el runtime Core ML (ML Program) en iOS 17 o superior.

La arquitectura subyacente es SRVGGNetCompact, una red convolucional compacta de aproximadamente 1,2 millones de parámetros, lo que la hace extremadamente ligera en comparación con los modelos de difusión o los transformers de superresolución. El modelo no genera texto ni procesa lenguaje: es un modelo puramente de visión, de tipo image-to-image, que recibe un tensor RGB normalizado y devuelve una versión ampliada cuatro veces.

Su relevancia radica en la combinación de tamaño reducido, licencia permisiva BSD 3-Clause y empaquetado nativo para el ecosistema Apple. Al estar convertido sin reentrenamiento y con pesos en fp16, es un candidato directo para integrarse en aplicaciones iOS que necesiten mejorar capturas de cámara, miniaturas o frames de vídeo en local, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (red convolucional compacta, familia Real-ESRGAN) |
| Parametros totales | aproximadamente 1,2 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | fp16 (ML Program); no se documentan otras variantes |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | BSD 3-Clause |
| Formato de pesos | `.mlpackage` (Core ML ML Program) |

Otros datos técnicos: entrada `image` de tipo float32 MultiArray en formato RGB NCHW con forma 1×3×256×256 y rango 0…1; salida `output` de tipo float32 MultiArray RGB NCHW con forma 1×3×1024×1024, recortada al rango 0…1. El tamaño de tesela es fijo en 256 píxeles.

## Arquitectura y entrenamiento

El modelo original realesr-general-x4v3 emplea SRVGGNetCompact, una variante de la familia VGG compacta diseñada para superresolución eficiente. Frente a arquitecturas más pesadas como RRDB (usada en Real-ESRGAN x4plus), SRVGGNetCompact reduce drásticamente el número de parámetros (en torno a 1,2 millones) manteniendo una calidad razonable en imágenes reales degradadas. El entrenamiento original de Real-ESRGAN se basa en datos sintéticos puros que simulan degradaciones del mundo real (ruido, desenfoque, compresión JPEG, reescalado), lo que permite al modelo generalizar mejor que los modelos entrenados solo con pares bicúbicos.

La conversión a Core ML se realizó con coremltools desde PyTorch sin reentrenamiento, en formato ML Program con precisión fp16 y compatibilidad declarada con iOS 17 o superior. La salida se recorta al rango 0…1. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento (no aplica), la composición exacta del dataset sintético ni si hubo etapas de ajuste fino adicionales; esos datos pertenecen al proyecto original y no se reproducen en esta ficha.

## Capacidades

- Superresolución x4 de imágenes RGB del mundo real: amplía una entrada de 256×256 a 1024×1024.
- Procesamiento de fotogramas de vídeo: al trabajar por teselas de 256×256, puede aplicarse frame a frame con solapamiento y posterior ensamblado.
- Eliminación parcial de degradaciones típicas (ruido, desenfoque suave, artefactos de compresión) gracias al entrenamiento con datos sintéticos del proyecto original.
- Ejecución local en dispositivos Apple mediante Core ML, sin necesidad de conexión a red.
- Inferencia en fp16, adecuada para GPUs y Neural Engine de Apple.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües; es exclusivamente un modelo de visión image-to-image.

## Casos de uso

- Mejora de miniaturas y avatares en aplicaciones iOS: el modelo puede ampliar imágenes pequeñas de perfil o portadas a resolución superior antes de mostrarlas, con inferencia local y sin coste de servidor.
- Restauración de capturas de cámara en apps de fotografía: aplicar superresolución x4 a fotos tomadas con el dispositivo para obtener versiones ampliadas con menos artefactos, aprovechando el Neural Engine.
- Preprocesado de imágenes para OCR: ampliar recortes de texto de baja resolución antes de pasarlos a un motor de reconocimiento, lo que suele mejorar la tasa de acierto en documentos escaneados.
- Mejora de fotogramas en apps de edición de vídeo: procesar frames por teselas de 256×256 con solapamiento y recomponer el vídeo a mayor resolución en el propio dispositivo.
- Enriquecimiento de imágenes en apps de comercio electrónico: ampliar fotos de producto de baja calidad subidas por vendedores antes de publicarlas en el catálogo.
- Restauración de imágenes históricas o de archivo: mejorar fotografías antiguas o comprimidas en una app de gestión de recuerdos, manteniendo los datos en el dispositivo por privacidad.
- Integración en pipelines de preprocesado de visión por computador: aumentar la resolución de imágenes de entrada antes de pasarlas a detectores o clasificadores, siempre que el coste de teselado sea asumible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: al tratarse de un modelo de aproximadamente 1,2 millones de parámetros en fp16, la huella de pesos es del orden de unos pocos megabytes; el consumo dominante es el de las activaciones de las teselas de 256×256, manejable en dispositivos móviles modernos.
- GPU recomendadas: no aplica en el sentido de GPUs de servidor; el destino es el hardware Apple (Neural Engine y GPU integrada de chips A-series y M-series con iOS 17 o macOS compatible con Core ML).
- Cabe en hardware de consumo: sí, está diseñado específicamente para iPhone y iPad; también puede ejecutarse en Mac con Core ML.
- Opciones de despliegue: Core ML (ML Program) mediante coremltools y las APIs de Vision/Core ML en iOS 17+; no se distribuye en formatos GGUF, safetensors ni ONNX en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del dispositivo y del número de teselas por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Factor de escala | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| RealESRGAN-General-x4v3-CoreML (este) | ~1,2 M | x4 | Core ML (`.mlpackage`), iOS 17+ | BSD 3-Clause | Conversión fp16 sin reentrenamiento, tesela fija 256 |
| realesr-general-x4v3 (original) | ~1,2 M | x4 | PyTorch | BSD 3-Clause | Mismo modelo base, sin empaquetado Apple |
| Real-ESRGAN x4plus (RRDB) | decenas de millones (no disponible con precisión) | x4 | PyTorch | BSD 3-Clause | Mayor calidad potencial, mucho más pesado |
| Real-ESRGAN x2plus | no disponible | x2 | PyTorch | BSD 3-Clause | Variante de factor x2 del mismo proyecto |

La comparación se limita al ecosistema Real-ESRGAN porque no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto, audio ni lenguaje; no admite instrucciones ni razonamiento.
- Tamaño de tesela fijo de 256×256: las imágenes mayores requieren división manual con solapamiento y ensamblado, lo que puede introducir costuras si el solapamiento es insuficiente.
- Riesgo de artefactos y alucinación visual: como todo modelo de superresolución, puede inventar texturas o detalles que no existen en la imagen original, especialmente en zonas muy degradadas.
- Sin datos publicados de benchmarks ni de evaluación cuantitativa en este repositorio; el rendimiento real debe validarse en el dispositivo objetivo.
- Compatibilidad limitada a iOS 17 o superior y a hardware Apple con soporte de Core ML; no es portable a otros runtimes sin reconversión.
- Licencia BSD 3-Clause: permite uso comercial con atribución y conservación del aviso de copyright; conviene revisar el archivo LICENSE incluido, copiado del repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño declarado de 0,0 GB; conviene verificar la integridad de los archivos antes de usarlo en producción.
- No se documentan sesgos específicos más allá de los inherentes al dataset sintético de entrenamiento del modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/singletonstudio/RealESRGAN-General-x4v3-CoreML
- Repositorio original de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Paper de Real-ESRGAN (ICCVW 2021): https://arxiv.org/abs/2107.10833
- Documentación de Core ML: https://developer.apple.com/documentation/coreml
- coremltools: https://github.com/apple/coremltools
