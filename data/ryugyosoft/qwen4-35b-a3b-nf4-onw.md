# ryugyosoft/Qwen4-35B-A3B-nf4-onw

## Resumen

Qwen4-35B-A3B-nf4-onw es una conversión cuantizada del modelo Qwen4-35B-A3B de Alibaba Cloud, publicada por el usuario ryugyosoft, orientada a ejecutar inferencia de un modelo MoE de 35 000 millones de parámetros exclusivamente sobre la NPU integrada de los procesadores Intel Core Ultra (a partir de Lunar Lake). El paquete incluye tanto los pesos como los grafos compilados para la NPU, y depende del motor propio del autor, llamado onw, para funcionar. No es un modelo nuevo: es una reempaquetado de pesos del modelo base en formatos (INT4 asimétrico, NF4, INT8) que la NPU puede ejecutar de forma eficiente.

La arquitectura del modelo base es un transformer híbrido con 30 capas de Gated DeltaNet y 10 capas de atención con compuertas, un MoE de 256 expertos del que se activan 8 más un experto compartido (unos 3 000 millones de parámetros activos por token), hiperconexiones con cuatro flujos residuales, embeddings n-gram y una capa MTP para decodificación especulativa. El modelo acepta texto e imagen (pipeline image-text-to-text) y está etiquetado para japonés e inglés.

La relevancia de esta ficha es acotada: no es una alternativa a los modelos de referencia en la nube, sino una demostración de ingeniería de cuantización y despliegue en hardware de consumo con NPU. Su utilidad práctica está limitada a equipos Intel Core Ultra de generaciones Lunar Lake, Panther Lake o posteriores, con Windows 11 o Ubuntu, y a un único motor de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 30 capas Gated DeltaNet + 10 capas de atención con compuertas; MoE con 256 expertos (8 activos + 1 compartido); hiperconexiones de 4 flujos residuales; embeddings n-gram; capa MTP |
| Parametros totales | 35B (35 000 millones) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible de forma explícita; la model card menciona atención dispersa QSA más allá de 2 048 tokens, con ventana efectiva de 512 bloques (2 048 tokens) y pruebas hasta 32K tokens |
| Tipos de cuantizacion | Expertos en INT4 asimétrico por fila con rotación Hadamard; DeltaNet y experto compartido en NF4 por fila (GPTQ); atención e hiperconexiones en INT8; capa de salida en INT8; tabla n-gram en IQ4_NL; embeddings en INT4 |
| Idiomas soportados | Japonés e inglés (según etiquetas del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos OpenVINO (XML + BIN) para NPU, más ficheros binarios auxiliares (experts.bin, ple_table.bin, qsa.npz); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención con compuertas, con un MoE de 256 expertos y activación de 8 más un experto compartido. Introduce dos innovaciones respecto a Qwen3.6: hiperconexiones, que mantienen cuatro flujos residuales y los mezclan por bloque mediante compuertas de bajo rango, y embeddings n-gram en la segunda capa, que consultan una tabla de 160 millones de filas a partir del hash de los dos o tres tokens anteriores y añaden el resultado al residual. Además, la compuerta de salida de DeltaNet pasa de silu a sigmoid, y se incluye una capa MTP que predice el token siguiente al siguiente para decodificación especulativa.

La model card no detalla el volumen ni la composición del dataset de entrenamiento del modelo base, ni si hubo RLHF o DPO. Lo que sí documenta es el proceso de cuantización: los expertos se rotan con una matriz de Hadamard y signos aleatorios antes de aplicar INT4 asimétrico por fila, con ajuste GPTQ en gate y up; DeltaNet y el experto compartido usan NF4 por fila con GPTQ; la calibración se hizo con unos 4 000 tokens de texto (README y código fuente del propio motor onw). La atención dispersa QSA, a partir de 2 048 tokens, agrupa las claves en bloques de cuatro y cada token atiende a los 512 bloques mejor puntuados por un indexador de 4 cabezas × 128 dimensiones.

## Capacidades

- Generación de texto conversacional multi-turno en japonés e inglés.
- Comprensión de imágenes: el ViT del modelo base (27 capas, misma estructura que Qwen3.6) se ejecuta en la NPU con entrada de 512×512 que produce 256 tokens visuales.
- Razonamiento de varios pasos y modos de pensamiento (la model card menciona pruebas con "sin pensamiento", "low" y "con pensamiento").
- Llamada a herramientas (tool calling): probado con dos herramientas en japonés e inglés, con 9 aciertos de 9 en Panther Lake y 8 de 9 en Lunar Lake.
- Decodificación especulativa mediante la capa MTP: acierto de predicción de aproximadamente 85 % en código, 70 % en inglés y 60 % en japonés.
- Atención dispersa QSA para contextos largos (más allá de 2 048 tokens), con selección de bloques de claves en el host y cómputo de atención en la NPU.
- API compatible con OpenAI en `http://localhost:8000/v1` a través del motor onw.

## Casos de uso

- Asistente local de escritorio sin conexión: el modelo se ejecuta íntegramente en la NPU de un portátil Intel Core Ultra, lo que permite un asistente conversacional en japonés o inglés sin enviar datos a la nube, con un consumo de memoria de trabajo de 23 a 26 GB en Panther Lake o unos 6 GB en Lunar Lake.
- Procesamiento de documentos con imágenes: al aceptar texto e imagen, puede describir capturas, extraer información de diagramas o responder preguntas sobre figuras en un flujo local, usando el ViT de 27 capas a 512×512.
- Automatización con llamadas a funciones en entornos controlados: su soporte de tool calling (9 de 9 en Panther Lake en las pruebas del autor) permite integrarlo en scripts que consulten APIs locales o bases de datos mediante el servidor compatible con OpenAI.
- Generación de código asistida en el propio equipo: el modo MTP acierta aproximadamente el 85 % de las predicciones en código, lo que acelera la generación en un editor local sin depender de servicios externos.
- Prototipado de agentes multi-paso en hardware de consumo: la ventana de contexto extendida con QSA y el modo de pensamiento permiten cadenas de razonamiento y llamadas encadenadas, aunque con latencias de 7,5 a 17 tokens por segundo según el equipo.
- Evaluación de cuantización y despliegue en NPU: el paquete sirve como referencia práctica para ingenieros que quieran medir la pérdida de calidad (KL de 0,088 a 0,089 frente al modelo fp32) y el rendimiento de un MoE de 35B en NPU Intel.
- Investigación sobre atención dispersa: los ficheros `qsa.npz` y las variables de entorno `ONW_QSA` permiten comparar el comportamiento con y sin atención dispersa en contextos de hasta 32K tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de calidad y velocidad medidas por el autor:

| Metrica | NPU 5010 (Panther Lake, 64 GB) | NPU 4000 (Lunar Lake, 16 GB) |
|---|---|---|
| Velocidad de generación (chat) | 14-17 tok/s (INT4: 13-15) | 7,5-9,5 tok/s (INT4: 7-8,5) |
| Prompt de 2 000 tokens | Unos 15 s (137 tok/s) | Unos 76 s (26 tok/s) |
| KL frente al modelo fp32 | 0,088 (INT4: 0,090) | 0,089 (INT4: 0,091) |
| Memoria de trabajo | 23-26 GB | Unos 6 GB (expertos: 4 GB en memoria) |
| Compilación inicial para NPU | Unos 25 min | 8-13 min |
| Tool calling (2 herramientas, ja/en) | 9 de 9 correctos | 8 de 9 correctos |

## Requisitos de hardware

- NPU Intel integrada en Core Ultra de generación Lunar Lake (NPU 4000) o Panther Lake (NPU 5010) o posteriores. Meteor Lake y Arrow Lake (NPU 3720) no soportan NF4 en NPU y deben usar la variante INT4 del mismo autor.
- Memoria: 23-26 GB de memoria de trabajo en Panther Lake; unos 6 GB en Lunar Lake, donde los expertos se leen desde SSD. La memoria crece unos 10 MB por cada 1 000 tokens de contexto. Con menos de 24 GB de RAM, los expertos se leen de disco y el prompt avanza en bloques de 16 tokens.
- Descarga: aproximadamente 31 GB, de los cuales 11,5 GB corresponden a la tabla n-gram.
- No cabe en GPU de consumo convencionales: el paquete está compilado exclusivamente para NPU Intel mediante OpenVINO. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: motor onw 3.8.0 o superior, con instalación mediante script de PowerShell en Windows o `curl | bash` en Ubuntu. Expone una API compatible con OpenAI.
- Latencia: la primera carga requiere compilar para la NPU (8 a 25 minutos); las cargas posteriores reutilizan la caché y tardan decenas de segundos.
- Variables de entorno para ajuste: `ONW_MTP=1/0` activa o desactiva la decodificación especulativa; `ONW_QSA=0` vuelve a la atención completa en lugar de la dispersa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-nf4-onw | 35B totales, ~3B activos | QSA más allá de 2 048; pruebas hasta 32K | KL 0,088-0,089 frente a fp32; 7,5-17 tok/s en NPU | Apache 2.0 | Solo NPU Intel Lunar Lake o posterior, motor onw |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Referencia fp32; sin datos de benchmarks en la información | Apache 2.0 | Pesos originales de Alibaba Cloud; requiere infraestructura GPU |
| Qwen4-35B-A3B-onw (INT4) | 35B totales, ~3B activos | Igual que la variante NF4 | KL 0,090-0,091; 7-15 tok/s en NPU | Apache 2.0 | NPU Intel Meteor Lake, Arrow Lake, Lunar Lake y Panther Lake |
| Qwen4-35B-A3B-GGUF (unsloth) | 35B totales, ~3B activos | No disponible | No disponible | Apache 2.0 | GGUF para llama.cpp y motores compatibles; la tabla n-gram IQ4_NL procede de este repositorio |

## Limitaciones y advertencias

- Dependencia total del motor onw y de la NPU Intel: no es un paquete portable a otras plataformas ni a GPU convencionales.
- La cuantización introduce pérdida de calidad medible (KL de 0,088 a 0,089 frente a fp32), y la model card advierte que las conversaciones con definiciones de herramientas son unas diez veces más sensibles a la cuantización que el texto plano, algo común a todos los Qwen4 de 4 bits.
- El tool calling falló en 1 de 9 pruebas en Lunar Lake (japonés, sin modo de pensamiento), por lo que no es fiable al 100 % en ese escenario.
- Idiomas limitados a japonés e inglés según las etiquetas del repositorio; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad.
- En equipos con menos de 24 GB de RAM, los expertos se leen de SSD, lo que reduce la velocidad y obliga a procesar el prompt en bloques de 16 tokens.
- La atención dispersa QSA es una aproximación: la model card reporta diferencias de KL de 0,010 a 4K tokens y 0,027 a 12K tokens frente a la atención completa, y en Lunar Lake resulta un 27 % más lenta que la atención completa a 32K.
- La compilación inicial para NPU puede tardar hasta 25 minutos, lo que complica despliegues efímeros.
- El repositorio tiene 48 descargas y 0 me gusta en el momento de la consulta, con lo que la validación por parte de la comunidad es mínima.
- Aunque la licencia es Apache 2.0, los pesos derivan del modelo base de Alibaba Cloud y de la tabla n-gram de unsloth; conviene revisar las condiciones de esos repositorios para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-nf4-onw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Variante INT4 para Meteor Lake y Arrow Lake: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-onw
- Tabla n-gram en GGUF (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
