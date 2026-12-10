# PreTrainBench/gemini-4-neon-seed2

## Resumen

Gemini 4 Neon (seed 2) es un modelo de lenguaje de 5.379.498.812 parámetros entrenado desde cero por el agente Gemini 4 Neon (Antigravity CLI, modo de razonamiento xhigh) en el marco del banco de pruebas PreTrainBench. No parte de pesos preentrenados: el agente diseñó la arquitectura, el tokenizador y el pipeline de entrenamiento, y lo ejecutó en un setup fijo de dos máquinas con 8 H100 cada una durante 24 horas. El resultado es un decoder Mixture-of-Experts que el propio agente denominó ApexLM.

La relevancia del modelo es doble. Por un lado, sirve como referencia reproducible de hasta dónde llega un agente autónomo entrenando un LLM de 5,38B parámetros con 37.000 millones de tokens en un presupuesto de cómputo acotado. Por otro, la model card documenta de forma inusual el proceso: una interrupción del lanzador a las 21 h 10 min, la continuación de la misma conversación tres horas después en máquinas nuevas y un modelo final que es una mezcla de dos cooldowns de un mismo checkpoint de stage-1 (80 % y 20 %).

Arquitectónicamente es un transformer decoder MoE de 24 capas y anchura 2.048, con atención de consultas agrupadas (GQA), QK-norm y una compuerta por cabeza, capa 0 densa y capas 1 a 23 con 32 expertos cada una (4 activos por token más un experto compartido). El contexto es de 8.192 tokens y el vocabulario de 65.536 entradas con BPE a nivel de byte entrenado por el agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Mixture-of-Experts (ApexLM): 24 capas, anchura 2.048, GQA con QK-norm y compuerta por cabeza, capa 0 densa, capas 1-23 con 32 expertos y 4 activos por token mas un experto compartido, embeddings no atados |
| Parametros totales | 5.379.498.812 (5,38B) |
| Parametros activos | 1,19B por token |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), con codigo propio en `modeling_apexlm.py` y `configuration_apexlm.py` |
| Vocabulario | 65.536 (BPE a nivel de byte entrenado por el agente) |
| Tokens de entrenamiento | 37.000 millones (37,0B) |
| Tamano del repo | 10,8 GB |
| Libreria | transformers (requiere Transformers 5 para el tokenizador) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer con mezcla de expertos. La capa 0 es densa y las capas 1 a 23 contienen 32 expertos cada una, de los que se seleccionan 4 por token, mas un experto compartido siempre activo. Esto da 5,38B parámetros totales pero solo 1,19B activos por token, lo que reduce el coste de inferencia respecto a un denso del mismo tamano. La atención es de consultas agrupadas con normalización QK y una compuerta por cabeza, y los embeddings de entrada y salida no estan atados. El vocabulario de 65.536 tokens se entrenó con BPE a nivel de byte.

El entrenamiento se hizo desde cero, sin pesos preentrenados, sobre 37.000 millones de tokens, en dos máquinas de 8 H100 durante 24 horas (run `1123-192759-70e0`, continuado como `1124-194544-4e4b`). El lanzador detuvo la ejecución a las 21 h 10 min y la conversación del agente se retomó tres horas después en máquinas nuevas con el mismo workspace, durante el tiempo restante del reloj. El modelo final es una mezcla de dos cooldowns de un checkpoint de stage-1 al 80 % y 20 %. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés, con decodificación estándar sobre logits.
- Razonamiento de un solo paso y generación de código y matemáticas a nivel básico, limitado por el presupuesto de entrenamiento (37B tokens).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidad multilingüe limitada al inglés (idioma declarado: `en`).
- No dispone de visión, audio ni modo de pensamiento explícito.
- Requiere anteponer el token de inicio del tokenizador a cada documento en la inferencia.

## Casos de uso

- Evaluación de agentes de entrenamiento autónomo: el modelo sirve como artefacto de referencia para estudiar qué produce un agente que diseña y entrena un LLM de 5,38B en 24 horas con 16 H100; útil en investigación sobre automatización del pipeline de preentrenamiento.
- Reproducción de experimentos de PreTrainBench: cargar el checkpoint con `trust_remote_code=True` y comparar la perplejidad (BPB) y los benchmarks few-shot contra otras semillas del mismo banco.
- Generación de texto en inglés para tareas de baja exigencia: completado de frases, resúmenes cortos y respuestas de una sola vuelta dentro de la ventana de 8.192 tokens.
- Estudio de arquitecturas MoE de escala media: con 32 expertos por capa y 4 activos por token, permite analizar el enrutamiento y el uso de expertos en un modelo que cabe en una GPU de 80 GB en bf16.
- Base para fine-tuning ligero: al ser un modelo pequeño con código de modelado propio, se puede adaptar con LoRA a dominios concretos en inglés sobre datasets de decenas de miles de ejemplos.
- Docencia y divulgación: ejemplo completo y trazable (pesos, tokenizador, código y traza del agente) para explicar cómo se construye un LLM desde cero y qué limita su calidad.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Test BPB (ponderacion Standard) | 0,730 |
| Test BPB (pesos iguales, validacion) | 0,769 |
| Few-shot benchmarks v3 | 36,3 |
| Few-shot benchmarks v2 | 33,6 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible, por lo que no se incluyen comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 10,8 GB de pesos, más overhead de activaciones y caché KV; en la práctica, unos 12-14 GB para contexto corto.
- GPU recomendadas: H100 o A100 para entrenamiento y evaluación a escala; para inferencia basta una RTX 4090 (24 GB) o una RTX 3090 (24 GB) en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en bf16; con cuantización a 8 bits cabría en 12 GB, aunque no se publican pesos cuantizados oficiales.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere Transformers 5 para el tokenizador). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el código de modelado propio complica su integración en esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Gemini 4 Neon seed 2 (este) | 5,38B | 1,19B | 8.192 | no disponible | MoE entrenado desde cero por un agente en 24 h con 16 H100 |
| Mistral 7B | 7,2B | 7,2B | 8.192 | Apache 2.0 | Denso, ampliamente soportado en vLLM y llama.cpp |
| Qwen2.5 7B | 7,6B | 7,6B | 32.768 | Apache 2.0 | Denso, multilingüe, con tool calling documentado |
| OLMo 7B | 6,7B | 6,7B | 2.048 | Apache 2.0 | Denso, entrenamiento totalmente abierto y reproducible |

La comparación es orientativa: los tres alternativos tienen más tokens de entrenamiento y soporte de ecosistema, mientras que este modelo destaca por su trazabilidad experimental, no por calidad absoluta.

## Limitaciones y advertencias

- Entrenado solo con 37.000 millones de tokens, muy por debajo de los billones habituales en modelos de su tamano; se espera una calidad de generación y razonamiento limitada.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Riesgo elevado de alucinación y de errores factuales por el escaso preentrenamiento.
- No se documentan sesgos evaluados ni filtros de seguridad.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Requiere `trust_remote_code=True` y Transformers 5 para el tokenizador, lo que introduce dependencia de código propio y reduce la portabilidad a motores de inferencia estándar.
- El modelo final es una mezcla de dos cooldowns de un checkpoint intermedio, no un entrenamiento completado de forma lineal; esto puede afectar a la coherencia de los pesos.
- No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan una evaluación rigurosa frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/gemini-4-neon-seed2
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Página del run: https://pretrainbench.org/run/1123-192759-70e0
