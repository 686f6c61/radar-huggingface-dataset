# tysirai/CRNN-STR

## Resumen

CRNN-STR es un modelo de reconocimiento de texto en escenas (scene text recognition, STR) publicado por TysirAI bajo el identificador `tysirai/CRNN-STR`. Se trata de la conversión a formato safetensors de los pesos originales de la red CRNN descrita por Shi, Bai y Yao en el artículo "An End-to-End Trainable Neural Network for Image-based Sequence Recognition and Its Application to Scene Text Recognition" (arXiv:1507.05717, IEEE TPAMI 2017). El modelo resuelve la transcripción de una imagen de texto a una secuencia de caracteres, sin necesidad de segmentación previa ni de un léxico externo.

La arquitectura es una CRNN clásica: una pila convolucional que extrae un mapa de características, una capa recurrente bidireccional que modela la secuencia y una capa de decodificación CTC (Connectionist Temporal Classification) que alinea imagen y texto. Con 8.333.861 parámetros, es un modelo extremadamente ligero, pensado para inferencia rápida y despliegue en entornos con recursos limitados.

Es relevante ahora porque TysirAI lo distribuye como modelo alojado con una interfaz tipada (`images` como entrada, `text:labels` como salida) y porque los pesos se han verificado contra la implementación DeepTextRecognition (DTR) con tolerancias atol=0 y rtol=0, lo que lo convierte en una referencia reproducible para tareas de OCR en producción. El entrenamiento se realizó sobre el conjunto MJSynth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + BiLSTM + CTC) |
| Parametros totales | 8.333.861 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo, pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La CRNN combina tres componentes en un único grafo entrenable de extremo a extremo. La parte convolucional actúa como extractor de características sobre la imagen de entrada y produce una secuencia de vectores de rasgos por columnas. Sobre esa secuencia se aplica una red recurrente bidireccional (LSTM) que captura dependencias contextuales entre caracteres. Finalmente, una capa CTC transforma la secuencia de salidas en la etiqueta de texto, permitiendo alinear sin segmentación explícita. Esta combinación es la que hace al modelo adecuado para texto de longitud variable y sin restricciones de léxico.

El entrenamiento de estos pesos se realizó sobre MJSynth (train), un corpus sintético de imágenes de texto en escenas generado por renderizado de palabras sobre fondos variados. La model card no documenta el número de tokens ni de pasos de entrenamiento, ni si hubo etapas de refinamiento con datos reales, RLHF o DPO. Los pesos publicados son una conversión a TysirAI de los pesos originales en PyTorch (`crnn.pth`), que a su vez fueron convertidos por el autor de `crnn.pytorch` desde el modelo original en Torch7 de `bgshih/crnn`. La fidelidad se verificó contra la implementación DTR con tolerancias nulas.

## Capacidades

- Reconocimiento de texto en imágenes de escenas (scene text recognition) a nivel de palabra o línea, sin segmentación previa.
- Decodificación CTC con alineamiento implícito entre imagen y secuencia de caracteres.
- Entrada de tipo imagen y salida de tipo `Text(B) [text]`, según la interfaz declarada por TysirAI.
- Funciona sin léxico externo (lexicon-free), lo que permite transcribir cadenas arbitrarias.
- Capacidad multilingüe: no disponible en la información proporcionada; el entrenamiento con MJSynth sugiere alfabeto latino, pero no se confirma.
- Soporte de tool calling / function calling: no aplica (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades especiales (thinking mode, visión general, audio): no disponible; la única modalidad documentada es imagen a texto.

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede transcribir recortes de líneas de texto de facturas, formularios o recibos, aprovechando su naturaleza lexicon-free para manejar cadenas alfanuméricas arbitrarias y su bajo coste computacional para procesar lotes grandes.
- Lectura de matrículas y señalización: al ser un modelo ligero de 8,3 M de parámetros, puede desplegarse en dispositivos de borde para reconocer texto en imágenes de cámaras de tráfico o control de accesos, con latencia baja.
- Extracción de texto en capturas de pantalla y UI: útil para pipelines de automatización que necesitan leer etiquetas, botones o campos de aplicaciones a partir de capturas, donde la ausencia de léxico permite reconocer identificadores y códigos.
- Preprocesado para sistemas RAG sobre documentos: integrado como primer paso OCR que convierte imágenes de páginas en texto antes de la indexación, reduciendo la dependencia de motores OCR propietarios.
- Análisis de imágenes de redes sociales o comercio electrónico: reconocimiento de texto superpuesto en fotos de producto, carteles o memes, donde el modelo puede procesar imágenes de tamaño variable sin segmentación.
- Verificación y benchmarking de pipelines OCR: gracias a la fidelidad documentada (atol=0, rtol=0 frente a DTR), sirve como referencia reproducible para validar implementaciones propias o comparar motores OCR.
- Automatización de archivo histórico: transcripción de recortes de prensa o documentos digitalizados en lotes, donde el coste por imagen es crítico y un modelo de 8 M de parámetros permite ejecución masiva en CPU o GPU modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa; con 8,3 M de parámetros, los pesos ocupan aproximadamente 33 MB en fp32 y unos 17 MB en fp16.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. Para lotes grandes se recomienda una GPU con al menos 8 GB para paralelizar el preprocesado de imágenes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con más de 1 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el modelo se distribuye a través del runtime de TysirAI (`tysirai.load("hf://tysirai/CRNN-STR@v1")`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo. Al estar en safetensors, puede cargarse con PyTorch estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/CRNN-STR | 8,3 M | imagen | STR lexicon-free | MIT | Hugging Face (TysirAI) |
| CRNN original (bgshih/crnn) | ~8,3 M | imagen | STR lexicon-free | MIT (codigo) | GitHub, pesos Torch7 |
| crnn.pytorch (meijieru) | ~8,3 M | imagen | STR lexicon-free | MIT | GitHub, pesos PyTorch |
| DeepTextRecognition (DTR) | no disponible | imagen | STR | no disponible | referencia de fidelidad citada en la model card |

La comparativa se limita a las implementaciones de la misma familia CRNN, ya que no se dispone de datos de benchmarks frente a otros modelos de OCR como TrOCR o PaddleOCR en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse únicamente con MJSynth (datos sintéticos), el modelo puede degradarse en texto real con fuentes, ruido, iluminación o perspectivas no representadas en el corpus sintético.
- Riesgo de alucinación: en modelos CTC el riesgo se manifiesta como sustituciones o inserciones de caracteres en regiones ambiguas; no hay métricas publicadas de tasa de error.
- Limitaciones de contexto o idioma: no se documenta el alfabeto ni los idiomas soportados; MJSynth sugiere alfabeto latino, pero no se confirma. No apto para escrituras no latinas sin validación previa.
- Restricciones de licencia: código y pesos bajo MIT, lo que permite uso comercial; sin embargo, la licencia de los datos de entrenamiento (MJSynth) figura como "unknown", lo que conviene revisar antes de un despliegue comercial.
- Caveats para producción: no se documentan cuantizaciones ni formatos alternativos a safetensors; el pipeline de Hugging Face figura como no disponible, por lo que la integración debe hacerse mediante el runtime de TysirAI o cargando los pesos manualmente. La fecha de creación del repositorio (2026-12-02) y el escaso número de descargas (22) sugieren poca validación comunitaria.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso; su uso debe limitarse a reconocimiento de texto en imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/CRNN-STR
- Paper original (arXiv:1507.05717): https://arxiv.org/abs/1507.05717
- Código original crnn.pytorch: https://github.com/meijieru/crnn.pytorch
- Pesos originales (Dropbox): https://www.dropbox.com/s/dboqjk20qjkpta3/crnn.pth?dl=0
- Implementación Torch7 original: https://github.com/bgshih/crnn
- Repositorio de referencia DeepTextRecognition (clovaai/deep-text-recognition-benchmark): https://github.com/clovaai/deep-text-recognition-benchmark
