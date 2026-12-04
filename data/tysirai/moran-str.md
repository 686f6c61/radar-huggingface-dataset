# tysirai/MORAN-STR

## Resumen

MORAN-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por TysirAI bajo el identificador `tysirai/MORAN-STR`. Se trata de una conversión de los pesos originales del modelo MORAN (Multi-Object Rectified Attention Network) presentado por Canjie Luo, Qingyu Sun y colaboradores en el artículo "MORAN: A Multi-Object Rectified Attention Network for Scene Text Recognition" (Pattern Recognition, 2019). El modelo resuelve el problema de reconocer cadenas de texto en imágenes naturales, incluyendo texto irregular o deformado, mediante una red de rectificación previa seguida de un módulo de atención para la decodificación.

El modelo es compacto: 20.359.635 parámetros (unos 20,4 millones) y un tamaño de repositorio de aproximadamente 0,1 GB en formato safetensors. Se entrenó sobre los conjuntos sintéticos MJSynth y SynthText, que son el estándar habitual para tareas de STR cuando no se dispone de datos reales etiquetados a gran escala. La interfaz declarada es de tipo imagen a etiquetas de texto (`images` → `text:labels`), con una API de carga propia del ecosistema TysirAI (`tysirai.load("hf://tysirai/MORAN-STR@v1")`).

Su relevancia actual es acotada pero específica: sirve como referencia reproducible de un modelo clásico de STR con licencia MIT declarada, útil para pipelines de OCR en entornos controlados, para comparativas con modelos más modernos (CRNN, SVTR, TrOCR) y para experimentos académicos. No es un modelo generativo de propósito general ni un LLM: es un reconocedor de texto especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MORAN: red de rectificación multi-objeto (CNN) + red de atención para reconocimiento (encoder-decoder con attention) |
| Parametros totales | 20.359.635 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre MJSynth y SynthText, mayoritariamente texto latino en inglés) |
| Licencia | MIT (código y pesos declarados); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |
| Entrada | imagen |
| Salida | `text:labels` (Text(B), etiquetas de texto) |
| Tarea | str/recognition (reconocimiento de texto en escena) |
| Tamano del repo | ~0,1 GB |
| Version | v1 |

## Arquitectura y entrenamiento

MORAN sigue el diseño original del artículo de 2019: una primera etapa de rectificación compuesta por una red convolucional que predice un mapa de desplazamiento por píxel (offset map) para corregir la deformación geométrica del texto, seguida de una segunda etapa de reconocimiento basada en un encoder convolucional y un decoder con mecanismo de atención que genera la secuencia de caracteres. Esta separación en dos módulos (rectificación + atención) es la innovación principal frente a los reconocedores CRNN clásicos, y está pensada para texto irregular o con perspectiva.

El entrenamiento declarado utiliza MJSynth y SynthText como conjuntos de entrenamiento, ambos sintéticos. No se especifica en la información disponible el número de tokens, la composición exacta del dataset, ni si hubo etapas de refinamiento con datos reales o ajuste fino con RLHF/DPO (no aplicable en este tipo de modelo). Los pesos publicados son una conversión de la release original alojada en Google Drive, y la model card indica que las salidas se verificaron contra la implementación DeepTextRecognition (DTR) con tolerancias `atol=0` y `rtol=0` sobre el conjunto de fidelidad.

## Capacidades

- Reconocimiento de texto en imágenes naturales (scene text recognition), incluyendo texto irregular o deformado gracias a la etapa de rectificación.
- Salida directa de etiquetas de texto a partir de una imagen de entrada, sin necesidad de post-procesado específico por parte del usuario.
- Manejo de múltiples objetos de texto en una misma imagen (el nombre "Multi-Object" hace referencia a la capacidad de rectificación multi-objeto).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el entrenamiento con MJSynth y SynthText está dominado por texto latino en inglés.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la lectura de texto en imágenes.

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede extraer cadenas de texto de recortes de imágenes de documentos, útil en pipelines de OCR donde el texto aparece en líneas o regiones recortadas y se necesita una etiqueta por región.
- Lectura de matrículas y señalética en imágenes controladas: para texto corto y alfanumérico en condiciones de iluminación razonables, la etapa de rectificación ayuda con ángulos y deformaciones moderadas.
- Preprocesado en pipelines de visión documental: usar MORAN-STR como componente de reconocimiento dentro de un sistema mayor (detección de cajas de texto + reconocimiento) para digitalizar formularios o tickets.
- Investigación y reproducción de resultados: al ser una conversión fiel de los pesos originales con tolerancia cero frente a DTR, es adecuado para reproducir experimentos del artículo MORAN y comparar con otros reconocedores.
- Extracción de texto en imágenes de señalización urbana: para texto latino en carteles, paneles o rótulos, dentro de un sistema de análisis de imágenes urbanas.
- Benchmarking de modelos STR: sirve como línea base clásica (2019) frente a modelos más recientes como SVTR o TrOCR en tareas de reconocimiento de texto en escena, especialmente en entornos académicos.
- Prototipado rápido con la API TysirAI: la carga mediante `tysirai.load("hf://tysirai/MORAN-STR@v1")` permite integrar el modelo en un script Python en pocas líneas para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta la verificación de fidelidad de las salidas frente a la implementación DeepTextRecognition (DTR) con `atol=0` y `rtol=0` sobre el conjunto `fidelity`, pero no incluye métricas de precisión (accuracy, F1, CER, WER) sobre conjuntos de evaluación estándar como IIIT5K, SVT, IC13 o CUTE80.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~20,4 millones de parámetros, la huella en memoria es muy reducida; en FP32 rondaría los 80-100 MB de pesos, y en FP16 aproximadamente 40-50 MB, más el espacio de activaciones para el lote de imágenes.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GPU integrada con soporte CUDA puede ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo con al menos 2 GB de VRAM, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: la vía documentada es la librería `tysirai`; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a LLMs y no aplican a este modelo). Para despliegue genérico se podría exportar a ONNX o TorchScript, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MORAN-STR (este modelo) | 20,4 M | imagen | STR (reconocimiento) | MIT (pesos y código); datos desconocidos | Hugging Face (tysirai) |
| CRNN (clásico) | ~8-10 M (típico) | imagen | STR | variable según implementación | Amplia, múltiples repos |
| SVTR | variable (tiny/base/large) | imagen | STR | MIT en implementaciones comunes | Hugging Face / PaddleOCR |
| TrOCR | ~334 M (base) / ~558 M (large) | imagen | STR / OCR | MIT (Microsoft) | Hugging Face |

La comparación con estos modelos es orientativa: MORAN-STR es más pequeño que TrOCR y está especializado en rectificación + atención, mientras que SVTR y CRNN son alternativas más ligeras o más modernas según la variante. No se dispone de métricas de rendimiento de MORAN-STR en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio original de MORAN indica que "el proyecto es solo para fines de investigación académica", lo que puede entrar en conflicto con el uso comercial aunque la model card declare licencia MIT en pesos y código; conviene revisar la licencia de los datos de entrenamiento (desconocida).
- Entrenado únicamente con datos sintéticos (MJSynth, SynthText): el rendimiento en imágenes reales con ruido, baja resolución o dominios muy distintos puede degradarse.
- Idiomas soportados no documentados; probablemente limitado a texto latino en inglés, sin garantías para otros alfabetos.
- Riesgo de alucinación de caracteres en texto borroso o muy deformado, propio de los modelos de reconocimiento con decoder atencional.
- No es un modelo generativo: no admite prompts, tool calling ni razonamiento; su uso está restringido a la tarea de reconocimiento de texto en imágenes.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos sintéticos, puede reflejar las distribuciones de fuentes y estilos de MJSynth y SynthText.
- El pipeline en Hugging Face no está declarado (`no disponible`), lo que puede complicar la integración con herramientas estándar del ecosistema Transformers.
- La fecha de creación del repositorio (2026-12-02) y el ecosistema TysirAI son poco habituales; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/MORAN-STR
- Paper MORAN (arXiv): https://arxiv.org/abs/1901.03003
- Código original: https://github.com/Canjie-Luo/MORAN_v2
- Pesos originales: https://drive.google.com/file/d/1IDvT51MXKSseDq3X57uPjOzeSYI09zip/view?usp=sharing
