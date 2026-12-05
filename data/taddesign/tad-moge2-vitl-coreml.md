# TadDesign/tad-moge2-vitl-coreml

## Resumen

Tad-moge2-vitl-coreml es una conversión a CoreML del modelo MoGe-2 ViT-L en su variante "normal", desarrollado originalmente por Microsoft Research (repositorio `microsoft/MoGe`). Se trata de un modelo de estimación de geometría monocular cuyo propósito es recuperar un mapa de puntos 3D (point map) a partir de una única imagen RGB, lo que permite reconstruir la estructura de una escena sin necesidad de sensores de profundidad dedicados. La conversión la firma TadDesign y está pensada para ejecutarse en el Neural Engine de dispositivos iOS dentro de la aplicación TAD Scan, orientada a la captura de estancias mediante fotografías.

El modelo original emplea una arquitectura transformer de tipo Vision Transformer (ViT-Large) adaptada a la predicción de geometría métrica afín-invariante. Esta variante CoreML fija la entrada a 392x294 píxeles (equivalente a 21x28 = 588 tokens) y cuantiza los pesos a FP16, lo que reduce el peso del paquete a unos 0,7 GB. La salida son dos tensores: un mapa de puntos `points` de forma (1, 3, 196, 259) y una máscara de validez `mask` de forma (1, 196, 259).

Su relevancia es práctica: demuestra que un modelo de geometría monocular de tamaño ViT-L puede ejecutarse en tiempo real sobre hardware móvil de Apple (aproximadamente 0,13 s por fotograma en un iPhone 14 Pro) usando el Neural Engine, lo que habilita captura de interiores y reconstrucción 3D sin depender de la nube ni de hardware especializado. La licencia es MIT, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large) para estimacion de geometria monocular (MoGe-2) |
| Parametros totales | no disponible (variante ViT-L; el numero exacto no se especifica en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 392x294 px = 588 tokens) |
| Tipos de cuantizacion | FP16 (unico formato publicado en este repo) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | CoreML `.mlpackage` (pesos en `weight.bin`, FP16) |

## Arquitectura y entrenamiento

El modelo subyacente, MoGe-2 de Microsoft, es un transformer de vision (ViT-Large) entrenado para estimar geometria monocular: a partir de una imagen predice un mapa de puntos 3D afín-invariante junto con una mascara de validez que indica que pixeles son fiables. La innovacion principal de la familia MoGe es la prediccion de geometria métrica con invarianza afín, lo que permite recuperar profundidad y estructura 3D sin calibracion explicita de la camara, y manejar escenas con puntos fuera del frustum visible.

Esta conversión concreta no aporta información sobre el dataset de entrenamiento original, el número de tokens vistos ni si hubo fases de ajuste fino con RLHF o DPO; esos detalles pertenecen a la model card original de `Ruicheng/moge-2-vitl-normal`, que no se incluye en la información proporcionada. La conversión a CoreML fija la resolución de entrada a 392x294 y exporta el modelo en FP16, con el objetivo de maximizar el rendimiento en el Neural Engine de Apple. El paquete incluye checksums SHA-256 de los ficheros `Manifest.json`, `model.mlmodel` y `weight.bin`.

## Capacidades

- Estimacion de profundidad y geometria monocular a partir de una unica imagen RGB.
- Generacion de un mapa de puntos 3D afín-invariante (`points`, forma 1x3x196x259).
- Prediccion de una mascara de validez (`mask`, forma 1x196x259) que filtra regiones no fiables.
- Ejecucion en el Neural Engine de iOS mediante CoreML (`.cpuAndNeuralEngine`).
- Inferencia en tiempo real: aproximadamente 0,13 s por fotograma en iPhone 14 Pro.
- Orientado a captura de interiores basada solo en fotografia (sin LiDAR).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Captura de interiores con el movil: la app TAD Scan usa el modelo para reconstruir la geometria de una habitacion a partir de fotos, sustituyendo o complementando sensores de profundidad dedicados.
- Escaneo 3D sin LiDAR: dispositivos iOS sin sensor de profundidad pueden obtener mapas de puntos densos a partir de imagenes, habilitando funciones de realidad aumentada y medicion.
- Realidad aumentada en tiempo real: la latencia de unos 0,13 s por fotograma permite insertar objetos virtuales anclados a la geometria estimada de la escena.
- Digitalizacion de espacios para inmobiliaria: generar modelos 3D aproximados de viviendas a partir de fotografias tomadas con el telefono.
- Preprocesado para pipelines de vision: el mapa de puntos y la mascara de validez sirven como entrada a etapas posteriores de reconstruccion, segmentacion o navegacion.
- Prototipado en investigacion movil: permite experimentar con geometria monocular directamente en dispositivo, sin enviar imagenes a un servidor.
- Aplicaciones de inventario o medicion de objetos: estimar dimensiones relativas de objetos en una escena a partir de la profundidad recuperada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento concreto es la latencia medida en la model card: aproximadamente 0,13 s por fotograma en un iPhone 14 Pro ejecutando en el Neural Engine.

## Requisitos de hardware

- Inferencia en dispositivo iOS con Neural Engine (el modelo esta exportado para `.cpuAndNeuralEngine`).
- Tamano del paquete: aproximadamente 0,7 GB en FP16.
- Latencia medida: aproximadamente 0,13 s por fotograma en iPhone 14 Pro.
- No esta pensado para GPU de escritorio ni para servidores; no se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo CoreML de vision).
- No se dispone de datos de VRAM ni de requisitos para GPU de consumo tipo RTX 4090, A100 o H100, ya que el modelo esta orientado a Apple Silicon / Neural Engine.
- El despliegue se realiza mediante CoreML en apps iOS; no se documentan otras plataformas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de estimacion de profundidad monocular (como Depth Anything, MiDaS o Metric3D) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo de vision sin capacidades de lenguaje: no genera texto, no razona y no soporta instrucciones.
- Entrada fija a 392x294 píxeles; resoluciones distintas requieren reescalado y pueden degradar la calidad de la geometria.
- Solo se publica la variante FP16 en CoreML; no hay versiones GGUF, safetensors ni otras cuantizaciones en este repo.
- La calidad de la geometria depende de la escena; la mascara de validez debe usarse para descartar regiones poco fiables.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica el concepto de alucinacion de lenguaje, pero si errores de estimacion de profundidad en escenas ambiguas).
- Aunque la licencia es MIT, conviene revisar la licencia del modelo original de Microsoft (`Ruicheng/moge-2-vitl-normal`) antes de un uso comercial.
- El modelo esta atado al ecosistema CoreML/Apple; no es portable directamente a otras plataformas sin reconversion.
- No se especifican los idiomas soportados porque el modelo no procesa lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TadDesign/tad-moge2-vitl-coreml
- Repositorio original de MoGe (Microsoft): https://github.com/microsoft/MoGe
- Modelo original en Hugging Face: https://huggingface.co/Ruicheng/moge-2-vitl-normal
