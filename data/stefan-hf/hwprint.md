# stefan-hf/hwprint

## Resumen

hwprint es un clasificador de imagen que determina si una palabra de un documento escaneado está escrita a mano o impresa a máquina. Lo desarrolla stefan-hf y está pensado como componente de pipelines de desidentificación (de-identification) que necesitan localizar escritura manuscrita sin depender del flag `TextType` de un servicio OCR comercial como AWS Textract. El modelo recibe la imagen completa de la página y el bounding box de la palabra, y devuelve la probabilidad de que esa palabra sea manuscrita.

Técnicamente es un ensemble de dos ResNet-18 (tres semillas cada uno, con promediado de probabilidades), uno de ellos alimentado con el recorte de la palabra y otro con un recorte de contexto más amplio que incluye la zona circundante. Suma 67,1 millones de parámetros y el repositorio ocupa 0,1 GB. La licencia es MIT, lo que permite uso comercial sin restricciones significativas.

Su relevancia práctica está en que resuelve un problema concreto de los flujos de anonimización documental: distinguir firmas y anotaciones manuscritas del texto impreso, incluidas las fuentes que imitan caligrafía y los sellos. Con un rendimiento declarado de 97,9% de acierto en el conjunto de test de RVL-CDIP frente al 94,9% de Textract, y un throughput de unas 2.000 palabras por segundo en GPU, es una pieza ligera y rápida para integrar en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos ResNet-18 (3 semillas cada uno), con promediado de probabilidades |
| Parametros totales | 67.122.828 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificador de imagen por recorte; canvas de 64×256 y 96×288 píxeles) |
| Tipos de cuantizacion | No disponible (pesos safetensors en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Solo escritura latina; entrenamiento casi exclusivamente en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo es un clasificador binario de imagen construido sobre dos ensembles de ResNet-18. La primera rama recibe un recorte de la palabra con un margen del 15% de su altura por cada lado, redimensionado a un canvas de 64×256 píxeles. La segunda rama recibe un recorte de contexto más amplio (una altura por arriba y por abajo, tres alturas a izquierda y derecha) con un canal adicional que marca la posición del bounding box, redimensionado a 96×288 píxeles. Las probabilidades de ambos ensembles se promedian para producir la salida final. Las palabras con una relación de aspecto superior a 8:1 (URLs, correos) se evalúan solo con sus primeras 8 alturas.

El entrenamiento combina unos 17.000 recortes de palabras del split de train de RVL-CDIP (documentos escaneados de la industria tabacalera de los años 80 y 90 del IIT-CDIP), etiquetados con el campo `TextType` a nivel de palabra de AWS Textract, por lo que las etiquetas son ruidosas. A esto se añaden unos 13.000 recortes sintéticos de palabras impresas: texto real de RVL-CDIP renderizado con fuentes de Google Fonts (OFL) en forma de líneas, celdas de tabla, etiquetas de mapas y sellos de goma, y posteriormente degradado para simular escaneos antiguos o fotos modernas. Se excluyeron deliberadamente las fuentes de estilo caligráfico porque imitan demasiado bien la escritura manuscrita de tipo print. La aumentación incluye papel gris o tintado, bajo contraste, iluminación desigual, desenfoque, ruido y vídeo invertido.

## Capacidades

- Clasificación binaria palabra a palabra entre manuscrito e impreso, con probabilidad de manuscrito como salida.
- Procesamiento por lotes de múltiples bounding boxes sobre una misma página en una sola llamada.
- Integración con salidas de OCR: helper específico para JSON de AWS Textract (`textract_words`) y CLI con exportación a CSV.
- Acepta bounding boxes de cualquier OCR o detector de texto, no solo de Textract.
- Generación de overlays visuales (palabras manuscritas en rojo, impresas en azul) para inspección humana.
- Manejo de palabras de relación de aspecto extrema (URLs, correos) mediante recorte limitado a las primeras 8 alturas.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes. Es exclusivamente un clasificador.

## Casos de uso

- Desidentificación de documentos médicos o legales: el modelo marca las palabras manuscritas (nombres, firmas, anotaciones al margen) para que el pipeline las redacte u oculte antes de compartir el documento, sin depender del flag de Textract.
- Verificación de pipelines OCR existentes: se ejecuta en paralelo al OCR y se comparan las etiquetas para detectar discrepancias; en el conjunto RVL-CDIP-N de 134 palabras donde Textract y un modelo anterior discrepaban, hwprint acertó 86 frente a 113 de Textract, lo que permite priorizar revisiones manuales.
- Indexación y búsqueda documental: separar campos manuscritos de campos impresos permite enrutar cada tipo de contenido a distintos motores de reconocimiento o a revisión humana.
- Digitalización de formularios históricos: sobre escaneos en escala de grises tipo RVL-CDIP es donde rinde mejor, con 97,9% de acierto en el test, adecuado para archivos de los años 80 y 90.
- Automatización de auditoría de formularios: el CLI con salida CSV y overlay permite generar informes de qué campos contienen escritura a mano en lotes de páginas, con un throughput de unas 2.000 palabras/s en GPU.
- Preprocesado para anonimización de firmas: al contar todas las firmas como manuscritas (incluido autopen), sirve para localizar y tratar específicamente las rúbricas antes de publicar documentos.
- Filtrado en pipelines de captura masiva: con 30 palabras/s en CPU, puede ejecutarse en servidores sin GPU para volúmenes moderados sin añadir coste de acelerador.

## Benchmarks y rendimiento

| Test set | hwprint | Textract |
|---|---|---|
| RVL-CDIP test, 681 palabras (mitad manuscritas, mitad impresas según Textract) | 97,9% | 94,9% |
| Palabras manuscritas encontradas, de 363 | 352 | 335 |
| RVL-CDIP-N, 200 palabras manuscritas aleatorias | 194 / 200 | 198 / 200 |
| RVL-CDIP-N, 200 palabras impresas aleatorias | 200 / 200 | 200 / 200 |
| RVL-CDIP-N, 134 palabras donde Textract y un modelo anterior discrepaban | 86 | 113 |

En RVL-CDIP-O (2.915 páginas fuera de distribución, 793.000 palabras), hwprint marca 1.171 palabras como manuscritas; en una muestra aleatoria de esas llamadas, el 35% (IC 95%: 27–44%) eran realmente manuscritas, y el 38% de esas eran palabras que Textract había etiquetado como impresas. Textract marca 342 palabras como manuscritas y casi todas lo son. Todos los números usan etiquetas humanas, excluyendo palabras ambiguas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en torno a 0,3–0,5 GB en FP32 para 67 millones de parámetros; no se documentan requisitos oficiales.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM; el modelo es lo bastante pequeño para ejecutarse en tarjetas de gama baja. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna con suficiente VRAM, e incluso en iGPU con memoria compartida.
- Opciones de despliegue: paquete Python `hwprint` (instalable con `pip install hwprint`), PyTorch nativo y CLI incluida. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: unas 2.000 palabras/s en GPU y unas 30 palabras/s en CPU, según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (RVL-CDIP test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hwprint | Ensemble ResNet-18 (clasificación) | 67,1 M | No aplica | 97,9% | MIT | Hugging Face + PyPI |
| AWS Textract (flag TextType) | Servicio OCR comercial | No disponible | No aplica | 94,9% | Propietaria (servicio de pago) | API de AWS |
| Modelo anterior mencionado en la model card | No especificado | No disponible | No disponible | 86/134 en subconjunto de discrepancia | No disponible | No disponible |

No se dispone de información sobre otros clasificadores manuscrito/impreso comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo escritura latina. Los datos de entrenamiento son casi exclusivamente en inglés y las fuentes sintéticas se limitaron a glifos latinos. No está probado con árabe, hebreo, chino, japonés, coreano, lenguas índicas (devanagari, bengalí, tamil, etc.), tailandés, cirílico ni griego.
- Las fuentes impresas de aspecto cursivo pueden clasificarse erróneamente como manuscritas; en las comprobaciones fuera de distribución, palabras impresas en árabe estuvieron entre las falsas alarmas.
- Rinde mejor en escaneos en escala de grises tipo RVL-CDIP. En documentos modernos, en color o fotografiados detecta escritura que Textract pasa por alto, pero también genera falsas alarmas en logotipos y texto de diseño.
- Las etiquetas de entrenamiento provienen de Textract y son ruidosas, lo que introduce sesgo en los datos.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de falsos positivos y falsos negativos en la clasificación.
- La licencia MIT permite uso comercial sin restricciones, pero conviene validar el modelo sobre los documentos propios antes de confiar en él en producción.
- No se documentan idiomas soportados más allá del latino ni variantes cuantizadas; el despliegue en FP32 es el único formato verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefan-hf/hwprint
- Repositorio de código: https://github.com/gxlarson/hwprint
- Dataset RVL-CDIP (Harley et al., 2015): https://adamharley.com/rvl-cdip/
- Paquete PyPI: https://pypi.org/project/hwprint/
