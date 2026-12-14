# youcoded/next-word-english

## Resumen
next-word-english es un modelo pequeno de prediccion de la siguiente palabra para ingles, desarrollado por Destin Moss a traves de youcoded.ai y publicado en 2026. No es un modelo conversacional ni genera texto libre: dada una secuencia de palabras, devuelve una distribucion de probabilidad sobre un vocabulario cerrado de 23.775 terminos. Su proposito es alimentar sugerencias de escritura en teclados en pantalla, concretamente el complemento Swipe Keyboard para KDE Plasma.

Tecnicamente es una LSTM de una sola capa con vectores de palabra de 128 dimensiones y 1.024 unidades ocultas, cuantizada a int8 (unos 4,3 millones de parametros empaquetados en un fichero de 4,7 MB). El modelo se entrena desde cero sobre texto web de FineWeb y frases de Tatoeba, y se distribuye en un formato binario propio (extension `en.nwp.bin`) legible sin dependencias de frameworks de aprendizaje automatico.

Su relevancia actual reside en el nicho de inferencia totalmente offline en dispositivos con recursos minimos: el fichero se lee con unas 250 lineas de C++ y no requiere red, GPU ni bibliotecas de ML en tiempo de ejecucion. Las cifras de precision publicadas corresponden a la mezcla del modelo con un paquete de n-gramas, no al modelo aislado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de una capa (word embeddings + LSTM + proyeccion de salida) |
| Parametros totales | Aproximadamente 4,3 millones de numeros (pesos int8), fichero de 4.657.632 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa la frase completa desde un token de inicio de frase; no se especifica limite) |
| Tipos de cuantizacion | int8 con una escala float32 por fila (formato propio, no GGUF ni safetensors) |
| Idiomas soportados | Ingles |
| Licencia | ODC-By 1.0 y CC BY 2.0 FR (solo atribucion) |
| Formato de pesos | Binario propietario `en.nwp.bin` con cabecera `SWKBNWP1`, checksum FNV-1a |

## Arquitectura y entrenamiento
El modelo es una LSTM de una capa que recibe vectores de palabra de 128 dimensiones y opera con 1.024 unidades ocultas, con una capa de proyeccion y sesgo de salida sobre un vocabulario de 23.775 palabras. Los pesos se exportan redondeados a 8 bits con una escala por fila, lo que reduce el tamano del fichero a 4,7 MB. La cabecera incluye dos parametros de mezcla (peso 0,7 para el modelo y 0,3 para el n-grama, con un desplazamiento de -0,5 para palabras que solo conoce el n-grama).

El entrenamiento se realizo desde cero en PyTorch sobre el primer shard de la muestra `sample-10BT` de FineWeb (texto web de Common Crawl) mas frases en ingles de Tatoeba cuyos identificadores no terminan en 0. El texto se paso a minusculas y se segmento en frases de palabras alfabeticas; las paginas con aspecto de foro o preguntas y respuestas se contaron dos veces. Se eliminaron las frases de entrenamiento que compartian una secuencia de 8 palabras con alguna frase de test. El vocabulario se limita a las 23.775 palabras mas frecuentes que tambien aparecen en la lista de palabras del teclado. Se uso AdamW en bfloat16, una sola pasada sobre los datos y una NVIDIA RTX 4070 Super; los flags exactos y la perdida final no se registraron, por lo que una replicacion sera aproximada.

## Capacidades
- Prediccion de la siguiente palabra: devuelve una probabilidad para cada una de las 23.775 palabras del vocabulario cerrado.
- Lectura de la frase completa desde un token de inicio de frase, sin memoria entre frases.
- Integracion con paquetes de n-gramas para ampliar la cobertura de vocabulario mediante una mezcla ponderada de log-probabilidades.
- Lectura directa del fichero binario desde C++ (lector de referencia `engine/src/nwp_model.cpp`) y desde Python con numpy.
- Funcionamiento totalmente offline en el dispositivo, sin red ni bibliotecas de ML.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto libre.
- Capacidad multilingue: solo ingles.

## Casos de uso
- Teclados en pantalla y metodos de entrada: el modelo suministra las tres primeras sugerencias de palabra en cada pulsacion, con un coste de lectura de un fichero de 4,7 MB y sin llamadas de red, lo que encaja en el complemento Swipe Keyboard de KDE Plasma.
- Prediccion de texto en aplicaciones de escritorio sin conexion: cualquier editor o campo de texto puede enlazar el lector C++ y ofrecer autocompletado local en equipos sin GPU.
- Sistemas embebidos y dispositivos de bajos recursos: el tamano y el formato int8 permiten cargar el modelo en memoria de dispositivos con pocos megabytes disponibles.
- Investigacion y docencia sobre modelos de lenguaje: sirve como ejemplo minimo y reproducible de una LSTM de lenguaje con formato binario documentado y script de exportacion.
- Extension de accesibilidad: sugerencias de palabra para usuarios con movilidad reducida que escriben en teclados en pantalla, donde la latencia y la independencia de la red son criticas.
- Prototipado de correctores o completadores ligeros: combinado con el paquete de n-gramas, puede integrarse en pipelines de procesamiento de texto que necesiten una puntuacion de fluidez local por palabra.

## Benchmarks y rendimiento

Los resultados declarados por el autor corresponden a la mezcla del modelo con el paquete de n-gramas; el modelo aislado no fue evaluado. La metrica es la palabra correcta dentro de las tres primeras sugerencias (a nivel de palabra, sin distinguir mayusculas).

| Conjunto de evaluacion | Precision top-3 (%) | Verificado |
|---|---|---|
| Common Voice, frases cotidianas, primeras 300 (CC0) | 29,36 | No |
| FineWeb, shard 001, primeras 300 frases | 31,62 | No |
| Tatoeba, decima parte reservada, primeras 300 frases | 43,83 | No |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM: no requiere GPU; el fichero de 4,7 MB se carga en memoria principal o en cache.
- GPU recomendadas: ninguna necesaria para inferencia. El entrenamiento se realizo en una NVIDIA RTX 4070 Super.
- Cabe en cualquier GPU de consumo y en CPU; el requisito es de unos pocos megabytes de RAM.
- Opciones de despliegue: lector C++ propio (`nwp_model.cpp`), script Python con numpy, o cualquier implementacion del formato binario documentado. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo y la ausencia de operaciones matriciales grandes, se espera una latencia muy baja en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| next-word-english | ~4,3 M (int8) | Frase completa, limite no especificado | LSTM de lenguaje con vocabulario cerrado | ODC-By 1.0 y CC BY 2.0 FR | Hugging Face, formato binario propio |
| KenLM (n-gramas) | No aplica (modelo estadistico) | Depende del orden del n-grama | n-gramas con suavizado | Varía segun el modelo | Amplia, usado en correccion y teclados |
| Modelos de lenguaje pequenos tipo GPT-2 small | 124 M | 1.024 tokens | Transformer decoder | MIT (segun version) | Hugging Face, safetensors/GGUF |

No se dispone de comparaciones de rendimiento directas entre estos modelos en la informacion proporcionada. La diferencia principal frente a un transformer pequeno es el tamano (dos ordenes de magnitud menor) y la ausencia de generacion libre de texto.

## Limitaciones y advertencias
- No es un modelo conversacional: no genera texto ni responde a instrucciones; solo puntua palabras de un vocabulario cerrado.
- Vocabulario limitado a 23.775 palabras; las palabras fuera de esa lista solo pueden sugerirse a traves del paquete de n-gramas.
- Solo ingles y texto en minusculas; no maneja otros idiomas ni preserva mayusculas.
- Sin memoria entre frases: cada prediccion parte de un token de inicio de frase.
- Riesgo de sesgo heredado del corpus FineWeb (texto web de Common Crawl), con posible sobrerrepresentacion de ciertos registros y dominios; el autor no documenta analisis de sesgos.
- Las cifras de precision no estan verificadas y corresponden a la mezcla con n-gramas, no al modelo aislado; no deben citarse como rendimiento del modelo solo.
- La licencia es de solo atribucion (ODC-By 1.0 y CC BY 2.0 FR); se permite uso comercial con atribucion, pero conviene revisar el fichero NOTICE.md del repositorio.
- El formato de pesos es propietario y requiere implementar el lector; no hay integracion con ecosistemas estandar de inferencia.
- Los detalles exactos de entrenamiento (flags, perdida final) no se registraron, lo que dificulta la replicacion exacta.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/youcoded/next-word-english
- Aviso de licencia: https://huggingface.co/youcoded/next-word-english/blob/main/NOTICE.md
- Repositorio del teclado y scripts de entrenamiento/exportacion: https://github.com/itsdestin/swipe-keyboard
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
