# Sokheng/anaksor-ocr

## Resumen

anaksor-ocr es un conjunto de pesos para OCR de jemer (khmer) y texto latino/inglés sobre documentos, recibos y fotografías de carteles. Lo publica el desarrollador Sokheng (SokhengDin) y es la base del paquete Python `anaksor-ocr` y de la demo alojada en ocr.sokhengdin.dev. No es un modelo de lenguaje generativo, sino un pipeline de dos etapas: un detector que localiza líneas de texto y un reconocedor que transcribe cada recorte.

La versión actual combina un reconocedor SVTRv2-B con cabeza CTC (release v4) y un detector mobile DBNet++ con backbone RepViT, RSEFPN, Adaptive Scale Fusion y cabeza DB (release DBNet++ v1). Opcionalmente incorpora un modelo de layout de página RT-DETR-L con backbone HGNetV2-L, que es PP-DocLayout_plus-L de PaddlePaddle rehospedado sin modificaciones.

Es relevante porque cubre un nicho poco atendido: el OCR de jemer, un sistema de escritura complejo con 211 caracteres en el conjunto de caracteres del modelo, y lo hace con pesos ligeros (el detector tiene 3,15 M de parámetros) distribuidos en ONNX y safetensors bajo licencia Apache 2.0, lo que permite despliegue comercial sin PyTorch obligatorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocimiento: SVTRv2-B + cabeza CTC. Deteccion: mobile DBNet++ (RepViT + RSEFPN + Adaptive Scale Fusion + cabeza DB). Layout opcional: RT-DETR-L con HGNetV2-L (PP-DocLayout_plus-L) |
| Parametros totales | Detector: 3,15 M. Reconocedor: no disponible. Layout: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de reconocimiento de altura 48 px y hasta 140 caracteres por linea. Layout con entrada de 800x800 px |
| Tipos de cuantizacion | No disponible (se distribuyen pesos completos en safetensors, ONNX y checkpoints .pth) |
| Idiomas soportados | Jemer (km) e ingles/latin (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX y checkpoints PyTorch (.pth) con configuracion YAML asociada |

## Arquitectura y entrenamiento

El reconocedor parte de SVTRv2-B preentrenado en chino por OpenOCR y se afina con un conjunto mixto: recortes de KhmerST (62.000 líneas impresas y 4.200 manuscritas), los datasets c_khmer_gemma_ocr_train y khmer-hanuman-100k, recortes de líneas en inglés de HierText y 300.000 líneas sintéticas renderizadas con HarfBuzz a partir del diccionario jemer y de texto de Wikipedia. Un 40 % de los recortes reales de entrenamiento reciben márgenes aleatorios para imitar las cajas que produce un detector. La cabeza es CTC; las pérdidas auxiliares GTC y de conteo solo se usan durante el entrenamiento.

El detector es mobile DBNet++ (Liao et al., TPAMI 2022), construido sobre la versión v3 previa más un bloque Adaptive Scale Fusion que añade unos 21.000 parámetros hasta los 3,15 M totales, afinado durante 40 épocas sobre el mismo dataset. El modelo de layout es PP-DocLayout_plus-L de PaddlePaddle, rehospedado sin cambios y sin afinado sobre páginas en jemer; etiqueta 20 clases de regiones (encabezado, pie, títulos, figuras, logos, sellos, fórmulas, tablas) y se exportó a ONNX verificando su equivalencia con PyTorch en 20 páginas.

## Capacidades

- Detección de líneas de texto en documentos, recibos, carteles y fotografías, con robustez mejorada frente a texto rotado.
- Reconocimiento de texto impreso y manuscrito en jemer, con normalización de texto jemer previa al cálculo de métricas.
- Reconocimiento de texto latino e inglés, con mejora sustancial en la versión v4 respecto a v3.
- Manejo de líneas mixtas jemer + latín en una misma línea.
- Análisis de layout de página opcional mediante `anaksor.OCR(regions=True)` en anaksor-ocr 0.2.0 o superior.
- Ejecución con ONNX Runtime sin PyTorch, o con backend PyTorch (CUDA, Apple MPS).
- Verificación de integridad de pesos mediante SHA-256 y caché local en `~/.cache/anaksor`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de visión-a-texto especializado.

## Casos de uso

- Digitalización de documentos administrativos en jemer: el pipeline detecta y transcribe líneas de formularios, certificados y escrituras, aprovechando el reconocimiento específico del alfabeto jemer y la normalización de texto incluida.
- Procesamiento de recibos y facturas: el detector localiza las líneas y el reconocedor las transcribe; el modelo de layout opcional permite separar encabezados, totales y tablas para postprocesar campos estructurados.
- Lectura de carteles y señalética en fotografía: el detector DBNet++ v1 mantiene un hmean de 0,690 en texto sin rotar y mejora notablemente en ángulos de 45°, 90° y 135° (0,421, 0,591 y 0,467 frente a 0,303, 0,468 y 0,314 de v3), lo que lo hace adecuado para imágenes tomadas en movilidad.
- Extracción de texto de manuscritos jemer: el reconocedor se afinó con 4.200 líneas manuscritas de KhmerST, por lo que puede abordar notas y documentos escritos a mano con las limitaciones propias de este dominio.
- Indexación y búsqueda de archivos escaneados: combinado con el modelo de layout, permite segmentar páginas por regiones y almacenar texto por bloque para motores de búsqueda internos.
- Digitalización de patrimonio cultural y prensa histórica: el soporte de jemer e inglés en la misma línea facilita el tratamiento de publicaciones bilingües y documentos coloniales.
- Integración en aplicaciones móviles o de borde: el detector de 3,15 M de parámetros y la disponibilidad de grafos ONNX permiten ejecución en CPU sin GPU dedicada.

## Benchmarks y rendimiento

Reconocimiento v4 (precisión de línea completa / tasa de error de carácter, tras normalización de texto jemer):

| Conjunto | Lineas | v3 (anterior) | v4 |
|---|---|---|---|
| Validación real, total | 3.878 | 84,8 % / 1,83 % | 86,7 % / 1,38 % |
| Jemer | 2.497 | 91,1 % / 0,63 % | 90,1 % / 0,73 % |
| Latin | 982 | 66,9 % / 6,98 % | 76,4 % / 4,29 % |
| Mixto jemer + latin | 331 | 96,4 % / 0,24 % | 95,5 % / 0,34 % |
| Líneas sintéticas largas | 3.000 | 97,8 % / 0,45 % | 98,3 % / 0,39 % |

Detección (precisión / recall / hmean):

| Conjunto | Preentrenado chino | v3 (anterior) | DBNet++ v1 |
|---|---|---|---|
| KhmerST validación (fotos) | 0,796 / 0,925 / 0,856 | 0,751 / 0,793 / 0,771 | 0,725 / 0,821 / 0,770 |
| HierText validación (inglés en fotos) | 0,526 / 0,547 / 0,537 | 0,755 / 0,688 / 0,720 | 0,763 / 0,689 / 0,724 |
| Páginas sintéticas | 0,781 / 0,949 / 0,857 | 0,999 / 0,997 / 0,998 | 1,000 / 0,998 / 0,999 |

Rotación (hmean sobre 100 imágenes de validación de HierText):

| Rotacion | 0° | 45° | 90° | 135° | 180° |
|---|---|---|---|---|---|
| v3 | 0,686 | 0,303 | 0,468 | 0,314 | 0,682 |
| DBNet++ v1 | 0,690 | 0,421 | 0,591 | 0,467 | 0,677 |

El autor advierte que las etiquetas de KhmerST solo marcan parte del texto de cada imagen y que el texto no etiquetado se marca como "don't care" usando las detecciones del modelo chino, lo que favorece artificialmente su puntuación en KhmerST; HierText es la comparación más justa para inglés en fotos.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Por el tamaño del detector (3,15 M de parámetros) y el uso de ONNX Runtime, el pipeline completo es viable en CPU; el reconocedor SVTRv2-B y el layout RT-DETR-L son los componentes de mayor coste.
- GPU recomendadas: no se especifican. El paquete soporta backend PyTorch con CUDA y Apple MPS, además de ONNX Runtime.
- GPU de consumo: no hay datos publicados de consumo de VRAM, pero el tamaño del repositorio (0,6 GB) y la naturaleza de los modelos sugieren que cabe en GPUs de consumo; no confirmado por el autor.
- Opciones de despliegue: paquete `anaksor-ocr` con ONNX Runtime (por defecto) o con extra `[torch]` para PyTorch; descarga de pesos vía `hf download`; ejecución offline con `ANAKSOR_WEIGHTS_DIR` y fijado de versión con `ANAKSOR_HF_REVISION`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anaksor-ocr | OCR detección + reconocimiento | Jemer, inglés/latín | Líneas de 48 px de alto, hasta 140 caracteres; layout 800x800 | Apache 2.0 | Hugging Face, paquete pip, demo web |
| OpenOCR SVTRv2-B (preentrenado) | Reconocimiento | Chino principalmente | No disponible | No disponible en la información | Proyecto OpenOCR |
| PaddlePaddle PP-DocLayout_plus-L | Layout de página | No especificado | 800x800, 20 etiquetas | No disponible en la información | Rehospedado dentro de anaksor-ocr |
| Modelos OCR genéricos tipo Tesseract | OCR clásico | Más de 100 idiomas | No aplica | Apache 2.0 | Ampliamente disponible |

La comparación cuantitativa con alternativas no está publicada en la información disponible; el autor solo compara sus propias versiones v3 y v4.

## Limitaciones y advertencias

- El reconocimiento de líneas exclusivamente en jemer retrocede ligeramente en v4 respecto a v3 (90,1 % frente a 91,1 % de precisión de línea), aunque mejora en latín y en el total.
- El modelo de layout PP-DocLayout_plus-L no se ha afinado sobre páginas en jemer, por lo que sus etiquetas de región pueden ser imprecisas en ese dominio.
- Las métricas de KhmerST están sesgadas al alza para el modelo preentrenado chino por el tratamiento de texto no etiquetado como "don't care"; no deben compararse directamente entre modelos.
- Riesgo de alucinación y errores de sustitución en caracteres jemer con diacríticos y signos combinados; la tasa de error de carácter en latín sigue siendo del 4,29 % en v4.
- El límite de 140 caracteres por línea y la altura fija de 48 px condicionan el rendimiento en líneas muy largas o con tipografías de gran tamaño.
- Solo se declaran jemer e inglés/latín; no hay soporte documentado para otros alfabetos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo de layout procede de PaddlePaddle y conviene verificar los términos de ese componente por separado.
- Los checkpoints `.pth` deben cargarse siempre junto al `.yml` de la misma revisión, ya que las configuraciones cambian entre versiones.
- No se han publicado datos de sesgo, evaluación de robustez ante dominios fuera de distribución ni latencias en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sokheng/anaksor-ocr
- Repositorio del paquete: https://github.com/SokhengDin/anaksor-ocr
- Demo: https://ocr.sokhengdin.dev
- Paper DBNet++ (Liao et al., TPAMI 2022): arXiv:2202.10304
- Paper DBNet original: arXiv:1911.08947
- Paper SVTR: arXiv:2205.00159
- Paper RT-DETR: arXiv:2304.08069
- Referencias adicionales citadas en los tags: arXiv:2411.15858, arXiv:2307.12270, arXiv:2503.17213
