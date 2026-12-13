# tablinum/Moon-Beam-3-35B-A3B-GGUF

## Resumen

Moon-Beam 3 35B-A3B es una distribución en formato GGUF del checkpoint CTRL-35B-A3B, un modelo de lenguaje y visión con arquitectura de mezcla de expertos (MoE) post-entrenado a partir de Qwen4-35B-A3B. Lo publica el usuario tablinum, que no modifica los pesos: los ficheros son byte-idénticos (mismo SHA-256) a los GGUFs de CTRL-35B-A3B, únicamente renombrados. El valor real de esta ficha está en el harness de servicio que la acompaña, terrabeam, y en las mediciones que el autor publica sobre contexto extremo.

El modelo declara 56.376.690.560 parámetros totales en safetensors (etiquetado comercialmente como "35B" con unos 3B activos por token). Su ventana nativa es de 1M tokens, que YaRN ×10 extiende hasta 10.485.760 tokens. La innovación práctica es TurboTerraKV, un sistema de caché KV cuantizada a 4 o 2 bits alojada en RAM del sistema, que permite cargar una ventana de 10M tokens en una GPU de 12 GB a costa de unos 46 GB de RAM.

Es relevante ahora porque ataca el cuello de botella clásico del contexto largo: la VRAM necesaria para la caché KV. El autor publica mediciones reproducibles (Staircase, LongMemEval-S, LoCoMo, AA-LCR, GPQA) y un paper propio, lo que permite evaluar el modelo sin entrenar nada nuevo. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto |
| Parametros totales | 56.376.690.560 (etiquetado como 35B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1M tokens nativa; 10.485.760 tokens con YaRN ×10 |
| Tipos de cuantizacion | IQ1_S, IQ2_M, Q4_K_XL, Q8_0 (GGUF); caché KV a 4 o 2 bits (TurboTerraKV) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 145 GB); base en safetensors |
| Modelo base | expedient-ai/CTRL-35B-A3B (post-entrenado de Qwen4-35B-A3B) |
| Pipeline | image-text-to-text |
| Extensión de contexto | YaRN ×10 |
| Caché KV | TurboTerraKV, 4 o 2 bits, en RAM del sistema |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal con unos 56.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. El modelo original es Qwen4-35B-A3B, sobre el que expedient-ai aplicó un post-entrenamiento para producir CTRL-35B-A3B. Moon-Beam 3 no introduce entrenamiento nuevo: la extensión de contexto se logra en tiempo de servicio mediante YaRN ×10 sobre la ventana nativa de 1M tokens, y los pesos son idénticos a los de CTRL-35B-A3B.

La contribución técnica del autor es el harness terrabeam, que combina dos piezas. Por un lado, TurboTerraKV mantiene la caché KV cuantizada a 4 o 2 bits en RAM del sistema en lugar de VRAM, lo que permite ventanas de millones de tokens en GPUs modestas. Por otro, un "session ledger" (registro de sesión) que recupera pasajes relevantes de turnos anteriores y los reinyecta en el contexto; según el autor, este mecanismo eleva la precisión en tareas de memoria conversacional sin cambiar los pesos ni la ventana de 32K usada en esas pruebas. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con ventanas de hasta 10M tokens.
- Comprensión de imágenes (pipeline image-text-to-text, etiqueta vision).
- Recuperación de información en conversaciones largas mediante el session ledger de terrabeam.
- Razonamiento y respuesta a preguntas de dominio científico-técnico (evaluado en GPQA Diamond y PLE).
- Evaluación en tareas de memoria a largo plazo (LongMemEval-S, LoCoMo, AA-LCR).
- Servicio con caché KV cuantizada en RAM para contextos extremos.
- Soporte de cuantizaciones GGUF para despliegue en hardware de consumo.
- Capacidades de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Análisis de conversaciones muy largas con cambios de decisión: replay de un hilo donde se movió una fecha límite y consulta "¿cuál es el plazo actual? cita el mensaje que lo cambió", usando el ledger para recuperar el pasaje original. Es el escenario que el propio autor documenta.
- Auditoría documental de expedientes extensos: cargar contratos o historiales de decenas de miles de tokens y hacer preguntas de trazabilidad, apoyándose en la ventana de 1M a 10M tokens y en la caché en RAM.
- Asistencia sobre repositorios o bases de conocimiento de gran tamaño: indexar documentación técnica y mantenerla en contexto sin trocear, gracias a la ventana extendida con YaRN.
- Procesamiento de imágenes con texto asociado: extracción de datos de capturas, diagramas o documentos escaneados combinados con instrucciones textuales, al ser un modelo image-text-to-text.
- Despliegue en estaciones de trabajo con GPU de 12-24 GB: servir contextos de un millón de tokens en una RTX A2000 o similar usando IQ1_S o IQ2_M con caché de 2 bits en RAM.
- Evaluación de investigación en memoria de agentes: reproducir los benchmarks del autor (Staircase, LongMemEval-S, LoCoMo) para comparar harnesses de memoria con los mismos pesos.
- Respuesta a preguntas técnicas de ingeniería: usar el modelo como base para pruebas de PLE y GPQA en entornos de investigación, teniendo en cuenta los resultados parciales publicados.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. No se han verificado de forma independiente.

| Benchmark | Configuración | Resultado |
|---|---|---|
| LongMemEval-S | Ledger activado, ventana 32K | 272/500 correctas (54,4 %) |
| LongMemEval-S | Ledger desactivado, ventana 32K | 93/500 correctas (18,6 %) |
| Staircase | Ledger desactivado | 45,0 % |
| Staircase | Ledger activado | 86,7 % |
| WorkBench | Ledger desactivado | 73,1 % |
| WorkBench | Ledger activado | 87,0 % |
| PLE (dev), 22 tareas emparejadas | Ledger desactivado | 0,0946 de media |
| PLE (dev), 22 tareas emparejadas | Ledger activado | 0,0896 de media |

En PLE el ledger elevó 5 puntuaciones, bajó 7 y dejó 10 sin cambios sobre 22 tareas emparejadas; el autor indica que 22 de 29 tareas tienen resultados en ambas configuraciones. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 10.994 MiB medidos en una RTX A2000 de 12 GB con IQ1_S y caché de 2 bits para 10.485.760 tokens.
- RAM del sistema: unos 46 GB para la caché KV de 10M tokens, más la tabla de n-gramas del ledger.
- GPU recomendadas por fichero: 12-16 GB para IQ1_S (1M por defecto, 10M con `--ctx 10M --no-vision`); 24 GB para IQ2_M (1M); 32 GB para Q4_K_XL (1M); 48 GB o más para Q8_0.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con las cuantizaciones bajas, a cambio de RAM abundante.
- Opciones de despliegue: terrabeam (harness del autor), compatible con endpoints; formato GGUF apto para llama.cpp y derivados (Ollama, etc.).
- Latencia: carga de una ventana de 10M tokens en 48 s en RTX A2000 12 GB con IQ1_S y caché de 2 bits. Throughput de generación: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Moon-Beam 3 35B-A3B | 56,4B totales, ~3B activos | 1M nativo, 10M con YaRN | Apache 2.0 | GGUF con TurboTerraKV y ledger |
| CTRL-35B-A3B | 56,4B totales, ~3B activos | 1M (según base) | Apache 2.0 | Mismos pesos; Moon-Beam 3 es su distribución GGUF |
| Qwen4-35B-A3B | 56,4B totales, ~3B activos | No disponible | No disponible | Modelo upstream del que deriva CTRL |

No se dispone de datos de rendimiento comparables de CTRL-35B-A3B ni de Qwen4-35B-A3B en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Los pesos no son nuevos: son idénticos a CTRL-35B-A3B; las mejoras de contexto dependen del harness terrabeam, no del modelo.
- Idioma declarado únicamente inglés; el rendimiento en castellano no está documentado.
- Los benchmarks son del autor, con una sola prueba por tarea en PLE y sin verificación independiente; en PLE el ledger empeoró la media global (0,0896 frente a 0,0946).
- El contexto de 10M tokens exige unos 46 GB de RAM del sistema además de la VRAM; no es viable en equipos con menos memoria.
- La caché KV a 2 bits puede degradar la fidelidad de la recuperación en comparación con precisión completa; el autor publica mediciones de fidelidad por fichero, pero no se detallan aquí.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Uso comercial permitido por Apache 2.0, pero conviene revisar las condiciones del modelo base y del upstream Qwen4.
- El etiquetado "35B" no coincide con los 56,4B parámetros reales; tenerlo en cuenta al dimensionar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-3-35B-A3B-GGUF
- Ficheros GGUF: https://huggingface.co/tablinum/Moon-Beam-3-35B-A3B-GGUF/tree/main
- Paper (HTML): https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Paper (PDF): https://huggingface.co/spaces/tablinum/memory-belongs-to-the-harness/resolve/main/paper/memory-belongs-to-the-harness.pdf
- Modelo base: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- GGUFs del modelo base: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- Upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia arXiv citada en las etiquetas: arxiv:2504.19874
