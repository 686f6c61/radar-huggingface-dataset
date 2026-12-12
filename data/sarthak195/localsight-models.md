# sarthak195/localsight-models

## Resumen

LocalSight models es una coleccion de tres modelos ONNX de pequeno tamano disenados para ejecutarse en el dispositivo del usuario como parte de la extension de navegador LocalSight. La extension lee el contenido de la pantalla, enmascara los datos personales antes de cualquier peticion de red y restaura los valores reales localmente para actuar sobre ellos. El proyecto fue desarrollado por el equipo 26_Plan-9 en el marco del SIH 2026 (problem statement SIH26171) y publicado por el usuario sarthak195.

Los tres modelos cubren tareas complementarias de privacidad: un detector de elementos de interfaz (RF-DETR Nano fine-tuneado para localizar diez tipos de elementos de pantalla), un reconocedor de entidades nombradas en texto devanagari (basado en las ocho capas inferiores de MuRIL) y un detector de firmas manuscritas (red totalmente convolucional). Todos se distribuyen en formato ONNX, con cuantizacion de 8 bits en los dos primeros y float32 en el detector de firmas.

La relevancia del conjunto reside en su enfoque de privacidad por diseno: inferencia local, sin datos reales en el entrenamiento (solo texto e imagenes sinteticas) y verificacion de integridad de los pesos mediante tamano y sha256 fijados en el manifiesto de la extension. La licencia Apache-2.0 facilita su reutilizacion comercial, aunque el rendimiento medido no se publica en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres modelos: detector de objetos RF-DETR Nano; clasificador de tokens MuRIL (8 capas inferiores); CNN totalmente convolucional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no son modelos MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MatMulNBits) en ui-detector y hindi-ner-synth; float32 en signature |
| Idiomas soportados | hindi/devanagari (hindi-ner-synth); el resto no depende de idioma |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17 en ui-detector); tokenizer JSON |

## Arquitectura y entrenamiento

El detector de interfaz parte del checkpoint RF-DETR Nano de COCO (rfdetr 1.11.0, Apache-2.0) y se fine-tunea para localizar diez clases de elementos de pantalla: boton, enlace, campo de texto, casilla, radio, selector, icono, imagen, texto y encabezado. Se entrena con el dataset ScreenParse y paginas sinteticas propias; las capturas cuyo texto coincidia con patrones de datos personales se eliminaron, las etiquetas se remapearon a las diez clases y las imagenes se cortaron en teselas cuadradas. La salida son cajas y puntuaciones de clase, con pesos MatMulNBits de 8 bits y activaciones float32.

El reconocedor de nombres en devanagari parte de `google/muril-base-cased`, conserva las ocho capas inferiores y recorta el vocabulario a devanagari y ASCII (75.036 tokens). Se entrena exclusivamente con texto sintetico generado por LocalSight (nombres de Faker, etiquetas de Wikidata y plantillas propias) y se cuantiza a 8 bits. El detector de firmas es una red totalmente convolucional entrenada desde cero sobre documentos sinteticos dibujados con fuentes manuscritas bajo SIL OFL 1.1 o Apache-2.0 y caras sinteticas (SFHQ, MIT); ocupa aproximadamente medio megabyte en float32. En ningun caso se usaron datos personales reales.

## Capacidades

- Deteccion de elementos de interfaz en pixeles: cajas y puntuaciones para diez clases de elementos de pantalla.
- Reconocimiento de entidades nombradas en texto devanagari: marca nombres de persona y direcciones postales.
- Deteccion de firmas manuscritas en documentos escaneados o capturas.
- Inferencia completamente local en el navegador mediante ONNX, sin peticiones de red para el calculo.
- Verificacion de integridad de los pesos contra tamano y sha256 fijados en el manifiesto de la extension.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: son modelos de vision y etiquetado, no generativos.

## Casos de uso

- Enmascarado de datos personales en formularios web: el detector de interfaz localiza campos y el NER identifica nombres y direcciones en devanagari antes de enviar cualquier dato a un servicio remoto.
- Extension de navegador con privacidad por diseno: los tres modelos se ejecutan en el dispositivo y la extension solo transmite texto ya enmascarado, lo que reduce la superficie de exposicion de datos.
- Automatizacion de tramites con documentos en hindi: el NER marca nombres y direcciones postales en formularios y documentos para su redaccion o sustitucion por marcadores.
- Verificacion de firmas en la validacion de documentos: el detector de firmas localiza la firma manuscrita en una captura para recortarla o comprobar su presencia antes de procesarla.
- Extraccion de estructura de pantallas: el detector de interfaz permite construir un mapa de elementos (botones, enlaces, campos) util para pruebas automatizadas de accesibilidad o de UI.
- Procesamiento offline en entornos con conectividad limitada: al ser modelos ONNX pequenos (37 MB el detector, menos de 1 MB el tokenizer y medio megabyte el detector de firmas), pueden ejecutarse sin GPU dedicada.
- Filtrado previo en pipelines de scraping etico: el detector elimina capturas con datos personales y el NER redacta el texto antes de almacenarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las cifras de precision provienen del arnes de evaluacion del proyecto y no se incluyen en la ficha.

## Requisitos de hardware

- VRAM estimada: no disponible; por tamano, el detector de interfaz (37 MB en 8 bits) y el detector de firmas (aproximadamente 0,5 MB) caben en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; el diseno apunta a ejecucion en el dispositivo del usuario, tipicamente CPU del navegador mediante ONNX Runtime Web o similar.
- Cabe en GPU consumer: si, con amplio margen, dado el reducido tamano de los pesos.
- Opciones de despliegue: ONNX Runtime (incluida la variante web para extensiones de navegador); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalSight models | Deteccion UI + NER devanagari + firmas | no disponible | no disponible | Apache-2.0 | Hugging Face (ONNX) |
| RF-DETR Nano (base) | Detector de objetos | no disponible | no aplica | Apache-2.0 | Roboflow / rfdetr |
| MuRIL base | Codificador multilingue | no disponible | no disponible | Apache-2.0 | Hugging Face (google/muril-base-cased) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se publican cifras de precision, recall ni latencia; la evaluacion queda en manos del arnes del proyecto.
- El NER solo cubre devanagari y nombres de persona y direcciones postales; no se documentan otras entidades ni otros idiomas.
- El detector de interfaz se limita a diez clases y no interpreta el contenido semantico de los elementos.
- El detector de firmas se entrena solo con datos sinteticos; su generalizacion a documentos reales no esta cuantificada.
- El detector de interfaz es derivado de ScreenParse (CC BY 4.0); la model card reconoce que no esta resuelto si los terminos del dataset alcanzan a los pesos entrenados, por lo que la atribucion se mantiene junto a los pesos.
- Aunque la licencia es Apache-2.0, conviene revisar las obligaciones de atribucion de ScreenParse antes de un uso comercial.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la deteccion y el etiquetado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sarthak195/localsight-models
- Dataset ScreenParse: https://huggingface.co/datasets/docling-project/screenparse
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Modelo base MuRIL: https://huggingface.co/google/muril-base-cased
