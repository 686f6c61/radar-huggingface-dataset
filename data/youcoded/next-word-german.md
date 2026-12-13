# youcoded/next-word-german

## Resumen

next-word-german es un modelo de prediccion de la siguiente palabra para aleman, desarrollado por Destin Moss a traves de youcoded.ai y publicado en 2026. No es un modelo conversacional ni un generador de texto al uso: dada la secuencia de palabras de una frase, devuelve una distribucion de probabilidad sobre un vocabulario cerrado de 23.987 palabras. Su proposito es alimentar el motor de sugerencias de Swipe Keyboard, un complemento de teclado en pantalla de codigo abierto para KDE Plasma, aunque el fichero es plano y legible por cualquier programa.

Tecnicamente es una LSTM de una sola capa con vectores de palabra de 128 dimensiones y 1.024 unidades ocultas, cuantizada a int8. El artefacto publicado pesa 4,7 MB (4.718.096 bytes), lo que lo hace viable en dispositivos sin GPU ni bibliotecas de aprendizaje automatico. La relevancia actual reside en su enfoque: inferencia totalmente offline, sin red, con un lector en C++ de unas 250 lineas, pensado para integrarse en software de sistema.

El modelo se disena para combinarse con un paquete de n-gramas (`de.ngram` y `de.vocab.tsv`) que amplia la cobertura lexica. Todas las metricas publicadas corresponden a esa mezcla, no al modelo aislado, un detalle importante para interpretar su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de una capa (word-level language model) |
| Parametros totales | Aproximadamente 4,3 millones de numeros (pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Frase completa desde token de inicio de frase; sin memoria entre frases |
| Tipos de cuantizacion | int8 con una escala por fila (float32) |
| Idiomas soportados | Aleman (de) |
| Licencia | ODC-By 1.0 y CC BY 2.0 FR (solo atribucion) |
| Formato de pesos | Binario propio `SWKBNWP1` (little-endian), fichero `de.nwp.bin` |
| Dimension del vector de palabra | 128 |
| Unidades ocultas | 1.024 |
| Vocabulario | 23.987 palabras (23.990 tokens con unknown, inicio y fin de frase) |
| Tamano del fichero | 4.718.096 bytes (4,7 MB) |
| Checksum | SHA-256 `bb881b20d227c7b1ed7c9a04d67171b08c25494a10b2f11138eb7914194dac84` |

## Arquitectura y entrenamiento

El modelo es una LSTM de una capa que procesa frases completas a nivel de palabra, partiendo de un token de inicio de frase. Cada palabra se representa con un vector de 128 dimensiones y la capa recurrente tiene 1.024 unidades; la salida proyecta sobre los 23.987 tokens del vocabulario. Los pesos se exportan redondeados a 8 bits con una escala por fila y se almacenan junto a dos parametros de mezcla en la cabecera del fichero.

Los datos de entrenamiento combinan texto web de FineWeb-2 (`deu_Latn`, derivado de Common Crawl) y frases en aleman de Tatoeba cuyos identificadores no terminan en 0. El texto se paso a minusculas y se segmento en frases de palabras compuestas solo por letras; las paginas con aspecto de foro o de preguntas y respuestas se contaron dos veces. El vocabulario se restringio a las 23.987 palabras mas frecuentes que tambien aparecen en la lista de palabras del teclado, de modo que toda sugerencia sea mostrable. Se descartaron frases de entrenamiento que compartieran una secuencia de 8 palabras con alguna frase de test. El entrenamiento se hizo desde cero en PyTorch, con AdamW y bfloat16, en una unica NVIDIA RTX 4070 Super y una sola pasada sobre los datos. El autor indica que no registro los flags exactos ni la perdida final, por lo que una reproduccion sera aproximada.

## Capacidades

- Prediccion de la siguiente palabra en aleman sobre un vocabulario cerrado de 23.987 palabras.
- Devuelve una probabilidad por palabra; permite obtener el top-k de candidatos.
- Procesa la frase completa desde su inicio, no solo las ultimas palabras.
- No mantiene estado entre frases: cada inferencia es independiente.
- Inferencia offline sin red y sin bibliotecas de machine learning (lector C++ de referencia y ejemplo en Python con numpy).
- Mezcla configurable con un paquete de n-gramas externo (peso 0,7 modelo + 0,3 n-grama en log-probabilidades para palabras compartidas).
- No soporta tool calling, agentes, vision ni audio.
- No es un modelo de chat ni genera texto libre.

## Casos de uso

- Teclado en pantalla para KDE Plasma: el caso de diseno original. El motor de Swipe Keyboard consume `de.nwp.bin` y ofrece hasta tres sugerencias por pulsacion, con inferencia local y sin latencia de red.
- Prediccion en dispositivos de recursos limitados: con 4,7 MB en disco y pesos int8, cabe en moviles, Raspberry Pi o sistemas embebidos donde un transformer no seria viable.
- Aplicaciones de accesibilidad: ayuda a la escritura a usuarios con dificultades motoras, reduciendo pulsaciones mediante sugerencias contextuales de la frase completa.
- Correctores ortograficos ligeros: el ranking de probabilidad por palabra puede reordenar candidatos de un corrector existente sin enviar texto a un servidor.
- Sistemas de escritura sin conexion: entornos air-gapped o con requisitos de privacidad estrictos donde el texto del usuario no puede salir del dispositivo.
- Prototipado de funciones de autocompletado en editores o formularios: el formato binario documentado y el lector de 250 lineas permiten integrarlo en cualquier lenguaje sin dependencias pesadas.
- Investigacion sobre modelos de lenguaje de bajo coste: sirve como linea base reproducible para comparar tecnicas de cuantizacion o mezcla con n-gramas en tareas de prediccion de palabra.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a la mezcla del modelo con el paquete de n-gramas, no al modelo aislado, que no fue evaluado por separado. La metrica es acierto de la palabra correcta en el top 3, a nivel de palabra e ignorando mayusculas.

| Dataset de evaluacion | Metrica | Valor |
|---|---|---|
| Common Voice, frases cotidianas, primeras 300 (CC0) | Palabra correcta en top 3 | 25,04 % |
| FineWeb-2, primeras 300 frases de test | Palabra correcta en top 3 | 24,22 % |
| Tatoeba, decima parte reservada, primeras 300 frases | Palabra correcta en top 3 | 31,57 % |

Los valores estan marcados como no verificados en el model-index. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; la inferencia corre en CPU. El fichero de pesos ocupa 4,7 MB y el estado LSTM es de 1.024 unidades, por lo que el consumo de memoria es de unos pocos megabytes.
- GPU recomendadas: no aplica para inferencia. El entrenamiento se realizo en una NVIDIA RTX 4070 Super.
- Cabe en cualquier GPU de consumo, pero no la necesita; tambien cabe en microcontroladores con suficiente RAM.
- Opciones de despliegue: lector C++ propio (`engine/src/nwp_model.cpp`) o cualquier implementacion que parsee el formato `SWKBNWP1`; el autor incluye un ejemplo en Python con numpy. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un transformer ni usa formatos GGUF/safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano y la arquitectura se espera del orden de microsegundos a pocos milisegundos por frase en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Los modelos de lenguaje generativos de proposito general (por ejemplo, familias de transformers pequenos) no son equivalentes: operan con vocabulario abierto, requieren formatos como GGUF o safetensors y no estan disenados para prediccion de palabra en teclados. La alternativa mas directa en este nicho es un modelo de n-gramas puro, que el propio autor usa como complemento; la model card no publica una comparacion cuantitativa entre ambos por separado.

| Criterio | next-word-german | n-gramas (paquete del teclado) | Transformers pequenos |
|---|---|---|---|
| Parametros | Aprox. 4,3 M | No disponible | Cientos de millones o mas |
| Contexto | Frase completa | Pares y triples de palabras | Miles de tokens |
| Formato | Binario propio int8 | Ficheros de texto | GGUF, safetensors |
| Licencia | ODC-By 1.0 + CC BY 2.0 FR | No disponible | Variable |
| Inferencia sin ML runtime | Si | Si | No |

## Limitaciones y advertencias

- No es un modelo generativo: no puede escribir texto ni mantener conversaciones; solo puntua palabras de su vocabulario.
- Vocabulario cerrado de 23.987 palabras; las palabras fuera de el solo pueden sugerirse a traves del paquete de n-gramas.
- Sin memoria entre frases; el contexto se reinicia en cada oracion.
- Solo aleman.
- El modelo aislado no fue evaluado; las cifras de precision corresponden a la mezcla con n-gramas y estan marcadas como no verificadas.
- Entrenamiento con una sola pasada y sin registro de hiperparametros finales, lo que limita la reproducibilidad exacta.
- Sesgos potenciales derivados de FineWeb-2 (texto web de Common Crawl) y de Tatoeba; no se documenta ningun analisis de sesgo.
- Riesgo de sugerencias inapropiadas en contextos sensibles, ya que no hay filtrado ni moderacion en el modelo.
- Licencia de solo atribucion (ODC-By 1.0 y CC BY 2.0 FR); es necesario revisar el fichero NOTICE.md para el cumplimiento exacto en uso comercial.
- El formato binario es propio y requiere implementar el parser; no hay soporte en herramientas estandar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youcoded/next-word-german
- Aviso de licencia: https://huggingface.co/youcoded/next-word-german/blob/main/NOTICE.md
- Repositorio de Swipe Keyboard: https://github.com/itsdestin/swipe-keyboard
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Tatoeba: no disponible enlace directo en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
