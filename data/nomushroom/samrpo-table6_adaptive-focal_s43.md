# noMushroom/samrpo-table6_adaptive-focal_s43

## Resumen

samrpo-table6_adaptive-focal_s43 es un checkpoint experimental de ajuste fino por refuerzo (RL) sobre el modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicado por el usuario noMushroom. Forma parte de los experimentos SA-MRPO (multi-reward reinforcement learning) orientados a razonamiento matematico, y corresponde a la configuracion "Focal Reward" con semilla 43 y un esquema de recompensa adaptativo que combina correccion y una penalizacion cuadratica de longitud con ventana (L_min, L_max) = (1024, 2048) tokens.

El modelo conserva la arquitectura Qwen2 del modelo base (transformer decoder-only denso de aproximadamente 7.615 millones de parametros) y se entrenó durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un limite de respuesta de 4096 tokens. Su relevancia es fundamentalmente de investigacion: sirve como punto de comparacion reproducible en la tabla 6 y figuras 2-3 del estudio SA-MRPO, no como un modelo de produccion pulido.

La licencia es MIT, heredada del modelo base, y los pesos se distribuyen en formato safetensors en float32. No hay informacion publicada sobre idiomas soportados ni sobre cuantizaciones oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 7.615.616.512 (aprox. 7,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (limite de respuesta en entrenamiento: 4096 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint DeepSeek-R1-Distill-Qwen-7B, que a su vez es un destilado de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen2 (transformer decoder-only denso con atencion por ventana deslizante y RoPE). No se introducen cambios arquitectonicos respecto al base; el trabajo se centra en el procedimiento de RL.

El entrenamiento emplea SA-MRPO con recompensa focal: una recompensa de correccion combinada con una recompensa cuadratica de longitud definida en la ventana (L_min, L_max) = (1024, 2048) tokens, de modo que las respuestas dentro de esa franja reciben la mejor senal y las que se alejan se penalizan de forma cuadratica. Se realizo una epoca (149 pasos) sobre DeepScaleR-Preview con 4 respuestas por prompt, 256 prompts por paso, learning rate 1e-6 y limite de generacion de 4096 tokens. No se menciona el uso de RLHF/DPO adicional, ni datos de composicion del dataset mas alla del nombre DeepScaleR-Preview.

## Capacidades

- Generacion de texto y razonamiento matematico en modo de cadena de pensamiento (el modelo base usa etiquetas think internas).
- Resolucion de problemas de competicion y matematicas formales (AIME, AMC, MATH, Minerva segun la evaluacion del autor).
- Generacion de codigo y matematicas basicas heredadas del modelo base Qwen2 destilado.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modelo base tiene capacidad de razonamiento, pero no se ha evaluado en tareas de agente.
- Capacidades multilingues: no disponibles; el autor no declara idiomas soportados.
- Modo de razonamiento extendido con control de longitud mediante la recompensa adaptativa de entrenamiento.

## Casos de uso

- Evaluacion academica de metodos de RL: el checkpoint sirve para reproducir los resultados de la tabla 6 y figuras 2-3 del estudio SA-MRPO, comparando la recompensa focal adaptativa frente a otras variantes de recompensa.
- Investigacion sobre control de longitud en razonamiento: el esquema de recompensa cuadratica en (1024, 2048) tokens permite estudiar el compromiso entre precision y verbosidad en modelos de razonamiento.
- Generacion de soluciones matematicas paso a paso en entornos de investigacion: util para prototipar pipelines de evaluacion con benchmarks como MATH500, AIME24 o AMC23.
- Base para experimentos de destilacion o ajuste adicional: al ser un checkpoint MIT de 7,6 B, se puede partir de el para nuevos ciclos de RL o SFT en dominios matematicos.
- Analisis comparativo de decodificacion codiciosa: el autor publica evaluaciones con greedy decoding y limite de 4096 tokens, lo que facilita comparaciones controladas con otros checkpoints.
- Docencia y formacion en tecnicas de RL multi-recompensa: el modelo y su configuracion (`samrpo/configs/table6_adaptive.yaml`) son un ejemplo reproducible de un pipeline SA-MRPO completo.

## Benchmarks y rendimiento

Evaluacion externa publicada por el autor con decodificacion greedy y limite de 4096 tokens:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 23,33 | 725 |
| AMC23 | 83 | 51,81 | 661 |
| MATH500 | 500 | 71,60 | 458 |
| Minerva | 272 | 26,10 | 463 |
| Promedio | | 43,21 | 576 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 30,5 GB, por lo que se requiere al menos ~32 GB de VRAM para cargar el modelo completo en precision nativa. En bfloat16 o float16 el modelo ocuparia ~15,2 GB; en cuantizacion de 8 bits ~7,6 GB; en 4 bits ~3,8 GB (estimaciones calculadas a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40GB/80GB, H100, L40S o similar para carga en float32; RTX 4090 (24 GB) es viable solo con cuantizacion en 8 o 4 bits.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizacion; en float32 no cabe en ninguna GPU de consumo.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles. No se menciona soporte de llama.cpp, Ollama o vLLM en la informacion disponible, aunque al ser Qwen2 es probable que existan conversiones comunitarias.
- Latencia y throughput: no disponibles. La evaluacion del autor usa `--tp` con 4 GPU por defecto, lo que sugiere despliegue multi-GPU para evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| samrpo-table6_adaptive-focal_s43 | 7,6 B | no disponible | MIT | Checkpoint RL experimental sobre DeepSeek-R1-Distill-Qwen-7B; promedio 43,21% en AIME24/AMC23/MATH500/Minerva |
| DeepSeek-R1-Distill-Qwen-7B (modelo base) | 7,6 B | 128K (segun model card del base) | MIT | Destilado de razonamiento de DeepSeek-R1; referencia directa del checkpoint |
| Qwen2.5-Math-7B | 7,6 B | 4K-32K segun variante | Apache 2.0 | Modelo matematico de Qwen; no disponible en la informacion proporcionada para comparar metricas |
| DeepSeek-R1-Distill-Llama-8B | 8 B | 128K (segun model card del base) | MIT | Alternativa de 8 B con razonamiento destilado; no disponible para comparar metricas |

No se dispone de resultados comparativos directos entre este checkpoint y los modelos alternativos en la informacion proporcionada, salvo la referencia implicita al modelo base.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigacion (semilla 43 de una tabla de ablaciones); no esta pensado como modelo de produccion ni ha pasado filtros de seguridad.
- Riesgo de alucinacion en razonamiento matematico: la precision en AIME24 (23,33%) y Minerva (26,10%) es baja, por lo que no es fiable en problemas de alta dificultad.
- El entrenamiento limita las respuestas a 4096 tokens; respuestas mas largas no estan cubiertas por el procedimiento de RL y pueden degradar.
- No hay informacion publicada sobre idiomas soportados, sesgos ni evaluaciones de seguridad.
- Licencia MIT permite uso comercial, pero el modelo hereda las limitaciones y posibles sesgos del base DeepSeek-R1-Distill-Qwen-7B, cuyas condiciones de uso tambien son MIT.
- El repositorio ocupa 30,5 GB por almacenar los pesos en float32; el despliegue en produccion requeriria conversion a bfloat16 o cuantizacion, no oficialmente soportada en la model card.
- No se documenta soporte de tool calling, agentes ni vision; no debe asumirse su disponibilidad sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-focal_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
