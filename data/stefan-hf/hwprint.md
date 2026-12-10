# stefan-hf/hwprint

## Resumen

hwprint es un clasificador de imagen binario que determina si una palabra de un documento escaneado está escrita a mano o impresa. Lo desarrolla stefan-hf y su propósito es servir como componente en pipelines de desidentificación de documentos: permite localizar escritura manuscrita sin depender del flag de tipo de texto de un servicio OCR comercial, que puede ser opaco, costoso o estar limitado por la licencia del proveedor.

El modelo no es un OCR ni genera texto: recibe la imagen completa de una página y las coordenadas de una caja delimitadora de una palabra (en píxeles), extrae el recorte y devuelve la probabilidad de que esa palabra sea manuscrita. Está pensado para integrarse después de cualquier detector de texto u OCR (Textract, Tesseract, Google Cloud Vision, Azure Document Intelligence, EasyOCR, hOCR) y funciona con independencia del motor que haya producido las cajas.

Arquitectura y tamaño son modestos: dos ensembles de ResNet-18 (3 semillas cada uno, probabilidades promediadas) con 67,1 millones de parámetros totales y un repo de 0,1 GB. La licencia es MIT, lo que permite uso comercial sin restricciones. Su relevancia práctica está en el rendimiento reportado: 98,4% de precisión sobre palabras detectadas por Textract y 96,5% sobre las detectadas por Tesseract en un conjunto de 681 palabras etiquetadas manualmente de RVL-CDIP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos ResNet-18 (3 semillas cada uno), promediado de probabilidades |
| Parametros totales | 67.122.828 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagen, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni INT8) |
| Idiomas soportados | no disponible (la tarea es visual; no depende del idioma del texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo combina dos vistas de cada palabra. La primera es un recorte de la palabra con un 15% de su altura añadido por cada lado, redimensionado a un lienzo de 64 × 256. La segunda es una vista de contexto: la caja más una altura por arriba y por abajo y tres alturas a izquierda y derecha, con un canal adicional que marca la posición de la caja, redimensionada a 96 × 288. Cada vista la procesa un ensemble de tres ResNet-18 entrenados con semillas distintas, y las probabilidades se promedian. Las palabras más anchas que 8 veces su altura (URLs, correos) se puntúan solo con sus primeras 8 alturas, lo que evita que el resize destruya la señal.

Los datos de entrenamiento provienen de RVL-CDIP (Harley et al., 2015), split de train únicamente: unas 17.000 palabras recortadas de documentos escaneados de la industria tabacalera de los años 80 y 90 (IIT-CDIP). Las etiquetas son el `TextType` a nivel de palabra de AWS Textract, por lo que son ruidosas. Se excluyeron de validación y test las páginas con casi duplicados entre splits. A esto se suman unas 13.000 palabras impresas sintéticas: texto real de RVL-CDIP renderizado con Google Fonts (OFL) como líneas planas, celdas de tabla, etiquetas de mapa y sellos de goma, y después degradado para imitar escaneos antiguos o fotos modernas. Las fuentes de estilo manuscrito se excluyeron deliberadamente porque imitan demasiado bien la escritura a mano de estilo impreso. La definición de etiqueta es estricta: manuscrito es todo lo hecho con pluma, incluidas firmas y autopen; impreso es todo lo producido por máquina, incluidos sellos, tipografías script y fuentes que imitan la escritura.

## Capacidades

- Clasificación binaria palabra a palabra: devuelve P(manuscrito) y la etiqueta `handwritten` o `printed` para cada caja.
- Integración con cualquier OCR o detector de texto: las cajas pueden venir de Textract, Google Cloud Vision, Azure Document Intelligence, Tesseract, hOCR o EasyOCR mediante el extra `hwprint[ocr]` y la librería ocronverter.
- Helper específico para AWS Textract: `textract_words` filtra palabras no soportadas y devuelve cajas listas para clasificar.
- Anotación y exportación: `annotate` añade el resultado al documento neutro de ocronverter y permite emitir hOCR, CSV u otros formatos.
- CLI incluida: `hwprint page.jpg --textract page.json --csv out.csv` o `--ocr page.hocr --format hocr`.
- Procesamiento a resolución original: los recortes se toman y redimensionan internamente, sin necesidad de preprocesar la página.
- Rendimiento: unas 2.000 palabras/s en GPU y unas 30 palabras/s en CPU.
- No hace OCR, no transcribe texto ni genera contenido: solo decide el tipo de trazo.

## Casos de uso

- Desidentificación de documentos médicos o legales: localizar anotaciones manuscritas (nombres, firmas, números de historia) que un OCR transcribe pero no marca como sensibles, y enmascararlas antes de compartir el documento.
- Cumplimiento de protección de datos en digitalización masiva: procesar lotes de PDFs escaneados con Tesseract o Textract como detector de cajas y usar hwprint para separar campos impresos de entradas manuscritas, generando un CSV auditable por página.
- Redacción de firmas y rúbricas: al clasificar como manuscritas todas las firmas (incluido autopen), permite aplicar recortes o desenfoque selectivo en contratos y formularios antes de archivarlos.
- Enriquecimiento de salidas OCR: añadir la etiqueta `hwprint` al `provider_meta` de cada palabra en el documento neutro de ocronverter y exportar a hOCR, de modo que los visores documentales resalten la escritura a mano.
- Verificación de calidad de digitalizaciones: detectar páginas donde el OCR ha perdido escritura manuscrita (Tesseract encuentra solo 187 de 363 palabras manuscritas en el conjunto de evaluación), señalando documentos que requieren revisión manual.
- Automatización de formularios en papel: en un pipeline de extracción de campos, usar hwprint para decidir si un valor proviene de una entrada manuscrita y aplicar un modelo de reconocimiento de escritura específico en lugar del OCR general.
- Análisis forense documental: distinguir texto impreso de anotaciones a pluma en documentos históricos o escaneos de los años 80 y 90, el dominio de entrenamiento del modelo.

## Benchmarks y rendimiento

Evaluación sobre 681 palabras etiquetadas manualmente de RVL-CDIP, comparando motores OCR como fuente de cajas:

| Motor | Palabras encontradas (de 681) | Manuscritas encontradas (de 363) | Precisión de hwprint en palabras encontradas |
|---|---|---|---|
| Textract | 681* | 363* | 98,4% (sobre las mismas 434 palabras que Tesseract) |
| Tesseract 4.1.1 | 434 | 187 | 96,5% |

\* Las palabras etiquetadas se muestrearon de las palabras de Textract, por lo que este las encuentra todas por construcción. Tesseract pierde aproximadamente la mitad de la escritura manuscrita, y hwprint no puede etiquetar una palabra que el OCR no ha detectado. No se han evaluado Google Vision, Azure ni hOCR. EasyOCR devuelve líneas completas en lugar de palabras, por lo que se espera un rendimiento inferior.

En la página de ejemplo de RVL-CDIP (un formulario de inspección de vallas publicitarias de 1984), hwprint procesó 110 palabras (33 manuscritas, 77 impresas, 0 omitidas) y coincidió con el `TextType` de Textract en las 110.

## Requisitos de hardware

- VRAM estimada: el repo pesa 0,1 GB y la descarga de pesos es de unos 130 MB; la inferencia cabe holgadamente en cualquier GPU con 1-2 GB de VRAM, incluidas integradas.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090, A100 o H100 no se aprovechan por el tamaño del modelo, pero alcanzan el throughput de unas 2.000 palabras/s. En CPU se obtienen unas 30 palabras/s.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (GTX 1050 en adelante) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: paquete Python `hwprint` (pip), CLI incluida, PyTorch nativo con safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput: aproximadamente 2.000 palabras/s en GPU y 30 palabras/s en CPU, según la model card.

## Comparativa con modelos similares

No se han publicado comparativas con otros clasificadores manuscrito/impreso en la información disponible. La alternativa funcional más directa es el flag `TextType` de AWS Textract, que el propio autor cita como referencia: en la página de ejemplo ambos coinciden en las 110 palabras, y en el conjunto de evaluación hwprint alcanza el 98,4% de precisión sobre las cajas de Textract. La ventaja de hwprint es que funciona con cualquier motor OCR y no ata el pipeline a un proveedor comercial.

| Criterio | hwprint | Flag TextType de Textract | Heurística con Tesseract |
|---|---|---|---|
| Tipo | Clasificador de imagen local (ResNet-18) | Servicio comercial en la nube | Sin modelo dedicado |
| Dependencia de proveedor | Ninguna (cajas de cualquier OCR) | AWS | Tesseract |
| Precisión reportada | 98,4% (Textract) / 96,5% (Tesseract) | No publicada | No aplica |
| Licencia | MIT | Comercial | Apache 2.0 (Tesseract) |
| Coste por página | Cero tras el despliegue | Por llamada API | Cero |

## Limitaciones y advertencias

- Las etiquetas de entrenamiento provienen de Textract y son ruidosas; el modelo hereda esos errores.
- Solo clasifica palabras que el OCR ha detectado previamente: si el motor pierde la escritura manuscrita (Tesseract pierde cerca de la mitad), hwprint no puede recuperarla.
- EasyOCR devuelve líneas en lugar de palabras y las cajas largas se puntúan solo con sus primeras 8 alturas, lo que degrada el resultado.
- Google Vision, Azure y hOCR no han sido evaluados; el rendimiento en esos motores es desconocido.
- El dominio de entrenamiento son documentos escaneados de los años 80 y 90 (industria tabacalera) más texto sintético; el comportamiento en otros dominios, idiomas o caligrafías no está documentado.
- Riesgo de confusión con tipografías que imitan la escritura: las fuentes script se etiquetan como impresas por definición, pero el modelo puede clasificarlas mal.
- No se documentan sesgos demográficos ni análisis de equidad; al ser un clasificador visual, podría comportarse de forma distinta según el estilo de escritura.
- Licencia MIT: permite uso comercial y modificación sin restricciones, pero sin garantías.
- El paquete requiere Python 3.10 o superior para el extra `hwprint[ocr]`.
- El proyecto tiene 40 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefan-hf/hwprint
- Repositorio de código: https://github.com/gxlarson/hwprint
- Librería ocronverter: https://github.com/gxlarson/ocronverter
- Dataset RVL-CDIP (Harley et al., 2015): https://adamharley.com/rvl-cdip/
- Ejemplo completo en el repo (página, JSON de Textract, script y salidas): carpeta `examples/` del repositorio de GitHub
