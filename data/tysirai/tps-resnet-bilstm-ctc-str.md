# tysirai/TPS-ResNet-BiLSTM-CTC-STR

## Resumen

TPS-ResNet-BiLSTM-CTC-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. No es un modelo de lenguaje: es un reconocedor óptico de caracteres que transforma una imagen recortada que contiene una palabra o línea de texto en la cadena de caracteres correspondiente. Su nombre describe con precisión su arquitectura: un módulo de transformación de perspectiva (TPS), un extractor de características ResNet, una capa recurrente BiLSTM y una cabeza de decodificación CTC.

El modelo resuelve el problema clásico de leer texto "in the wild": rótulos, señales, matrículas, carteles o capturas de pantalla donde el texto aparece con perspectiva, curvatura, iluminación irregular o ruido de fondo. Con 48.958.910 parámetros (aproximadamente 49 millones) y un repositorio de solo 0,2 GB, es un modelo compacto pensado para inferencia eficiente, no para entrenamiento a gran escala.

Es relevante ahora porque la familia TPS-ResNet-BiLSTM-CTC es una de las líneas base canónicas en reconocimiento de texto en escena, y esta variante publica resultados en un conjunto amplio de benchmarks estándar (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los subconjuntos de dificultad de Union14M-L). Está publicada bajo licencia Apache-2.0, lo que facilita su uso comercial, y se distribuye en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TPS + ResNet + BiLSTM + CTC (reconocimiento de texto en escena) |
| Parametros totales | 48.958.910 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje); longitud máxima de secuencia de salida no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (entrenado sobre MJSynth y SynthText, predominantemente texto latino en inglés) |
| Licencia | Apache-2.0 (código y pesos); licencia de los datos de entrenamiento: desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño estándar de la literatura STR: un módulo de transformación de perspectiva (TPS, thin plate spline) que rectifica la imagen de entrada y normaliza distorsiones geométricas; un backbone convolucional ResNet que extrae un mapa de características; una capa BiLSTM que modela la secuencia de características en ambas direcciones; y una cabeza CTC que alinea la secuencia de salida con la etiqueta sin necesidad de segmentación carácter a carácter. Esta combinación es la descrita en el artículo referenciado en las etiquetas del modelo (arXiv:1904.01906), un trabajo de referencia sobre reconocimiento de texto en escena.

El entrenamiento declarado utiliza los datasets sintéticos MJSynth y SynthText, habituales en esta familia de modelos por su gran volumen y su capacidad de generalización a texto real. La model card no detalla el número exacto de tokens ni de imágenes de entrenamiento, la composición del dataset, ni si se aplicaron etapas de ajuste fino supervisado, RLHF o DPO (no aplicables en este tipo de modelo). Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto en imágenes recortadas: convierte una imagen de una palabra o línea de texto en la cadena correspondiente.
- Robustez geométrica: el módulo TPS permite manejar texto con perspectiva, rotación moderada y distorsiones.
- Manejo de texto irregular: los resultados en SVTP, CUTE80 y TextZoom indican cierta capacidad sobre texto curvado y de baja resolución.
- Reconocimiento sobre texto sintético y real: entrenado con MJSynth y SynthText, evaluado en benchmarks reales.
- Salida de secuencia mediante CTC: no requiere segmentación previa de caracteres.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidades multilingües: no documentadas; el vocabulario y los datos apuntan a texto latino.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades multimodales más allá del reconocimiento de texto.

## Casos de uso

- Digitalización de documentos escaneados: recortar líneas o palabras de facturas, formularios o recibos y pasarlas por el modelo para extraer el texto; su tamaño compacto permite ejecutarlo en CPU o GPU modesta dentro de un pipeline OCR.
- Lectura de rótulos y señalética: en aplicaciones de accesibilidad o navegación, el modelo puede transcribir carteles y señales capturados con cámara, apoyándose en el módulo TPS para corregir la perspectiva del disparo.
- Reconocimiento de matrículas y texto en vehículos: útil como etapa de lectura tras un detector de regiones, aunque conviene validar el rendimiento en dominios específicos, ya que los benchmarks generales no cubren matrículas.
- Extracción de texto en capturas de pantalla: para indexar o buscar contenido en imágenes de interfaz, el modelo transcribe el texto recortado de cada región detectada.
- Procesamiento de texto en entornos industriales o logísticos: lectura de etiquetas, códigos y rótulos en almacenes, donde la robustez frente a distorsión geométrica es relevante.
- Preprocesado para pipelines de NLP: como primer eslabón de un sistema que digitaliza texto impreso antes de pasarlo a un modelo de lenguaje o a un motor de búsqueda.
- Investigación en STR: como línea base reproducible y ligera para comparar arquitecturas o técnicas de aumento de datos en reconocimiento de texto en escena.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`). Métricas: word accuracy y 1 - NED (normalized edit distance invertida, cuanto más alta mejor).

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 86,53 | 95,90 |
| SVT | test | 86,09 | 95,44 |
| IC03 | test | 90,72 | 95,03 |
| IC13 | test | 86,48 | 94,19 |
| IC15 | test | 70,00 | 86,65 |
| SVTP | test | 76,74 | 90,73 |
| CUTE80 | test | 71,18 | 87,28 |
| SVHN | test | 58,60 | 60,43 |
| COCO-Text-V2 | valid | 56,48 | 73,45 |
| TextZoom | test | 82,38 | 91,57 |
| Union14M-L (curve) | benchmark_curve | 10,51 | 43,02 |
| Union14M-L (multi-oriented) | benchmark_multi_oriented | 0,88 | 9,68 |
| Union14M-L (artistic) | benchmark_artistic | 30,33 | no disponible en el extracto |

## Requisitos de hardware

- VRAM estimada para inferencia: con ~49 millones de parámetros en FP32, los pesos ocupan aproximadamente 196 MB; en FP16, unos 98 MB. Sumando activaciones y buffers, la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se recomiendan A100, H100 o RTX 4090; para producción de bajo coste, una T4, L4 o RTX 3060 es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: al ser un modelo de visión con arquitectura personalizada (librería `tysirai`), no se documenta soporte en vLLM, llama.cpp, Ollama o TGI. El despliegue previsible es mediante PyTorch/TorchScript/ONNX con la implementación del autor; conviene exportar a ONNX o TensorRT para producción.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos por imagen en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/secuencia | Word accuracy (IIIT5K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TPS-ResNet-BiLSTM-CTC-STR (este) | STR clásico | ~49 M | no disponible | 86,53 | Apache-2.0 | Hugging Face |
| TrOCR (Microsoft) | Transformer encoder-decoder | ~334 M (base) / ~558 M (large) | 512 tokens de salida | no disponible en esta ficha | MIT | Hugging Face |
| PARSeq | Transformer STR | ~24 M | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face / repos |
| CRNN (línea base clásica) | CNN + RNN + CTC | ~8-10 M | no disponible | no disponible en esta ficha | variable | Repos académicos |

No se dispone de resultados de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación numérica se limita al modelo de esta ficha. Las alternativas citadas son las más habituales en la categoría de reconocimiento de texto en escena.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`); deben tomarse con cautela.
- Rendimiento bajo en texto muy difícil: 0,88 % de word accuracy en multi-oriented y 10,51 % en curve de Union14M-L indican que el modelo no está pensado para texto muy rotado o curvado.
- SVHN (58,60 %) y COCO-Text-V2 (56,48 %) muestran degradación en texto de escenas naturales y dígitos, lejos de los resultados en datasets de texto recortado controlado.
- Riesgo de alucinación: como todo modelo CTC, puede producir cadenas plausibles pero incorrectas en imágenes ambiguas o de baja calidad; conviene aplicar umbrales de confianza.
- Idiomas: no documentados; probablemente limitado a caracteres latinos, sin soporte para alfabetos no latinos.
- Sesgos: no documentados, pero los datos sintéticos (MJSynth, SynthText) pueden no representar bien tipografías, idiomas o condiciones de captura del mundo real.
- Licencia: Apache-2.0 permite uso comercial del código y los pesos, pero la licencia de los datos de entrenamiento es desconocida (`training_data: unknown`), lo que puede ser un riesgo legal en producción.
- El modelo no es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento ni tareas conversacionales.
- Sin soporte documentado en runtimes estándar (vLLM, Ollama); requiere la implementación de la librería `tysirai` o una exportación propia.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/TPS-ResNet-BiLSTM-CTC-STR
- Paper de referencia (arXiv:1904.01906): https://arxiv.org/abs/1904.01906
- Leaderboard de resultados STR del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Dataset MJSynth: no disponible enlace directo en la información proporcionada
- Dataset SynthText: no disponible enlace directo en la información proporcionada
