# tysirai/CRNN-STR-ONNX

## Resumen

CRNN-STR-ONNX es la exportación a formato ONNX del modelo `tysirai/CRNN-STR@v1` (revisión `04a86f45`), una red neuronal convolucional recurrente (CRNN) para reconocimiento de texto en escenas (scene text recognition, STR). El autor, tysirai, publica el modelo como artefacto listo para inferencia en navegador y entornos sin PyTorch, con una fidelidad verificada frente al original: la mayor diferencia en la salida de la red sobre el conjunto de fidelidad de 16 muestras es de 1,6e-3.

El modelo resuelve el problema clásico de leer texto alfanumérico en imágenes recortadas de una sola línea, combinando una CNN para extracción de características con una capa recurrente y decodificación CTC. Es relevante porque su tamaño reducido y su empaquetado ONNX permiten ejecutarlo en el navegador con ONNX Runtime Web, como demuestra el Space `tysirai/STR-Demo`, sin necesidad de GPU ni de infraestructura de servidor.

La arquitectura CRNN original proviene de Shi, Bai y Yao (IEEE TPAMI, 2017), y los pesos son la conversión a PyTorch de Jieru Mei (`crnn.pytorch`) del modelo Torch7 de `bgshih/crnn`, entrenado sobre MJSynth. La licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + capa recurrente + CTC) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia de imagen, no de texto) |
| Tipos de cuantización | no disponible (el repo es una exportación ONNX en float32) |
| Idiomas soportados | no disponible (alfabeto alfanumérico ASCII en minúsculas: `0-9a-z`) |
| Licencia | MIT |
| Formato de pesos | ONNX (float32) |
| Entrada | `input`, float32, shape `(batch, 1, 32, 100)`: imagen en gris, redimensionada a 32 x 100 con filtro bilineal de Pillow, escalada a [0, 1] y normalizada como `(x - 0.5) / 0.5` |
| Salida | `permute_2_out`, float32, shape `(batch, 26, 37)`: 26 pasos sobre 37 clases (blank CTC primero, luego `0123456789abcdefghijklmnopqrstuvwxyz`) |
| Decodificación | CTC greedy |
| Librería | onnx |
| Pipeline | image-to-text |
| Tamaño del repo | 0,0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CRNN descrita en "An End-to-End Trainable Neural Network for Image-based Sequence Recognition and Its Application to Scene Text Recognition" (Shi, Bai y Yao, IEEE TPAMI 39, 2017). La red procesa una imagen de entrada de 32 x 100 píxeles en escala de grises mediante una CNN que extrae un mapa de características, que se interpreta como una secuencia de 26 pasos temporales sobre un vocabulario de 37 clases (blank CTC más 36 caracteres alfanuméricos en minúsculas). La salida se decodifica con CTC greedy para obtener la cadena de texto.

Los pesos proceden de la conversión a PyTorch de Jieru Mei (`crnn.pytorch`) del modelo original de Torch7 de `bgshih/crnn`, entrenado sobre el conjunto MJSynth. El autor no documenta en la model card el número de tokens, la composición detallada del dataset ni si hubo etapas de ajuste fino o refuerzo; esos datos no están disponibles. La exportación a ONNX se realizó con `tysirai export` (tysirai 0.1.4, PyTorch 2.16) y el archivo `tysirai-export.json` del repositorio registra los ficheros de origen, las herramientas empleadas y la comprobación de fidelidad.

Un detalle técnico importante: los pasos de preprocesado y postprocesado (redimensionado bilineal, normalización y decodificación CTC) quedan fuera del archivo ONNX, por lo que cualquier integración debe reimplementarlos. El notebook `str/browser-demo.ipynb` de `tysirai/examples` reproduce la exportación y verifica el JavaScript del demo frente a los pasos en Python.

## Capacidades

- Reconocimiento de texto en imágenes de una línea (scene text recognition) con alfabeto alfanumérico en minúsculas: dígitos `0-9` y letras `a-z`.
- Salida mediante decodificación CTC greedy sobre 26 pasos temporales y 37 clases.
- Ejecución en navegador con ONNX Runtime Web, según el demo del autor.
- Inferencia en CPU sin dependencias de PyTorch, al estar empaquetado en ONNX.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión general más allá del reconocimiento de texto.
- No hay soporte multilingüe documentado; el vocabulario se limita a caracteres ASCII alfanuméricos en minúsculas.
- No se documenta soporte de mayúsculas, signos de puntuación ni caracteres acentuados.

## Casos de uso

- Digitalización de matrículas y rótulos en aplicaciones web: el modelo puede ejecutarse íntegramente en el navegador con ONNX Runtime Web, de modo que el usuario sube una imagen recortada del texto y obtiene la cadena sin enviar datos a un servidor. Es adecuado por su tamaño reducido y su empaquetado ONNX.
- Lectura de etiquetas y códigos en apps móviles o de escritorio: al no requerir PyTorch ni GPU, encaja en clientes ligeros que ya dispongan de un runtime ONNX.
- Preprocesado de documentos escaneados en pipelines OCR: se puede usar como etapa de reconocimiento de líneas de texto ya segmentadas, alimentando la imagen de 32 x 100 a la red y decodificando la salida CTC.
- Verificación de calidad en líneas de producción: integrado en un sistema de inspección visual que lea códigos alfanuméricos impresos en piezas, con latencia baja en CPU.
- Demo educativa y de referencia: el Space `tysirai/STR-Demo` y el notebook `browser-demo.ipynb` sirven como ejemplo reproducible de exportación ONNX y de comparación entre implementaciones Python y JavaScript.
- Prototipado rápido de OCR en entornos sin GPU: al ser un modelo pequeño y con licencia MIT, permite experimentar con reconocimiento de texto en escenas sin infraestructura de aceleración.
- Componente de sistemas de accesibilidad: lectura en voz alta de rótulos o etiquetas capturadas por cámara en el navegador, aprovechando la inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es la fidelidad de la exportación ONNX frente al modelo PyTorch original: sobre el conjunto de fidelidad de 16 muestras, la mayor diferencia en la salida de la red es de 1,6e-3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por el tamaño del repo (0,0 GB) y la naturaleza del modelo, el consumo de memoria es bajo y cabe en CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en CPU y en navegador con ONNX Runtime Web.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer, aunque no hay datos publicados de VRAM ni de latencia.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador), y cualquier runtime compatible con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el modelo se basa en la implementación CRNN de `bgshih/crnn` y en la conversión a PyTorch de `meijieru/crnn.pytorch`, que son las alternativas directas en la misma familia; no se han encontrado en la información disponible datos de parámetros, contexto ni rendimiento de esas alternativas para comparar.

## Limitaciones y advertencias

- El vocabulario de salida se limita a 36 caracteres alfanuméricos en minúsculas más el blank CTC; no se documenta soporte de mayúsculas, puntuación, espacios ni caracteres acentuados.
- El preprocesado (redimensionado bilineal a 32 x 100, escala a [0, 1] y normalización `(x - 0.5) / 0.5`) y la decodificación CTC greedy quedan fuera del archivo ONNX y deben reimplementarse correctamente en cada integración.
- El modelo está entrenado sobre MJSynth, un conjunto sintético; no se documenta su comportamiento sobre texto real, manuscrito o con degradaciones severas, por lo que el riesgo de errores en dominios distintos al de entrenamiento es relevante.
- No hay información publicada sobre sesgos, tasas de alucinación ni evaluación en conjuntos de test reales.
- La licencia MIT permite uso comercial, pero se recomienda conservar el aviso de copyright de Jieru Mei (2017) y la atribución a los autores originales de CRNN.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0,0 GB; conviene verificar la integridad de los archivos antes de usarlo en producción.
- No se documentan versiones cuantizadas ni requisitos mínimos de runtime ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/CRNN-STR-ONNX
- Modelo base: https://huggingface.co/tysirai/CRNN-STR
- Demo Space: https://huggingface.co/spaces/tysirai/STR-Demo
- Notebook de exportación y demo en navegador: https://github.com/tysirai/examples/tree/main/str
- Implementación CRNN en PyTorch: https://github.com/meijieru/crnn.pytorch
- Implementación original en Torch7: https://github.com/bgshih/crnn
