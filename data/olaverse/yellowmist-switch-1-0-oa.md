# olaverse/YellowMIST-Switch-1.0-OA

## Resumen

YellowMIST-Switch-1.0-OA es un modelo de clasificación de tokens (token classification) de 15 millones de parámetros desarrollado por Olaverse. Su tarea es la identificación de idioma a nivel de palabra en texto con cambio de código (code-switching), es decir, mensajes en los que el hablante alterna entre dos o más lenguas dentro de la misma frase. El modelo devuelve, para cada palabra, la etiqueta del idioma al que pertenece, incluyendo una categoría `other` para números, puntuación y símbolos.

El modelo se construye por fine-tuning sobre `olaverse/YellowMIST-Encoder-15M-OA`, un encoder de caracteres de 15M de parámetros. Al operar a nivel de carácter, no depende de un tokenizador basado en subpalabras: eresiste a errores ortográficos, jerga, falta de diacríticos y variaciones de escritura que romperían un tokenizador convencional. Está diseñado para ejecutarse en dispositivo (on-device) con ONNX Runtime sobre CPU, lo que lo hace adecuado para aplicaciones móviles y de borde.

Esta variante concreta cubre 17 idiomas de los alfabetos griego, hebreo, georgiano, armenio y thaana (más `other`). Es relevante para desarrolladores que necesitan detección de idioma robusta y ligera en entornos multilingües con recursos limitados, donde un modelo grande de identificación de idioma sería inviable por latencia, memoria o privacidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres tipo transformer (base: YellowMIST-Encoder-15M-OA), fine-tuned para token classification |
| Parámetros totales | 15.020.706 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta ~250 caracteres por llamada (según el ejemplo de la model card) |
| Tipos de cuantización | INT8 (model.int8.onnx disponible); pesos safetensors en precisión original |
| Idiomas soportados | 17 idiomas: aii, div, ell, grc, hbo, heb, hye, hyw, kat, nqo, pnt, rmn, syc, syr, tzm, xmf, ydd, más `other` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.int8.onnx), PyTorch |

## Arquitectura y entrenamiento

El modelo es un encoder de caracteres de 15M de parámetros (arquitectura transformer, según la nomenclatura del modelo base) que recibe una secuencia de caracteres y emite una etiqueta por carácter; las predicciones se promedian por palabra para obtener la etiqueta final. Esta aproximación character-level elimina la dependencia de un vocabulario de subpalabras y permite procesar texto con ortografía irregular sin fallos de tokenización.

El fine-tuning se realizó durante 6.000 pasos con 64 ejemplos por paso. Cada ejemplo se construye empalmando tramos de palabras de dos idiomas del grupo en fronteras de palabra: el idioma principal aporta aproximadamente el 65% de las palabras y el secundario suele ser una lingua franca (inglés, francés, español, portugués, árabe, ruso, hindi o suajili, según el grupo). Un 30% de los ejemplos son monolingües para que el modelo aprenda a no detectar cambios de idioma inexistentes. Todo el texto de entrenamiento proviene del corpus YellowMIST; los conjuntos LinCE se usan solo como test y no se almacenan en el repositorio. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Identificación de idioma a nivel de palabra en texto con cambio de código entre los 17 idiomas del grupo y `other`.
- Detección de puntos de cambio de idioma (switch points) dentro de una frase.
- Robusto a errores ortográficos, jerga, falta de marcas diacríticas y variaciones de escritura gracias al procesamiento a nivel de carácter.
- Etiquetado de números, puntuación y símbolos como `other`.
- Ejecución en dispositivo con ONNX Runtime sobre CPU (modelo INT8).
- API de librería (Python, JavaScript, CLI) con selección automática de región por idioma y parámetro de sensibilidad.
- Fine-tuning adicional posible con el notebook y la librería `yellowmist[train]`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión: es exclusivamente un clasificador de tokens.

## Casos de uso

- Moderación de contenido multilingüe: clasificar cada palabra de un mensaje para detectar el idioma real y aplicar políticas por lengua, incluso cuando el usuario mezcla griego y árabe en la misma frase.
- Enrutamiento de atención al cliente: determinar en qué idioma está escribiendo el usuario palabra a palabra para dirigir la conversación al agente o cola adecuada, con la ventaja de ejecutarse en el dispositivo sin enviar texto a un servidor.
- Procesamiento de documentos históricos o religiosos: los idiomas grc (griego antiguo), hbo (hebreo bíblico), syc/syr (siríaco) y georgiano/armenio aparecen mezclados en manuscritos; el modelo ayuda a segmentar por lengua.
- Análisis de redes sociales y foros: detectar cambios de código en publicaciones multilingües para estudios sociolingüísticos o para mejorar la calidad de traducción automática posterior.
- Preprocesado para pipelines de NLP: etiquetar palabras por idioma antes de aplicar modelos monolingües especializados (traducción, análisis de sentimiento, NER) en textos mixtos.
- Aplicaciones móviles sin conexión: al ser un modelo INT8 de 15M de parámetros que corre en CPU con ONNX Runtime, puede integrarse en apps de Android/iOS para identificación de idioma local sin coste de red ni de privacidad.
- Transcripción y subtitulado: marcar qué palabras de una transcripción pertenecen a cada idioma para generar subtítulos con etiquetas de lengua correctas.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| Texto mixto sintético (documentos held-out) | Precisión por palabra | 92,6% |
| Texto mixto sintético (documentos held-out) | F1 en puntos de cambio | 0,967 |

No se han publicado resultados en conjuntos de test públicos de code-switching para este grupo de idiomas; la model card indica que el test sintético es el único disponible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo INT8 ocupa aproximadamente 15 MB de pesos y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; está diseñado para CPU con ONNX Runtime.
- Cabe en cualquier GPU consumer (RTX 4090, etc.) e incluso en dispositivos de borde sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (recomendado), librería `yellowmist` (Python, JavaScript, CLI), PyTorch para fine-tuning.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 15M de parámetros en INT8 sobre CPU, se espera latencia de milisegundos por llamada de hasta ~250 caracteres, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-OA | 15M | ~250 caracteres | Identificación de idioma por palabra (code-switching) | Apache-2.0 | Hugging Face, ONNX, librería propia |
| YellowMIST-Encoder-15M-OA (base) | 15M | No disponible | Encoder de caracteres genérico | Apache-2.0 | Hugging Face |
| Modelos de identificación de idioma basados en fastText | Variable (típicamente <10M) | Frase completa | Identificación de idioma a nivel de frase | BSD / MIT | Bibliotecas públicas |
| Modelos de code-switching basados en transformers grandes (p. ej., XLM-R) | 270M–560M | 512 tokens | Identificación de idioma y POS en code-switching | MIT / Apache-2.0 | Hugging Face |

No se dispone de comparativas directas publicadas con modelos equivalentes de code-switching para este grupo de idiomas en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en code-switching real es inferior al sintético: los cambios dentro de una palabra, los préstamos léxicos y los idiomas fuera del grupo degradan la precisión.
- Las palabras que se escriben igual en dos idiomas son ambiguas de forma aislada; el contexto ayuda pero no siempre resuelve.
- La ventana de contexto es muy corta (~250 caracteres por llamada), lo que limita el análisis de documentos largos sin segmentación previa.
- Solo cubre 17 idiomas de cinco alfabetos; no es un modelo multilingüe universal.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en fronteras de palabra y en texto ruidoso.
- Sesgos: no documentados en la información disponible; el entrenamiento usa el corpus YellowMIST, cuya composición puede introducir sesgos de dominio.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del corpus de entrenamiento si se redistribuyen derivados.
- No es un modelo generativo: no debe usarse para tareas de generación, razonamiento o código.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-OA
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-OA
- Documentación: https://olaverse-labs.github.io/yellowmist/
- GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Librería Dew: https://pypi.org/project/dew-lm/
