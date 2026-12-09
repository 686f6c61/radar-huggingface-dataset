# olaverse/YellowMIST-Switch-1.0-CY

## Resumen

YellowMIST-Switch-1.0-CY es un modelo de identificación de idioma a nivel de palabra (token-classification) desarrollado por Olaverse Labs, diseñado específicamente para texto con mezcla de idiomas (code-switching) en lenguas de escritura cirílica. Se trata de un fine-tune del encoder de caracteres YellowMIST-Encoder-15M-CY, de unos 15 millones de parámetros, que asigna una etiqueta de idioma a cada carácter y luego promedia las predicciones por palabra para determinar el idioma de cada token.

El modelo resuelve un problema concreto: en mensajes reales de chat, los hablantes alternan entre su lengua local y una lengua puente (típicamente ruso, inglés o francés) a mitad de frase. Los tokenizadores de subpalabras convencionales se rompen ante slang, faltas de ortografía o marcas diacríticas ausentes; al operar a nivel de carácter, este modelo es robusto frente a esas variaciones. Cubre 55 lenguas cirílicas más una clase `other` para números, puntuación y símbolos.

Es relevante por su enfoque en despliegue on-device: el modelo se distribuye en formato ONNX (incluida una variante int8) y se ejecuta en CPU con ONNX Runtime, integrándose en la librería `yellowmist` (Python, JavaScript y CLI). Su tamaño reducido y licencia Apache 2.0 lo hacen adecuado para aplicaciones móviles y de escritorio que necesitan identificar idioma por palabra sin depender de la nube. El repositorio ha sido movido al repo agregado `olaverse/YellowMIST-Switch-1.0`, carpeta `CY/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres tipo transformer (base: YellowMIST-Encoder-15M-CY), clasificación por carácter promediada por palabra |
| Parametros totales | 15.019.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | aproximadamente 250 caracteres por llamada (según la model card) |
| Tipos de cuantizacion | ONNX int8 (`model.int8.onnx`); pesos safetensors en precisión original |
| Idiomas soportados | 55 lenguas de escritura cirílica (abk, abq, ady, agx, alt, ava, azj, bak, bel, bul, bxr, che, chu, chv, crh, dar, gag, inh, kaa, kaz, kbd, khk, kir, kjh, koi, kpv, krc, kum, lbe, lez, mdf, mhr, mkd, mrj, myv, nog, orv, oss, rmy, ron, rue, rus, sah, srp, tab, tat, tgk, tuk, tyv, udm, uig, ukr, uzn, xal, yrk) más clase `other` |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluida variante int8), PyTorch |

## Arquitectura y entrenamiento

El modelo se construye sobre un encoder de caracteres de 15M de parámetros (YellowMIST-Encoder-15M-CY). La tarea se formula como clasificación de tokens a nivel de carácter: cada carácter recibe una etiqueta de idioma y la predicción final por palabra se obtiene promediando los logits de los caracteres que la componen. Esta decisión de diseño elimina la dependencia de un tokenizador de subpalabras, lo que permite procesar texto con errores tipográficos, sin mayúsculas o sin marcas diacríticas sin degradación del vocabulario.

El fine-tune se realizó durante 6.000 pasos con lotes de 64 ejemplos construidos a partir del corpus YellowMIST. La composición de los ejemplos mezcla tres patrones: la mitad son texto en lengua principal con islas de una o dos palabras en otra lengua (mayoritariamente ruso, el patrón real más común); el resto alternan tramos de palabras entre dos idiomas; y un 30% de los ejemplos son monolingües. Los idiomas se muestrean en proporción al tamaño de su corpus elevado a la potencia 0,3, lo que evita que las lenguas mayoritarias dominen las predicciones sobre las minoritarias. Se aplicó ruido de estilo chat (sin puntuación y en minúsculas donde el alfabeto distingue caja). Los conjuntos LinCE se usaron únicamente como test.

## Capacidades

- Identificación de idioma a nivel de palabra en texto con code-switching entre lenguas cirílicas.
- Detección de puntos de cambio de idioma (switch-point detection) dentro de una misma frase.
- Robustez ante variaciones ortográficas: slang, erratas, ausencia de mayúsculas y de marcas diacríticas, gracias al procesamiento a nivel de carácter.
- Clasificación de 55 lenguas cirílicas más la etiqueta `other` para números, puntuación y símbolos.
- Restricción opcional del conjunto de etiquetas candidatas mediante el parámetro `langs`, que mejora notablemente la precisión.
- Ajuste de sensibilidad (0-1) para detectar más o menos cambios de idioma.
- Ejecución on-device en CPU con ONNX Runtime, sin necesidad de GPU.
- Integración con la librería `yellowmist` en Python, JavaScript y línea de comandos.
- No soporta tool calling, agentes ni generación de texto: es un modelo discriminativo de etiquetado.

## Casos de uso

- Normalización de entrada en asistentes conversacionales multilingües: antes de enrutar un mensaje a un modelo generativo o a un motor de traducción, el sistema identifica qué tramos están en qué lengua cirílica y aplica el tratamiento adecuado a cada segmento.
- Moderación de contenido en foros regionales: detectar automáticamente el idioma de cada palabra permite aplicar filtros o políticas por lengua sin depender de que el usuario declare su idioma.
- Análisis de sentimiento y minería de opiniones en redes sociales de Asia Central y Cáucaso: al etiquetar por palabra, se pueden separar los tramos en ruso de los tramos en la lengua local antes de alimentar un clasificador monolingüe.
- Transcripción y post-procesado de ASR: en aplicaciones de dictado o subtitulado donde el hablante mezcla lenguas, el modelo marca qué palabras pertenecen a cada idioma para segmentar o etiquetar la salida.
- Enrutamiento de traducción en aplicaciones de mensajería: con el parámetro `langs` restringido a las lenguas que el usuario escribe, el sistema decide qué fragmentos enviar a cada motor de traducción, reduciendo coste y errores.
- Procesamiento por lotes en pipelines de datos: dado su tamaño (15M de parámetros, ~0,3 GB de repo) y su ejecución en CPU con ONNX int8, puede etiquetar grandes volúmenes de documentos en servidores sin GPU.
- Aplicaciones móviles y de escritorio offline: el modelo cabe en el presupuesto de memoria de un dispositivo de consumo y funciona sin conexión, útil en regiones con conectividad limitada.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Conjunto | Métrica | Resultado |
|---|---|---|
| Texto mixto sintético (documentos held-out) | Precisión por palabra | 91,3% |
| Texto mixto sintético (documentos held-out) | F1 de punto de cambio | 0,860 |
| Mensajes etiquetados a mano, idiomas indicados | Precisión por palabra | 91,3% |
| Mensajes etiquetados a mano, idiomas indicados | F1 de punto de cambio | 0,750 |
| Mensajes etiquetados a mano, idiomas indicados | Mensaje completo correcto | 81,8% |
| Mensajes etiquetados a mano, sin pista de idiomas | Precisión por palabra | 63,0% |
| Mensajes etiquetados a mano, sin pista de idiomas | F1 de punto de cambio | 0,600 |
| Mensajes etiquetados a mano, sin pista de idiomas | Mensaje completo correcto | 36,4% |

El conjunto de mensajes etiquetados a mano consta de 11 mensajes cortos, por lo que el autor advierte que variaciones de pocos puntos deben tratarse como ruido. No existe un conjunto público de test de code-switching que cubra un par dentro de este grupo de lenguas.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo se ejecuta en CPU. Con 15M de parámetros, los pesos en precisión completa ocupan del orden de 60 MB y la variante ONNX int8 en torno a 15-20 MB.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con más de 1 GB de memoria sirve.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles y sistemas embebidos.
- Opciones de despliegue: ONNX Runtime (recomendado, incluido en la librería `yellowmist`), PyTorch, y exportación a otros runtimes compatibles con ONNX.
- Latencia y throughput: no se han publicado cifras concretas. El procesamiento es por llamadas de hasta ~250 caracteres, lo que implica múltiples invocaciones para textos largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Switch-1.0-CY | 15M | ~250 caracteres por llamada | Identificación de idioma por carácter, 55 lenguas cirílicas | Apache 2.0 | Hugging Face, ONNX, librería `yellowmist` |
| YellowMIST-Encoder-15M-CY (modelo base) | 15M | no disponible | Encoder de caracteres sin fine-tune de identificación | Apache 2.0 | Hugging Face |
| Modelos de identificación de idioma basados en fastText (p. ej. lid.176) | ~1M-10M | documento completo | Clasificación a nivel de documento o frase | MIT / CC | Bibliotecas estándar |
| yellowmist (otras regiones, p. ej. Switch-1.0 con otros grupos de escritura) | 15M por región | ~250 caracteres | Mismo enfoque, otras familias de escritura | Apache 2.0 | Hugging Face |

La comparación con fastText es aproximada: fastText opera a nivel de frase o documento y no está especializado en code-switching intra-frase ni en lenguas cirílicas minoritarias. No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación manual es muy pequeño (11 mensajes), por lo que las métricas tienen alta incertidumbre.
- Sin el parámetro `langs` (sin pista de idiomas), la precisión por palabra cae al 63,0% y solo el 36,4% de los mensajes completos se clasifican correctamente; se recomienda encarecidamente indicar las lenguas del usuario.
- La ventana de procesamiento es de aproximadamente 250 caracteres por llamada; textos más largos requieren segmentación manual.
- El modelo solo cubre lenguas de escritura cirílica; no identifica idiomas en otros alfabetos.
- No existe un conjunto público de test de code-switching para pares dentro de este grupo, lo que limita la validación externa.
- Riesgo de confusión entre lenguas cercanas o con pocos datos de entrenamiento, aunque el muestreo proporcional a la potencia 0,3 mitiga el sesgo hacia las mayoritarias.
- Es un modelo discriminativo: no genera texto, no razona y no soporta tool calling; no debe usarse para tareas generativas.
- El repositorio ha sido movido a `olaverse/YellowMIST-Switch-1.0` (carpeta `CY/`); este repo se mantiene solo para versiones antiguas de la librería, lo que puede generar confusión sobre cuál es la versión canónica.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del corpus YellowMIST subyacente si se redistribuyen datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Switch-1.0-CY
- Repositorio agregado (versión actual): https://huggingface.co/olaverse/YellowMIST-Switch-1.0
- Carpeta CY del repositorio agregado: https://huggingface.co/olaverse/YellowMIST-Switch-1.0/tree/main/CY
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-CY
- Repositorio de la librería yellowmist: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tune: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
