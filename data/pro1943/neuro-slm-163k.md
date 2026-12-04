# Pro1943/neuro-slm-163k

## Resumen

neuro-slm-163k es un modelo de lenguaje extremadamente pequeno (aproximadamente 163.000 parametros) desarrollado por Pro1943, construido siguiendo el estilo de llama2.c. Se trata de un GPT minimo con dimension de embedding 64, 3 capas, 4 cabezas de atencion, vocabulario de 256 tokens y longitud de secuencia de 128. Su proposito no es competir con modelos de gran escala, sino demostrar que es viable ejecutar inferencia de un transformer generativo en un microcontrolador ESP32.

El modelo se ha entrenado sobre aproximadamente 2 MB de articulos de Wikipedia en ingles centrados en neurociencia, lo que le confiere un sesgo tematico muy marcado: genera texto con apariencia de neurociencia, pero sin fiabilidad factual. Es un artefacto principalmente educativo y experimental, orientado a quienes quieren entender el ciclo completo de entrenamiento y despliegue de un LLM en hardware embebido.

Su relevancia actual reside en el nicho de los modelos ultraligeros para edge computing y sistemas embebidos. No es util para produccion en tareas de NLP general, pero si como referencia para estudiar cuantizacion a int8 (Q8_0), exportacion a formato llama2.c y ejecucion en dispositivos con recursos de memoria del orden de kilobytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo llama2.c (GPT) |
| Parametros totales | ~163.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (seq len) |
| Tipos de cuantizacion | int8 (Q8_0) en `neuro_q8.bin` |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | binario llama2.c export version 2 (`neuro_q8.bin`), checkpoint PyTorch (`ckpt.pt`) |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de tipo GPT, con la topologia clasica de llama2.c: dimension de modelo 64, 3 capas, 4 cabezas de atencion, vocabulario de 256 tokens y ventana de contexto de 128 tokens. El vocabulario de 256 entradas sugiere un tokenizador de nivel de byte o un SentencePiece muy reducido (se incluye `tok256.model` como modelo SentencePiece y `tok256.bin` para el codigo de ejecucion de llama2.c).

El entrenamiento se realizo sobre aproximadamente 2 MB de texto en ingles extraido de articulos de Wikipedia sobre neurociencia (licencia CC BY-SA 4.0 del texto fuente). No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La innovacion tecnica destacable no esta en la arquitectura, sino en el objetivo de despliegue: exportacion a int8 Q8_0 y ejecucion en un ESP32.

## Capacidades

- Generacion de texto autoregresiva a nivel de caracter o subpalabra, limitada a secuencias de 128 tokens.
- Generacion de texto con tematica de neurociencia en ingles, sin garantia de coherencia factual.
- No dispone de soporte de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- Capacidad multilingue practicamente nula: entrenado solo en ingles.
- No incluye modo de razonamiento (thinking), vision ni audio.
- Capacidad de ejecucion en hardware embebido (ESP32) gracias a su tamano y cuantizacion int8.

## Casos de uso

- Demostracion educativa de un LLM completo en un microcontrolador: permite mostrar el ciclo entrenamiento, exportacion y ejecucion de un transformer en un ESP32, util en cursos y talleres de sistemas embebidos.
- Prueba de concepto de inferencia en edge: sirve para validar pipelines de cuantizacion int8 y despliegue en dispositivos con memoria limitada antes de escalar a modelos mayores.
- Generacion de texto tematico de relleno: puede producir fragmentos con apariencia de neurociencia para prototipos de interfaz o pruebas de UI donde no se requiere precision factual.
- Benchmark de referencia para llama2.c: util como caso base minimo para comparar latencia y consumo de memoria frente a variantes mayores del mismo runtime.
- Investigacion sobre tokenizadores minimos: el vocabulario de 256 tokens y el SentencePiece incluido permiten estudiar el efecto de vocabularios reducidos en la calidad de generacion.
- Docencia sobre sesgos de datos: al entrenarse solo con Wikipedia de neurociencia, es un ejemplo claro de como el corpus determina el dominio y las limitaciones del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en pesos int8 (163K parametros), por lo que cabe holgadamente en cualquier GPU consumer e incluso en memoria de microcontrolador.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU (RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en todas; tambien en CPU y en ESP32.
- Opciones de despliegue: runtime llama2.c (run.c) con los ficheros `neuro_q8.bin` y `tok256.bin`; el checkpoint `ckpt.pt` permite reexportar. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| neuro-slm-163k | ~163K | 128 | MIT | Hugging Face |
| Modelos llama2.c de referencia (p. ej. tiny stories) | variable (tipicamente 10M-100M) | variable | variable | Repositorios de llama2.c |
| Modelos GPT minimos para ESP32 | orden de 100K-1M | variable | variable | Repositorios comunitarios |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Fiabilidad factual nula: el propio autor advierte que la salida es texto con sabor a neurociencia, no fiable factualmente.
- Sesgo de dominio: entrenado solo con Wikipedia de neurociencia en ingles, por lo que fuera de ese dominio la generacion carece de sentido.
- Riesgo alto de alucinacion: con 163K parametros y 2 MB de datos, el modelo no puede almacenar conocimiento factual.
- Contexto muy limitado: 128 tokens impiden conversaciones multi-turno o documentos largos.
- Solo ingles: no soporta castellano ni otros idiomas.
- Licencia MIT: permite uso comercial, pero el texto de entrenamiento procede de Wikipedia bajo CC BY-SA 4.0, lo que conviene tener en cuenta si se redistribuye contenido derivado.
- No apto para produccion: sin soporte de tool calling, agentes ni alineacion; su uso es experimental y educativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pro1943/neuro-slm-163k
- Repositorio llama2.c (runtime de referencia): https://github.com/karpathy/llama2.c
- Wikipedia (fuente del corpus, CC BY-SA 4.0): https://www.wikipedia.org
