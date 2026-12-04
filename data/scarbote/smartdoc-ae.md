# Scarbote/smartdoc-ae

## Resumen

SmartDoc AE es un autoencoder convolucional disenado para la restauracion de documentos escaneados en escala de grises (facturas, cartas, formularios y contratos). Lo desarrolla el autor identificado como Scarbote en el contexto de un proyecto de sintesis de la asignatura Sistemas distribuidos e IA de la ECE (curso 2026-2027), con codigo publicado en el repositorio `smartdoc-project/smartdoc`. El modelo aborda el problema de la degradacion tipica de los escaneos: bavura y perdida de tinta, transparencia del reverso, textura del papel, iluminacion irregular, manchas, pliegues, polvo, desenfoque, ruido, binarizacion tipo fax y artefactos de compresion JPEG.

Tecnicamente es una red totalmente convolucional de solo 1,04 M de parametros (4,2 MB) construida con bloques NAFNet (LayerNorm por pixel, convolucion depthwise y SimpleGate) sin atencion global. El cuello de botella es un latente con forma `8 x H/8 x W/8`, es decir, ocho veces menos valores que pixeles, y ninguna conexion lo evita, de modo que toda la reconstruccion depende de esa representacion comprimida. El modelo opera sobre la densidad de tinta (`1 - x`) y acota la salida al rango [0, 1].

Es relevante como referencia de pipeline completo y reproducible: incluye generador de dataset sintetico, esquema de degradaciones, funcion de perdida y evaluacion cuantitativa. No obstante, se trata de un primer entrenamiento corto (4 000 iteraciones) concebido para validar el pipeline, que el autor anuncia que sera sustituido por entrenamientos mas largos. No se ha evaluado sobre escaneos reales y su unico idioma declarado es el frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder convolucional totalmente convolucional con bloques NAFNet (LayerNorm por pixel, convolucion depthwise, SimpleGate), sin atencion global |
| Parametros totales | 1,04 M (4,2 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; procesa la pagina por mosaicos de 256 px con solapamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Frances (`fr`) |
| Licencia | No disponible |
| Formato de pesos | `model.pt` (checkpoint PyTorch con `config` y `state_dict`, cargado con `weights_only=True`) |

## Arquitectura y entrenamiento

La red es un autoencoder convolucional puro. El submuestreo se realiza mediante PixelUnshuffle y convoluciones de paso 2, y el sobremuestreo mediante PixelShuffle. El latente es una rejilla de `8 x H/8 x W/8` y, de forma deliberada, ninguna conexion de salto lo rodea: la reconstruccion de la pagina depende integramente de esa representacion comprimida. Los bloques internos siguen el diseno NAFNet, con LayerNorm aplicada por pixel, convoluciones depthwise y la no linealidad SimpleGate, y prescinden de atencion global. El modelo trabaja sobre la densidad de tinta (`1 - x`) y limita la salida a [0, 1].

El entrenamiento se realizo sobre 600 paginas sinteticas A4 a 150 dpi generadas por `model/datasets/generate.py`, con textos y maquetaciones variados, fuentes TeX Gyre, tablas, sellos y firmas. Las degradaciones se aplican de forma aleatoria: bavura y falta de tinta, transparencia del reverso, textura del papel, iluminacion, manchas, pliegues, polvo, desenfoque, remuestreo, ruido, binarizacion fax y JPEG. Se emplean recortes de 128 x 128 mayoritariamente centrados en texto, de los cuales la mitad se re-degrada en cada extraccion. La funcion de perdida combina L1 y L1 sobre gradientes, con optimizador AdamW, warmup seguido de decaimiento coseno y media exponencial de pesos; lote de 32 y 4 000 iteraciones. No se documenta uso de RLHF ni DPO, algo esperable en una tarea de restauracion de imagen.

## Capacidades

- Restauracion de documentos escaneados en escala de grises: eliminacion de ruido, manchas, pliegues, polvo y artefactos de compresion JPEG.
- Correccion de iluminacion irregular y de la transparencia del reverso (sangrado del dorso de la pagina).
- Recuperacion de densidad de tinta en zonas con bavura o falta de tinta.
- Procesamiento de paginas completas mediante mosaicos de 256 px con solapamiento a traves de `restore_page`.
- Tratamiento de documentos con maquetacion compleja: tablas, sellos y firmas presentes en el dataset de entrenamiento.
- Salida en imagen de un solo canal (escala de grises) normalizada en [0, 1].
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo image-to-image.
- Capacidad multilingue limitada al frances en los datos de entrenamiento (fuentes y contenido textual sintetico).

## Casos de uso

- Digitalizacion de archivos administrativos: aplicar `restore_page` sobre lotes de facturas y formularios escaneados para mejorar la legibilidad antes de un pipeline de OCR, gracias al incremento medido de PSNR en zona de texto (de 15,2 dB a 16,8 dB).
- Preprocesado para OCR en produccion: insertar el modelo como etapa previa a un motor OCR para reducir errores derivados de ruido, manchas y binarizacion fax, especialmente en documentos con degradacion heterogenea.
- Limpieza de escaneos de contratos y cartas: corregir iluminacion irregular y transparencia del reverso en documentos de una sola cara escaneados a doble cara.
- Prototipado de pipelines de restauracion: al ser un modelo de 4,2 MB, permite iterar rapidamente en local y validar el esquema de degradaciones antes de invertir en modelos mayores.
- Investigacion y docencia: sirve como base reproducible (dataset sintetico, perdidas y evaluacion incluidos) para experimentar con autoencoders con cuello de botella agresivo y bloques NAFNet.
- Restauracion en entornos con recursos muy limitados: el reducido numero de parametros permite ejecutarlo en CPU o en GPU de gama baja para procesar lotes pequenos de paginas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 60 paginas de test completas, procesadas por mosaicos de 256 con solapamiento. El PSNR de texto se calcula en torno a la tinta de la pagina limpia.

| Metodo | PSNR (dB) | SSIM | PSNR texto (dB) |
|---|---:|---:|---:|
| Pagina degradada | 21,4 | 0,873 | 15,2 |
| Filtro mediana 3 x 3 | 19,9 | 0,899 | 12,6 |
| SmartDoc AE | 26,4 | 0,971 | 16,8 |

El desglose por perfil de degradacion esta disponible en `evaluation_test.json` del repositorio. No se han publicado comparaciones con otros modelos de restauracion de documentos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB; el modelo pesa 4,2 MB y procesa mosaicos de 256 px, por lo que cabe holgadamente en cualquier GPU con al menos 2 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090 o A100 estaran infrautilizadas. Una GPU integrada o incluso CPU es viable para lotes pequenos.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050 o superiores, y en CPU.
- Opciones de despliegue: PyTorch nativo (unica via documentada, mediante el codigo del repositorio `smartdoc-project/smartdoc`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de restauracion de documentos ni datos de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Entrenado exclusivamente con documentos sinteticos; no se ha evaluado sobre escaneos reales, por lo que el rendimiento en produccion es incierto.
- El latente es con perdida: en escaneos ya limpios, la pagina restaurada pierde algo de nitidez respecto a la entrada.
- Algunos caracteres finos pueden reconstruirse incorrectamente.
- Entrenamiento corto (4 000 iteraciones) que solo valida el pipeline; el autor anuncia versiones con entrenamientos mas largos.
- Idioma de entrenamiento limitado al frances; el comportamiento con otros alfabetos o sistemas de escritura no esta documentado.
- Licencia no disponible: no puede asumirse permiso para uso comercial sin consultar al autor.
- Riesgo de sesgo derivado del generador sintetico: maquetaciones, fuentes y tipos de degradacion limitados a los definidos en `generate.py`.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier expectativa en ese sentido es un error de uso.
- Repositorio sin descargas ni interacciones en el momento de la consulta, lo que reduce la validacion externa del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scarbote/smartdoc-ae
- Repositorio de codigo: https://github.com/smartdoc-project/smartdoc
