# Viv0605101/anlp-a3-transformer_long

## Resumen

Este modelo es un decodificador de cifrados basado en un transformer pequeño, desarrollado por Viv0605101 como entrega de la práctica 3 (Parte A) de una asignatura de NLP avanzado del IIIT (Indian Institute of Information Technology). No es un modelo de lenguaje general: su función es descifrar texto cifado (cipher) recuperando el texto en claro a partir de un ciphertext, usando un mecanismo híbrido que combina una recurrencia que elimina el flujo de clave (keystream) con tablas por posición calculadas sobre el conjunto de entrenamiento.

La relevancia del modelo es principalmente académica y didáctica: demuestra cómo una arquitectura transformer puede resolver una tarea de descifrado por sustitución/polialfabética sin aprender la clave, copiando los tokens conocidos de las tablas y rellenando las posiciones desconocidas a partir del contexto decodificado. Con solo unos 3 millones de parámetros (2.952.998 según safetensors; la model card cita 802.304 para una etapa concreta) y 20.000 pasos de entrenamiento, alcanza un 99,47 % de exact match en el split de test.

No es un modelo pensado para producción ni para tareas generales de NLP; su interés está en la investigación sobre criptoanálisis con redes neuronales y como material de referencia para la asignatura. El reporte completo (`2024122002_a3.pdf`) y el código están disponibles en el repositorio Git interno de la institución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador para descifrado, con front end de recurrencia (eliminación de keystream) y tablas de símbolos por posición |
| Parametros totales | 2.952.998 (safetensors); la model card cita 802.304 para la etapa descrita |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | etiqueta "8-bit" en el repositorio; no se especifica cuantización aplicada |
| Idiomas soportados | no disponible (tarea de descifrado sobre símbolos/letras, no un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder al que se antepone un front end fijo (no aprendido) con dos componentes: una recurrencia que elimina el keystream del ciphertext, y tablas por posición (`sym_table`, almacenada como buffer) construidas por conteo sobre el split de entrenamiento, que mapean cada símbolo del texto cifado a un token de letra o a un token de "desconocido". El transformer opera sobre esta representación: copia los tokens conocidos y genera el contenido de las posiciones marcadas como desconocidas a partir del contexto ya decodificado. Un detalle notable es que la red no aprende la clave de cifrado, lo que sugiere que el front end se encarga de la parte criptográfica y el modelo se centra en la reconstrucción del texto.

El entrenamiento constó de 20.000 pasos (según la model card). No se ha publicado información sobre el número de tokens, la composición del dataset más allá de la mención a un split de entrenamiento, ni sobre el uso de técnicas de alineación por preferencias (RLHF, DPO), que no serían aplicables a esta tarea. No se documentan innovaciones como decodificación especulativa o attention lineal; la contribución técnica principal es el front end determinista de eliminación de keystream combinado con tablas de símbolos por posición.

## Capacidades

- Descifrado de texto cifado (cipher decoding): recupera el texto en claro a partir del ciphertext con una exactitud de coincidencia exacta del 99,47 % en el split de test.
- Copia de tokens conocidos: reproduce fielmente las posiciones que las tablas de símbolos identifican como letras conocidas.
- Rellenado contextual de posiciones desconocidas: para los símbolos mapeados al token de "desconocido", genera la letra a partir del contexto decodificado.
- No es un modelo de lenguaje general: no genera texto libre, no razona sobre dominios abiertos, no hace tool calling, no soporta agentes ni capacidades multimodales (visión, audio).
- No hay soporte documentado de capacidades multilingües ni de instrucciones.

## Casos de uso

- Criptoanálisis académico: sirve como línea base reproducible para investigar descifrado de sustitución polialfabética con transformers, dado que el pipeline de evaluación (`bash scripts/part1/test_assn.sh`) está documentado.
- Docencia en NLP avanzado: material de referencia para estudiantes que estudien cómo descomponer una tarea criptográfica en un front end determinista más un modelo neuronal.
- Investigación en arquitecturas híbridas simbólico-neuronales: el uso de tablas de símbolos como buffers y de recurrencias para eliminar el keystream es un ejemplo de integración de componentes simbólicos con redes neuronales.
- Benchmarking de modelos de descifrado: sus métricas (exact match, character accuracy, word accuracy, Levenshtein medio) permiten comparar enfoques alternativos sobre el mismo split.
- Prototipado de decodificadores ligeros: con menos de 3 millones de parámetros, es adecuado para experimentos en hardware muy modesto, incluidas CPU.
- Verificación de hipótesis sobre aprendizaje de claves: como la red no aprende la clave, es útil para estudiar qué parte de la tarea puede resolverse sin modelar el keystream.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Split | Exact match (%) | Character accuracy (%) | Word accuracy (%) | Mean Levenshtein |
|---|---|---|---|---|
| validation | 99,57 | 99,999 | 99,98 | 0,010 |
| test | 99,47 | 99,989 | 99,51 | 0,096 |

No hay comparaciones con modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.952.998 parámetros en precisión completa (float32), el modelo ocupa unos 12 MB de memoria; en cualquier GPU, incluso de gama baja, la inferencia es trivial.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU con 1 GB de VRAM o más es suficiente. La inferencia en CPU es perfectamente viable.
- Consumer GPUs: cabe con holgura en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo (librería pytorch, model_hub_mixin). No hay soporte documentado de vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo. La forma prevista de uso es el script del repositorio del curso (`bash scripts/part1/test_assn.sh`), que descarga el modelo y decodifica el split de test.
- Latencia y throughput: no disponibles; dado el tamaño del modelo, se esperan latencias bajas incluso en CPU.

## Comparativa con modelos similares

No se han publicado modelos comparables en la información disponible. Como referencia contextual, este tipo de modelo (decodificador de cifrados académico de menos de 3 M de parámetros) no compite con LLM generales; alternativas en la literatura de criptoanálisis neuronal no están documentadas en la model card. Comparativa no disponible.

## Limitaciones y advertencias

- Ámbito de tarea muy restringido: solo descifra el tipo de cifrado para el que fue entrenado; no es útil como modelo de lenguaje ni para tareas generales.
- Dependencia del front end fijo: las tablas de símbolos (`sym_table`) se calcularon sobre el split de entrenamiento; ciphertexts con distribuciones de símbolos fuera de ese dominio degradarán el rendimiento, ya que las posiciones desconocidas dependen del contexto decodificado.
- No aprende la clave: si el mecanismo de cifrado cambia (otro keystream u otra longitud de clave), el front end recurrente fijo puede no generalizar.
- Sesgos: no aplicable en el sentido habitual de LLM; posible sesgo hacia las frecuencias y patrones del split de entrenamiento.
- Alucinación: no aplicable como riesgo de LLM, pero las posiciones desconocidas se rellenan por contexto y pueden equivocarse (el 0,53 % de fallos en test lo refleja).
- Contexto e idiomas: longitud de contexto e idiomas no documentados.
- Licencia: no especificada en la model card; antes de cualquier reutilización, conviene verificar los términos con el autor. Es además una entrega académica, con lo que su uso fuera del contexto del curso puede tener restricciones institucionales.
- Procedencia: modelo de un repositorio educativo con 110 descargas y 0 likes; no ha pasado revisión comunitaria ni pruebas de robustez para producción.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/Viv0605101/anlp-a3-transformer_long
- Repositorio de código y comandos (IIIT, commit a5ab590): https://code.iiit.ac.in/advanced-nlp/m26-assignment3-vidvathama.babu
- Reporte de la práctica: `2024122002_a3.pdf`, incluido en el repositorio de Hugging Face.
- Branches con etapas previas del modelo: `rule-inputs` y `step-inputs` en el repositorio de Hugging Face.
