# zubairH123/clickcrowd

## Resumen

ClickCrowd es un modelo de clasificación de texto desarrollado por Zubair Hussain que estima qué titular o etiqueta de página (`title`) recibirá más clics entre dos opciones escritas para la misma página. Se construye sobre DistilBERT (tomando únicamente las primeras 4 de sus 6 capas) y cuenta con 52,8 millones de parámetros, con un contexto efectivo de 64 tokens al uso. Su propósito es resolver un problema concreto de SEO y optimización de contenidos: predecir diferencias de CTR entre titulares sin necesidad de lanzar un test A/B real.

El modelo se entrenó con 45.810 titulares procedentes de 10.846 experimentos aleatorizados reales del archivo Upworthy Research Archive (2013-2015), con 168,6 millones de impresiones y 2,26 millones de clics. Es relevante ahora porque demuestra que un modelo pequeño, entrenado con una función de pérdida derivada de la verosimilitud exacta de clics observados dentro de cada experimento (en lugar de un clasificador binario de clic/no clic), puede ordenar titulares con una precisión por pares del 76,5% en pruebas no vistas, superando ampliamente a heurísticas como TF-IDF con regresión ridge (65,9%) o la de elegir siempre el titular más largo (55,1%).

Además, el autor publica una versión cuantizada ONNX de 53 MB que puede ejecutarse íntegramente en el navegador mediante ONNX Runtime Web, lo que lo convierte en un caso de estudio útil sobre modelos de ranking desplegables en el cliente. El modelo es de dominio público en su totalidad bajo licencia Apache 2.0 y está orientado exclusivamente a inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder), recortado a las 4 primeras de sus 6 capas |
| Parametros totales | 52.778.497 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto nativo; el uso recomendado trunca a 64 tokens |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`, 53 MB); safetensors sin cuantizar |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (framework `transformers`) y ONNX |

## Arquitectura y entrenamiento

Arquitectura transformer encoder derivada de DistilBERT-base-uncased, con las 4 primeras de las 6 capas del modelo base (52,8 millones de parámetros), configurada como `AutoModelForSequenceClassification`. El modelo produce un logit que se interpreta como una tasa de clic relativa a los rivales del mismo experimento: solo es comparable entre titulares escritos para una misma página, no en valores absolutos.

El entrenamiento utilizó 45.810 titulares de 10.846 experimentos (168,6 millones de impresiones, 2,26 millones de clics) del Upworthy Research Archive. La función de pérdida modela la verosimilitud exacta de los clics observados dentro de cada experimento, de forma que la salida es una tasa de clic logarítmica relativa. Se probaron tres tasas de aprendizaje durante 4 épocas cada una; la menor pérdida de validación se obtuvo con 2e-5 tras la época 2. Se eliminó toda experimento de entrenamiento que compartiera titular con el conjunto de test. El entrenamiento se ejecutó en una GPU gratuita de Kaggle, unos 3 minutos por tasa de aprendizaje. No se empleó RLHF ni DPO.

Como innovación práctica, el autor aplica una corrección de calibración: multiplicar los scores por 0,85, ya que en las pruebas no vistas un +10% predicho resultó ser aproximadamente +8,5% real. El autor justifica esta calibración en la model card por esa desviación medida, sin explicar el método exacto de estimación del factor.

## Capacidades

- Clasificación de texto y comparación por pares de titulares (ranking de dos candidatos para una misma página).
- Estimación de tasa de clic relativa mediante logits comparables dentro del mismo par.
- Aplicable a SEO, analítica de titulares, `title` tags y copy de anuncios.
- Ejecución en navegador mediante ONNX Runtime Web con el `onnx/model_quantized.onnx`.
- Compatible con `transformers` y con Text Embeddings Inference / endpoints compatibles en el Hub.
- No dispone de tool calling, agentes, visión, audio, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Optimización de títulos para SEO en redacción de contenidos: dado un artículo, generar dos o más variantes y usar el modelo para seleccionar la que presenta mayor probabilidad relativa de clic antes de publicar, evitando ciclos de test A/B costosos.
- Elección de `title` tag en tiendas online: comparar dos redacciones de la etiqueta `title` de una ficha de producto y escoger la de mayor score, aplicando el factor de calibración 0,85 para estimar el incremento.
- Priorización en experimentos A/B de email marketing: ordenar variantes de asunto y reducir el número de experimentos a lanzar, usando el modelo solo sobre asuntos escritos para la misma campaña.
- Aplicaciones web del lado cliente: desplegar `onnx/model_quantized.onnx` con ONNX Runtime Web (ejemplo en `src/score.ts`) para ofrecer una herramienta de análisis de titulares en el propio navegador sin enviar datos a servidores.
- Evaluación automática de calidad editorial: integrar el modelo en una pipeline de revisión de titulares que detecte variantes con baja probabilidad de clic antes del paso a revisión humana.
- Análisis retrospectivo de corpus: puntuar pares de titulares históricos para estudiar qué patrones de redacción se asocian con mayor CTR en un archivo propio de contenidos.

En todos los casos anteriores, el modelo debe emplearse para comparar titulares escritos para la misma página y no para estimar un CTR absoluto.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente). La métrica "pair accuracy" mide con qué frecuencia el modelo elige el mejor de dos titulares del mismo experimento, sobre 6.193 pares con ganador claro (`|z| > 1,96`) de 2.674 experimentos de test no vistos (11.404 titulares).

| Método | Pair accuracy | Rango 95% | Clics extra |
|---|---:|---:|---:|
| ClickCrowd | 76,5% | 75,1-77,9% | +14,4% |
| ClickCrowd, copia de navegador (ONNX) | 76,5% | 75,0-77,8% | +14,4% |
| Conteo simple de palabras (TF-IDF + ridge) | 65,9% | 64,2-67,4% | +8,7% |
| Siempre el titular más largo | 55,1% | 53,4-56,7% | +2,1% |
| Lanzar una moneda | 50,0% | — | 0% |

Calibración observada en validación (607 experimentos, antes de aplicar el factor 0,85):

| Diferencia predicha (bruta) | Frecuencia de acierto del ganador |
|---|---:|
| Menos de 5% | 50% |
| 5-10% | 57% |
| 10-15% | 60% |
| 15-20% | 67% |
| 20-30% | 75% |
| Más de 30% | 84% |

Por ello, el autor recomienda tratar como empate toda diferencia inferior al 10%.

## Requisitos de hardware

- VRAM estimada: ~200-250 MB en FP32 para 52,8 millones de parámetros; el modelo cabe holgadamente en cualquier GPU, incluso en tarjetas integradas.
- GPU recomendadas: cualquiera con Tensor Cores o más de 4 GB de VRAM; en la práctica, la inferencia en GPU es trivial (incluso en una GTX 1660 o superior). El autor entrenó con una GPU gratuita de Kaggle en minutos.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual y también en CPU.
- Opciones de despliegue: `transformers` (`AutoModelForSequenceClassification`), ONNX Runtime Web (navegador), Text Embeddings Inference, endpoints compatibles del Hub, ONNX Runtime en CPU/GPU.
- Latencia y throughput estimados: no disponible como dato medido en la información proporcionada; por el tamaño del modelo y el truncado a 64 tokens, la latencia esperada es de milisegundos en GPU y del orden de decenas de milisegundos en CPU, pero es una estimación, no un dato publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClickCrowd (DistilBERT-4) | 52,8 M | 64 tokens (uso recomendado) | 76,5% pair accuracy en títulos de Upworthy | Apache 2.0 | Hugging Face + ONNX |
| DistilBERT-base-uncased | 66 M | 512 tokens | no entrenado para predicción de clics; sería un baseline sin ajuste | Apache 2.0 | Hugging Face |
| TF-IDF + ridge (baseline del autor) | no aplica | no aplica | 65,9% pair accuracy | no disponible | código del autor |
| BERT-base-uncased | 110 M | 512 tokens | no disponible | Apache 2.0 | Hugging Face |

No hay en la información proporcionada otros modelos de predicción de CTR basados en titulares comparables con benchmarks públicos.

## Limitaciones y advertencias

- Sesgo de fuente: entrenado exclusivamente con datos de Upworthy (sitio de noticias, 2013-2015). El autor advierte de que no se ha probado en resultados de Google, tiendas, servicios ni páginas de negocios locales.
- No modela la intención de búsqueda: no puede evaluar si un titular responde a lo que el usuario ha buscado.
- Titulares atípicos pueden puntuar alto: el autor documenta que "Untitled Document" puntúa por encima de "How to fix a slow website"; solo deben compararse titulares publicables.
- Riesgo de sesgo hacia clickbait: al haber aprendido de clics reales, el modelo puede preferir estilos sensacionalistas; los titulares deben ser fieles al contenido de la página.
- Solo inglés. No soporta español ni otros idiomas.
- Los scores no son comparables entre páginas distintas, solo entre titulares de la misma página.
- Diferencia inferior al 10% debe interpretarse como empate (precisión cercana al 50% en ese rango).
- Riesgo de alucinación: no aplica como en un modelo generativo; el riesgo real es una sobreestimación de clic (corregida con el factor 0,85) y falsos positivos en pares sin ganador claro.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin atribución obligatoria más allá de la licencia; el dataset de origen (Upworthy Research Archive) está bajo CC BY 4.0 y exige atribución.
- No está conectado a Google ni Search Console; ninguno de sus datos proviene de Google.
- Reputación muy reducida en el Hub en el momento de redacción (0 descargas, 0 likes), por lo que conviene validar el rendimiento en datos propios antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zubairH123/clickcrowd
- Demo (HF Spaces): https://huggingface.co/spaces/zubairH123/clickcrowd
- Vídeo de presentación (51 s): https://zubair-hussain.github.io/clickcrowd/video/
- Código y tests: https://github.com/Zubair-hussain/clickcrowd
- Dataset: https://huggingface.co/datasets/zubairH123/clickcrowd-50m
- Notebook de entrenamiento: https://www.kaggle.com/code/zubairhussain786/clickcrowd-title-click-model-training
- Notebook de test final y exportación a navegador: https://www.kaggle.com/code/zubairhussain786/clickcrowd-final-test-and-browser-export
- Ejemplo de uso en navegador: https://github.com/Zubair-hussain/clickcrowd/blob/main/src/score.ts
- Upworthy Research Archive (paper): https://doi.org/10.1038/s41597-021-00934-7
- Web del autor: https://zubairhussain.xyz
- Proyecto de afiliación (Sightline): https://sightaud.com
