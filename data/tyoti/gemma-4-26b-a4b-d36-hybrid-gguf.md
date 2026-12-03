# Tyoti/Gemma-4-26B-A4B-D36-Hybrid-GGUF

## Resumen

Gemma-4-26B-A4B-D36-Hybrid-GGUF es una cuantización GGUF de precisión mixta, no oficial, del modelo Google Gemma 4 26B A4B en su variante instruct con cuantización QAT. Lo mantiene el usuario Tyoti como derivado de investigación a partir de los checkpoints oficiales de Google publicados bajo licencia Apache 2.0. El objetivo declarado no es mejorar la calidad del original, sino reducir el peso en disco y la huella de VRAM lo suficiente como para ejecutar las 31 capas del modelo completamente en GPU, con una asignación de contexto de 64K en KV F16, sobre una única GPU de consumo de 16 GB.

El modelo base es un transformer con mezcla de expertos (MoE) de aproximadamente 25,8 mil millones de parámetros totales, con 128 expertos enrutados y top-8 activos por token, lo que sitúa los parámetros activos en torno a 4 mil millones. La contribución de esta ficha es una arquitectura de cuantización denominada Pad-768, que inserta filas y columnas de ceros en los tensores de los expertos para alinear la longitud intermedia a 768 y así permitir codificaciones Q3_K y Q2_K más agresivas en las matrices gate_up y down respectivamente.

La relevancia práctica es acotada pero clara: demuestra que un MoE de este tamaño puede caber en una RTX 4080 SUPER con contexto largo, a costa de una degradación medible en tareas de razonamiento y de una paridad de calidad que el propio autor no reclama como demostrada. La verificación se limita a generación de texto en inglés, coreano y japonés en modo no-thinking; visión, audio y tool calling no están verificados ni soportados según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 128 expertos enrutados, top-8 activos por token |
| Parametros totales | 27.309.322.526 (dato de safetensors); la model card cita 25,8B en el checkpoint base y 25.233.142.046 como denominador del cálculo de bpw sobre tensores de texto |
| Parametros activos | Aproximadamente 4B (top-8 de 128 expertos, denominación A4B) |
| Longitud de contexto | 65.536 tokens (n_ctx = 65.536, KV en F16); probado además con entrada de 49.127 tokens |
| Tipos de cuantizacion | Precisión mixta: ffn_gate_up_exps en Q3_K (QAT), ffn_down_exps en Q2_K (PTQ calibrado con imatrix), resto de tensores copiados del checkpoint base (incluye Q4_0 en algunas partes) |
| Idiomas soportados | Inglés, coreano, japonés (verificados); el modelo base de Google soporta más idiomas, no verificados en esta cuantización |
| Licencia | Apache 2.0 (con enlace adicional a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF |
| Tamano de fichero | 11.454.854.176 bytes (11,455 GB decimales / 10,668 GiB) |
| Bits por peso efectivos | 3,626668 orig_bpw sobre el payload de tensores |
| SHA-256 | c019baa173ec1a98ad40c29e07ea27ce123cc11f78e5b376e696dac8694102d9 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con 128 expertos enrutados y enrutamiento top-8 por token, lo que da una relación de activación de aproximadamente 4B parámetros sobre 25,8B totales. Esta cuantización no entrena el modelo desde cero: parte de los checkpoints QAT oficiales de Google (`gemma-4-26B-A4B-it-qat-q4_0-unquantized` y su versión GGUF) y aplica un pipeline de compresión en dos fases diferenciadas por tipo de tensor.

La innovación técnica es el esquema Pad-768: antes de cuantizar, se insertan 64 filas de ceros tras cada mitad de `gate_up` (quedando `[gate; zeros; up; zeros]`) y se añaden 64 columnas de ceros a `down` en su eje de entrada intermedia, de modo que el metadato GGUF declara `gemma4.expert_feed_forward_length = 768`. Sobre esa estructura, las 30 capas de `ffn_gate_up_exps` se codifican a Q3_K tras un QAT por capas con LSQ+STE optimizando el MSE local del experto, el MSE post-norm del MoE y el MSE de salida de capa; las 30 capas de `ffn_down_exps` se codifican a Q2_K mediante PTQ calibrado con imatrix a partir de D36. En el ablation D36 sobre Wiki dev, restaurar el PTQ calibrado de `down` manteniendo el QAT de `gate_up` bajó la NLL de 6,7386 a 6,6014, frente a 6,6306 del D36 todo-PTQ. El resto de tensores (atención, MLP compartida, embeddings atados, normas, routers y `rope_freqs.weight`) se copian literalmente del checkpoint base.

No se documenta en la información disponible un entrenamiento adicional con RLHF o DPO específico de esta cuantización; el alineamiento procede del checkpoint instruct QAT de Google. La codificación nativa se realizó con llama.cpp build `b12720` (`33aeb17f8`) y la generación final en CUDA con el backend llama.cpp empaquetado en LM Studio 2.83.0, con Flash Attention, KV F16, temperatura 0 y plantilla de chat de texto no-thinking.

## Capacidades

- Generación de texto conversacional e instrucciones en modo no-thinking, verificado en inglés, coreano y japonés.
- Razonamiento de varios pasos y resolución de problemas aritméticos: evaluado con ARC-221 (207/221) y GSM-300 (292/300) en la suite privada del autor.
- Traducción: evaluado con el corpus NTREX sobre 112 pasajes por idioma, con chrF de 35,68 en coreano y 39,84 en japonés.
- Seguimiento de formato: la model card reporta tasas de cumplimiento de formato de 29 sobre 30 en coreano y 29 sobre 30 en japonés en el conjunto ciego.
- Contexto largo: soporta entradas de hasta 65.536 tokens con KV F16, con una prueba completada de 49.127 tokens de entrada.
- Tool calling / function calling: no verificado y no reclamado como soportado por el autor.
- Capacidades de agente y razonamiento multi-paso autónomo: no verificadas.
- Visión (proyector mmproj) y audio: no verificadas y explícitamente no reclamadas, aunque el modelo base Gemma 4 sea multimodal.
- Modo thinking: la plantilla usada es no-thinking; el comportamiento en modo thinking no está evaluado en esta cuantización.

## Casos de uso

- Despliegue en estación de trabajo con GPU de consumo: el caso central del modelo es ejecutar un MoE de 25,8B con 64K de contexto en una RTX 4080 SUPER de 16 GB, con las 31 capas offloaded y un pico de VRAM medido de 13.983 MiB en la prueba de 64K. Es adecuado para prototipado local e investigación sin acceso a clústeres.
- Traducción EN-KO y EN-JA de documentos largos: el contexto de 65.536 tokens permite procesar pasajes extensos sin truncar, y el modelo obtiene chrF de 35,68 y 39,84 respectivamente en NTREX, con mejora estadísticamente significativa frente a la variante M1.
- Asistente conversacional local multilingüe: para aplicaciones de chat en inglés, coreano o japonés donde la privacidad exige inferencia on-premise y el presupuesto de VRAM es de 16 GB, el modelo mantiene tasas de formato altas (29/30 en KO y JA).
- Razonamiento aritmético y resolución de problemas tipo GSM: con 292/300 en GSM-300, es utilizable en pipelines de verificación de cálculos o tutoría automatizada donde no se requiere paridad estricta con el modelo original.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia práctica para investigadores que quieran reproducir el esquema Pad-768 o comparar QAT+PTQ mixto frente a cuantizaciones uniformes, dado que el autor publica informe técnico, hashes y métricas de ablación.
- Generación de texto por lotes en throughput moderado: con 160,6-165,9 tok/s en tg128 y 127,4-129,1 tok/s en decodificación de prompt largo, es viable para tareas de generación masiva offline en una sola GPU.
- Base para fine-tuning ligero o experimentación con adaptadores: el formato GGUF no es el ideal para entrenamiento, pero el checkpoint base Apache 2.0 permite partir de los pesos originales y usar esta cuantización como referencia de calidad mínima aceptable.

## Benchmarks y rendimiento

| Benchmark | M1 (3,932 bpw) | D36-Hybrid (3,627 bpw) | Nota |
|---|---:|---:|---|
| ARC-221 (privado) | 212/221 | 207/221 (Δ -2,3 pp, p=0,18) | Sin significación estadística |
| GSM-300 (privado) | 291/300 | 292/300 (Δ +0,3 pp, p=1,0) | Sin significación estadística |
| NTREX chrF coreano | 35,23 | 35,68 (p=0,008) | 112 pasajes |
| NTREX chrF japonés | 38,98 | 39,84 (p<0,001) | 112 pasajes |
| Preferencia ciega KO (30 pasajes) | 13:9 | 9:13 (8 empates, p=0,52) | Revisores LLM, no humanos |
| Preferencia ciega JA (30 pasajes) | 11:7 | 7:11 (12 empates, p=0,48) | Revisores LLM, no humanos |
| NLL Wiki dev (ablación D36) | — | 6,6014 (híbrido) vs 6,6306 (todo-PTQ) | Datos de desarrollo, no holdout |

| Métrica de despliegue | Valor |
|---|---|
| Tamano de fichero | 11,455 GB (-20,7% frente al oficial C de 14,439 GB) |
| Buffer de pesos en CUDA | 10.909,16 MiB (-918 MiB frente a M1) |
| Pico de VRAM, bench corto 8K | 12.848 MiB |
| Pico de VRAM, 64K | 13.983 MiB |
| Throughput tg128 | 160,6 tok/s (M1) / 165,9 tok/s (Hybrid) |
| Decodificación de prompt largo | 127,4 tok/s (M1) / 129,1 tok/s (Hybrid) |

No se han publicado resultados de benchmarks públicos estándar (MMLU, HumanEval, GSM8K oficial) en la información disponible; todas las cifras proceden de suites privadas del autor y de datos de desarrollo, no de un holdout final. El autor declara explícitamente que no se demostró paridad de calidad ni en razonamiento ni en comparaciones semánticas ciegas.

## Requisitos de hardware

- VRAM estimada: 10.909,16 MiB de buffer de pesos en CUDA; pico medido de 12.848 MiB con contexto corto (8K) y 13.983 MiB con 64K y KV F16.
- GPU recomendada: NVIDIA RTX 4080 SUPER (16.376 MiB) es la plataforma de referencia verificada, con las 31 capas offloaded. Una RTX 4090 (24 GB) ofrece margen adicional para contexto o KV de mayor precisión.
- GPU de consumo: cabe en 16 GB con contexto de 64K según la medición del autor. En GPUs de 12 GB no hay datos publicados; el buffer de pesos de 10,9 GiB deja poco margen para KV y overhead.
- Despliegue: llama.cpp (build b12720 o posterior) y el backend llama.cpp empaquetado en LM Studio 2.83.0 con Flash Attention. No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: 165,9 tok/s en tg128 y 129,1 tok/s en decodificación de prompt largo en la RTX 4080 SUPER; tiempos de generación final aproximadamente 2-4% más cortos que M1 en trabajos GSM, KO y JA.
- Nota: el uso compartido de GPU no está confirmado en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-D36-Hybrid (este) | 25,8B / ~4B | 65.536 | Q3_K + Q2_K mixto, 3,627 bpw | Apache 2.0 | GGUF, 11,455 GB |
| Gemma 4 26B A4B QAT Q4_0 oficial (C) | 25,8B / ~4B | no disponible en la información | Q4_0, 4,573 bpw | Apache 2.0 | GGUF, 14,439 GB |
| Gemma-4-26B-A4B M1 (variante del mismo autor) | 25,8B / ~4B | 65.536 | Q3_K gate_up sin imatrix, 3,932 bpw | Apache 2.0 | GGUF, 12,417 GB |

La comparación relevante es interna a la familia Gemma 4 26B A4B, ya que el autor no proporciona comparaciones con MoEs de otros fabricantes. Frente al oficial C, esta cuantización reduce el tamaño un 20,7% y el buffer CUDA en 918 MiB respecto a M1, a costa de una caída de 5 puntos en ARC-221 (no significativa) y una mejora significativa en chrF de traducción. No hay datos disponibles para comparar con alternativas como Mixtral, Qwen MoE o DeepSeek MoE en esta información.

## Limitaciones y advertencias

- Paridad de calidad no demostrada: el autor declara explícitamente que ni el razonamiento ni las comparaciones semánticas ciegas demostraron equivalencia con el modelo de referencia; los resultados no significativos no constituyen prueba de igualdad.
- Evaluación con revisores LLM: todos los revisores ciegos y el agregador pertenecen a una única familia de modelos, por lo que no se pueden descartar sesgos sistemáticos compartidos pese a la alta kappa entre revisores.
- Datos de NLL/KL de desarrollo: todas las cifras de Wiki NLL/KL proceden de datos de desarrollo, no de un holdout final.
- Capacidades no verificadas: visión (mmproj), audio y tool calling no están verificados ni reclamados como soportados, aunque el modelo base Gemma 4 sea multimodal.
- Cobertura lingüística limitada en la verificación: solo inglés, coreano y japonés; otros idiomas del modelo base no han sido evaluados en esta cuantización.
- Riesgo de alucinación: no cuantificado en la información disponible; es esperable un aumento respecto al checkpoint QAT original por la cuantización agresiva a Q2_K en las matrices down.
- Degradación en razonamiento: la caída de 5 puntos en ARC-221 (-2,3 pp) y la preferencia ciega desfavorable en KO y JA, aunque no significativas, apuntan a una pérdida de calidad que puede ser relevante en producción.
- Licencia: Apache 2.0 con enlace adicional a la licencia de Gemma 4 de Google; conviene revisar los términos de uso de Gemma antes de un despliegue comercial, ya que la model card remite a `ai.google.dev/gemma/docs/gemma_4_license`.
- Modelo derivado no oficial: no está mantenido por Google; el soporte y la integridad dependen del autor, con un único fichero y hash SHA-256 publicado.
- Contexto largo con KV F16: el pico de 13.983 MiB en 64K deja poco margen en GPUs de 16 GB para otras asignaciones; no se documenta comportamiento con KV cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tyoti/Gemma-4-26B-A4B-D36-Hybrid-GGUF
- Informe técnico: https://github.com/Tyoti/gemma4-moe-quantization-research/blob/main/reports/TECHNICAL_REPORT.md
- Repositorio de investigación: https://github.com/Tyoti/gemma4-moe-quantization-research
- Checkpoint base sin cuantizar: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Checkpoint base GGUF: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
