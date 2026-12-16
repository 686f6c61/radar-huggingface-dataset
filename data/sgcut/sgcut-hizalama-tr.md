# SGCut/sgcut-hizalama-tr

## Resumen

SGCut/sgcut-hizalama-tr es una conversión a ONNX del modelo de alineamiento forzado (forced alignment) de palabras en turco mpoyraz/wav2vec2-xls-r-300m-cv7-turkish, publicado por el usuario SGCut para su uso interno en el editor de vídeo SGCut. El modelo toma audio en turco a 16 kHz y devuelve una matriz de probabilidades por fotograma y carácter, que permite sincronizar los tiempos de cada palabra de un subtítulo con el audio correspondiente.

Se trata de un modelo wav2vec2 de aproximadamente 300 millones de parámetros, derivado de la familia XLS-R de Facebook/Meta y ajustado al turco sobre Common Voice 7 por el autor original mpoyraz. La conversión a ONNX (opset 17) mantiene los pesos sin cambios y añade al grafo la normalización del audio (media 0, varianza 1) y el log-softmax, de modo que la salida ya es directamente utilizable para decodificación tipo CTC.

Su relevancia es práctica: ofrece un pipeline de alineamiento forzado autocontenido, ligero y portable (ONNX) para turco, un idioma con menos recursos que el inglés, con licencia CC-BY-4.0 que permite uso comercial con atribución. No es un modelo generativo ni un LLM, sino un modelo acústico especializado en alineamiento temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (XLS-R), encoder transformer convolucional + autoatención, cabeza CTC |
| Parametros totales | aproximadamente 300 millones (modelo base wav2vec2-xls-r-300m) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable; el modelo procesa secuencias de audio completas) |
| Tipos de cuantizacion | no disponible (pesos ONNX en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | turco (tr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (opset 17), con fichero `sozluk.json` para el vocabulario de caracteres y el token blank |

## Arquitectura y entrenamiento

El modelo base es mpoyraz/wav2vec2-xls-r-300m-cv7-turkish, un wav2vec2 de 300 millones de parámetros inicializado desde XLS-R (preentrenamiento multilingüe auto-supervisado de Meta sobre audio de más de 100 idiomas) y ajustado en turco sobre Common Voice 7. La arquitectura es un encoder convolucional que extrae representaciones de audio a 16 kHz seguido de un transformer con atención, y una cabeza de clasificación CTC sobre un vocabulario de caracteres turcos más el token blank.

La conversión realizada por SGCut a ONNX (opset 17) no modifica los pesos: únicamente exporta el grafo e integra en él la normalización de la entrada (media 0, varianza 1) y el log-softmax de salida. La entrada es audio float32 mono a 16 kHz con forma `[1, muestras]` y la salida es una matriz de probabilidades `[1, fotogramas, caracteres]`. El autor reporta una diferencia máxima de 0,0005 frente a la salida en PyTorch y una coincidencia del 100 % en las decisiones de carácter, lo que valida la fidelidad de la exportación.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de ajuste adicionales más allá del fine-tuning sobre Common Voice 7.

## Capacidades

- Alineamiento forzado de palabras y caracteres en audio en turco: dado un audio y su transcripción, produce las probabilidades por fotograma necesarias para estimar los tiempos de inicio y fin de cada palabra.
- Generación de marcas de tiempo a nivel de carácter y de palabra mediante decodificación CTC.
- Procesamiento de audio mono a 16 kHz en formato float32.
- Ejecución portable mediante ONNX Runtime, sin dependencia de PyTorch en producción.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje generativo).
- No soporta visión, audio generativo ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al turco; el preentrenamiento XLS-R es multilingüe, pero el ajuste y el vocabulario son específicos de turco.

## Casos de uso

- Sincronización automática de subtítulos en editores de vídeo: el modelo recibe la pista de audio y la transcripción y devuelve los tiempos por palabra, permitiendo resaltar palabras en karaoke o ajustar cortes con precisión de fotograma. Es el caso de uso original en SGCut.
- Generación de subtítulos SRT/VTT con marcas de tiempo por palabra: a partir de una transcripción existente (por ejemplo, de un ASR previo), el alineador refina los tiempos y produce subtítulos con granularidad de palabra.
- Indexación y búsqueda de contenido audiovisual: al disponer de tiempos exactos por palabra, se puede construir un índice temporal que permita saltar a la frase o palabra buscada dentro de un vídeo largo.
- Doblaje y traducción con sincronía labial aproximada: los tiempos por palabra sirven para segmentar el audio original y ajustar la duración de las locuciones traducidas.
- Análisis fonético y de pronunciación en turco: la salida por carácter permite estudiar la correspondencia entre fonemas y tiempos, útil en herramientas de evaluación de pronunciación o investigación lingüística.
- Etiquetado de datasets de voz: el alineamiento automático permite anotar corpus de audio turco con tiempos por palabra sin intervención manual, acelerando la creación de datasets para ASR.
- Integración en pipelines de CI/CD de procesamiento de audio: al ser ONNX, puede desplegarse en servicios ligeros (por ejemplo, con ONNX Runtime en contenedores) para procesar lotes de vídeos de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de validación reportado por el autor es la fidelidad de la conversión: diferencia máxima de 0,0005 frente a la salida en PyTorch y coincidencia del 100 % en las decisiones de carácter sobre el mismo audio.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene aproximadamente 300 millones de parámetros en float32 (unos 1,2 GB de pesos); el repositorio ocupa 1,3 GB. Con activaciones y buffers de audio, se estima un consumo de VRAM en torno a 2-3 GB en float32.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque el modelo es lo bastante pequeño como para que la GPU no sea un cuello de botella.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más de VRAM; también puede ejecutarse en CPU con ONNX Runtime, aunque con mayor latencia.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript, etc.), así como los runtimes compatibles con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un modelo de 300 millones de parámetros sobre audio de 16 kHz, se espera una inferencia del orden de décimas de segundo por minuto de audio en GPU, pero no hay cifras publicadas que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| SGCut/sgcut-hizalama-tr | ~300 M | audio variable a 16 kHz | turco | CC-BY-4.0 | ONNX |
| mpoyraz/wav2vec2-xls-r-300m-cv7-turkish | ~300 M | audio variable a 16 kHz | turco | CC-BY-4.0 | PyTorch (safetensors/bin) |
| wav2vec2-xls-r-300m (Meta) | ~300 M | audio variable a 16 kHz | multilingüe (preentrenamiento) | MIT / CC-BY-4.0 según variante | PyTorch |
| Modelos de alineamiento tipo MMS o WhisperX | variable | audio variable | multilingüe | variable según modelo | PyTorch / ONNX |

La comparación más directa es con el modelo original de mpoyraz: misma arquitectura, mismos pesos y misma licencia, pero en formato PyTorch. La ventaja de la versión de SGCut es la portabilidad de ONNX y la inclusión de la normalización y el log-softmax en el grafo. Frente a modelos multilingües como XLS-R sin ajuste o soluciones de alineamiento basadas en Whisper, este modelo está especializado en turco, lo que suele mejorar la precisión en ese idioma a costa de no cubrir otros. No se dispone de datos de benchmarks comparativos publicados para cuantificar estas diferencias.

## Limitaciones y advertencias

- Sesgos conocidos: al estar ajustado sobre Common Voice 7 en turco, hereda los sesgos de ese corpus (variedad de acentos, dominancia de ciertos registros y posibles desequilibrios de género o edad en los hablantes).
- Riesgo de alucinación: no aplica en el sentido generativo, pero el alineamiento puede fallar o desalinearse si la transcripción no coincide con el audio (errores de ASR, palabras omitidas, ruido de fondo o música).
- Limitaciones de contexto o idioma: el modelo solo está ajustado para turco; su uso con otros idiomas no está garantizado. El audio debe ser mono a 16 kHz y en float32; entradas con otra frecuencia de muestreo o canales requieren preprocesado.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial, pero exige atribución al autor original (mpoyraz) y a la conversión (SGCut), e indicar si se han realizado cambios. No se permite añadir restricciones adicionales.
- Caveats para producción: el modelo no incluye un decodificador CTC ni lógica de segmentación; el usuario debe implementar la decodificación y el cálculo de tiempos por palabra. La salida es probabilidades por fotograma, no tiempos directamente. Además, el repositorio tiene pocas descargas y likes, y no se documentan pruebas exhaustivas fuera del caso de uso de SGCut, por lo que conviene validarlo con datos propios antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/SGCut/sgcut-hizalama-tr
- Modelo base: https://huggingface.co/mpoyraz/wav2vec2-xls-r-300m-cv7-turkish
- Repositorio del modelo base en Hugging Face (mismo enlace anterior; no se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible).
