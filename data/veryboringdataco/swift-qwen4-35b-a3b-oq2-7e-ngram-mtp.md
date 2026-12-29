# VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.7e-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ2.7e-ngram-mtp es una cuantizacion en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, que a su vez es un fine-tune de Qwen/Qwen4-35B-A3B. La publica el repositorio VeryBoringDataCo mediante el cuantizador de precision mixta oQ de oMLX (nivel oQ2.7e, variante "enhanced" con matriz de importancia), pensada para ejecucion en Apple silicon. Conserva la cabeza de prediccion multi-token (MTP) y la tabla de n-gramas a precision original, e incluye el torre de vision del modelo base.

El modelo resuelve el problema de ejecutar un modelo MoE de 35B parametros totales y 3B activos en equipos Apple con memoria unificada, reduciendo el peso en disco a 56,7 GB frente a los 80 GB del nivel oQ8e. La arquitectura subyacente es qwen4_moe, con pipeline image-text-to-text, lo que lo hace apto para tareas multimodales ademas de generacion de texto, razonamiento y codigo.

Es relevante ahora porque muestra el estado del arte en cuantizacion mixta para MLX: asignacion por tensor de bits segun importancia, preservacion de la tabla n-grama sin cuantizar y soporte de MTP, con mediciones publicadas de velocidad y memoria en un Mac Studio M5 Ultra de 256 GB. El repo tiene 76 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE, transformer multimodal con torre de vision) |
| Parametros totales | 35B segun el nombre del ID; recuento sin verificar |
| Parametros activos | 3B segun el nombre del ID; recuento sin verificar |
| Longitud de contexto | No disponible en la informacion proporcionada; las pruebas de velocidad cubren prompts de hasta 64K tokens |
| Tipos de cuantizacion | oQ2.7e (oQ nivel 2.7, modo enhanced con matriz de importancia), group size 64, 2-bit; niveles alternativos publicados de oQ2e a oQ8e |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (Apple silicon) |
| Tamano en disco | 56,7 GB |
| Cabeza MTP | Preservada (-mtp) |
| Tabla n-grama | Preservada a precision original (-ngram), unos 26 GB del total |
| Torre de vision | Incluida |
| Cuantizador | oMLX v0.8.6rc2 |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B (revision 1b5a2e9eaf9d) |
| Libreria | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen4_moe del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token segun la nomenclatura del ID. Incluye una torre de vision que habilita la entrada de imagenes junto con texto (pipeline image-text-to-text). El checkpoint conserva dos componentes anadidos por el autor del modelo base: una cabeza de prediccion multi-token (MTP) y una tabla de busqueda de n-gramas almacenada a precision de origen, que ocupa aproximadamente 26 GB del total de 56,7 GB y puede mapearse desde disco en lugar de residir en memoria.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO en la documentacion proporcionada. Respecto a la cuantizacion, se usa el cuantizador oQ de oMLX v0.8.6rc2 en modo enhanced con matriz de importancia: calibracion con el conjunto integrado oqe_code_multilingual, muestras de 512 tokens, 128 solicitudes ampliadas de 128 en 128 hasta 1.024 para cubrir todos los expertos, semilla de calibracion 4002 compartida entre niveles y group size 64. La asignacion de bits por tensor queda registrada en config.json. La relacion con el modelo base es exclusivamente de cuantizacion: no hay fine-tuning adicional ni otros cambios.

## Capacidades

- Generacion de texto multimodal: procesa imagenes y texto de entrada y produce texto de salida.
- Razonamiento con modo thinking activado en las evaluaciones publicadas.
- Generacion de codigo: evaluado en LiveCodeBench v6 con 57,1%.
- Razonamiento cientifico y de conocimiento: evaluado en GPQA Diamond con 84,3%.
- Prediccion multi-token mediante cabeza MTP preservada.
- Decodificacion asistida por tabla de n-gramas a precision original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la calibracion usa un conjunto denominado oqe_code_multilingual, pero no se detallan los idiomas soportados.
- Capacidades de audio: no disponible.

## Casos de uso

- Analisis de capturas y diagramas en local: el modelo acepta imagenes y texto, por lo que puede describir o extraer informacion de capturas, graficos y diagramas sin salir del equipo Apple, aprovechando la torre de vision incluida.
- Asistente de codigo en estacion de trabajo Apple: con 57,1% en LiveCodeBench v6 y generacion sostenida de 221 tok/s con prompts de 8K en un M5 Ultra, es viable como autocompletado y explicacion de codigo en local con privacidad total de los ficheros.
- Razonamiento cientifico y tecnico de alta precision: el 84,3% en GPQA Diamond lo hace adecuado para preguntas de dominio especializado en fisica, quimica o biologia donde se necesita razonar paso a paso con el modo thinking activado.
- Procesamiento por lotes con contexto largo: con prompts de 64K el modelo mantiene 91 tok/s en una peticion y 97 tok/s con ocho en paralelo, por lo que sirve para resumir o extraer informacion de documentos extensos en lote.
- Servicio local multiusuario en Mac Studio: la configuracion de ocho peticiones en paralelo alcanza 358 tok/s de salida con prompts de 8K y un pico de 23,9 GB, adecuada para un pequeno grupo de investigadores compartiendo un endpoint oMLX.
- Decodificacion acelerada por n-gramas en tareas repetitivas: la tabla de n-gramas a precision original permite mapearla desde disco y aprovechar patrones repetidos en dominios estructurados como registros, plantillas o logs.
- Prototipado de agentes multimodales antes de invertir en GPU: permite validar flujos de vision-lenguaje en Apple silicon a bajo coste antes de migrar a despliegue en servidor.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al nivel oQ4e-ngram-mtp, ejecutado con un harness independiente, no a este checkpoint oQ2.7e. Configuracion: thinking activado, temperatura 0, 250.000 tokens maximos de salida, 4 peticiones en paralelo, oMLX con la tabla n-grama mapeada desde disco. Una respuesta que alcanza el limite de tokens antes de terminar cuenta como fallo. Una sola pasada; el autor advierte que consideraciones comparables han variado varios puntos entre pasadas. SimpleQA se responde sin herramientas ni busqueda y se puntua con Claude Sonnet 5.5.

| Benchmark | Puntuacion (oQ4e) | Cortadas por limite | Minutos | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| GPQA Diamond | 84,3% | 8 de 198 | 121 | 81,7 GB | 3.130.783 |
| LiveCodeBench v6 | 57,1% | 24 de 175 | 265 | 77,5 GB | 7.295.033 |
| SimpleQA (muestra de 300) | 9,0% | 15 de 300 | 156 | 80,0 GB | 4.231.457 |

Rendimiento de velocidad y memoria medido en un Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2 y tabla n-grama mapeada desde disco; cada solicitud envia un prompt de la longitud indicada y genera 1.024 tokens:

| Prompt | Peticiones en paralelo | Prefill tok/s | Salida tok/s | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 9.037 | 221 | 4,6 s | 20,1 GB |
| 8K | 2 | 8.094 | 274 | 7,5 s | 20,7 GB |
| 8K | 4 | 7.981 | 321 | 12,8 s | 20,8 GB |
| 8K | 8 | 7.123 | 358 | 22,9 s | 23,9 GB |
| 16K | 1 | 9.422 | 171 | 6,0 s | 21,1 GB |
| 16K | 2 | 8.629 | 214 | 9,6 s | 21,4 GB |
| 16K | 4 | 8.164 | 247 | 16,6 s | 23,7 GB |
| 16K | 8 | 7.464 | 257 | 31,9 s | 26,5 GB |
| 32K | 1 | 9.573 | 137 | 7,5 s | 22,2 GB |
| 32K | 2 | 8.810 | 154 | 13,3 s | 24,0 GB |
| 32K | 4 | 8.308 | 161 | 25,4 s | 26,2 GB |
| 32K | 8 | 7.567 | 167 | 49,0 s | 31,2 GB |
| 64K | 1 | 9.623 | 91 | 11,2 s | 24,1 GB |
| 64K | 2 | 8.890 | 96 | 21,4 s | 28,2 GB |
| 64K | 4 | 8.332 | 98 | 41,8 s | 31,6 GB |
| 64K | 8 | 7.512 | 97 | 84,3 s | 41,9 GB |

Los niveles oQ2e, oQ2.5e, oQ2.7e (este checkpoint), oQ3e, oQ3.5e, oQ5e, oQ6e y oQ8e no han sido evaluados.

## Requisitos de hardware

- Plataforma: exclusivamente Apple silicon (formato MLX safetensors); no se ha probado con otros tiempos de ejecucion MLX.
- Memoria unificada minima: las mediciones con el nivel oQ4e muestran 20,1 GB de pico con prompt de 8K y una peticion, hasta 41,9 GB con 64K y ocho peticiones en paralelo.
- Memoria para evaluacion larga: las pruebas de benchmark del nivel oQ4e alcanzaron entre 77,5 y 81,7 GB de pico con thinking activado y hasta 250.000 tokens de salida; el hardware de referencia es un Mac Studio M5 Ultra con 256 GB.
- Cabe en equipos de consumo Apple: si cabe un Mac con memoria unificada de 32 GB o superior (los datos de pico del nivel oQ4e arrancan en 20 GB), aunque el nivel oQ2.7e ocupa 56,7 GB en disco por la tabla n-grama sin cuantizar.
- Opcion de mapa de disco: activar el offload SSD de la tabla n-grama en oMLX permite no mantener en memoria los aproximadamente 26 GB que ocupa.
- Despliegue: solo oMLX v0.8.6rc2 (con el loader de esta arquitectura) ha sido probado; vLLM, llama.cpp, Ollama y TGI no admiten formato MLX y no estan soportados segun la informacion disponible.
- Requisito de codigo remoto: el checkpoint incluye tokenizer y processor personalizados del repositorio base, por lo que hay que activar trust_remote_code por modelo en oMLX.
- Latencia y throughput: 221 a 358 tok/s de salida segun paralelismo con prompts de 8K; 91 a 97 tok/s con 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (oQ2.7e-ngram-mtp) | 35B / 3B activos (ID, sin verificar) | MLX safetensors, 2-bit mixto | 56,7 GB | Apache 2.0 | MTP y n-grama preservados; solo oMLX probado |
| Variante propia oQ4e-ngram-mtp | 35B / 3B activos | MLX safetensors | 63,4 GB | Apache 2.0 | Mismo base, mayor precision; unico nivel con benchmarks publicados |
| Variante propia oQ8e-ngram-mtp | 35B / 3B activos | MLX safetensors | 80,0 GB | Apache 2.0 | Mayor precision de la familia propia |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B activos (ID) | No disponible | No disponible | Apache 2.0 segun el checkpoint derivado | Modelo base sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos (ID) | No disponible | No disponible | No disponible en la informacion proporcionada | Modelo original de Qwen |

No se dispone de datos de benchmarks de estos modelos ni de comparativas oficiales entre ellos; la unica comparacion numerica disponible es la de los niveles oQ de la propia familia, en la que solo oQ4e esta evaluado.

## Limitaciones y advertencias

- Solo esta evaluado el nivel oQ4e; el rendimiento de este checkpoint oQ2.7e no se ha medido, por lo que su calidad puede differir del 84,3% en GPQA Diamond o del 57,1% en LiveCodeBench v6 reportados.
- Al ser una cuantizacion de 2 bits, es previsible degradacion en tareas de conocimiento factual: el propio nivel oQ4e solo alcanza un 9,0% en SimpleQA.
- 39 respuestas de 198 en GPQA Diamond, 24 de 175 en LiveCodeBench v6 y 15 de 300 en SimpleQA se cortaron por el limite de 250.000 tokens y contaron como fallo, lo que indica tendencia a razonamientos muy largos con el modo thinking activado.
- Riesgo de alucinacion: el 9,0% en SimpleQA refleja baja fiabilidad en preguntas factuales cerradas sin herramientas.
- Compatibilidad limitada: formato MLX para Apple silicon; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, y otros tiempos de ejecucion MLX no han sido probados.
- Requiere trust_remote_code activado por el codigo de tokenizer y processor heredado del modelo base.
- Consumo de memoria: aunque el formato es de 2 bits, los picos medidos en el nivel oQ4e llegan a 81,7 GB, por lo que modelos Apple con menos memoria unificada pueden no sostener cargas con thinking activado.
- La tabla n-grama ocupa unos 26 GB sin cuantizar; sin el offload a SSD puede comprometer el uso del modelo en equipos con memoria justa.
- La licencia es Apache 2.0 y permite uso comercial, pero se recomienda revisar los terminos del modelo base y del fine-tune del que deriva.
- Repositorio con baja adopcion (76 descargas, 0 likes): no hay evidencia comunitaria de uso en produccion.
- Las evaluaciones son una sola pasada con harness propio y el autor advierte variaciones de varios puntos entre consideraciones comparables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.7e-ngram-mtp
- Modelo base (fine-tune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizador oMLX: https://github.com/jundot/omlx
- Variantes de cuantizacion de la misma familia:
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2.5e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ3.5e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ5e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ6e-ngram-mtp
  - https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp
