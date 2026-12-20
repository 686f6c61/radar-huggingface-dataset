# VisualInference/Matilda-Quokka-1-40B-MLX-Agent-Mixed

## Resumen

Matilda-Quokka-1-40B-MLX-Agent-Mixed es una cuantización mixta en formato MLX del modelo Matilda-Quokka-1-40B de Maincode, publicada por VisualInference para ejecución en Apple Silicon mediante `mlx-lm`. El modelo pesa 19,00 GiB y emplea una mezcla de 3, 4 y 6 bits por peso, calibrada sobre una sesión sintética de programación orientada a uso de herramientas. Está pensado para despliegues locales de agentes en Macs con memoria unificada, no para servidores con GPU NVIDIA.

La relevancia de esta variante radica en su ajuste específico para tool calling: frente a la versión de 3 bits, reduce la divergencia KL en posiciones de llamada a herramientas y alcanza un 100 % de acuerdo top-1 con el modelo BF16 en el conjunto de evaluación de herramientas. El modelo base tiene 40B de parámetros (según el identificador), pero no se dispone de detalles de arquitectura, contexto nativo ni datos de entrenamiento en la información proporcionada.

La licencia es Apache 2.0, lo que permite uso comercial, aunque requiere cargar código remoto (`trust_remote_code`) por un cargador MLX personalizado que implementa un Relay en FP32 después de la capa 43.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Matilda-Quokka-1-40B; el cargador personalizado menciona un Relay FP32 tras la capa 43 y proyecciones DeltaNet a/b) |
| Parametros totales | 40B (según el identificador del modelo; recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como valor nominal; la model card documenta pruebas con 19.343 tokens de contexto final y 16.522 tokens en sesión de herramientas |
| Tipos de cuantizacion | Mixta 3/4/6 bits: 162 matrices MLP a 3 bits, 126 matrices MLP a 4 bits, claves y valores de atención completa a 6 bits, resto de pesos cuantizados a 4 bits; grupos afines MLX de 64; Relay, proyecciones DeltaNet a/b, convoluciones y normas sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), 19,00 GiB, 4,17 bits por peso de media |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base ni sobre su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). El identificador y la model card indican que el modelo base es Maincode/Matilda-Quokka-1-40B, con 40B de parámetros, y que esta publicación es una cuantización del mismo.

La innovación técnica destacable de esta variante es el esquema de cuantización mixta calibrado específicamente para uso de herramientas. La calibración se realizó midiendo el error de salida de las capas MLP en 255 posiciones de asistente sobre 1.950 tokens, y asignando bits mediante programación dinámica. Las claves y valores de atención completa se mantienen a 6 bits para preservar la fidelidad del contexto largo. El cargador MLX personalizado (`quokka.py`) mantiene en FP32 un Relay tras la capa 43 y deja sin cuantizar las proyecciones DeltaNet a/b, convoluciones y normas. La cuantización usa grupos afines MLX de 64.

Los resultados de calibración muestran que, frente a una permutación aleatoria de igual tamaño de las asignaciones MLP, la calibración redujo la KL media en herramientas de 0,004102 a 0,001857. La permutación aleatoria obtuvo mejor resultado en respuestas cortas y en el último cuarto de la traza de herramientas.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia.
- Razonamiento configurable mediante `reasoning_effort` (valores documentados: `low`, `xhigh` por defecto, y modo sin pensamiento con `enable_thinking=False`).
- Tool calling estructurado con argumentos en forma de diccionario y resultados devueltos con rol `tool`; ambos stop IDs están habilitados.
- Uso en agentes de múltiples pasos: la prueba con Hermes Agent 0.19.0 completó hasta 22 llamadas a herramientas encadenadas.
- Generación de código y tareas de programación: en la prueba de agente generó y probó una CLI de Python offline y un README.
- Capacidad multilingüe: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Agentes locales de programación en Apple Silicon: el modelo puede ejecutar bucles de agente con tool calling estructurado en un Mac con 36 GiB o más de memoria unificada, como demuestra la prueba con Hermes Agent (22 llamadas, generación de una CLI de Python y su suite de tests). Es adecuado porque la cuantización mixta preserva el comportamiento de llamada a herramientas del BF16.
- Asistentes de terminal con herramientas simuladas o locales: con 14 llamadas completadas en una simulación de seis turnos y recuperación de un identificador de versión anterior, el modelo sirve para tareas de consulta y ejecución de comandos en local sin conexión.
- Generación de documentación técnica: en la prueba de agente generó un README a partir de código y tests; es adecuado para pipelines locales de documentación donde no se quiere enviar código a la nube.
- Prototipado de agentes con contexto largo: la model card documenta ejecuciones con 19.343 tokens de contexto final con caché KV en BF16 o 8 bits, útil para sesiones de agente con historial extenso y archivos de referencia.
- Evaluación y comparación de cuantizaciones: la publicación incluye seis builds (3, 4, 5, 6, 8 bits y Agent Mixed) con métricas KL y acuerdo top-1 frente a BF16, lo que permite elegir el compromiso memoria/fidelidad en función del hardware disponible.
- Investigación en cuantización mixta: el esquema de asignación por programación dinámica sobre errores MLP y la calibración con sesión de herramientas sirven como referencia reproducible para estudiar cuantización orientada a agentes.
- Despliegue de chat privado en Mac: con `mlx-lm` y 19 GiB de pesos más margen para contexto y búferes, es viable para asistentes conversacionales locales con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye métricas de fidelidad de cuantización frente a BF16 y resultados de una prueba de agente:

| Build MLX | Pesos (GiB) | Bits por peso | KL corta ↓ | KL herramientas ↓ | Acuerdo top-1 en herramientas |
|---|---:|---:|---:|---:|---:|
| 3-bit Mixed | 17,11 | 3,76 | 0,054597 | 0,007247 | 99,5 % |
| Agent Mixed | 19,00 | 4,17 | 0,026180 | 0,001857 | 100,0 % |
| 4-bit | 20,62 | 4,53 | 0,015411 | 0,001755 | 100,0 % |
| 5-bit | 25,17 | 5,53 | 0,003243 | 0,000770 | 99,7 % |
| 6-bit | 29,71 | 6,53 | 0,000912 | 0,000108 | 100,0 % |
| 8-bit | 38,80 | 8,52 | 0,000300 | 0,000017 | 100,0 % |

Evaluación: 136 posiciones en respuestas cortas y 384 posiciones de asistente en una sesión de herramientas de 16.522 tokens; KL en nats/token.

Prueba de agente en vivo con Hermes Agent 0.19.0 sobre un M5 Max de 36 GiB (22 peticiones, pensamiento desactivado, KV en BF16):

| Build | Resultado | Tiempo | Llamadas a herramientas | Tokens/s de decodificación | Pico MLX |
|---|---|---:|---:|---:|---:|
| 3-bit Mixed | Completado, 4/4 archivos | 13m 32s | 18 | 15,6 | 25,33 GiB |
| Agent Mixed | Límite alcanzado, 3/4 archivos | 10m 12s | 22 | 14,4 | 26,15 GiB |

Simulación de agente con herramientas simuladas (seis turnos, greedy, pensamiento desactivado):

| Caché KV | Contexto final | Pico de asignación MLX | Tokens/s de decodificación |
|---|---:|---:|---:|
| BF16 | 19.343 | 22,11 GiB | 15,8 |
| 8-bit | 19.343 | 21,31 GiB | 13,7 |

## Requisitos de hardware

- Peso de los pesos: 19,00 GiB en formato MLX; se necesita memoria adicional para contexto, búferes temporales y otras aplicaciones.
- Caché KV en BF16: añade 1,5 GiB por cada 16.384 tokens en 24 capas de atención a batch 1; la caché en 8 bits reduce el pico en unos 0,8 GiB en el ejemplo documentado.
- GPU recomendadas: Apple Silicon con memoria unificada; la model card recomienda el build de 3 bits en Macs de 36 GiB si se quiere más margen. En la prueba en vivo con Agent Mixed se alcanzó un pico MLX de 26,15 GiB y macOS emitió avisos de memoria en aproximadamente el 66 % de las muestras con otras aplicaciones abiertas.
- Cabe en GPU de consumo: no aplica a NVIDIA; requiere Apple Silicon. No se dispone de datos para GPUs NVIDIA con este formato.
- Despliegue: `mlx-lm==0.32.2`, `mlx==0.32.5` y `transformers==5.27.1` con `--trust-remote-code`; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento estimado: 14,4-15,8 tokens/s de decodificación en un M5 Max de 36 GiB con KV en BF16 (excluyendo el procesamiento del prompt); 13,7 tokens/s con KV en 8 bits.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de terceros en la información proporcionada. La comparativa disponible es entre las variantes del mismo modelo publicadas por VisualInference:

| Variante | Pesos (GiB) | Bits por peso | KL herramientas ↓ | Acuerdo top-1 en herramientas | Licencia |
|---|---:|---:|---:|---:|---|
| 3-bit Mixed | 17,11 | 3,76 | 0,007247 | 99,5 % | Apache 2.0 |
| Agent Mixed | 19,00 | 4,17 | 0,001857 | 100,0 % | Apache 2.0 |
| 4-bit | 20,62 | 4,53 | 0,001755 | 100,0 % | Apache 2.0 |
| 5-bit | 25,17 | 5,53 | 0,000770 | 99,7 % | Apache 2.0 |
| 6-bit | 29,71 | 6,53 | 0,000108 | 100,0 % | Apache 2.0 |
| 8-bit | 38,80 | 8,52 | 0,000017 | 100,0 % | Apache 2.0 |

## Limitaciones y advertencias

- La model card advierte explícitamente de que una única tarea de agente no permite establecer la calidad global del modelo como agente.
- En la prueba en vivo, Agent Mixed alcanzó el límite de peticiones (22) antes de guardar el README y completó 3 de 4 archivos; además, uno de sus 16 tests pasó vacío.
- La calibración se realizó sobre una sesión sintética de programación que comparte estructura con el conjunto de evaluación de herramientas, por lo que las métricas de KL en herramientas pueden estar optimistas. La permutación aleatoria de asignaciones MLP obtuvo mejor resultado en respuestas cortas y en el último cuarto de la traza.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Requiere `trust-remote-code` por el cargador MLX personalizado (`quokka.py`); la model card recomienda revisar el código antes de habilitar código remoto.
- En Macs de 36 GiB con otras aplicaciones abiertas, macOS emitió avisos de memoria en aproximadamente el 66 % de las muestras durante la prueba en vivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben conservar el tokenizador, la plantilla, la licencia y los avisos originales incluidos en el repositorio.
- El recuento de parámetros de 40B no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-Agent-Mixed
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/Maincode/Matilda-Quokka-1-40B/tree/86b1d4e3462822e60f077c1454d501cd24adfb15
- Cargador MLX personalizado: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-Agent-Mixed/blob/main/quokka.py
- Colección con los seis builds MLX: https://huggingface.co/collections/VisualInference/matilda-quokka-1-40b-apple-silicon-mlx
- Variante 3-bit Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-3bit-Mixed
- Variante 4-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-4bit
- Variante 5-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-5bit
- Variante 6-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-6bit
- Variante 8-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-8bit
- Registro HTTP de la IANA citado en la prueba de agente: https://www.iana.org/assignments/http-status-codes/
