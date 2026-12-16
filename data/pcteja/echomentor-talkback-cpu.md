# pcteja/EchoMentor-TalkBack-CPU

## Resumen

EchoMentor-TalkBack-CPU es un clasificador de texto experimental desarrollado por el usuario pcteja para una lección de "teach-back" sobre la función `range()` de Python en inglés. El modelo recibe una explicación textual y la clasifica en una de tres categorías: `excludes_stop`, `includes_stop` o `unclear`. No transcribe audio, no genera voz ni otorga crédito de lección; es un componente de clasificación dentro de un pipeline educativo mayor.

Técnicamente es un modelo lineal muy ligero: 19.881 parámetros entrenados (6.626 vectores de características por 3 pesos, más tres sesgos) almacenados en un único archivo `params.json` de 248.704 bytes. Utiliza n-gramas de caracteres y palabras normalizados y dispersos, junto con características de indicios (cue features), sobre una cabeza softmax lineal de tres clases. Está diseñado para ejecutarse en CPU con la biblioteca estándar de Python, sin dependencias externas en inferencia.

Su relevancia es limitada y experimental: se entrenó con 1.772 ejemplos sintéticos derivados de plantillas y se evaluó con 62 casos redactados manualmente, sin evaluación independiente ni ciega. El propio autor advierte que no es fiable para sustituir la puntuación o la política de la lección. Es un ejemplo de clasificador ultraligero para entornos educativos con restricciones de recursos, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal softmax de tres clases sobre n-gramas dispersos de caracteres y palabras más características de indicios |
| Parametros totales | 19.881 (6.626 vectores de características × 3 pesos + 3 sesgos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificador de transcripciones; no se especifica ventana) |
| Tipos de cuantizacion | No disponible (pesos en JSON de precisión completa) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | JSON (`params.json`, 248.704 bytes; SHA-256 `186b9315fe5417db5142a900c9ea025e89136d13898a7e17eda2bf98699df90d`) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal de tres clases entrenado desde inicialización cero en CPU. La entrada se representa mediante n-gramas de caracteres y palabras normalizados y dispersos, complementados con características de indicios de endpoint y de incertidumbre. Las características de indicios están diseñadas manualmente, mientras que los coeficientes se aprenden. Una cabeza softmax lineal produce las tres puntuaciones (`excludes_stop`, `includes_stop`, `unclear`), y un umbral junto con una puerta de margen entre clases puede devolver `unclear` como abstención.

El entrenamiento utilizó 1.772 ejemplos sintéticos derivados de plantillas. Doce casos redactados aparte fijaron el umbral y 62 casos redactados aparte comprobaron el comportamiento. Todo el texto fue creado para este experimento; no se incluyen registros de estudiantes, grabaciones de usuarios ni archivos privados. La evaluación no fue independiente ni ciega: las iteraciones de diseño usaron el conjunto de desafío redactado durante el desarrollo. El script `train.py` contiene las plantillas sintéticas y los casos de evaluación, y requiere NumPy; ejecutar `OPENBLAS_NUM_THREADS=1 python train.py` ajusta los pesos y emite el informe de evaluación (`evaluation.json`).

## Capacidades

- Clasificación de texto en tres clases: `excludes_stop`, `includes_stop` y `unclear`.
- Abstención mediante umbral y puerta de margen entre clases para devolver `unclear`.
- Procesamiento de explicaciones en inglés sobre la función `range()` de Python.
- Inferencia en CPU usando solo la biblioteca estándar de Python (`inference.py`).
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (no transcribe audio, no genera voz, no procesa imagen).
- Sin modo de pensamiento ni capacidades especiales más allá de la clasificación y la abstención.

## Casos de uso

- Clasificación de explicaciones en una lección de teach-back: el modelo recibe la transcripción textual de la explicación del estudiante sobre `range()` y devuelve si excluye el límite superior, lo incluye o resulta ambigua, integrándose en el flujo de la lección como componente de señal.
- Filtrado previo de respuestas ambiguas: gracias a la puerta de abstención, las explicaciones con margen bajo entre clases se marcan como `unclear` para revisión humana en lugar de puntuarse automáticamente.
- Prototipado educativo en entornos sin GPU: al ejecutarse con la biblioteca estándar de Python y ocupar menos de 250 KB en disco, puede desplegarse en aulas, portátiles o contenedores mínimos sin dependencias de aceleración.
- Investigación sobre clasificadores ultraligeros: sirve como referencia reproducible para estudiar el equilibrio entre precisión y abstención en clasificación de texto con muy pocos parámetros.
- Componente de un pipeline de voz a texto a clasificación: el modelo se combina con el pipeline de voz del Space (Moonshine Tiny q8 o Whisper) para clasificar la transcripción resultante, manteniendo el audio en el dispositivo.
- Evaluación de técnicas de aumento sintético de datos: los 1.772 ejemplos generados por plantillas y los conjuntos de umbral y desafío permiten reproducir experimentos sobre datos sintéticos en tareas de clasificación educativa.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desafío de 62 casos redactados manualmente:

| Metrica | Resultado |
|---|---|
| Clasificaciones correctas por argmax sin abstención | 48/62 |
| Clasificaciones correctas con puerta de abstención | 42/62 |
| Predicciones definidas correctas | 18 de 23 |
| Ejemplos ambiguos clasificados como definidos | 2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica que la evaluación no fue independiente ni ciega, que no se midió precisión con voz real ni por teléfono, y que los resultados no deben extrapolarse a precisión conversacional.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para CPU y sus pesos ocupan 248.704 bytes en JSON.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier CPU consumer, incluso en entornos sin GPU y con memoria muy limitada.
- Opciones de despliegue: `inference.py` con la biblioteca estándar de Python; el Space público EchoMentor-CPU incluye además un pipeline de voz en navegador con Moonshine Tiny q8 (28,2 MB de pesos) y Whisper Tiny/Base q8 como alternativas.
- Latencia y throughput: no se publican cifras para el clasificador de texto. Para el pipeline de voz, en una prueba de humo sintética con seis clips en CPU, el tiempo mediano en caliente fue de 1,06 s con Moonshine Tiny q8 frente a 4,21 s con la ruta anterior de Whisper Tiny; el payload de pesos del encoder/decoder fue de 28,2 MB frente a 40,8 MB (31 % menor), con 17 ediciones de palabras frente a 12 y 3/6 transcripciones normalizadas exactas en ambos casos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores lineales de texto ultraligeros para tareas educativas específicas) con datos de parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no es lo bastante fiable para sustituir la puntuación ni la política de la lección.
- Evaluación no independiente ni ciega: las iteraciones de diseño usaron el conjunto de desafío redactado durante el desarrollo, por lo que las métricas publicadas pueden estar sesgadas al alza.
- Entrenado con 1.772 ejemplos sintéticos derivados de plantillas; el dominio está restringido a explicaciones en inglés sobre la función `range()` de Python y no debe extrapolarse a otros temas ni a precisión conversacional.
- No se midió precisión con voz real ni por teléfono; el clasificador de texto y el pipeline de voz son componentes separados.
- Las puntuaciones son salidas del modelo, no probabilidades calibradas de corrección.
- Dos ejemplos ambiguos fueron clasificados como definidos en la evaluación, lo que indica riesgo de falsos positivos en casos límite.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- Solo soporta inglés; no hay capacidades multilingües.
- Diferencias de punto flotante o de bibliotecas pueden alterar los decimales serializados al reproducir el entrenamiento.
- El pipeline de voz mantiene el audio en el dispositivo y descarga el worker tras 60 segundos de inactividad, pero el checkpoint cuantizado seleccionado debe caber en memoria; el troceado de audio no pagina pesos desde disco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pcteja/EchoMentor-TalkBack-CPU
- Checkpoint `params.json`: https://huggingface.co/pcteja/EchoMentor-TalkBack-CPU/resolve/main/params.json?download=true
- Runner de CPU `inference.py`: https://huggingface.co/pcteja/EchoMentor-TalkBack-CPU/resolve/main/inference.py?download=true
- Space público EchoMentor CPU: https://huggingface.co/spaces/pcteja/EchoMentor-CPU
- Moonshine Tiny q8 (ONNX): https://huggingface.co/onnx-community/moonshine-tiny-ONNX/tree/a6da1241cd305dcd64eab1edbd615f2bb9aabb95
- Documentación de estadísticas de descargas de Hugging Face: https://huggingface.co/docs/hub/models-download-stats
