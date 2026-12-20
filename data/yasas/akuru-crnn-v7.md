# yasas/akuru-crnn-v7

## Resumen

akuru-crnn-v7 es un sistema de OCR de codigo abierto desarrollado por el usuario yasas, disenado para leer texto impreso en sinhala, ingles y tamil a partir de fotografias, escaneos, capturas de pantalla y carteles decorados. El sistema se compone de dos redes pequenas: un detector de lineas de texto (10,1 M de parametros) que localiza lineas completas, incluidas las inclinadas y curvadas, y un lector CRNN con decodificacion CTC (5,0 M de parametros) que convierte una linea en texto Unicode en forma NFC.

La relevancia de este modelo radica en su enfoque hacia el despliegue offline en dispositivos moviles: ambos modelos se distribuyen tambien como paquetes Core ML (iOS 17+) con pesos en fp16 e int8, con tamanos de 10,2 MB y 5,1 MB respectivamente. Es la evolucion de akuru-crnn-v4, que solo soportaba sinhala e ingles, y anade soporte para tamil moderno y un detector de lineas propio que mejora notablemente el rendimiento en paginas completas y carteles decorados.

El proyecto se publica bajo licencia CC BY 4.0, utiliza PyTorch como libreria principal y el repositorio ocupa aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes: detector de lineas (10,1 M de parametros) y lector CRNN + CTC (5,0 M de parametros) |
| Parametros totales | 15,1 M (10,1 M detector + 5,0 M lector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision OCR, no de lenguaje) |
| Tipos de cuantizacion | fp32 (safetensors), fp16 e int8 (Core ML) |
| Idiomas soportados | Sinhala (si), ingles (en), tamil (ta) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (32-bit floats) y Core ML (.mlpackage) |

## Arquitectura y entrenamiento

El sistema se divide en dos componentes independientes. El detector de lineas es una red convolucional que predice cinco mapas por pixel: puntuacion de texto (logit), distancia logaritmica a los bordes superior e inferior de la linea en unidades de 16 px, y la direccion de lectura (x, y). El lector es una red CRNN con decodificacion CTC greedy que produce logits de forma (1, W/4, 248), donde 248 es el numero de clases del charset (la clase 0 es el blank de CTC). La entrada del lector es una imagen en escala de grises de 48 px de alto y anchos de 320, 640 o 960 px, normalizada con (pixel/255 - 0,5) / 0,5.

El lector se ajusto fino a partir de versiones anteriores usando lineas sinteticas en los tres alfabetos (renderizadas con HarfBuzz y WebKit con ruido intenso), lineas recortadas de carteles y documentos sinteticos, y 186.041 lineas impresas reales del dataset pathnirvana/sinhala-pali-ocr-lines (CC BY 4.0), que incluye las Sri Lankan Acts de avishadilhara/sinhala-ocr-lk-acts-1010. El detector se entreno desde cero con 44.683 paginas sinteticas de carteles y documentos, algunas curvadas en arcos y circulos. El repositorio incluye codigo de referencia en `akuru/` para preprocesado, decodificacion CTC, enderezado de lineas curvas (`ribbons.py`) y eliminacion de marcas de agua (`watermarks.py`).

## Capacidades

- Reconocimiento de texto impreso en sinhala, ingles y tamil, con salida en Unicode NFC.
- Deteccion de lineas de texto completas, incluidas lineas inclinadas y curvadas.
- Procesamiento de paginas completas (`read_page`) o de lineas individuales (`read_line`).
- Salida con puntuacion de confianza por linea.
- Ejecucion offline en dispositivos moviles mediante Core ML (iOS 17+).
- Exposicion de pesos en safetensors para uso con PyTorch.
- Filtrado de marcas de agua (pequeno texto inclinado repetido), configurable con `keep_watermarks=True`.
- No soporta escritura manuscrita.
- No es un modelo de lenguaje: no tiene tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Digitalizacion de libros y documentos historicos en sinhala y pali: el modelo puede procesar paginas escaneadas completas con su detector de lineas propio, logrando un CER del 1,16 % en las Sri Lankan Acts y del 4,80-5,98 % en libros sinhala de distintas epocas, lo que lo hace adecuado para proyectos de preservacion documental.
- OCR en aplicaciones moviles offline: los paquetes Core ML (10,2 MB detector + 5,1 MB lector en int8) permiten integrar lectura de texto en apps iOS sin conexion a internet, con una perdida de precision minima (99,2 % de coincidencia de texto frente a PyTorch en 243 lineas de fotos).
- Lectura de carteles y letreros decorativos: el detector maneja lineas curvadas e inclinadas, y el sistema reduce el CER en carteles decorados de sinhala del 84,7 % (v4 con Apple Vision) al 11,4 %, lo que lo hace util para digitalizar carteles publicitarios o letreros.
- Procesamiento de documentos administrativos: las Sri Lankan Acts se leen con un CER del 1,16 % en paginas completas, un nivel adecuado para digitalizacion de actas y documentos legales impresos.
- Extraccion de texto de capturas de pantalla y fotos de documentos en ingles: con un CER del 1,28 % en bloques de texto ingles del Indic OCR Bench, es adecuado para escaneo rapido de documentos en ingles en contextos multilingues.
- Reconocimiento de texto tamil moderno: soporta tamil con un CER del 5,05 % en palabras del conjunto de test Mozhi (9.944 palabras), util para digitalizar publicaciones tamil contemporaneas.
- Integracion en pipelines de digitalizacion masiva: al exponer pesos safetensors y codigo de referencia en Python, puede integrarse en flujos automatizados de procesamiento por lotes con PyTorch.

## Benchmarks y rendimiento

Character error rate (CER) en imagenes reales tras normalizacion NFC. Menor es mejor.

**Paginas completas** (lineas detectadas y leidas). v4 no tiene detector propio y se ejecuto con `VNDetectTextRectanglesRequest` de Apple Vision; v7 usa su propio detector.

| Conjunto de test | v4 + Apple Vision | v7 |
|---|---|---|
| Sri Lankan Acts, paginas de test (202) | 4,48 % | 1,16 % |
| Libro sinhala, impresion de 2007 (100 paginas) | 5,67 % | 4,80 % |
| Libro sinhala, impresion de 1964 (100 paginas) | 6,19 % | 5,57 % |
| Buddha Jayanti Tripitaka, sinhala (100 paginas) | 7,16 % | 5,98 % |
| Buddha Jayanti Tripitaka, pali (86 paginas) | 9,69 % | 8,56 % |
| Bloques de texto ingles, Indic OCR Bench (299) | 3,10 % | 1,28 % |
| Bloques de texto tamil, Indic OCR Bench, impresion moderna (imagenes 000-198) | no soportado | 3,14 % |
| Carteles decorados de letras sinhala (9, 154 lineas) | 84,7 % | 11,4 % |

**Lineas individuales** (solo el lector):

| Conjunto de test | v4 | v7 |
|---|---|---|
| Lineas impresas de libros sinhala no vistos (12.368) | 1,50 % | 1,51 % |
| Lineas de fotos y hojas de letras, sinhala (148) | 3,74 % | 3,67 % |
| Lineas de fotos, ingles (88) | 10,30 % | 7,57 % |
| Palabras tamil, test Mozhi (9.944) | no soportado | 5,05 % |

**Equivalencia Core ML frente a PyTorch** (verificado en un Mac):

| Metrica | PyTorch | Core ML fp16 | Core ML int8 |
|---|---|---|---|
| Lector: mismo texto, 243 lineas de fotos | - | 99,6 % | 99,2 % |
| Lector: CER, mismas lineas | 5,16 % | 5,16 % | 5,17 % |
| Detector: lineas encontradas completas, 9 carteles | 152 de 154 | 153 de 154 | 153 de 154 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo completo en fp32 ocupa aproximadamente 60 MB (15,1 M de parametros), y en int8 unos 15 MB.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En moviles, Core ML en iOS 17+ con Neural Engine.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en CPU sin problemas.
- Opciones de despliegue: PyTorch con safetensors, Core ML (iOS 17+) con paquetes fp16 o int8, y el codigo de referencia `akuru/` para preprocesado y decodificacion.
- Latencia y throughput: la velocidad en iPhone no se ha medido todavia. No se han publicado datos de latencia en GPU o CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | CER (paginas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| akuru-crnn-v7 | 15,1 M (10,1 M + 5,0 M) | si, en, ta | no aplica | 1,16-11,4 % segun conjunto | CC BY 4.0 | Hugging Face + Core ML |
| akuru-crnn-v4 | no disponible | si, en | no aplica | 4,48-84,7 % segun conjunto | CC BY 4.0 | Hugging Face |
| Apple Vision (VNDetectTextRectanglesRequest) | no disponible | multilingue | no aplica | usado como baseline en v7 | propietaria | integrado en iOS/macOS |

No se dispone de datos de otros modelos OCR comparables en la informacion proporcionada. La comparativa se limita a la version anterior del propio modelo (v4) y al detector de Apple Vision usado como referencia en los benchmarks.

## Limitaciones y advertencias

- Solo texto impreso: no reconoce escritura manuscrita.
- El tipo decorado sigue siendo dificil: solo el 28 % de las lineas de carteles se leen sin ningun error.
- Lineas curvadas: probado solo en carteles curvados por codigo (21,8 % CER), no en impresion curvada real.
- Los alfabetos a veces se confunden: algunas lineas poco claras de sinhala o ingles salen con letras tamil.
- Tamil: solo impresion moderna. Los libros antiguos sin pulli (punto) se leen mal, y no hay test en fotos tamil.
- Las mayusculas en letreros a veces se leen como minusculas.
- Los signos de vocal larga y corta (ී y ි) se confunden en fuentes decorativas gruesas.
- Pali: mas palabras contienen errores que con lineas detectadas por Apple Vision (38 % frente a 34 %), aunque menos caracteres son incorrectos.
- Marcas de agua: el texto pequeno inclinado repetido se elimina por defecto; en disenos muy curvados puede descartar alguna linea real (se puede desactivar con `keep_watermarks=True`).
- Los textos de referencia de los libros omiten encabezados y numeros de pagina, que cuentan como errores en las metricas.
- Los textos de los carteles fueron mecanografiados por un asistente de IA y no han sido revisados por una segunda persona.
- Licencia CC BY 4.0: permite uso comercial con atribucion; no es una licencia de codigo abierto permisiva sin condiciones, requiere citar al autor.
- La velocidad en iPhone no se ha medido todavia.

## Enlaces

- Hugging Face: https://huggingface.co/yasas/akuru-crnn-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/pathnirvana/sinhala-pali-ocr-lines
- Dataset de actas de Sri Lanka: https://huggingface.co/datasets/avishadilhara/sinhala-ocr-lk-acts-1010
- Repositorio del modelo: https://huggingface.co/yasas/akuru-crnn-v7
