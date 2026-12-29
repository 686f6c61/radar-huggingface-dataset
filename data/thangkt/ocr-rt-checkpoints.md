# thangkt/ocr-rt-checkpoints

## Resumen

OCR-RT es un modelo de reconocimiento de texto impreso en vietnamita, desarrollado por thangkt como un fine-tune de PaddlePaddle/PP-OCRv6_tiny_rec. Su propósito es leer lineas de texto ya recortadas directamente en dispositivos moviles o en el navegador, sin conexion a internet, con un peso de solo 2,5 MB en formato ONNX. Resuelve el problema de desplegar OCR vietnamita en entornos con recursos muy limitados (Android 9+, WebAssembly) donde un modelo de 8 MB o superior resulta demasiado pesado.

La relevancia principal esta en el rediseno del vocabulario: el vocabulario original de PP-OCRv6 tiny carecia de 92 de las 134 letras vietnamitas con acento, por lo que se eliminaron 6.174 caracteres chinos y se anadieron esas 92 letras. Ademas, se entreno con fuentes tipograficas en las que los diacriticos apilados (como en `ề`, `ố` o `ễ`) estan reconstruidos correctamente, lo que reduce drasticamente los errores en escaneos reales.

El proyecto es un ejemplo representativo de los modelos especializados en edge computing: un checkpoint de pocos megas, refinado para una lengua concreta y orientado a inferencia local con un tiempo de aproximadamente 8 ms por linea en CPU (2 hilos en una maquina Kaggle).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocimiento de texto (image-to-text) basado en PP-OCRv6 tiny rec; familia CRNN/transformer no detallada en la model card |
| Parametros totales | No disponible en la model card; el fichero ONNX principal pesa 2,5 MB (el original 4,4 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento por linea, no generativo) |
| Tipos de cuantizacion | No disponible; se distribuye directamente en ONNX ya optimizado |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | Mixta, definida en la model card (`mixed-see-model-card`), con enlace a la seccion de licencia del propio modelo |
| Formato de pesos | ONNX (ficheros `tiny_vi.onnx` y `tiny_vi_syn.onnx`); vocabulario en `vi_dict.txt` |

## Arquitectura y entrenamiento

El modelo es un fine-tune de reconocimiento de lineas de texto de PP-OCRv6 tiny rec, entrenado para leer una linea recortada a la vez. No se detalla en la model card la arquitectura interna exacta (capas o tipo de backbone), aunque pertenece a la familia de reconocedores de texto de PaddleOCR, validos para image-to-text sobre lineas. Los checkpoints se entrenaron sobre lineas sinteticas generadas con fuentes tipograficas reprogramadas para colocar correctamente los diacriticos apilados vietnamitas, combinadas en el modelo principal con unos 9.000 ejemplos de lineas reales de escaneos administrativos (dataset `ademax/ocr_scan_vi_01`). Se eliminaron duplicados cercanos entre entrenamiento y test.

Se distribuyen dos variantes: `tiny_vi.onnx` (principal, entrenado con lineas sinteticas mas escaneos reales) y `tiny_vi_syn.onnx` (solo con lineas sinteticas, la empleada en la demo web y en la aplicacion Android). El scope de entrenamiento incluye reconstruccion de diacriticos, reduccion del vocabulario (eliminacion de 6.174 caracteres chinos y adicion de 92 letras vietnamitas acentuadas) y rechazo de caracteres fuera del alfabeto vietnamita. No se menciona el uso de RLHF ni DPO, ya que el modelo no es generativo.

## Capacidades

- Reconocimiento de texto impreso en vietnamita, linea a linea, desde imagenes recortadas.
- Manejo de diacriticos apilados y tipografias variadas (Times, Arial, fuentes libres).
- Inferencia totalmente offline en Android (Kotlin, Android 9+) y en navegador (WebAssembly/JavaScript).
- Tiempo aproximado de 8 ms por linea en CPU de 2 hilos (maquina Kaggle).
- La variante `tiny_vi_syn` se emplea en la demo web y la app Android; la principal es la de mayor precision en escaneos.
- No soporta deteccion de lineas completo: requiere un detector previo (por ejemplo `PP-OCRv6_tiny_det_onnx`) para paginas enteras.
- No dispone de generacion de texto ni razonamiento; su tarea es estrictamente OCR de linea.

## Casos de uso

- Digitalizacion de documentos administrativos escaneados: partir de paginas con deteccion previa y reconocer cada linea con el modelo principal, con CER del 0,54% sobre escaneos de oficina.
- Aplicacion Android de escaneo de recibos y comprobantes: el modelo corre offline en movil con 2,5 MB y 8 ms por linea, permitiendo reconocer lineas de factura sin subir imagenes a un servidor.
- Demo web sin servidor de OCR: la variante `tiny_vi_syn` funciona via WebAssembly en el navegador, ofreciendo transcripcion de lineas sin enviar datos a un backend.
- Digitalizacion de formularios y cartas en waiting room (movilidad): el reducido peso permite embarcar el checkpoint en dispositivos con almacenamiento limitado.
- Preprocesado de documentos fotografiados en entornos sin conectividad: el modelo sustituye a soluciones basadas en API en despliegues de campo (administraciones remotas, transporte, inspecciones) con necesidad de privacidad local.
- Extraccion de texto en apps de lectura asistida: la salida de linea a linea puede realimentar TTS o traduccion local en vietnamita, evitando el envio a la nube.
- Filtrado de documentos antes de un OCR de mayor calidad: con 8 ms por linea, el modelo puede emplearse como primera pasada sobre muchisimas lineas para descartar imagenes o priorizar segmentos.

## Benchmarks y rendimiento

Character Error Rate (CER, menor es mejor) con intervalos de confianza bootstrap del 95%, tal como se publica en la model card:

| Modelo | Tamano | Escaneos de oficina | Fotos simuladas | MC-OCR 2021 (fotos de recibos) | Tiempo por linea |
|---|---:|---:|---:|---:|---:|
| Principal (`tiny_vi`) | 2,5 MB | 0,54% [0,42–0,66] | 1,78% [1,53–2,08] | 13,71% [12,60–14,91] | 8 ms |
| Solo sintetico (`tiny_vi_syn`) | 2,5 MB | 1,24% [1,04–1,46] | 4,62% [4,17–5,13] | 13,05% [11,92–14,31] | 8 ms |
| PP-OCRv5 mobile, vietnamita | 8 MB | 0,73% [0,59–0,88] | 0,80% [0,65–0,97] | 9,49% [8,46–10,73] | 64 ms |
| PP-OCRv6 tiny original | 4,4 MB | 15,98% | 18,02% | 17,91% [16,95–19,19] | 10 ms |

Advertencias publicadas: el modelo principal vio unos 9.000 ejemplos de la misma fuente que los escaneos de oficina (sin duplicados cercanos), por lo que su ventaja no necesariamente se extrapola a otros documentos; las fotos reales de recibos siguen siendo dificiles (ambos mejoran al original pero por detras de PP-OCRv5 y fallan mas en digitos); las cifras de MC-OCR corresponden a lineas pre-recortadas, no a la metrica oficial del reto; cada configuracion se entreno una sola vez.

## Requisitos de hardware

- Inferencia en CPU: aproximadamente 8 ms por linea con 2 hilos (maquina Kaggle); en un telefono el tiempo no se cuantifica en la model card.
- VRAM estimada: no aplica; el modelo se ejecuta en CPU/GPU en ONNX Runtime, con un fichero de 2,5 MB que cabe en la memoria de cualquier dispositivo.
- GPU recomendadas: no se especifican; en CPU es suficiente y en movil no se requiere GPU dedicada.
- Consumer GPU: cabe sin problemas en cualquier GPU consumer (de hecho no necesita GPU para funcionar).
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`); Android (Kotlin, Android 9+); navegador via WebAssembly; la model card propone `ondnrt` en Python; compatible con el flujo PaddleOCR.
- Latencia y throughput: 8 ms por linea en CPU de 2 hilos; throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | CER escaneos | CER recibos reales | Tiempo/linea | Idiomas | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|---|
| OCR-RT `tiny_vi` | 2,5 MB | 0,54% | 13,71% | 8 ms | Vietnamita | Mixta (ver model card) | Hugging Face |
| PP-OCRv5 mobile rec vi (dekthedev) | 8 MB | 0,73% | 9,49% | 64 ms | Vietnamita | No disponible | Hugging Face |
| PP-OCRv6 tiny rec (original) | 4,4 MB | 15,98% | 17,91% | 10 ms | Varios (chino, etc.) | No disponible | Hugging Face |
| PP-OCRv6 tiny det | No disponible | No disponible | No disponible | No disponible | Varios | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo principal se entrenó con unos 9.000 ejemplos de la misma fuente que los escaneos de oficina, por lo que el CER del 0,54% puede no mantenerse en documentos de otro dominio.
- Las fotos reales de recibos son un punto debil: el CER sube al 13,71% (16,95–19,19 de intervalo) y los fallos en digitos son mas frecuentes que en el modelo original.
- Los resultados de MC-OCR 2021 son sobre lineas pre-recortadas, no sobre la metrica oficial del reto, por lo que no son comparables con su leaderboard.
- No detecta lineas por si solo: requiere un detector previo (por ejemplo PP-OCRv6 tiny det) para paginas completas.
- Soporta unicamente vietnamita; no se ha validado en otros idiomas.
- Licencia mixta (`mixed-see-model-card`): conviene revisar la seccion de licencia del modelo antes de uso comercial; hay restricciones especificas en la variante principal.
- El modelo se entreno una vez por configuracion, sin barridos de hiperparametros publicados.
- No se documentan sesgos ni modos de fallo concretos mas alla de los senalados en la model card.
- No tiene capacidad generativa: no debe usarse para tareas fuera del reconocimiento de lineas de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thangkt/ocr-rt-checkpoints
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec
- Detector recomendado: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det_onnx
- Codigo fuente: https://github.com/pnthang04/OCR-RT
- Demo en vivo: https://pnthang04.github.io/OCR-RT/
- APK Android: https://github.com/pnthang04/OCR-RT/releases
- Dataset de escaneos vietnamitas: https://huggingface.co/datasets/ademax/ocr_scan_vi_01
- Wikipedia en vietnamita: https://huggingface.co/datasets/wikimedia/wikipedia
- MC-OCR 2021 (copia en Kaggle): https://www.kaggle.com/datasets/domixi1989/vietnamese-receipts-mc-ocr-2021
- Modelo comparable PP-OCRv5 mobile vietnamita: https://huggingface.co/dekthedev/PP-OCRv5-mobile-rec-vi-synth-RK3588
- Licencia (seccion de la model card): https://huggingface.co/thangkt/ocr-rt-checkpoints#license
