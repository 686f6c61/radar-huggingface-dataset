# sarthak195/localsight-models

## Resumen

LocalSight models es un repositorio de tres modelos ONNX de pequeno tamano desarrollados por el equipo 26_Plan-9 para el Smart India Hackathon 2026 (problema SIH26171). Forman el nucleo de LocalSight, una extension de navegador que lee la pantalla en el dispositivo del usuario, enmascara datos personales antes de cualquier peticion de red y restaura los valores reales localmente para actuar sobre ellos. El repositorio agrupa tres piezas especializadas: un detector de elementos de interfaz, un reconocedor de entidades nombradas en devanagari y un detector de firmas manuscritas.

Los tres modelos estan disenados para ejecutarse en el dispositivo con requisitos minimos: el mayor pesa 123 MB (NER hindi), el detector de UI 37 MB y el detector de firmas apenas 550 KB. Todos se distribuyen en formato ONNX con licencia Apache 2.0 y el repositorio incluye un manifiesto `files.json` con tamanos y hashes SHA-256 para verificar la integridad de cada descarga. No son modelos generativos: son clasificadores y detectores especializados que se integran en un pipeline de privacidad.

El interes practico reside en su enfoque de privacidad por diseno: el procesamiento ocurre integramente en local, los datos de entrenamiento son sinteticos (sin datos personales reales) y la arquitectura prioriza el despliegue en navegador sobre el rendimiento en benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres modelos: detector de objetos RF-DETR Nano (ui-detector), clasificador de tokens basado en MuRIL (hindi-ner-synth) y red totalmente convolucional (signature) |
| Parametros totales | No disponible (el repositorio indica tamanos en bytes: 123,7 MB, 37,0 MB y 0,55 MB respectivamente) |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MatMulNBits) en ui-detector y hindi-ner-synth; float32 en signature |
| Idiomas soportados | Hindi (devanagari) en el NER; el resto son modelos de vision independientes del idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17 en el detector de UI) |

## Arquitectura y entrenamiento

El detector de UI (`ui-detector-q8.onnx`) es un RF-DETR Nano afinado para localizar diez clases de elementos de pantalla (boton, enlace, cuadro de texto, casilla, boton de radio, selector, icono, imagen, texto y encabezado) en pixeles que el texto de la pagina no puede describir. Usa pesos MatMulNBits de 8 bits con activaciones float32. Se entreno sobre el dataset ScreenParse (CC BY 4.0) y paginas sinteticas propias, con etiquetas remapeadas a diez clases y las capturas cortadas en teselas cuadradas.

El NER hindi (`hindi-ner-synth-v1.onnx`) es un clasificador de tokens que parte de las 8 capas inferiores de `google/muril-base-cased`, con el vocabulario recortado a devanagari y ASCII (75.036 tokens). Se entreno exclusivamente con texto sintetico generado por LocalSight (nombres de Faker, etiquetas de Wikidata y plantillas propias) y se cuantizo a 8 bits. Marca nombres de persona y direcciones postales.

El detector de firmas (`signature-fp32.onnx`) es una red totalmente convolucional pequena entrenada desde cero sobre documentos sinteticos dibujados con fuentes de caligrafia bajo licencia SIL OFL 1.1 o Apache 2.0, y caras sinteticas (SFHQ, MIT). No parte de ningun checkpoint preentrenado.

## Capacidades

- Deteccion de elementos de interfaz en capturas de pantalla: diez clases de componentes visuales con cajas delimitadoras y puntuaciones de clase.
- Reconocimiento de entidades nombradas en texto devanagari: nombres de persona y direcciones postales.
- Deteccion de firmas manuscritas en documentos escaneados o capturas.
- Ejecucion integramente en el dispositivo (on-device), sin envio de datos a servidores.
- Verificacion de integridad de pesos mediante manifiesto con SHA-256 y direcciones fijadas a un commit.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales generativas.

## Casos de uso

- Enmascaramiento de datos personales en el navegador: el NER hindi detecta nombres y direcciones en texto devanagari antes de que la extension envie una peticion de red, sustituyendo los valores por marcadores y restaurandolos localmente tras la respuesta.
- Automatizacion de formularios web: el detector de UI localiza botones, cuadros de texto y selectores en pantallas donde el DOM no expone etiquetas utiles, permitiendo a la extension interactuar con ellos.
- Deteccion de firmas en tramites digitales: el modelo de firmas identifica si un documento contiene una firma manuscrita antes de decidir si requiere verificacion adicional o enmascaramiento.
- Cumplimiento de privacidad en extensiones de productividad: al procesar todo en local, la extension puede operar sobre pantallas con datos sensibles sin cumplir requisitos de transferencia internacional de datos.
- Clasificacion de capturas para auditoria: el detector de UI puede etiquetar elementos de pantalla en capturas almacenadas para construir indices o buscar componentes concretos.
- Filtrado previo en pipelines de OCR: el detector de UI identifica regiones de texto, encabezados e imagenes para dirigir el OCR solo a las zonas relevantes, reduciendo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las cifras de precision provienen del arnes de evaluacion del proyecto y se muestran el dia de la presentacion, sin incluirlas en el repositorio.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todos los casos; el modelo mayor (NER hindi) ocupa 123,7 MB en disco y el detector de UI 37 MB.
- GPU recomendadas: no requiere GPU dedicada; disenado para ejecucion en CPU dentro del navegador mediante ONNX Runtime Web o en un portatil convencional.
- Cabe en cualquier GPU consumer y en la mayoria de dispositivos moviles modernos.
- Opciones de despliegue: ONNX Runtime (web, Python, C++), integracion directa en extensiones de navegador mediante el manifiesto `files.json`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| LocalSight ui-detector | Detector de UI (RF-DETR Nano) | 37 MB | Apache 2.0 | Hugging Face, ONNX |
| LocalSight hindi-ner-synth | NER devanagari (MuRIL, 8 capas) | 123,7 MB | Apache 2.0 | Hugging Face, ONNX |
| LocalSight signature | Detector de firmas (FCN) | 0,55 MB | Apache 2.0 | Hugging Face, ONNX |
| RF-DETR Nano COCO | Detector de objetos generico | No disponible | Apache 2.0 | Checkpoint base |
| google/muril-base-cased | Codificador multilingue (12 capas) | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Precision no documentada en el repositorio: las cifras de evaluacion no se publican junto a los pesos.
- El NER hindi se entreno solo con texto sintetico; su comportamiento sobre texto real en devanagari no esta validado en la model card.
- El detector de UI se entreno sobre un subconjunto de ScreenParse y paginas sinteticas; puede degradarse en interfaces fuera de esa distribucion.
- El detector de firmas se entreno con documentos sinteticos; no se ha validado con firmas reales escaneadas.
- La atribucion de ScreenParse (CC BY 4.0) se mantiene junto a los pesos, pero la model card senala que no esta resuelto si los terminos del dataset alcanzan a los pesos entrenados.
- No hay datos sobre sesgos, tasas de alucinacion (no aplica a modelos discriminativos) ni cobertura de idiomas mas alla del hindi en el NER.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero la atribucion a ScreenParse debe conservarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sarthak195/localsight-models
- Dataset ScreenParse: https://huggingface.co/datasets/docling-project/screenparse
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Modelo base MuRIL: `google/muril-base-cased` (referenciado en la model card, sin URL explicita)
- Manifiesto de ficheros: `files.json` en la raiz del repositorio
