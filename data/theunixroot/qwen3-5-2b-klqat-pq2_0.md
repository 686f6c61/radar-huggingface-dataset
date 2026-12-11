# Theunixroot/Qwen3.5-2B-KLQAT-PQ2_0

## Resumen

`Qwen3.5-2B-KLQAT-PQ2_0` es un artefacto de investigación publicado por el usuario Theunixroot (TheUnixRoot) que consiste en una cuantización ternaria del modelo base `Qwen/Qwen3.5-2B` de Alibaba Qwen. Los pesos se reducen al conjunto {-1, 0, +1} con una escala fp16 por cada 128 pesos, lo que da 2,125 bits por peso y un fichero GGUF de solo 493,3 MiB. El proceso combina una rotación de Hadamard por bloques de 512, una inicialización GPTQ ternaria y un entrenamiento consciente de la cuantización (QAT) por divergencia KL contra el profesor F16 congelado.

El modelo resuelve el problema de ejecutar un LLM de 1.880 millones de parámetros en hardware muy limitado: en una GTX 1050 de 2 GB decodifica a unos 59,8 tokens/s con todos los pesos en GPU. No obstante, el propio autor lo describe como un artefacto de aprendizaje, no un modelo de producción, y reconoce que queda por detrás del mejor ternario público de tamaño similar (`Ternary-Bonsai-2-2B` de PrismML).

La relevancia actual es doble: por un lado demuestra que el pipeline ternario (Hadamard + GPTQ + KL-QAT) es reproducible con un coste de entrenamiento de unos 5,5 EUR en una H100; por otro, expone las limitaciones reales de esta técnica a 2B, con una perplejidad de 23,23 frente a 10,65 del F16 de referencia. Requiere un fork específico de llama.cpp, ya que el tipo `PQ2_0` no existe en la versión upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen3.5-2B; el GGUF conserva tensores `ssm_alpha`/`ssm_beta`, lo que sugiere componentes SSM) |
| Parámetros totales | 1.881.825.088 (1,88 B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los ejemplos usan `-c 2048`) |
| Tipos de cuantización | ternaria `PQ2_0` (2,125 bits/peso, 493,3 MiB); F16 rotado intermedio (3,52 GiB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (principal), safetensors (pack de entrenamiento con niveles int8 y escalas fp16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.5-2B original, un transformer (con indicios de componentes de espacio de estados en los tensores `ssm_alpha` y `ssm_beta`, que se mantienen en F32). Sobre esa base, el autor aplica un pipeline de compresión en tres fases: primero pliega una rotación de Hadamard por bloques de 512 con signos explícitos (`prism.hadamard` v2) sobre los pesos; después realiza una inicialización GPTQ ternaria con la receta "N3A-1"; finalmente ejecuta un QAT por divergencia KL contra el profesor F16 congelado durante 427 pasos en una H100 de 80 GB, con un coste de 6.716 segundos (aproximadamente 5,5 EUR).

El resultado son 151 tensores ternarios con niveles exactos {-d, 0, +d} y 169 tensores F32 (normas y parámetros SSM) que no se cuantizan. El pack de safetensors contiene los niveles int8 y las escalas fp16 por grupo, y el GGUF `PQ2_0` es una reempaquetado directo de ese pack mediante `llama-quantize`, con verificación de ida y vuelta (14.688.256 grupos, 0 con fuga, diferencia máxima 0,0). El entrenamiento no incluye RLHF ni DPO; la única señal de ajuste es la destilación por KL.

## Capacidades

- Generación de texto conversacional en inglés, con la plantilla de chat y los marcadores de razonamiento de Qwen3.5 (etiquetas think).
- Razonamiento básico y respuesta a instrucciones, aunque degradado respecto al F16 por la cuantización ternaria.
- No se han validado capacidades de código, matemáticas o tool calling: el autor solo midió perplejidad y una prueba de humo de 10 prompts.
- Soporte multilingüe limitado al inglés según la model card.
- No dispone de visión ni audio.
- Compatible con endpoints (`endpoints_compatible` en los tags), pero condicionado al fork de llama.cpp.

## Casos de uso

- Inferencia en GPUs de gama muy baja: el modelo completo cabe en 493,3 MiB y se ejecuta íntegramente en una GTX 1050 de 2 GB a 59,8 tokens/s, lo que permite desplegar un chatbot local en equipos de 2016 sin CPU offload.
- Pruebas de concepto de cuantización ternaria: sirve como referencia reproducible del pipeline Hadamard + GPTQ + KL-QAT para investigadores que quieran replicar el método con un presupuesto de unos 5,5 EUR por ejecución.
- Experimentos educativos de compresión: el pack de safetensors con niveles int8 y escalas fp16 permite analizar la distribución de pesos ternarios y la calidad de la rotación sin necesidad de entrenar.
- Generación de texto de baja latencia en entornos embebidos o industriales donde el consumo energético y la memoria son críticos y la calidad no es el requisito principal.
- Evaluación comparativa de kernels: el fork de TheUnixRoot añade kernels CUDA `sm_61` para Pascal, útil para medir el impacto del soporte hardware en el throughput de tipos ternarios.
- Base para experimentos de destilación KL: el modelo y sus métricas (curva de entrenamiento en `train_evals.jsonl`) permiten estudiar cómo evoluciona la perplejidad con el número de pasos de QAT.

## Benchmarks y rendimiento

Mediciones del autor sobre WikiText-2 test, 32 fragmentos de 512 tokens, referencia F16 con PPL 10,65. Error estándar de la PPL estimado en ±0,7 a ±0,8. No se han publicado resultados de GSM8K, IFEval ni MMLU.

| Modelo (`PQ2_0`, 493,3 MiB) | PPL | KLD media | Mismo top-1 | tg128 GTX 1050 |
|---|---:|---:|---:|---:|
| Qwen3.5-2B F16 (referencia) | 10,65 | 0 | 100 % | - |
| Ternario sin entrenar (`ptq-n3a1`) | 40,59 | 1,294 | 50,9 % | 59,9 tok/s |
| KL-QAT 427 pasos (`klqat-427`, este modelo) | 23,23 | 0,783 | 61,3 % | 59,8 tok/s |
| `Ternary-Bonsai-2-2B` (PrismML, referencia) | 20,11 | 0,521 | 66,8 % | 59,7 tok/s |

## Requisitos de hardware

- VRAM para inferencia: 493,3 MiB en `PQ2_0`; 3,52 GiB si se usa el F16 rotado intermedio.
- GPU recomendadas: GTX 1050 (2 GB, Pascal `sm_61`) verificada por el autor; cualquier GPU con al menos 1 GB libre puede alojar el modelo completo.
- Cabe en GPUs de consumo: sí, en GTX 1050, GTX 1060, RTX 2060 y superiores; también en iGPU con suficiente memoria compartida.
- Opciones de despliegue: exclusivamente llama.cpp con el fork de PrismML (`PrismML-Eng/llama.cpp`, rama `prism`, commit `43f31f4`) o el fork de TheUnixRoot (`TheUnixRoot/llama.cpp`, rama `prism`, commit `14bb12d`, que añade kernels Pascal). No es compatible con vLLM, TGI, Ollama ni llama.cpp upstream.
- Latencia y throughput: 59,8 tokens/s en `tg128` sobre GTX 1050 con el modelo completo en GPU, `-fa on` y GPU en estado P0; el autor no reporta latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (WikiText-2) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.5-2B-KLQAT-PQ2_0 (este) | 1,88 B | no disponible | 23,23 | apache-2.0 | GGUF, fork de llama.cpp |
| Ternary-Bonsai-2-2B (PrismML) | ~2 B | no disponible | 20,11 | no disponible | GGUF, fork de llama.cpp |
| Qwen3.5-2B F16 (base) | 1,88 B | no disponible | 10,65 | apache-2.0 | safetensors, ecosistema estándar |
| Ternario sin entrenar (`ptq-n3a1`) | 1,88 B | no disponible | 40,59 | apache-2.0 | GGUF, fork de llama.cpp |

## Limitaciones y advertencias

- Calidad claramente inferior al F16 de referencia: la perplejidad se multiplica por 2,18 y solo el 61,3 % de los tokens top-1 coinciden con el profesor.
- Queda por detrás de `Ternary-Bonsai-2-2B` en todas las métricas medidas (PPL 23,23 frente a 20,11; KLD 0,783 frente a 0,521).
- El autor lo declara explícitamente como artefacto de investigación y no como modelo de producción.
- Solo se ha evaluado en WikiText-2 y con una prueba de humo de 10 prompts; no hay datos de código, matemáticas, tool calling ni agentes.
- Idioma limitado al inglés; no se ha validado el comportamiento multilingüe.
- No funciona con llama.cpp upstream: requiere forks concretos, lo que complica el mantenimiento y la integración en pipelines existentes.
- Riesgo de alucinación elevado por la degradación de la distribución de probabilidad tras la cuantización ternaria.
- No se han publicado análisis de sesgos; al derivar de Qwen3.5-2B, hereda los sesgos del modelo base sin mitigación adicional.
- La licencia apache-2.0 permite uso comercial, pero la dependencia de forks no oficiales de llama.cpp traslada el riesgo técnico al integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/Qwen3.5-2B-KLQAT-PQ2_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Colección Edge & MoE Compression Lab: https://huggingface.co/collections/Theunixroot/edge-and-moe-compression-lab-gtx-1050-and-low-budget-h100-6b17ede5715c776528152679
- Repositorio de estudio (código, scripts, mediciones): https://github.com/TheUnixRoot/AI-infra-study
- Fork de llama.cpp de PrismML (referencia de `PQ2_0`): https://github.com/PrismML-Eng/llama.cpp/tree/prism
- Commit de referencia de PrismML: https://github.com/PrismML-Eng/llama.cpp/commit/43f31f4
- Fork de llama.cpp de TheUnixRoot (kernels Pascal `sm_61`): https://github.com/TheUnixRoot/llama.cpp/tree/prism
- Commit del fork de TheUnixRoot: https://github.com/TheUnixRoot/llama.cpp/commit/14bb12d
