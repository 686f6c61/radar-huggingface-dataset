# TobiasLogic/Feather-3B-Ternary

## Resumen

Feather-3B-Ternary es una cuantización ternaria extrema del modelo Nanbeige4.3-3B, publicada por el usuario TobiasLogic. Comprime los 4.169.800.704 parámetros del modelo original en un único archivo GGUF de 917 MB que incluye tokenizer, embeddings y cabeza de salida, y que puede ejecutarse completamente offline en CPU x86-64-v3 con AVX2, sin necesidad de Python ni GPU.

La propuesta es llevar el modelo a un régimen de 1,75 bits por peso mediante bloques PTQ1_0 de 28 bytes por cada 128 pesos, manteniendo 45 tensores de normalización en FP32 junto con escalas y datos del tokenizer. El autor distribuye un runner precompilado (derivado de ik_llama.cpp con parches propios) porque el modelo requiere rotaciones personalizadas y una tokenización que un cargador GGUF estándar puede no soportar.

Su relevancia radica en explorar el límite práctico de la compresión ternaria: el modelo retiene el 76,37% de la puntuación agregada del padre en BF16 según la evaluación propia del autor, con PIQA como tarea mejor preservada y GSM8K como la más degradada. Es un experimento de cuantización, no un modelo nuevo entrenado desde cero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Nanbeige4.3-3B (no se detalla en la información disponible) |
| Parámetros totales | 4.169.800.704 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 2.048 tokens de entrada incluyendo plantilla; hasta 512 tokens nuevos por generación en el runner incluido |
| Tipos de cuantización | Ternaria PTQ1_0 (28 bytes por bloque de 128 pesos, 1,75 bits/peso con overhead); 45 tensores de normalización en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 917 MB con tokenizer, embeddings y cabeza de salida) |

## Arquitectura y entrenamiento

Feather no es un modelo entrenado, sino una cuantización post-entrenamiento (PTQ) del modelo Nanbeige4.3-3B. La arquitectura subyacente es la del padre, un transformer de aproximadamente 4.170 millones de parámetros; la información disponible no detalla capas, cabezas de atención ni configuración interna. Nanbeige visita 22 bloques físicos dos veces, y Feather almacena 156 matrices en bloques PTQ1_0.

El proceso de compresión se describe como iterativo: la ronda 23 partió de la ronda 18 y, con escalas y normas fijas, probó valores ternarios vecinos en ocho proyecciones de salida de atención, aceptando cambios solo cuando la reconstrucción mejoraba en ambas mitades de calibración. Ambas rondas obtuvieron 59/134 en el conjunto de desarrollo separado. No se informa del número de tokens de entrenamiento del modelo base, de la composición del dataset ni de si hubo RLHF o DPO.

Como innovación técnica, el autor destaca las rotaciones personalizadas y la tokenización específica que el runner debe aplicar, motivo por el cual se distribuye un binario parcheado sobre una revisión fijada de ik_llama.cpp en lugar de confiar en un cargador GGUF genérico.

## Capacidades

- Generación de texto conversacional y de formato pregunta-respuesta, con pipeline `text-generation` y etiqueta `conversational`.
- Razonamiento básico y respuesta a preguntas de conocimiento general, con retención desigual según la tarea (PIQA mejor preservada, GSM8K muy degradada).
- Ejecución offline en CPU sin GPU ni Python, mediante el runner `feather.sh`.
- Decodificación greedy en el runner incluido, con 1 a 32 hilos configurables y hasta 512 tokens nuevos.
- Soporte multilingüe: no disponible; el autor documenta explícitamente un fallo de traducción en el que el modelo repite la frase en inglés.
- Tool calling, function calling, modo thinking, visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia offline en CPU sin GPU: el archivo de 917 MB y el runner precompilado permiten generar texto en equipos x86-64-v3 con AVX2 y Ubuntu 22.04 o similar, útil en entornos aislados sin red ni acelerador.
- Evaluación de métodos de cuantización ternaria: el autor publica puntuaciones por tarea, tamaños de archivo y curvas de desarrollo (rondas 6 a 23), lo que convierte al modelo en un caso de estudio reproducible para investigar el compromiso entre compresión y precisión.
- Clasificación y puntuación de continuaciones: las tareas tipo PIQA y HellaSwag, evaluadas por log-verosimilitud negativa por carácter, sugieren uso en selección entre candidatos de texto en lugar de generación libre.
- Demostraciones educativas de cuantización: el repositorio incluye vídeo con salidas de CPU, transcripción y CSV de puntuaciones, adecuado para explicar qué se pierde al bajar a 1,75 bits por peso.
- Procesamiento por lotes de prompts cortos en servidores sin GPU: el runner admite bucles de prompt línea a línea con recarga del modelo, útil para tareas de una sola frase como resúmenes o definiciones.
- Prototipado de pipelines conversacionales con restricciones de memoria: con un pico medido de 950,7 MiB de RSS en una prueba corta, encaja en contenedores con límites de RAM estrictos, siempre que se acepte la pérdida de calidad frente al padre.

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre 816 preguntas muestreadas, no benchmarks completos. Cada pregunta cuenta igual, por lo que las muestras más grandes pesan más. ARC-Challenge y OpenBookQA usan verosimilitud de la letra de respuesta; PIQA y HellaSwag usan log-verosimilitud negativa por carácter; GSM8K usa el último número de una completación greedy limitada a 512 tokens.

| Tarea | Feather | Padre BF16 |
|---|---:|---:|
| ARC-Challenge | 79/120 | 106/120 |
| OpenBookQA | 73/120 | 101/120 |
| PIQA | 168/256 | 185/256 |
| HellaSwag | 123/256 | 156/256 |
| GSM8K | 16/64 | 53/64 |
| Total agregado | 459/816 (56,25%) | 601/816 (73,65%) |

Feather alcanza el 76,37% de la puntuación agregada del padre. En GSM8K agotó el límite de 512 tokens 13 veces, frente a 2 del padre. En la comparación con otros archivos pequeños, Feather superó a Qwen3 0.6B Q8_0 (413/816) pero quedó por detrás de Qwen3 1.7B Q2_K (471/816) y Llama 3.2 1B Instruct Q4_K_M (494/816).

En CPU, sobre un AMD EPYC 7702 con cuatro hilos y repacking de tensores, el build parcheado decodificó aproximadamente 9 tokens/s y alcanzó un pico de 950,7 MiB de RSS en una prueba corta (mediana de tres ejecuciones tras un calentamiento, 64 tokens de salida, excluyendo el primer token). El autor advierte que no es una estimación para portátiles ni un límite de RAM.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para ejecutarse en CPU.
- RAM: pico medido de 950,7 MiB de RSS en una prueba corta; el autor recomienda dejar memoria extra para prompts largos y el sistema operativo.
- CPU: x86-64-v3 con AVX2 (por ejemplo, AMD EPYC 7702); el runner acepta de 1 a 32 hilos.
- GPU: no requerida. Para la evaluación de referencia se usó un runner de GPU que expandía las matrices ternarias a BF16.
- Cabe en equipos de consumo: sí, en cualquier CPU moderna con AVX2; no se documenta soporte en GPU de consumo.
- Despliegue: runner propio `feather.sh` con binario precompilado o compilación desde fuente sobre ik_llama.cpp (revisión fijada `bc40f75d218eaf8f4256ed5f8d9b87120e8ecb1b`) con OpenMP, CMake, Ninja y parches incluidos. No se garantiza compatibilidad con cargadores GGUF estándar como llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: aproximadamente 9 tokens/s en decodificación con 4 hilos en EPYC 7702; sin datos de latencia de prefill.
- Dependencias: Bash, curl, tar, `sha256sum`, `libstdc++` y `libgomp` (paquete `libgomp1` en Ubuntu).

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Puntuación agregada (816 preguntas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Feather-3B-Ternary | 4.169.800.704 | Ternaria PTQ1_0 (1,75 bits/peso) | 459/816 (56,25%) | Apache 2.0 | GGUF con runner propio |
| Nanbeige4.3-3B (padre) | 4.169.800.704 | BF16 | 601/816 (73,65%) | Apache 2.0 | Hugging Face |
| Qwen3 0.6B Q8_0 | No disponible | Q8_0 | 413/816 | No disponible | GGUF (bartowski) |
| Qwen3 1.7B Q2_K | No disponible | Q2_K | 471/816 | No disponible | GGUF (bartowski) |
| Llama 3.2 1B Instruct Q4_K_M | No disponible | Q4_K_M | 494/816 | No disponible | GGUF (bartowski) |

Las comparaciones proceden de la evaluación del autor; los formatos de chat y los runtimes difieren, y el runner de CPU empaquetado puede producir salidas distintas. Los márgenes pequeños deben interpretarse con cautela.

## Limitaciones y advertencias

- Pérdida de precisión sustancial frente al padre: 56,25% frente a 73,65% en la evaluación agregada, con GSM8K como mayor caída (16/64 frente a 53/64).
- Las puntuaciones son muestras personalizadas, no benchmarks completos; no deben presentarse como capacidades globales del modelo.
- El runner incluido usa decodificación greedy y limita la entrada a 2.048 tokens y la salida a 512 tokens nuevos.
- Requiere rotaciones personalizadas y tokenización específica: un cargador GGUF estándar puede no funcionar correctamente.
- El modelo base no documenta idiomas soportados y el autor registra al menos un fallo de traducción con repetición de la frase en inglés.
- Riesgo de alucinación no cuantificado en la información disponible; la degradación en razonamiento matemático sugiere mayor propensión a errores en tareas de varios pasos.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0 para el modelo, con avisos MIT para el runtime y créditos a OpenBonsai en el archivo NOTICE; conviene revisar NOTICE antes de redistribuir.
- La velocidad medida (≈9 tokens/s) corresponde a un servidor EPYC 7702 y no debe extrapolarse a portátiles.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TobiasLogic/Feather-3B-Ternary
- Modelo base Nanbeige4.3-3B: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revisión del modelo base usada: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Repositorio ik_llama.cpp (revisión fijada): https://github.com/ikawrakow/ik_llama.cpp/tree/bc40f75d218eaf8f4256ed5f8d9b87120e8ecb1b
- Vídeo con salidas de ejemplo: https://huggingface.co/TobiasLogic/Feather-3B-Ternary/resolve/main/media/Feather-3B-Ternary.mp4
- GGUF de referencia bartowski: https://huggingface.co/bartowski
