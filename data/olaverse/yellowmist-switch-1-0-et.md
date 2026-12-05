# olaverse/YellowMIST-Switch-1.0-ET

## Resumen

YellowMIST-Switch-1.0-ET es un modelo de clasificación de tokens a nivel de carácter, desarrollado por Olaverse, que identifica el idioma de cada palabra en texto con mezcla de lenguas (code-switching). Está especializado en el grupo de escritura etiópica (Ge'ez), cubriendo amhárico (amh) y tigriña (tir), más una etiqueta `other` para números, puntuación y símbolos. Con 14.978.451 parámetros, es un modelo diminuto pensado para ejecutarse en dispositivo (on-device) mediante ONNX Runtime sobre CPU.

El modelo parte de `olaverse/YellowMIST-Encoder-15M-ET`, un encoder de caracteres de 15M de parámetros, y se afina con una etiqueta por carácter que luego se promedia por palabra. Al operar a nivel de carácter, no depende de un tokenizador y tolera errores ortográficos, jerga o marcas diacríticas ausentes, lo que resulta útil en texto informal y multilingüe.

Su relevancia radica en la detección de cambios de idioma dentro de una misma frase, un problema frecuente en comunidades bilingües de Etiopía y Eritrea, donde se alternan amhárico, tigriña y lenguas francas como el inglés o el árabe. El modelo se distribuye con licencia Apache-2.0 y se integra en la librería `yellowmist` (Python, JavaScript y CLI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres tipo transformer (base: YellowMIST-Encoder-15M-ET) |
| Parametros totales | 14.978.451 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta ~250 caracteres por llamada (según model card) |
| Tipos de cuantizacion | int8 (ONNX, `model.int8.onnx`); pesos PyTorch/safetensors sin cuantizar |
| Idiomas soportados | amh (amhárico), tir (tigriña), más etiqueta `other` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo es un encoder de caracteres de aproximadamente 15M de parámetros, afinado para clasificación de tokens (token-classification) con una etiqueta por carácter que se agrega por palabra mediante promedio de logits. La entrada se normaliza en NFC y se procesa como secuencia de caracteres, con un token especial `<eot>` al inicio y un límite práctico de unos 250 caracteres por inferencia. La salida es una distribución por carácter que, restringida a los idiomas del grupo más `other`, permite asignar un idioma a cada palabra.

El entrenamiento consistió en 6.000 pasos de 64 ejemplos. Cada ejemplo empalma tramos de palabras de dos idiomas del grupo en fronteras de palabra, con el idioma principal aportando en torno al 65% de las palabras y el secundario siendo normalmente una lengua franca (inglés, francés, español, portugués, árabe, ruso, hindi o suajili cuando el grupo la incluye). Un 30% de los ejemplos contiene un solo idioma para que el modelo aprenda a no detectar cambios inexistentes. Todo el texto de entrenamiento proviene del corpus YellowMIST; los conjuntos LinCE se usan solo como test y no se almacenan en el repositorio. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Identificación del idioma por palabra en texto con mezcla de amhárico y tigriña, más etiqueta `other` para números, puntuación y símbolos.
- Detección de puntos de cambio de idioma (switch points) dentro de una frase.
- Robustez ante errores ortográficos, jerga y ausencia de marcas diacríticas, al operar a nivel de carácter sin tokenizador.
- Clasificación de tokens (pipeline `token-classification`).
- Ejecución en dispositivo mediante ONNX Runtime sobre CPU.
- Control de sensibilidad (parámetro `sensitivity`, 0-1) para ajustar cuántos cambios se detectan.
- Restricción a un subconjunto de idiomas declarado por el usuario (`langs`), lo que mejora la precisión frente a elegir entre todos los idiomas de la región.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Enrutamiento multilingüe en atención al cliente: el modelo etiqueta cada palabra de un mensaje entrante para decidir si responder en amhárico o tigriña, o derivar a un agente humano con el idioma adecuado.
- Preprocesado para traducción automática: segmentar y marcar el idioma de cada palabra antes de enviar el texto a un sistema de traducción, mejorando el manejo de frases mixtas.
- Moderación de contenido en foros bilingües: identificar el idioma de cada palabra para aplicar filtros o políticas específicas por lengua en comunidades etíopes y eritreas.
- Análisis lingüístico y sociolingüístico: cuantificar la frecuencia y posición de los cambios de idioma en corpus de redes sociales o mensajería, con la etiqueta de switch-point F1 como métrica de referencia.
- Corrección y normalización ortográfica: al operar a nivel de carácter, tolera variantes y erratas, lo que permite clasificar texto informal antes de procesos de normalización.
- Aplicaciones móviles sin conectividad: al ser un modelo de ~15M de parámetros en ONNX int8, cabe en dispositivos de gama baja y funciona en CPU sin GPU, adecuado para apps de mensajería o teclados predictivos.
- Etiquetado de datos para entrenamiento: generar anotaciones de idioma por palabra en corpus no etiquetados para alimentar modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| Texto mixto sintético (documentos reservados) | Exactitud por palabra | 95,5% |
| Texto mixto sintético (documentos reservados) | F1 de punto de cambio | 0,870 |

El conjunto de test sintético se construye empalmando tramos de palabras de dos párrafos reales en fronteras de palabra, procedentes de documentos no usados en entrenamiento. La model card indica que no existe un conjunto público de code-switching que cubra un par dentro de este grupo, por lo que el test sintético es el único disponible. No se han publicado resultados en MMLU, HumanEval, GSM8K ni benchmarks estándar de razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo int8 ONNX ocupa una fracción pequeña de memoria (repo de 0,2 GB) y se ejecuta en CPU.
- GPU recomendadas: no aplica; el diseño es on-device sobre CPU. Cualquier GPU moderna puede ejecutarlo, pero no es el objetivo.
- Cabe en cualquier dispositivo consumer: móviles, Raspberry Pi y portátiles sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (recomendado), librería `yellowmist` en Python, JavaScript o CLI; pesos PyTorch/safetensors para reentrenamiento.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 15M de parámetros con entradas de ~250 caracteres, la latencia esperada en CPU es baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-ET | 14,98M | ~250 caracteres | Identificación de idioma por palabra (amh/tir) | Apache-2.0 | Hugging Face, ONNX, librería yellowmist |
| YellowMIST-Encoder-15M-ET (base) | ~15M | no disponible | Encoder de caracteres base | no disponible en la información | Hugging Face |
| Modelos de identificación de idioma multilingües genéricos (p. ej. fastText lid.176) | variable | por frase | Identificación de idioma a nivel de frase | MIT (fastText) | Público |

No se dispone en la información proporcionada de otros modelos de code-switching específicos para el grupo etiópico con los que comparar parámetros y rendimiento de forma directa.

## Limitaciones y advertencias

- El code-switching real es más desordenado que el texto empalmado: cambios dentro de una palabra, préstamos léxicos y lenguas fuera del grupo reducen la exactitud por debajo del 95,5% sintético.
- Palabras escritas igual en dos idiomas son ambiguas de forma aislada; el contexto ayuda, pero no siempre resuelve.
- Cobertura limitada a amhárico y tigriña (escritura etiópica) más `other`; no cubre otras lenguas del grupo ni escrituras distintas.
- Ventana de contexto corta (~250 caracteres por llamada), lo que obliga a trocear textos largos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en fronteras de palabra o en texto ruidoso.
- No se documentan sesgos específicos en la información disponible; al entrenarse con el corpus YellowMIST, puede heredar los sesgos de composición de dicho corpus.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del corpus de entrenamiento y de los conjuntos LinCE usados como test.
- No es un modelo generativo: no produce texto, no razona ni ejecuta tool calling; su uso en producción debe limitarse a etiquetado de idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-ET
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-ET
- Documentación: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub: https://github.com/Olaverse-Labs/yellowmist
- Playground: https://huggingface.co/spaces/olaverse/yellowmist-playground
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Paquete Dew en PyPI: https://pypi.org/project/dew-lm/
