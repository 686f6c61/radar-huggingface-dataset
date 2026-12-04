# singletonstudio/NAFNet-REDS-CoreML

## Resumen

NAFNet REDS (width 64) — Core ML es una conversión a Core ML del modelo NAFNet ("Simple Baselines for Image Restoration", Liangyu Chen, Xiaojie Chu, Xiangyu Zhang, Jian Sun), desarrollada por el usuario singletonstudio. No es un modelo de lenguaje: es una red de restauración de imagen especializada en *deblurring*, es decir, en eliminar desenfoque de movimiento y de cámara de fotografías. Se distribuye empaquetada como `mlpackage` para ejecución en dispositivo (on-device) en iOS 18 o superior, y se usa en la aplicación Halo para iPhone como herramienta "Remove blur".

El modelo no genera texto ni razona: recibe una imagen RGB de 384 × 384 píxeles y devuelve otra imagen RGB de la misma resolución con el desenfoque atenuado. Internamente trabaja en float16 y procesa fotografías de mayor tamaño mediante teselado con solapamiento. Su relevancia radica en que ofrece una restauración de imagen de calidad de investigación empaquetada para inferencia local en hardware Apple, sin depender de servidores ni de conexión de red.

Al tratarse de una conversión de pesos preexistentes, no hay entrenamiento propio por parte de singletonstudio: la autoría científica corresponde a megvii-research, y los pesos originales se publican bajo licencia MIT. El repositorio ocupa 0,1 GB y tiene un uso muy reducido en Hugging Face (10 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet (red neuronal convolucional para restauración de imagen, sin activaciones no lineales tradicionales; variante width 64) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de imagen 384 × 384) |
| Tipos de cuantizacion | float16 para todo el modelo en la conversión Core ML |
| Idiomas soportados | no disponible (modelo de imagen, no lingüístico) |
| Licencia | MIT (código y pesos originales, Copyright (c) 2022 megvii-model) |
| Formato de pesos | Core ML `mlpackage` (`mlprogram`), objetivo mínimo iOS 18 |

## Arquitectura y entrenamiento

NAFNet es una arquitectura de restauración de imagen presentada en el trabajo "Simple Baselines for Image Restoration". La conversión mantiene la red sin cambios salvo una reescritura de `LayerNorm2d` con operaciones simples para que el modelo pueda trazarse a Core ML. La variante aquí publicada es la de ancho 64 (width 64) con los pesos preentrenados `NAFNet-REDS-width64.pth`, orientada a *deblurring*.

Los pesos originales fueron entrenados por megvii-research sobre el conjunto de datos REDS (Seungjun Nah et al., "NTIRE 2019 Challenge on Video Deblurring and Super-Resolution: Dataset and Study"), publicado bajo CC BY 4.0. No se dispone de información sobre el número exacto de tokens, composición detallada del dataset ni sobre si hubo etapas de RLHF o DPO (no aplicables a una tarea de restauración de imagen). La innovación técnica destacable de esta ficha es la propia conversión: precisión float16 en todo el modelo, con una PSNR de la salida Core ML frente a la referencia PyTorch fp32 de 59,9–62,7 dB sobre cuatro teselas, lo que indica una degradación numérica muy baja.

## Capacidades

- Eliminación de desenfoque de movimiento y de cámara en fotografías (deblurring).
- Restauración de imagen genérica dentro del pipeline `image-to-image`.
- Procesamiento de imágenes de entrada de 384 × 384 píxeles RGB con valores 0…255; el escalado a 0…1 y la vuelta se realizan dentro del modelo.
- Procesamiento de fotografías de mayor tamaño mediante teselado en bloques de 384 × 384 con 64 px de solapamiento y mezcla posterior.
- Inferencia on-device en iOS 18 o superior mediante Core ML.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la restauración de imagen.

## Casos de uso

- Aplicación móvil de fotografía: integración del `mlpackage` en una app iOS para ofrecer un botón de "quitar desenfoque" que procesa la imagen localmente, sin enviar datos a un servidor, aprovechando la inferencia Core ML en el dispositivo.
- Edición fotográfica de consumo: corrección de fotos movidas tomadas con el móvil antes de publicarlas en redes sociales, con latencia baja al ejecutarse en el propio teléfono.
- Preprocesado en pipelines de visión por computador: limpieza de imágenes desenfocadas antes de pasarlas a un modelo de detección o reconocimiento, mejorando la calidad de entrada.
- Digitalización de documentos y fotos antiguas: atenuación de desenfoque en capturas escaneadas con cámara, aplicando el teselado de 384 × 384 con solapamiento para páginas completas.
- Procesamiento por lotes en macOS con Core ML: restauración de colecciones de imágenes en local usando el mismo `mlpackage`, sin depender de GPUs dedicadas.
- Prototipado e investigación en restauración de imagen: uso de la conversión como referencia para comparar la fidelidad numérica de una implementación Core ML frente a la PyTorch original (PSNR de 59,9–62,7 dB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la PSNR de la salida Core ML frente a la referencia PyTorch fp32 sobre cuatro teselas (59,9–62,7 dB), que mide fidelidad de la conversión, no calidad de restauración frente a datasets de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecución on-device en hardware Apple (iPhone/iPad con iOS 18 o superior) y en macOS mediante Core ML.
- GPU recomendadas: hardware Apple con soporte Core ML (chips de la serie A y M); no se especifican requisitos para GPUs NVIDIA.
- Cabe en hardware de consumo: sí, está diseñado para ejecutarse en un iPhone; el repositorio ocupa 0,1 GB y el modelo trabaja en float16.
- Opciones de despliegue: Core ML (`mlpackage`, `mlprogram`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NAFNet REDS (width 64) — Core ML (este) | Deblurring / restauración de imagen | no disponible | Imagen 384 × 384 | MIT | Core ML, iOS 18+ |
| NAFNet original (megvii-research) | Deblurring / restauración de imagen | no disponible | Imagen (resolución variable) | MIT | PyTorch, GitHub |
| Alternativas de deblurring (p. ej. Restormer, MPRNet) | Restauración de imagen | no disponible | Imagen (resolución variable) | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento (PSNR/SSIM) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier uso en ese sentido es inadecuado.
- Entrada fija de 384 × 384: las imágenes mayores deben teselarse con 64 px de solapamiento, lo que puede introducir artefactos en las costuras si el mezclado no es perfecto.
- Especializado en *deblurring* sobre el dominio de REDS; su comportamiento en otros tipos de degradación (ruido, compresión, baja resolución) no está garantizado.
- Precisión float16: aunque la PSNR frente a fp32 es alta (59,9–62,7 dB), existe una degradación numérica pequeña respecto a la referencia.
- Dependencia de plataforma: el `mlpackage` requiere iOS 18 o superior y Core ML; no es portable directamente a otros runtimes sin reconversión.
- Licencia MIT para código y pesos, pero los datos de entrenamiento (REDS) están bajo CC BY 4.0, lo que conviene tener en cuenta en la atribución si se redistribuye.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero la red puede inventar texturas o detalles al restaurar zonas muy degradadas.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre REDS, puede rendir peor en dominios visuales alejados de ese dataset.
- Uso comercial: permitido por la licencia MIT, manteniendo el aviso de copyright.

## Enlaces

- Hugging Face: https://huggingface.co/singletonstudio/NAFNet-REDS-CoreML
- Código y pesos originales de NAFNet: https://github.com/megvii-research/NAFNet
- Dataset REDS: https://seungjunnah.github.io/Datasets/reds.html
- Licencia CC BY 4.0 del dataset REDS: https://creativecommons.org/licenses/by/4.0/
- Script de conversión (repo de la app Halo): `Tools/ModelConversion/convert_nafnet.py`
