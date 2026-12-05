# tysirai/ASTER-STR

## Resumen

ASTER-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face bajo el identificador `tysirai/ASTER-STR`. Se trata de una conversión de los pesos originales del trabajo ASTER (Shi et al., "ASTER: An Attentional Scene Text Recognizer with Flexible Rectification", IEEE TPAMI 2019) al formato propietario de la librería TysirAI, que expone el modelo como un componente alojado con una interfaz de imagen de entrada y etiquetas de texto de salida.

El modelo resuelve el problema de transcribir texto presente en imágenes naturales, un paso habitual en pipelines de OCR que va después de la detección de regiones de texto. La implementación subyacente es la reimplementación no oficial en PyTorch (aster.pytorch), que incluye únicamente el decodificador de atención de izquierda a derecha y no el decodificador bidireccional descrito en el paper original.

Con 21.086.601 parámetros y un tamaño de repositorio de 0,1 GB, es un modelo compacto orientado a inferencia, no a generación de lenguaje general. Es relevante para quien necesite un componente de reconocimiento de texto ligero con licencia MIT y pesos verificados frente a una implementación de referencia (DeepTextRecognition), aunque su adopción es todavía nula (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con rectificación flexible y decodificador de atención (ASTER, reimplementación PyTorch); detalles de capas no disponibles |
| Parametros totales | 21.086.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de imagen a texto, no de contexto largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos y código); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors (formato TysirAI) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ASTER descrita por Shi et al. (IEEE TPAMI, 2019): un módulo de rectificación espacial que corrige la deformación del texto en la imagen, seguido de un extractor de características y un decodificador con atención. La versión publicada aquí es la reimplementación no oficial en PyTorch (`ayumiymk/aster.pytorch`), que incorpora solo el decodificador de atención de izquierda a derecha; el decodificador bidireccional del paper original no está incluido. La tarea declarada es `str/recognition` y la interfaz es de imagen a etiquetas de texto.

El entrenamiento se realizó sobre MJSynth y SynthText (datos sintéticos), según la model card. No se especifican el número de tokens ni la composición detallada del dataset, y no hay información sobre RLHF, DPO ni otras fases de ajuste. Los pesos se convirtieron desde la release original (`demo.pth.tar`) al formato de TysirAI y se validaron contra la implementación DeepTextRecognition (DTR) con tolerancias `atol = 0` y `rtol = 0` sobre el conjunto de fidelidad, lo que indica una coincidencia exacta de salidas respecto a la referencia.

## Capacidades

- Reconocimiento de texto en escena (image-to-text): transcribe el contenido textual de una imagen de entrada.
- Rectificación flexible de texto deformado o con perspectiva, heredada de la arquitectura ASTER.
- Salida de etiquetas de texto por lote (tipo `Text(B) [text]`), adecuada para procesar múltiples recortes en una sola llamada.
- Integración con la librería TysirAI mediante `tysirai.load("hf://tysirai/ASTER-STR@v1")`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- Cobertura multilingüe: no disponible; los datos de entrenamiento sintéticos no garantizan un alfabeto o idioma concreto más allá de lo que aprenda de MJSynth y SynthText.

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede transcribir recortes de texto en facturas, formularios o páginas escaneadas una vez detectadas las regiones, aprovechando la rectificación para líneas inclinadas o curvadas.
- Lectura de matrículas y señalización: reconocimiento de texto en fotografías de vehículos o carteles, donde la deformación por perspectiva es habitual y el módulo de rectificación aporta robustez.
- Extracción de texto en imágenes de producto: lectura de etiquetas, precios o códigos en fotos de catálogo para poblar bases de datos de comercio electrónico.
- Preprocesado en pipelines de OCR: como etapa de reconocimiento tras un detector de texto, con salida por lote que permite procesar muchas regiones en una sola pasada.
- Indexación de capturas y documentos: transcripción automática de imágenes para búsqueda full-text en archivos o repositorios.
- Prototipado académico: al ser una conversión fiel de un modelo de referencia con licencia MIT, sirve para reproducir resultados de investigación en STR sin reentrenar.
- Automatización de tareas de accesibilidad: generación de texto alternativo para imágenes que contienen texto relevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificación de fidelidad frente a DeepTextRecognition con `atol = 0` y `rtol = 0`, sin métricas de precisión (accuracy, CER, WER) sobre conjuntos estándar como IIIT5K, SVT o ICDAR.

## Requisitos de hardware

- VRAM estimada: con 21,1 M de parámetros, los pesos en precisión completa ocupan aproximadamente 84 MB (4 bytes por parámetro); en FP16, unos 42 MB. La VRAM real depende del tamaño de lote y de las activaciones, pero es reducida.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090 o A100 queda sobredimensionada para este modelo. Una GPU de gama media o incluso CPU puede bastar para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM disponible, incluidas GTX 1650 o superiores.
- Opciones de despliegue: la vía documentada es la librería TysirAI (`tysirai.load`). No se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo de reconocimiento de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ASTER-STR | 21,1 M | no disponible | STR (imagen a texto) | MIT | Hugging Face (TysirAI) |
| ASTER original (bgshih/aster) | no disponible | no disponible | STR | MIT (código) | Repositorio GitHub, TensorFlow |
| aster.pytorch (ayumiymk) | no disponible | no disponible | STR | MIT | GitHub, pesos `demo.pth.tar` |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo incluye el decodificador de atención de izquierda a derecha; no incorpora el decodificador bidireccional del paper, lo que puede reducir la precisión frente a la versión original.
- Entrenado únicamente con datos sintéticos (MJSynth, SynthText); el rendimiento en dominios reales no está documentado.
- Idiomas y alfabetos soportados no especificados; no se garantiza cobertura multilingüe.
- Los datos de entrenamiento tienen licencia desconocida, lo que introduce incertidumbre sobre su uso comercial aunque los pesos sean MIT.
- El README del repositorio original advierte que, pese a la licencia MIT, la intención del autor es que sea gratuito para investigación académica; conviene revisar este punto antes de un uso comercial.
- Riesgo de alucinación de caracteres en imágenes con ruido, baja resolución o texto no latino, inherente a los modelos de reconocimiento.
- Sin métricas de benchmarks publicadas ni descargas registradas; madurez y soporte de la comunidad no verificables.
- Dependencia de la librería TysirAI para su carga; no hay formatos alternativos documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ASTER-STR
- Paper ASTER: Shi et al., "ASTER: An Attentional Scene Text Recognizer with Flexible Rectification", IEEE TPAMI 41(9), 2019
- Código original (TensorFlow): https://github.com/bgshih/aster
- Reimplementación PyTorch: https://github.com/ayumiymk/aster.pytorch
- Pesos originales: https://github.com/ayumiymk/aster.pytorch/releases/download/v1.0/demo.pth.tar
