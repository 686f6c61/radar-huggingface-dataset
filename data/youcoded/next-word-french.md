# youcoded/next-word-french

## Resumen

next-word-french es un modelo de predicción de la siguiente palabra para frances, desarrollado por Destin Moss a traves de youcoded.ai y publicado en 2026. No es un modelo generativo conversacional: es un modelo de lenguaje estadistico compacto disenado especificamente para teclados en pantalla, en concreto como complemento del proyecto de codigo abierto Swipe Keyboard para KDE Plasma. Dada una secuencia de palabras, devuelve una distribucion de probabilidad sobre un vocabulario cerrado de 23.920 palabras francesas.

La relevancia del modelo reside en su extremada eficiencia: ocupa 4,7 MB en disco, usa pesos int8 y se ejecuta sin ninguna libreria de machine learning, solo con un lector en C++ de unas 250 lineas. Esto lo hace apto para inferencia totalmente offline en dispositivos con recursos limitados, sin red y sin dependencias pesadas.

Arquitectonicamente es una LSTM de una sola capa con vectores de palabra de 128 dimensiones y 1.024 unidades ocultas, entrenada desde cero sobre texto web frances de FineWeb-2 y frases de Tatoeba. El modelo se distribuye junto con un paquete de n-gramas que amplia la cobertura de vocabulario, y las metricas publicadas corresponden a la mezcla de ambos, no al modelo aislado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de una capa (word-level language model) |
| Parametros totales | Aproximadamente 4,3 millones de numeros (pesos int8); no disponible el desglose exacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa la frase completa desde un token de inicio de frase, sin limite documentado) |
| Tipos de cuantizacion | int8 con una escala por fila (unica version publicada) |
| Idiomas soportados | Frances (fr) |
| Licencia | ODC-By 1.0 y CC BY 2.0 FR (solo atribucion) |
| Formato de pesos | Binario propietario `fr.nwp.bin` (4.698.696 bytes), little-endian, cabecera `SWKBNWP1` |

## Arquitectura y entrenamiento

El modelo es una LSTM de una sola capa que opera a nivel de palabra. El vocabulario consta de 23.920 palabras (mas tres tokens especiales: desconocido, inicio de frase y fin de frase), cada una representada por un vector de 128 dimensiones. La capa recurrente tiene 1.024 unidades ocultas, con pesos de entrada, pesos recurrentes, sesgos de puerta y proyeccion. La salida es una distribucion de probabilidad sobre el vocabulario completo. Los pesos se exportan a int8 con una escala float32 por fila, lo que reduce el tamano del fichero a 4,7 MB.

El entrenamiento se realizo desde cero con PyTorch sobre una unica GPU NVIDIA RTX 4070 Super, en bfloat16, con AdamW y una sola pasada sobre los datos. Los datos provienen de FineWeb-2 (`fra_Latn`, texto web de Common Crawl) y de frases francesas de Tatoeba cuyos identificadores no terminan en 0; las paginas con aspecto de foro o de preguntas y respuestas se contaron dos veces. El texto se paso a minusculas y se segmento en frases de palabras solo alfabeticas. Para evitar filtraciones, se descarto cualquier frase de entrenamiento que compartiera una secuencia de ocho palabras con una frase de test. El vocabulario final son las 23.920 palabras mas frecuentes que tambien aparecen en la lista de palabras del teclado, garantizando que toda sugerencia sea mostrable. Los flags exactos de entrenamiento y la perdida final no se registraron, por lo que una reejecucion dara resultados aproximados, no identicos.

La innovacion principal no es arquitectonica sino de despliegue: el fichero es autocontenido y legible por cualquier programa, con un formato documentado byte a byte (cabecera, vocabulario, matrices int8 con escalas, checksum FNV-1a de 8 bytes). El modelo se combina en produccion con un paquete de n-gramas (`fr.ngram` y `fr.vocab.tsv`) mediante una mezcla de log-probabilidades: para palabras conocidas por ambos, puntuacion = 0,7 x modelo + 0,3 x n-grama; para palabras solo del n-grama, su puntuacion mas 0,0. Ambos pesos se almacenan en la cabecera del fichero.

## Capacidades

- Prediccion de la siguiente palabra en frances: devuelve una probabilidad para cada una de las 23.920 palabras del vocabulario dada la secuencia previa.
- Sugerencia de palabras para teclados en pantalla y entradas de texto, pensada para integrarse en el flujo de escritura por gestos (swipe) del teclado Swipe Keyboard.
- Inferencia totalmente offline y en dispositivo, sin red ni libreria de machine learning; el lector de referencia en C++ ocupa unas 250 lineas.
- Procesamiento de la frase completa desde un token de inicio, sin memoria entre frases (el estado se reinicia en cada oracion).
- Mezcla con n-gramas para ampliar la cobertura de vocabulario mas alla de las 23.920 palabras del modelo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue nula: solo frances.
- No es un modelo de chat ni puede escribir texto libre; solo puntua palabras de su vocabulario.

## Casos de uso

- Teclados en pantalla para KDE Plasma: integracion directa en Swipe Keyboard mediante el lector C++ `engine/src/nwp_model.cpp`, ofreciendo sugerencias de siguiente palabra sin conexion y con un consumo de memoria minimo (4,7 MB de pesos).
- Prediccion de texto en dispositivos embebidos o de bajos recursos: al no requerir libreria de ML y caber en cualquier almacenamiento, puede ejecutarse en moviles antiguos, Raspberry Pi o terminales ligeros.
- Aplicaciones de accesibilidad: entrada de texto asistida para usuarios con movilidad reducida, donde las sugerencias reducen el numero de pulsaciones necesarias, con latencia baja y funcionamiento sin red.
- Correctores y autocompletado en editores de texto franceses: el modelo puede puntuar candidatos de siguiente palabra en un campo de texto, combinado con el paquete de n-gramas para mayor cobertura.
- Procesamiento por lotes de texto frances para tareas de puntuacion de candidatos: al ser un fichero plano y legible, puede integrarse en scripts de Python con numpy (como el ejemplo de la model card) para analisis linguistico o generacion de listas de sugerencias.
- Sistemas de dictado o transcripcion asistida en frances: uso como capa de desambiguacion de la siguiente palabra en un pipeline de reconocimiento de voz, aprovechando el contexto de la frase completa.
- Investigacion y docencia sobre modelos de lenguaje ligeros: ejemplo reproducible de entrenamiento desde cero de una LSTM a nivel de palabra, con formato de exportacion documentado y licencia permisiva.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a la mezcla del modelo con el paquete de n-gramas (no al modelo aislado) y miden la precision de la palabra correcta en el top 3, a nivel de palabra e ignorando mayusculas. No estan verificados de forma independiente.

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Sugerencia de siguiente palabra (mezcla con n-gramas) | Common Voice, frases cotidianas, primeras 300 (CC0) | Palabra correcta en top 3 | 22,10 % |
| Sugerencia de siguiente palabra (mezcla con n-gramas) | FineWeb-2, paginas de test, primeras 300 frases | Palabra correcta en top 3 | 31,97 % |
| Sugerencia de siguiente palabra (mezcla con n-gramas) | Tatoeba, decima parte reservada, primeras 300 frases | Palabra correcta en top 3 | 32,79 % |

No se han publicado resultados del modelo aislado sin la mezcla con n-gramas, ni metricas de perplejidad, latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; los pesos ocupan 4,7 MB y el estado de la LSTM es de 1.024 unidades, por lo que cabe en cualquier dispositivo con unos pocos MB de memoria libre.
- GPU recomendadas: no requiere GPU; la inferencia de referencia es en CPU con C++ o numpy. El entrenamiento se realizo en una NVIDIA RTX 4070 Super.
- Cabe en cualquier GPU consumer y tambien en CPU, moviles y sistemas embebidos.
- Opciones de despliegue: lector C++ propio (`engine/src/nwp_model.cpp`), script Python con numpy (ejemplo incluido en la model card), o cualquier implementacion que respete el formato binario documentado. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un transformer ni usa formatos estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo y la ausencia de dependencias, se espera una latencia muy baja, pero no se han publicado cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo se situa en la categoria de modelos de lenguaje ligeros para teclados y prediccion de texto, frente a los cuales destaca por su tamano (4,7 MB), su licencia solo de atribucion y su ausencia total de dependencias de ML. No se conocen en la informacion disponible alternativas concretas con parametros, contexto y rendimiento comparables.

## Limitaciones y advertencias

- No es un modelo generativo: no puede escribir texto ni mantener conversaciones; solo puntua palabras de su vocabulario cerrado de 23.920 entradas.
- Vocabulario limitado: cualquier palabra fuera de la lista es tratada como token desconocido; la cobertura se compensa parcialmente con el paquete de n-gramas.
- Sin memoria entre frases: el estado se reinicia en cada oracion, por lo que no hay contexto a nivel de parrafo o documento.
- Las metricas publicadas corresponden a la mezcla con n-gramas, no al modelo aislado, y no han sido verificadas de forma independiente.
- El proceso de entrenamiento no registro los flags exactos ni la perdida final, lo que impide una reproduccion exacta.
- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse sobre texto web de Common Crawl y Tatoeba, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las sugerencias pueden ser gramaticalmente validas y semanticamente inadecuadas al contexto.
- Restricciones de licencia: ODC-By 1.0 y CC BY 2.0 FR, que exigen atribucion; no se documentan restricciones adicionales para uso comercial, pero debe consultarse el fichero NOTICE.md del repositorio.
- Para produccion: el formato binario es propietario y requiere implementar el lector segun la especificacion; no hay soporte de herramientas estandar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youcoded/next-word-french
- Aviso de licencia: https://huggingface.co/youcoded/next-word-french/blob/main/NOTICE.md
- Repositorio del teclado Swipe Keyboard: https://github.com/itsdestin/swipe-keyboard
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
