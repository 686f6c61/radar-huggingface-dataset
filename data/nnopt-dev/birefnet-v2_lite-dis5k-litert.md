# nnopt-dev/BiRefNet-V2_lite-DIS5K-LiteRT

## Resumen

BiRefNet-V2_lite-DIS5K-LiteRT es un port a LiteRT del modelo de segmentacion de imagen BiRefNet-V2_lite-DIS5K, orientado a la eliminacion de fondo (background removal) directamente en dispositivos Android. Lo publica nnopt-dev, una plataforma que automatiza el portado y la optimizacion de modelos para hardware concreto, y parte del modelo original de ZhengPeng7 (Peng Zheng), disponible en Hugging Face. El objetivo es ejecutar la red completa (backbone y decoder) en la GPU Adreno de un smartphone, sin depender de la nube.

El repositorio contiene un grafo LiteRT en fp32 (`birefnet_lite_1024.tflite`, 144 MB) junto con un runner en C para Android. Segun las mediciones verificadas del autor, el modelo procesa una imagen de 1024x1024 en 2,28 s en la GPU Adreno 840 de un Samsung Galaxy S26+ (Snapdragon 8 Elite Gen 5, Android 16), con un tiempo de carga de 2,60 s y un pico de memoria de 661 MB. La precision respecto al modelo de referencia en PyTorch se mantiene con una similitud coseno minima de 0,99999999 y un error relativo maximo de 0,015 %.

Su relevancia actual radica en que demuestra que un modelo de segmentacion de alta calidad puede llevarse a hardware movil con fidelidad numerica practicamente identica al original, abriendo la puerta a aplicaciones de edicion de imagen en dispositivo sin coste de inferencia en servidor ni problemas de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 (red de segmentacion con backbone y decoder; backbone derivado de DINOv3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 1024x1024) |
| Tipos de cuantizacion | fp32 (pesos y activaciones) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT (con restriccion adicional de la licencia DINOv3 por el backbone) |
| Formato de pesos | LiteRT / TFLite (`birefnet_lite_1024.tflite`) |

## Arquitectura y entrenamiento

BiRefNet-V2_lite-DIS5K es un modelo de segmentacion de imagen binaria (imagen a mascara) disenado para extraer el objeto principal de una fotografia. La arquitectura combina un backbone de extraccion de caracteristicas derivado de DINOv3 de Meta con un decoder que produce la mascara final a resolucion 1024x1024. El sufijo "lite" indica una variante reducida del modelo BiRefNet-V2, y "DIS5K" hace referencia al conjunto de datos de segmentacion dicotoma de alta resolucion empleado en su entrenamiento o evaluacion.

El port a LiteRT mantiene la red completa (backbone y decoder) ejecutandose en la GPU via el acelerador OpenCL de LiteRT 2.3.1. El preprocesado (redimensionado y normalizacion de la foto) y el postprocesado (conversion de la salida en mascara) se realizan en el host, no en el dispositivo. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que el modelo es de vision y la model card del port no los documenta.

## Capacidades

- Segmentacion de imagen binaria: genera la mascara del objeto principal de una fotografia a 1024x1024.
- Eliminacion de fondo (background removal): a partir de la mascara se obtiene el recorte (cut-out) del sujeto.
- Inferencia en dispositivo (on-device): ejecucion completa en GPU Adreno de un smartphone Android, sin conexion a la nube.
- Fidelidad numerica alta: coincidencia con el modelo original en PyTorch (coseno >= 0,999 y error relativo <= 3 % en los 8 casos de verificacion).
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Eliminacion de fondo en apps de edicion fotografica movil: el modelo procesa una foto de 1024x1024 en 2,28 s en la GPU del telefono, lo que permite ofrecer recorte de sujeto sin subir imagenes a un servidor y sin coste de inferencia en la nube.
- Privacidad en el tratamiento de imagenes: al ejecutarse integramente en el dispositivo, las fotos del usuario no salen del telefono, lo que resulta adecuado para aplicaciones sensibles (documentos, rostros, imagenes medicas).
- Generacion de miniaturas y stickers: la mascara permite recortar automaticamente al sujeto para crear stickers o avatares en apps de mensajeria, con latencia de unos pocos segundos por imagen.
- Catalogos de producto en comercio electronico: extraccion automatica del producto sobre fondo blanco o transparente para fichas de e-commerce, ejecutable en un dispositivo de campo o en un telefono de operario.
- Herramientas de accesibilidad: aislamiento de objetos para apps que describen o amplian elementos de una escena, aprovechando la segmentacion en dispositivo.
- Prototipado de pipelines de vision en Android: el runner en C y el grafo LiteRT sirven como base para integrar segmentacion en apps nativas o en flujos de CI que validen el portado contra el modelo de referencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo por imagen (1024x1024, GPU Adreno 840) | 2,28 s |
| Tiempo de carga | 2,60 s |
| Memoria pico | 661 MB |
| Similitud coseno minima (8 casos) | 0,99999999 |
| Error relativo maximo (8 casos) | 0,015 % |
| Diferencia maxima de mascara vs. PyTorch | 1 nivel de gris |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al tratarse de un modelo de segmentacion de imagen.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 700 MB de memoria libre en el dispositivo (pico medido de 661 MB).
- GPU recomendadas: GPU Adreno (probado en Adreno 840 del Snapdragon 8 Elite Gen 5, Samsung Galaxy S26+); se requiere un telefono Adreno con soporte OpenCL.
- Cabe en GPU consumer: no aplica en el sentido habitual; el objetivo es GPU movil Adreno, no GPU de escritorio.
- Opciones de despliegue: LiteRT 2.3.1 con acelerador GPU (OpenCL) y runner en C propio; el despliegue se realiza via adb (`deploy.sh`) y la inferencia con `run_demo.py`.
- Latencia y throughput: 2,28 s por imagen de 1024x1024 en el dispositivo probado; no se documenta throughput para lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| BiRefNet-V2_lite-DIS5K-LiteRT (este) | Segmentacion, port LiteRT | Imagen 1024x1024 | MIT + DINOv3 | Hugging Face, Android |
| ZhengPeng7/BiRefNet-V2_lite-DIS5K | Segmentacion, PyTorch original | Imagen 1024x1024 | MIT + DINOv3 | Hugging Face |
| BiRefNet (demo original) | Segmentacion, PyTorch | Imagen | MIT | Hugging Face Spaces |

No se dispone de datos de rendimiento comparativos con otras alternativas de segmentacion en dispositivo en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: aunque el port es MIT, el backbone proviene de DINOv3 de Meta, por lo que el uso de los pesos debe cumplir tambien la licencia DINOv3 (`LICENSE-DINOv3.md`).
- Dependencia de hardware: requiere un telefono con GPU Adreno y soporte OpenCL; no se ha verificado en otras GPU moviles.
- Preprocesado en host: el redimensionado y la normalizacion de la imagen se hacen fuera del dispositivo, por lo que el pipeline completo no es 100 % on-device.
- Precision fp32: el modelo ocupa 144 MB y consume unos 700 MB de memoria; no se ofrecen variantes cuantizadas (int8, fp16) en este repositorio.
- Riesgo de alucinacion en segmentacion: como todo modelo de segmentacion, puede fallar en escenas con multiples objetos, objetos poco contrastados o fondos complejos; no se documentan metricas de calidad por escenario.
- Sin soporte de texto ni multilingue: no es aplicable a tareas de lenguaje.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/nnopt-dev/BiRefNet-V2_lite-DIS5K-LiteRT
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet-V2_lite-DIS5K
- Demo original de BiRefNet: https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Plataforma nnopt: https://nnopt.dev
- Carpeta del port: https://huggingface.co/nnopt-dev/BiRefNet-V2_lite-DIS5K-LiteRT/tree/main/sm8850-gpu-fp32
