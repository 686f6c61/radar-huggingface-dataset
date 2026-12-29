# ryugyosoft/MiniCPM5-15B-A2.5B-nf4-onw

## Resumen
MiniCPM5-15B-A2.5B-nf4-onw es una conversión cuantizada del modelo MiniCPM5-15B-A2.5B de OpenBMB, publicada por el usuario ryugyosoft, diseñada específicamente para ejecutarse en las NPU de Intel mediante la aplicación onw (versión 3.22.0 o superior). Se trata de un modelo de tipo Mixture-of-Experts (MoE) con 15B parámetros totales y 2,5B activos por token, repartidos en 28 capas con 160 expertos enrutados más un experto compartido, del que se activan 16 por token.

El modelo original está orientado a generación de texto conversacional con soporte de razonamiento y llamada a herramientas (tool calling). Esta versión concreta transforma los pesos a NF4/INT4/INT8 para aprovechar la aceleración de las NPU Intel Lunar Lake en adelante (NPU 3720), con cuantización NF4 en atención y experto compartido, INT4 con corrección GPTQ en los expertos enrutados, INT8 en la cabeza LM, y un modelo borrador DSpark en NF4 para decodificación especulativa.

Es relevante porque permite ejecutar un modelo MoE de 15B en hardware de consumo con NPU integrada (por ejemplo Panther Lake o Lunar Lake) con un consumo de memoria aproximado de 9 GB y velocidades de generación de 23-32 tok/s en texto general y 43-57 tok/s en código y matemáticas, con una degradación medida frente al modelo en bf16 de KL media de 0,11 y coincidencia de top-1 del 90%.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 28 capas, 160 expertos enrutados y 1 experto compartido |
| Parámetros totales | 15B |
| Parámetros activos | 2,5B (16 de 160 expertos + experto compartido por token) |
| Longitud de contexto | No disponible (el modelo card menciona pruebas con contextos de 256, 1K y 4K tokens) |
| Tipos de cuantización | NF4 en atención y experto compartido, INT4 (con corrección GPTQ) en expertos enrutados, INT8 en cabeza LM; borrador DSpark en NF4 |
| Idiomas soportados | Inglés (en), chino (zh), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de onw (no GGUF ni safetensors estándar visible) |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer MoE con 28 capas, 160 expertos enrutados y un experto compartido, activando 16 expertos por token, lo que da 2,5B parámetros activos sobre un total de 15B. El modelo original de OpenBMB está entrenado para razonamiento con modo de pensamiento y soporte de tool calling; la información sobre composición del dataset, número de tokens de entrenamiento y técnicas de alineación (RLHF, DPO) no está disponible en la información proporcionada.

La innovación principal de esta versión es la adaptación para NPU Intel: se aplica cuantización NF4 canal por canal en atención y experto compartido, INT4 con compensación de error GPTQ en expertos enrutados, INT8 en la cabeza LM y un ajuste en el sesgo del router (se elimina un sesgo común de +170 a +257 sin alterar el orden de selección para evitar que en fp16 de NPU se sustituyan entre un 10% y un 30% de los expertos). Además, se incluye un modelo borrador DSpark (MiniCPM5-15B-A2.5B-DSpark en NF4) que predice los siguientes 7 tokens y permite que el modelo principal verifique bloques de 2 a 8 tokens con decodificación especulativa, logrando aceleraciones de 1,4 a 1,9 veces en código y matemáticas sin cambio en la calidad de la respuesta. La carga de prompts se realiza en bloques de 128 tokens.

## Capacidades
- Generación de texto conversacional multi-turno en inglés, chino y japonés.
- Modo de razonamiento mediante etiquetas think, de acuerdo con el modelo original MiniCPM5.
- Soporte de tool calling (llamada a funciones) y flujos de razonamiento multi-paso.
- Ejecución en NPU Intel mediante la aplicación onw, con exposición como servidor de API compatible con OpenAI.
- Decodificación especulativa con el modelo borrador DSpark incluido para acelerar generación en código y matemáticas.
- Capacidad de verificación de bloques de tokens (2 a 8 tokens) antes de adoptarlos, conservando la calidad del modelo original.
- Compatibilidad con contextos de al menos 4K tokens, según las mediciones publicadas.

## Casos de uso
- Asistente local en portátiles con NPU Intel Lunar Lake o Panther Lake: el modelo se integra con la aplicación onw y permite conversaciones en modo chat sin conexión, consumiendo alrededor de 9 GB de memoria.
- Generación de código asistida en equipos sin GPU dedicada: con 43 a 57 tok/s en tareas de código y matemáticas, es adecuado para autocompletado y explicación de fragmentos dentro de un IDE en un portátil con NPU.
- Automatización de tareas de razonamiento con tool calling: el soporte de llamada a herramientas permite integrarlo en flujos locales que consulten APIs o ejecuten funciones, expuesto como servidor compatible con OpenAI.
- Atención al cliente en japonés o chino en entornos embebidos: los tres idiomas soportados (en, zh, ja) cubren escenarios de asistencia en mercados asiáticos sin depender de la nube.
- Procesamiento por lotes de descripciones y resúmenes en local: con memoria moderada (9 GB) y 30-32 tok/s en textos cortos, se pueden procesar documentos en lotes en equipos de escritorio con NPU.
- Evaluación de técnicas de cuantización y decodificación especulativa en investigación: la inclusión de un modelo borrador DSpark y la métrica de KL frente al bf16 (mediana 0,03, media 0,11) permiten estudiar el impacto de la cuantización en modelos MoE sobre NPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son medidas de inferencia del propio modelo cuantizado:

| Métrica | Contexto 256 | Contexto 1K | Contexto 4K |
|---|---|---|---|
| Generación de texto (tok/s) | ~32 | ~30 | ~23 |
| Velocidad de ingesta de prompt (tok/s) | No disponible | ~660 (1K) | 500-580 (4K) |

| Métrica adicional | Valor |
|---|---|
| Generación en código y matemáticas (tok/s) | ~43-57 |
| Memoria utilizada | ~9 GB |
| Tamaño de descarga | ~8,1 GB |
| KL frente al modelo bf16 (mediana / media, 160 puntos) | ~0,03 / ~0,11 |
| Coincidencia de token top-1 frente a bf16 | ~90% |
| Aceleración con DSpark (código y matemáticas) | 1,4 a 1,9x |

## Requisitos de hardware
- VRAM o memoria unificada estimada: aproximadamente 9 GB, según la información publicada.
- Aceleración necesaria: NPU Intel Lunar Lake en adelante (NPU 3720). Para Meteor Lake y Arrow Lake (NPU 3720) se indica una versión INT4 alternativa (MiniCPM5-15B-A2.5B-onw).
- GPU recomendadas: no aplica, es un formato específico para NPU; no se mencionan GPUs compatibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: aplicación onw 3.22.0 o superior (con servidor API compatible con OpenAI); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 32 tok/s en contexto 256, 30 tok/s en 1K, 23 tok/s en 4K, 43-57 tok/s en código, ~660 tok/s de prefill en 1K tokens, 500-580 tok/s en 4K.
- La primera carga requiere una compilación para NPU de varios minutos; las cargas posteriores son más rápidas.

## Comparativa con modelos similares
No disponible. No se proporcionan datos de rendimiento de modelos comparables en la misma categoría.

| Modelo | Parámetros | Contexto | Quantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-nf4-onw (este modelo) | 15B / 2,5B activos | No disponible (≥4K) | NF4 + INT4 + INT8 | Apache 2.0 | NPU Intel Lunar Lake y posteriores |
| MiniCPM5-15B-A2.5B (base) | 15B / 2,5B activos | No disponible | bf16 | Apache 2.0 | Hugging Face |
| MiniCPM5-15B-A2.5B-onw (INT4) | 15B / 2,5B activos | No disponible | INT4 | Apache 2.0 | NPU Intel Meteor Lake y Arrow Lake |
| MiniCPM5-15B-A2.5B-DSpark | No disponible | No disponible | bf16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Es un formato de pesos propietario de la aplicación onw, no estándar en GGUF ni safetensors, por lo que no se puede usar fuera de esa aplicación.
- Restricción de hardware: solo funciona en NPU Intel Lunar Lake en adelante (NPU 3720); no es compatible con Meteor Lake ni Arrow Lake en esta versión NF4.
- La cuantización introdujo una degradación medible: KL media ~0,11 frente al modelo bf16 y 90% de coincidencia top-1, lo que implica divergencias en generaciones largas o de alta precisión.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible en la información proporcionada; el modelo base es de 15B, por lo que no debe asumirse su fiabilidad para tareas factuales críticas.
- Idiomas soportados limitados a inglés, chino y japonés; no hay declaración sobre español u otros idiomas.
- Licencia Apache 2.0, con `LICENSE` y `NOTICE` que documentan los cambios; uso comercial permitido, pero es obligatorio conservar avisos y atribuir.
- La primera carga en NPU requiere varios minutos de compilación, lo que afecta a despliegues con arranque frecuente.
- El dato de contexto máximo no está especificado en la información disponible.
- La decodificación especulativa solo aporta aceleración significativa en código y matemáticas (1,4 a 1,9x); en japonés y chino la mejora es mínima.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/MiniCPM5-15B-A2.5B-nf4-onw
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Modelo borrador DSpark: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Aplicación onw: https://huggingface.co/ryugyosoft/onw
- Versión INT4 para NPU 3720: https://huggingface.co/ryugyosoft/MiniCPM5-15B-A2.5B-onw
