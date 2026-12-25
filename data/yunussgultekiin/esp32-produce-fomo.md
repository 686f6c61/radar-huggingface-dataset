# yunussgultekiin/esp32-produce-fomo

## Resumen

ESP32-CAM Produce FOMO es un detector de objetos TinyML disenado para ejecutarse en una placa AI-Thinker ESP32-CAM con camara OV5640. El modelo identifica cinco clases de frutas y verduras sobre superficies de mesa y transmite tanto el video como las detecciones a una aplicacion de escritorio mediante UART. Lo desarrolla el usuario yunussgultekiin y se publica bajo licencia MIT en Hugging Face.

El modelo sigue el enfoque FOMO (Faster Objects, More Objects) de Edge Impulse: en lugar de predecir cajas delimitadoras, genera un mapa de calor sobre una rejilla de 12 x 12 con 5 canales de clase a partir de entradas de 96 x 96 pixeles. Con solo 26.053 parametros y 8,65 millones de multiply-adds, esta pensado para inferencia en microcontroladores con recursos muy limitados, donde un modelo de deteccion convencional no cabria.

Su relevancia radica en que demuestra un flujo completo y reproducible de extremo a extremo para edge AI: conjunto de datos etiquetado con asistencia de modelos grandes (LLMDet, Grounding DINO, SAM 2.1), validacion cruzada agrupada, exportacion a ONNX y TFLite Micro int8, firmware Arduino y visor de escritorio en Qt 6. Los resultados son medidos y honestos: macro F1 fuera de fold de 0,926 en fp32 y 0,924 en int8, con una debilidad conocida y cuantificada frente al cambio de superficie de mesa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo FOMO con backbone MobileNetV2 0.5 (mobilenetv2_050) |
| Parametros totales | 26.053 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 96 x 96 pixeles) |
| Tipos de cuantizacion | fp32 y int8 per-channel; int4 evaluado y descartado (macro F1 0,274) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | PyTorch, ONNX (opset 21), TFLite Micro int8 (Edge Impulse) |

## Arquitectura y entrenamiento

El modelo emplea un backbone MobileNetV2 con factor de ancho 0,5 (`mobilenetv2_050`) inicializado con pesos de ImageNet, adaptado a la cabeza FOMO que produce una rejilla de 12 x 12 con 5 canales de clase sobre una entrada de 96 x 96. La salida es un mapa de calor por clase en lugar de cajas delimitadoras, lo que reduce drasticamente el coste computacional: 8,65 millones de multiply-adds por inferencia.

El entrenamiento se realizo en PyTorch 2.15.0 con timm 1.0.32 y aumentos de datos con albumentations (version >= 2.0.8). El conjunto de datos, `yunussgultekiin/tabletop-produce`, se etiqueto con asistencia de modelos grandes: LLMDet large, Grounding DINO base y SAM 2.1 tiny, con informacion de ejecucion registrada en `labeling_run.json`. La evaluacion usa validacion cruzada agrupada con macro F1 fuera de fold de 0,926 (error estandar 0,009) y un conjunto de test retenido de 68 imagenes con 0,931. La exportacion a ONNX es fiel: diferencia maxima de salida de 1,7e-6 y 100 % de acuerdo en detecciones sobre las 68 imagenes de test. La cuantizacion int8 per-channel reduce el macro F1 fuera de fold en 0,008 y da 0,924 en test, reduciendo los pesos de 99.540 a 44.444 bytes.

## Capacidades

- Deteccion de objetos sobre rejilla (FOMO) para cinco clases de frutas y verduras.
- Inferencia en microcontrolador ESP32-CAM con 1,6 s por inferencia mientras el video se transmite a 22 fps.
- Exportacion a ONNX y TFLite Micro int8 para despliegue en hardware embebido.
- Explicabilidad: en pruebas de oclusion, el 97,6 % de las detecciones verdaderas positivas (122 de 125) tienen su pico dentro del objeto correcto; las atribuciones int8 y fp32 correlacionan a 0,99.
- Flujo de streaming: el firmware envia frames JPEG por UART a 921.600 baudios y un visor Qt 6 en escritorio muestra video y detecciones.
- Salida opcional en pantalla OLED SSD1306 con las ultimas 5 detecciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision puro).

## Casos de uso

- Clasificacion de frutas y verduras en entornos de cocina o laboratorio: el modelo detecta cinco clases sobre una mesa con una rejilla de 12 x 12, adecuado para prototipos de inventario visual o educacion en edge AI.
- Prototipado de sistemas embebidos de bajo coste: sirve como referencia reproducible para llevar un detector CNN a un ESP32-CAM con PSRAM, incluyendo firmware, protocolo de paquetes y visor de escritorio.
- Monitorizacion de lineas de montaje sencillas: con una camara fija sobre una cinta, el modelo puede contar o verificar presencia de articulos a intervalos de 4 segundos, suficiente para procesos lentos.
- Investigacion en TinyML y cuantizacion: el proyecto documenta el impacto de int8 frente a fp32 (perdida de 0,008 en macro F1) y el fracaso de int4 (0,274), util como caso de estudio metodologico.
- Educacion y formacion tecnica: el repositorio incluye CI, tests de host, pipeline de etiquetado asistido por modelos grandes y firmware Arduino, ideal para ensenar el ciclo completo de un proyecto de IA en el borde.
- Sistemas de bajo consumo con OLED: la integracion con SSD1306 permite mostrar las ultimas 5 detecciones sin necesidad de un ordenador, util en instalaciones autonomas de demostracion.
- Evaluacion de robustez ante dominio: el autor documenta la caida a 0,419 de macro F1 al cambiar de superficie de mesa, lo que lo convierte en un ejemplo practico para estudiar generalizacion de dominio en modelos diminutos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro F1 fuera de fold (fp32) | 0,926 (error estandar 0,009) |
| Macro F1 en test retenido (68 imagenes, fp32) | 0,931 |
| Macro F1 fuera de fold (int8 per-channel) | 0,918 (perdida de 0,008) |
| Macro F1 en test (int8) | 0,924 |
| Macro F1 en test (int4) | 0,274 (descartado) |
| Diferencia maxima ONNX vs PyTorch | 1,7e-6 |
| Acuerdo de detecciones ONNX vs PyTorch | 100 % (68 imagenes) |
| Detecciones con pico en el objeto correcto (oclusion) | 97,6 % (122 de 125) |
| Correlacion de atribuciones int8 vs fp32 | 0,99 |
| Macro F1 en otra superficie de mesa (modelo entrenado en una) | 0,419 |
| Macro F1 entrenado en ambas superficies | 0,922 y 0,935 |
| Tiempo de inferencia en ESP32-CAM | 1,6 s |
| Tasa de video en streaming | 22 fps |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; los datos anteriores son las metricas especificas del proyecto.

## Requisitos de hardware

- VRAM para inferencia en escritorio: irrelevante; el modelo pesa 99.540 bytes en fp32 y 44.444 bytes en int8, por lo que cabe en cualquier GPU o CPU moderna.
- Hardware de despliegue principal: placa AI-Thinker ESP32-CAM con PSRAM obligatoria (el firmware asigna los buffers grandes alli), camara OV5640 sin filtro IR-cut a QVGA 320 x 240, calidad JPEG 12 y reloj de sensor a 20 MHz.
- Pantalla opcional: OLED SSD1306 de 128 x 64 por I2C en la direccion 0x3C, con SDA en GPIO 13 y SCL en GPIO 14 (I2C por software).
- Inferencia: 1,6 s por ejecucion en la propia placa ESP32-CAM, ejecutando el modelo cada 4 segundos sobre una copia del frame mientras el video se transmite a 22 fps por UART a 921.600 baudios.
- Opciones de despliegue: TensorFlow Lite Micro int8 mediante la libreria Edge Impulse `esp32-produce-fomo_inferencing` 1.0.3 (deploy version 3, sin compilacion EON), Arduino ESP32 core 3.3.12, ONNX Runtime >= 1.29.0 en escritorio y PyTorch para reentrenamiento.
- Visor de escritorio: aplicacion Qt 6.4 o superior (Gui, Widgets, SerialPort, Charts, Test) compilada con CMake 3.21 o superior en C++20, sobre un ordenador con adaptador USB-serial (prefiere FTDI, vendor ID 0x0403).
- No requiere GPU dedicada ni cabe en categorias tipo RTX 4090, A100 o H100: el destino es el microcontrolador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESP32-CAM Produce FOMO | 26.053 | 96 x 96, rejilla 12 x 12 | Macro F1 0,926-0,931 | MIT | Hugging Face y GitHub |
| FOMO de Edge Impulse (generico) | no disponible | no disponible | no disponible | no disponible | Edge Impulse |
| MobileNetV2 0.5 clasificacion estandar | ~350.000 | 224 x 224 | no disponible en la informacion | Apache 2.0 en timm | timm / PyTorch Hub |
| Detector CNN generico en ESP32 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Sensibilidad a la superficie de mesa: un modelo entrenado en una sola superficie obtiene solo 0,419 de macro F1 en la otra; entrenar con ambas superficies eleva el resultado a 0,922 y 0,935. Es imprescindible incluir variabilidad de fondo en el entrenamiento.
- Dominio muy acotado: solo cinco clases de frutas y verduras sobre superficies de mesa, con entrada de 96 x 96 pixeles; no detecta objetos fuera de ese dominio ni a distancias o angulos no vistos.
- Cuantizacion: int8 introduce una perdida pequena (0,008 en macro F1 fuera de fold), pero int4 degrada el rendimiento hasta 0,274 en test y no es viable.
- Dependencia de PSRAM: el firmware de ESP32-CAM requiere una placa con PSRAM; sin ella no puede asignar los buffers de imagen e inferencia.
- Rendimiento temporal: la inferencia tarda 1,6 s en la placa y se ejecuta cada 4 s, por lo que no es adecuado para aplicaciones que exijan deteccion en tiempo real por debajo de ese intervalo.
- Limitaciones de etiquetado: las etiquetas se generaron con asistencia de LLMDet, Grounding DINO y SAM 2.1, por lo que heredan los sesgos y errores de esos modelos; el autor publica un informe de calidad de etiquetas en el conjunto de datos.
- Licencia MIT: permite uso comercial y modificacion, pero el proyecto no oferta garantias ni soporte; los modelos de terceros usados en el etiquetado (LLMDet, Grounding DINO, SAM 2.1) tienen sus propias condiciones si se reutilizan esas etapas.
- Sin datos de sesgo demografico ni etnico aplicables al ser un modelo de objetos; el sesgo relevante es de dominio visual (iluminacion, tipo de superficie, camara).
- Modo de razonamiento: no aplica; el modelo no emplea etiquetas think ni capacidades de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunussgultekiin/esp32-produce-fomo
- Conjunto de datos: https://huggingface.co/datasets/yunussgultekiin/tabletop-produce
- Repositorio GitHub: https://github.com/yunussgultekiin/esp32-produce-fomo
- README en GitHub: https://github.com/yunussgultekiin/esp32-produce-fomo#readme
- Carpeta de modelo en Hugging Face: https://huggingface.co/yunussgultekiin/esp32-produce-fomo/tree/main/model
- Carpeta de firmware en Hugging Face: https://huggingface.co/yunussgultekiin/esp32-produce-fomo/tree/main/firmware
- Carpeta de escritorio en Hugging Face: https://huggingface.co/yunussgultekiin/esp32-produce-fomo/tree/main/desktop
- Licencia: https://huggingface.co/yunussgultekiin/esp32-produce-fomo/blob/main/LICENSE
- CI en GitHub Actions: https://github.com/yunussgultekiin/esp32-produce-fomo/actions/workflows/ci.yml
