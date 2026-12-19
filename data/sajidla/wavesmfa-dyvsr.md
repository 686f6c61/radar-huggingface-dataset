# Sajidla/WaveSMFA-DyVSR

## Resumen

WaveSMFA-DyVSR (Wave v1) es un modelo de superresolucion de video e imagen orientado especificamente a animacion SDR, desarrollado por el autor Sajidla bajo el nombre de proyecto Wave. Se trata de un upscaler RGB causal y recurrente que opera con dos cabezas de escala (2x y 4x) y un total de 901.326 parametros desplegados, lo que lo situa en la categoria de modelos ultraligeros para restauracion de video. El modelo se distribuye en dos formatos: grafos ONNX listos para inferencia en CPU y un checkpoint compartido en PyTorch con pesos en SafeTensors.

La relevancia de este modelo radica en su enfoque de eficiencia extrema: con menos de un millon de parametros, propone un pipeline de reescalado causal que mantiene estado entre fotogramas consecutivos, lo que permite procesar secuencias de video de forma ordenada sin necesidad de ventanas temporales grandes. Esta disenado para contenido de animacion, donde las lineas finas, el texto y los colores planos presentan retos particulares frente a la superresolucion fotografica convencional.

Es importante senalar que el modelo no es un transformer de lenguaje ni un modelo multimodal generativo: es un modelo de vision puro de tipo image-to-image, sin capacidades de texto, razonamiento ni tool calling. Su utilidad se limita al reescalado y restauracion de imagen y video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional recurrente y causal para superresolucion (WaveSMFA-DyVSR), con estado oculto de 96 canales a resolucion mitad |
| Parametros totales | 901.326 (sumando cabezas 2x y 4x); metadatos del Hub: 908.526 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el estado recurrente se mantiene entre fotogramas) |
| Tipos de cuantizacion | No disponible; se distribuyen grafos ONNX en float32 y pesos PyTorch en SafeTensors |
| Idiomas soportados | Ingles (etiqueta de idioma del Hub); el modelo no procesa texto, la etiqueta es administrativa |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (wave2.onnx, wave4.onnx) y SafeTensors (model.safetensors) con config.json |

## Arquitectura y entrenamiento

WaveSMFA-DyVSR es un upscaler RGB causal y recurrente. La arquitectura mantiene un estado oculto de 96 canales a la mitad de la resolucion de entrada (forma `[1, 96, (h+1)//2, (w+1)//2]`), que se pasa de un fotograma al siguiente para explotar la coherencia temporal en video. La inferencia acepta una bandera `first` que indica el inicio de una secuencia, y el estado debe reiniciarse al cambiar de plano, de resolucion o al procesar imagenes no relacionadas. El modelo expone dos cabezas de escala, 2x y 4x, compartiendo el checkpoint PyTorch; en ONNX se elige un grafo por escala.

El entrenamiento se realizo sobre 2.000 secuencias de cinco fotogramas cada una, con una coleccion que incluye extractos de animacion comercial y que permanece privada. Los registros historicos de adquisicion estan incompletos y el reentrenamiento independiente no es reproducible a partir de esta release. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision. La conversion del checkpoint PyTorch v1 a SafeTensors se hizo sin reentrenamiento: los 342 tensores coincidieron exactamente y se verifico la salida recurrente en CPU sobre seis fotogramas.

## Capacidades

- Superresolucion de imagen RGB con factores de escala 2x y 4x.
- Superresolucion de video con coherencia temporal mediante estado recurrente causal entre fotogramas.
- Restauracion de video orientada a animacion SDR (lineas finas, texto, colores planos).
- Procesamiento local en CPU mediante ONNX Runtime, sin necesidad de GPU ni de codigo remoto.
- Inferencia en PyTorch con interfaz NCHW float RGB en rango [0,1].
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision multimodal, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Reescalado de archivos de animacion antigua: el modelo permite subir resolucion de episodios o peliculas de animacion SDR a 2x o 4x manteniendo coherencia temporal entre fotogramas gracias al estado recurrente, lo que reduce el parpadeo tipico de upscalers independientes por fotograma.
- Restauracion de clips de animacion comprimidos: al entrenarse con condiciones sinteticas de blur y JPEG, puede aplicarse a material con artefactos de compresion para mejorar la nitidez percibida antes de su publicacion o archivo.
- Procesamiento por lotes en servidores sin GPU: los grafos ONNX se ejecutan en CPU con ONNX Runtime, lo que permite integrar el reescalado en pipelines de postproduccion o archivado sin depender de aceleradores.
- Aplicacion de escritorio para usuarios finales: el proyecto publica una app de escritorio que envuelve el modelo, adecuada para creadores que quieran reescalar clips cortos localmente sin infraestructura en la nube.
- Preparacion de material para plataformas de video: util para subir la resolucion de contenido de animacion antes de subirlo a plataformas que exigen minimos de resolucion, aceptando que el resultado no reconstruye detalles originales.
- Prototipado e investigacion en restauracion de video: con menos de un millon de parametros y un checkpoint abierto en SafeTensors, sirve como linea base ligera para experimentos de superresolucion recurrente en animacion.
- Integracion en pipelines de edicion con reencuadre: al procesar fotogramas completos y permitir reiniciar el estado al cambiar de plano, encaja en flujos donde se corta por escenas antes de aplicar el upscaling.

## Benchmarks y rendimiento

La model card reporta una evaluacion sobre once extractos cortos de cuatro peliculas de animacion, comparando cuatro metodos en dos condiciones (limpia y con blur sintetico mas JPEG). En la condicion sintetica de blur y JPEG, Wave obtuvo el menor error medio CIEDE2000 por titulo en ambas escalas entre los cuatro metodos. En la condicion limpia, el metodo bicubico obtuvo el menor error. El autor advierte que estas mediciones no establecen preferencia humana ni recuperacion de detalles originales.

| Condicion | Resultado de WaveSMFA-DyVSR | Mejor metodo |
|---|---|---|
| Limpia | No disponible (no es el mejor) | Bicubico (menor error CIEDE2000) |
| Blur sintetico + JPEG | Menor error medio CIEDE2000 por titulo en 2x y 4x entre cuatro metodos | WaveSMFA-DyVSR |

No se han publicado resultados de benchmarks estandar (PSNR, SSIM, LPIPS, VMAF) en la informacion disponible. No se han publicado comparativas numericas frente a modelos de superresolucion de referencia en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 901.326 parametros en float32 el peso del modelo ronda los 3,6 MB, por lo que la memoria dominante es la de las activaciones, proporcional al area del fotograma y al estado recurrente de 96 canales a media resolucion.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecutarse en CPU via ONNX Runtime y funciona en cualquier GPU capaz de ejecutar PyTorch u ONNX Runtime.
- Cabe en GPU de consumo: si, con margen amplio; el cuello de botella es la resolucion del fotograma, no el tamano del modelo.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider en el ejemplo oficial), PyTorch con el codigo del repositorio Wave, y la aplicacion de escritorio oficial.
- Latencia y throughput estimados: no disponibles. El autor advierte que entradas grandes pueden requerir memoria de CPU sustancial y recomienda empezar con clips cortos o recortes pequenos.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos de superresolucion de video comparables (por ejemplo, Real-ESRGAN, BasicVSR++ o similares). La unica comparativa reportada es frente a bicubico y otros dos metodos no identificados en la model card, en el contexto de la evaluacion con once extractos de animacion.

| Modelo | Parametros | Contexto / estado | Licencia | Disponibilidad |
|---|---|---|---|---|
| WaveSMFA-DyVSR | 901.326 | Estado recurrente de 96 canales a media resolucion | BSD-3-Clause | Hugging Face (ONNX + SafeTensors) |
| Alternativas de superresolucion de video | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las salidas pueden alterar lineas finas, texto y colores; el autor recomienda usar el original para cualquier tarea que requiera evidencia fiel.
- Las metricas reportadas no establecen preferencia humana ni recuperacion de detalles originales; en condicion limpia, bicubico tiene menor error CIEDE2000.
- El modelo esta orientado a animacion SDR; su comportamiento en fotografia real, HDR u otros dominios no esta documentado.
- La coleccion de entrenamiento es privada y los registros de adquisicion estan incompletos; el reentrenamiento independiente no es reproducible desde esta release.
- La licencia BSD-3-Clause cubre codigo y pesos del proyecto, pero no otorga derechos sobre medios de terceros; no se distribuyen material de entrenamiento ni footage de evaluacion.
- El estado recurrente debe reiniciarse al cambiar de plano, de resolucion o al procesar imagenes no relacionadas; no hacerlo degrada la salida.
- Entradas grandes pueden consumir mucha memoria de CPU; se recomienda procesar clips cortos o recortes.
- El modelo no es un checkpoint de Transformers AutoModel; requiere el codigo especifico del repositorio Wave para la ruta PyTorch.
- El repositorio figura con 0 descargas y 0 likes en el Hub en el momento de la consulta, y el tamano reportado del repo es 0.0 GB, lo que sugiere metadatos incompletos o recien publicados.
- No hay informacion sobre sesgos, comportamiento multilingue ni robustez fuera del dominio de animacion.

## Enlaces

- Hugging Face: https://huggingface.co/Sajidla/WaveSMFA-DyVSR
- GitHub del proyecto: https://github.com/meylim/WaveSMFA-DyVSR
- Comparador de fotogramas: https://meylim.github.io/WaveSMFA-DyVSR/
- Aplicacion de escritorio: https://meylim.github.io/WaveSMFA-DyVSR/download.html
- Informe tecnico: https://github.com/meylim/WaveSMFA-DyVSR/blob/main/docs/REPORT.md
- Documentacion de entrenamiento y procedencia: https://github.com/meylim/WaveSMFA-DyVSR/blob/main/docs/RESEARCH.md
