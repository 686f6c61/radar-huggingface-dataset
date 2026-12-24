# UGREENDEV/RK182X-CNN-YOLO26s

## Resumen

CNN-YOLO26s-T20 es un modelo de deteccion de objetos basado en una red convolucional YOLO (familia YOLO26, variante "s") convertido al formato RKNN por UGREENDEV para ejecutarse sobre los SoC con NPU Rockchip de la plataforma RK182X (chips RK1820 y RK1828). El modelo deriva del repositorio ultralytics/ultralytics y se distribuye como artefactos RKNN ya compilados, no como pesos en PyTorch, con una unica configuracion publicada: resolucion de entrada 640x640, cuantizacion w8a8 (pesos y activaciones de 8 bits) y un unico nucleo NPU.

Su relevancia actual reside en el despliegue edge: permite ejecutar deteccion de objetos asequible y de baja latencia sobre hardware Rockchip sin necesidad de recompilar el modelo, siempre que el entorno coincida con la version de runtime RKNN documentada (v1.1.0) y el driver del dispositivo. Al ser un modelo puramente convolucional orientado a inferencia en NPU, no ofrece capacidades generativas, de razonamiento ni multilingues; su funcion es exclusivamente de vision por computador para deteccion.

La ficha se publica a fecha de 24 de diciembre de 2026. El repositorio tiene un tamano reportado de 0,0 GB, 0 descargas y 0 likes, y fue creado el 19 de noviembre de 2026 con ultima actualizacion el 17 de diciembre de 2026. El modelo original esta bajo licencia GNU Affero General Public License v3.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (YOLO, familia YOLO26, variante "s"), convertida a RKNN |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | w8a8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | other; el modelo fuente se distribuye bajo GNU Affero General Public License v3.0 |
| Formato de pesos | RKNN (runtime version v1.1.0); sin safetensors ni GGUF publicados |
| Tamano del repositorio | 0,0 GB |
| Resolucion de entrada | 640x640 |
| Nucleos NPU | 1 |
| Chips soportados | RK1820, RK1828 (etiqueta de chip RK182X) |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional de deteccion de objetos del tipo YOLO, en la variante "s" de la familia YOLO26 y convertida al formato RKNN mediante el flujo de compilacion de Rockchip. La model card indica que el modelo fuente procede de ultralytics/ultralytics y que la conversion corresponde a la version de runtime RKNN v1.1.0, compilada para un unico nucleo NPU con cuantizacion w8a8 y entrada de 640x640 pixeles. Los parametros totales, el numero de capas y la estructura exacta del backbone no se detallan en la informacion disponible.

No se documenta en la informacion proporcionada el proceso de entrenamiento: no constan el numero de tokens o imagenes, la composicion del dataset, si se aplico RLHF, DPO ni tecnicas de aumento de datos. Tampoco se mencionan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal, ya que el modelo no usa atencion ni generacion autoregresiva. La unica innovacion documentada es de despliegue: la conversion a RKNN con cuantizacion w8a8 para ejecutar la red en la NPU de los chips RK1820 y RK1828.

## Capacidades

- Deteccion de objetos en imagenes a resolucion fija de 640x640, con salida de cajas y clases segun el formato YOLO.
- Inferencia acelerada por NPU sobre los SoC RK1820 y RK1828 mediante el runtime RKNN v1.1.0.
- Cuantizacion w8a8 lista para produccion, que reduce huella de memoria y tiempo de inferencia respecto a los pesos en punto flotante.
- Verificacion de integridad de los artefactos mediante ficheros SHA256SUMS incluidos en cada directorio de configuracion.
- No soporta tool calling ni function calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos "thinking", vision generativa o audio.
- No es un modelo de lenguaje ni admite prompts en lenguaje natural.

## Casos de uso

- Vigilancia y seguridad perimetral en camaras edge: el modelo procesa fotogramas de 640x640 sobre un SoC RK1820 o RK1828 y detecta personas u objetos directamente en el dispositivo, evitando enviar video a la nube y reduciendo el ancho de banda.
- Inspeccion industrial en linea de produccion: al ejecutarse en NPU con cuantizacion w8a8, puede integrarse en un PLC o controlador industrial para detectar defectos o piezas mal posicionadas en tiempo real sobre cadenas de fabricacion.
- Inventario y conteo automatico en comercio minorista: el modelo detecta y cuenta productos en estanterias a partir de imagenes capturadas por camaras locales, con la ventaja de que toda la inferencia ocurre en el hardware empotrado sin dependencia de conectividad.
- Robotica movil y automatizacion: en robots de almacen o vehiculos autonomos de baja velocidad, el modelo proporciona deteccion de obstaculos y objetos con latencia consistente sobre la NPU integrada del SoC.
- Agricultura de precision: deteccion de plagas, madurez de frutos o malas hierbas a partir de imagenes capturadas por drones o estaciones de campo equipadas con chips Rockchip RK1820 o RK1828.
- Deteccion de intrusiones en instalaciones IoT: integracion en camaras IP domesticas o industriales con hardware Rockchip para activar alertas locales cuando se detecta presencia de personas o vehiculos.
- Analisis de aforo y trafico peatonal: el modelo puede contar personas en imagenes fijas de 640x640 en pasillos, estaciones o eventos, sirviendo de base para sistemas de control de aforo con procesamiento local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware de ejecucion obligatorio: SoC Rockchip RK1820 o RK1828, con NPU RK182X; el modelo no esta pensado para ejecutarse en GPU generica.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente. La model card indica comprobar la version en el dispositivo con el comando `rknn-smi -v` antes de la ejecucion.
- Configuracion: un unico nucleo NPU, entrada 640x640, cuantizacion w8a8.
- VRAM/RAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no aplica; no se proporcionan requisitos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el artefacto es RKNN para NPU Rockchip.
- Opciones de despliegue: propietario del ecosistema Rockchip RKNN (runtime v1.1.0); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Integridad de despliegue: debe ejecutarse `sha256sum -c SHA256SUMS` en el directorio de configuracion `YOLO26s-640x640-w8a8-1` antes de desplegar, y usar conjuntamente todos los ficheros de la configuracion seleccionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CNN-YOLO26s-T20 (UGREENDEV) | CNN YOLO26s en RKNN | no disponible | 640x640 | other; fuente AGPL v3.0 | Hugging Face, runtime RKNN v1.1.0 |
| ultralytics/ultralytics (modelo fuente) | CNN YOLO26 | no disponible | variable | AGPL v3.0 | GitHub y Hugging Face, pesos PyTorch |
| Otras variantes YOLO (no esta en la informacion) | CNN YOLO | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otras variantes de YOLO26 o con modelos comparables no esta documentada en la informacion proporcionada; los unicos datos confirmados son que CNN-YOLO26s-T20 deriva de ultralytics/ultralytics y que se distribuye como artefactos RKNN para chips RK1820 y RK1828.

## Limitaciones y advertencias

- Alcance funcional acotado: el modelo solo realiza deteccion de objetos; no genera texto, no razona y no soporta prompt natural. Cualquier expectativa de un modelo de lenguaje es incorrecta.
- Compatibilidad de hardware muy estricta: unicamente funciona en chips RK1820 y RK1828 con el runtime RKNN v1.1.0 y el driver correspondiente; una version distinta puede impedir la ejecucion.
- Ausencia de datos publicados de rendimiento: no hay benchmarks que permitan estimar precision (mAP) ni latencia en el repositorio.
- Riesgo de alucinacion aplicado a vision: como todo detector, puede producir falsos positivos y falsos negativos; sin datos de mAP publicados no es posible calibrar umbrales de confianza a priori.
- Licencia AGPL v3.0 sobre el modelo fuente: implica obligaciones copyleft que deben revisarse para cualquier uso comercial o distribuido; la licencia del artefacto RKNN se etiqueta como "other" y debe consultarse el fichero NOTICE y los terminos de RKNN Toolkit y RKNN Runtime.
- Repositorio con 0 descargas y 0 likes: no hay evidencia publica de uso o validacion comunitaria.
- Resolucion fija de 640x640: el despliegue debe redimensionar las imagenes a ese tamano, lo que puede degradar la deteccion de objetos muy pequenos en escenas de alta resolucion.
- Documentacion limitada a la configuracion publicada (`YOLO26s-640x640-w8a8-1`); no existen variantes de cuantizacion alternativas en el repositorio.
- Sesgos conocidos: no se documentan sesgos especificos; al no conocerse el dataset de entrenamiento del modelo fuente, no puede evaluarse su comportamiento en dominios no representados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-CNN-YOLO26s
- Modelo fuente (GitHub): https://github.com/ultralytics/ultralytics
- Directorio de configuracion: https://huggingface.co/UGREENDEV/RK182X-CNN-YOLO26s/tree/main/YOLO26s-640x640-w8a8-1
- Fichero README en ingles: https://huggingface.co/UGREENDEV/RK182X-CNN-YOLO26s/blob/main/README.md
- Fichero README en chino: https://huggingface.co/UGREENDEV/RK182X-CNN-YOLO26s/blob/main/README_CN.md
- Licencia: https://huggingface.co/UGREENDEV/RK182X-CNN-YOLO26s/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/UGREENDEV/RK182X-CNN-YOLO26s/blob/main/NOTICE
