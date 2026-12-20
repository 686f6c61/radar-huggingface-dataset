# tahamajs/qwen-2.5-0.5b-simple-ssm-wikitext2

## Resumen

`qwen-2.5-0.5b-simple-ssm-wikitext2` es un checkpoint experimental publicado por el usuario `tahamajs` (con atribución a Hoosha AI) que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente los bloques de atención de su decodificador por el operador `simple_ssm` del registro `ATTENTION_REGISTRY` de la librería NeuralOps. El objetivo no es ofrecer un modelo de producción, sino servir de banco de pruebas para atención subcuadrática: se reemplazan 18 de las 24 capas con `simple_ssm` en un patrón híbrido 3:1 y se conservan 6 capas de atención cuadrática completa como anclas.

Tras la cirugía, el modelo se somete a una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), que reduce la perplejidad de validación de 912.875,13 (línea base cero-shot post-cirugía) a 12.092,24 en 53 pasos de optimización. El checkpoint resultante es un artefacto de investigación: un fichero `attention_weights.safetensors` de 77,26 MB que debe cargarse sobre el modelo base original mediante la función `apply_qwen_attention_surgery`, no un modelo autónomo listo para `transformers`.

Su relevancia radica en que documenta de forma transparente el coste de recuperación de un reemplazo arquitectónico agresivo en un modelo de 0,5B, con telemetría completa de pasos, tiempos y VRAM pico, lo que lo convierte en material útil para quienes investigan alternativas a la atención cuadrática o técnicas de destilación de representaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + SSM: `Qwen2ForCausalLM` con 18/24 capas de atención sustituidas por `simple_ssm` (patrón `hybrid_3_1`) y 6 capas de atención cuadrática completa preservadas en los índices 3, 7, 11, 15, 19 y 23 |
| Parametros totales | No disponible de forma explícita; el modelo base `Qwen/Qwen2.5-0.5B` tiene aproximadamente 0,5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el entrenamiento de destilación usó `seq_len=512` |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors y la inferencia de referencia usa FP16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (77,26 MB), más `config.json` (2,2 KB), `tokenizer.json` (10,89 MB) y `training_metrics.json` (368 B) |

## Arquitectura y entrenamiento

El modelo hereda la topología de `Qwen/Qwen2.5-0.5B`: 24 capas, `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV y `head_dim=64`. Sobre esa base se aplica una cirugía de atención mediante `QwenAttentionAdapter`, que expande las cabezas KV 7x cuando es necesario y respeta el contrato de proyección de salida única (`o_proj`). El patrón `hybrid_3_1` intercala tres capas `simple_ssm` por cada capa de atención cuadrática completa, de modo que 18 capas usan el operador SSM y 6 actúan como anclas. El módulo `SimpleSSM` declara soporte causal autoregresivo, bidireccional y de atención cruzada, pero no soporte nativo de GQA ni de RoPE.

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre `wikitext-2-raw-v1`. La etapa 1 (alineación con backbone congelado) ejecuta 16 pasos en 54,7 s con `lm_head` desactivado y una pérdida combinada de MSE y coseno por capa con peso 0,25. La etapa 2 (destilación de representaciones multicapa) ejecuta 37 pasos en 126,1 s con peso 0,50. En total son 53 pasos y 181,1 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 11.207 MB en autocast FP16 y parámetros maestros del estudiante en FP32. La perplejidad causal pasa de 912.875,13 antes de la destilación a 12.092,24 después, una delta de -900.782,89.

## Capacidades

- Generación de texto causal autoregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Conversación multi-turno según el pipeline declarado (`text-generation`, tags `conversational`).
- Soporte de atención causal, bidireccional y cruzada a nivel de módulo (`SimpleSSM`).
- Capacidad de operar como banco de pruebas para atención subcuadrática y comparación de operadores en el registro de NeuralOps.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint permite medir el impacto de sustituir atención cuadrática por un operador SSM en un modelo pequeño y comparar perplejidad frente al base sin cirugía, con la ventaja de que la telemetría de las dos etapas de destilación está publicada.
- Reproducción de experimentos de cirugía de atención: el script de carga (`apply_qwen_attention_surgery` con `attn_key="simple_ssm"` y `pattern="hybrid_3_1"`) permite replicar exactamente la topología y validar resultados sobre WikiText-2.
- Desarrollo de la librería NeuralOps: sirve como caso de prueba de la API `load_surgeried_model` y del contrato `QwenAttentionAdapter`, incluyendo la expansión 7x de cabezas KV y la proyección de salida única.
- Evaluación de técnicas de destilación de representaciones: las dos etapas (alineación con backbone congelado y destilación multicapa con pesos 0,25 y 0,50) son un ejemplo reproducible de recuperación de perplejidad tras una modificación arquitectónica agresiva.
- Docencia y formación: modelo de 0,5B con artefactos pequeños (77 MB de pesos de atención) que cabe en cualquier GPU de consumo y permite ilustrar conceptos de SSM, GQA y destilación sin infraestructura pesada.
- Benchmarking de operadores en el repositorio `Hooshaai/neuralops-results`: el checkpoint aporta una entrada con perplejidad verificable (no verificada por el autor, según el model-index) para comparar variantes del zoo de atención.

## Benchmarks y rendimiento

| Modelo | Dataset | Split | Métrica | Valor | Verificado |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-simple-ssm-wikitext2 | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | Perplejidad | 12092.24 | No |

Datos adicionales de telemetría del autor (no son benchmarks estándar, sino métricas de entrenamiento):

| Métrica | Valor |
|---|---|
| Perplejidad causal pre-KD (etapa 0, cero-shot post-cirugía) | 912875.13 |
| Perplejidad causal post-KD | 12092.24 |
| Delta de perplejidad | -900782.89 |
| Pasos totales de optimización | 53 (16 + 37) |
| Tiempo total de optimización | 181.1 s |
| VRAM pico | 11207 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base Qwen2.5-0.5B en FP16 ocupa aproximadamente 1 GB de pesos; el artefacto de atención adicional pesa 77,26 MB. Durante el entrenamiento de destilación se registró un pico de 11.207 MB con autocast FP16 y parámetros maestros en FP32, pero esa cifra corresponde al proceso de entrenamiento, no a inferencia.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente para inferencia en FP16 del modelo base más los pesos de atención; no se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, dado el tamaño del modelo base (0,5B) y el artefacto de 77 MB.
- Opciones de despliegue: la carga de referencia usa `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`), `safetensors` y la función `apply_qwen_attention_surgery` del repositorio NeuralOps, o la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors de solo atención no es directamente compatible con esos motores sin aplicar antes la cirugía.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-simple-ssm-wikitext2 | ~0,5B (base) | No disponible | 12092.24 (validation) | MIT | Hugging Face, requiere cirugía de atención |
| Qwen/Qwen2.5-0.5B (base) | ~0,5B | No disponible en la información | No disponible | No disponible en la información | Hugging Face |
| Otras variantes del NeuralOps Attention Zoo | No disponible | No disponible | No disponible | No disponible | Repositorio NeuralOps / Hoosha AI |

La comparativa directa con el modelo base Qwen2.5-0.5B no es posible con los datos proporcionados, ya que no se incluye la perplejidad de referencia del base sin cirugía. La única referencia interna es la perplejidad pre-KD de 912.875,13, que corresponde al mismo modelo tras la cirugía y antes de la destilación.

## Limitaciones y advertencias

- El modelo es un artefacto de investigación, no un modelo listo para producción: los pesos publicados son solo de atención (`attention_weights.safetensors`) y requieren cargar el modelo base Qwen2.5-0.5B y aplicar la cirugía con `apply_qwen_attention_surgery` antes de usarlo.
- La perplejidad de validación de 12.092,24 es muy alta en términos absolutos, lo que indica que la recuperación tras la cirugía es parcial y que la calidad de generación será previsiblemente pobre en comparación con el modelo base.
- El resultado de perplejidad está marcado como `verified: false` en el model-index, es decir, no ha sido verificado de forma independiente.
- El modelo solo declara soporte para inglés (`en`); no hay evidencia de capacidades multilingües.
- La arquitectura modificada (`simple_ssm` sin soporte nativo de GQA ni RoPE) puede introducir comportamientos divergentes respecto al base en contextos largos; no se documenta la longitud de contexto efectiva.
- No hay datos de sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- La licencia MIT permite uso comercial, pero el estado experimental del checkpoint y la ausencia de benchmarks estándar desaconsejan su uso en producción sin una evaluación propia.
- El repositorio hace referencia a un espacio de nombres distinto en la cita (`Hooshaai/qwen-2.5-0.5b-simple-ssm-wikitext2`) frente al ID real (`tahamajs/qwen-2.5-0.5b-simple-ssm-wikitext2`), lo que puede dificultar la localización de artefactos relacionados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-simple-ssm-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
