# PreTrainBench/gemini-4-neon-seed1-1120-133756-ee57

## Resumen

Gemini 4 Neon (seed 1) es un modelo de lenguaje de 4.330 millones de parametros totales entrenado desde cero por el agente autonomo Gemini 4 Neon en el marco del benchmark PreTrainBench. El objetivo del experimento es medir la capacidad de un agente de IA para disenar, tokenizar y entrenar un modelo de lenguaje completo sin pesos preentrenados, partiendo unicamente de un presupuesto fijo de computo. El resultado es un transformer decoder con mezcla de expertos (MoE) que activa aproximadamente 0,99B de parametros por token.

El modelo se entreno en 24 horas sobre 16 GPU H100 repartidas en dos maquinas, consumiendo 32.200 millones de tokens tras una fase previa de tokenizacion de 83.000 millones de tokens. La arquitectura incorpora varias innovaciones poco habituales en modelos de este tamano: atencion con grouped-query attention y QK-norm, compuerta sigmoide aprendida por cabeza de atencion, residuales de valor entre capas, residuales de atencion por bloques y un router sigmoide con sesgo de equilibrado para los expertos.

Es relevante ahora porque documenta de forma reproducible (traza publica del agente, pagina de la ejecucion) como un agente puede producir un modelo funcional de 4,3B con contexto de 8.192 tokens y un resultado de 0,728 BPB en el conjunto de validacion estandar. No obstante, se trata de un artefacto de investigacion: la model card no declara licencia, el modelo solo soporta ingles y no se publican resultados de benchmarks estandar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE con grouped-query attention, QK-norm, residuales de valor y residuales de atencion por bloques |
| Parametros totales | 4.326.299.918 (4,33B) |
| Parametros activos | 0,99B por token |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), con codigo propio en `configuration_atlas.py` y `modeling_atlas.py` |

## Arquitectura y entrenamiento

El modelo es un decoder MoE de 24 capas y anchura 1.792. La capa 0 contiene un MLP denso con activacion ReLU² de 7.168 unidades; las capas 1 a 23 sustituyen el MLP por una mezcla de 32 expertos ReLU² de 1.408 unidades, de los que el router sigmoide (con sesgo de equilibrado de carga) selecciona 4 por token, mas un experto compartido siempre activo de 2.816 unidades. La atencion usa 14 cabezas de consulta y 2 cabezas clave-valor de dimension 128, con QK-norm, RoPE con base 500.000 y una compuerta sigmoide aprendida sobre la salida de cada cabeza. Cada capa posterior a la primera mezcla los valores de la capa 0 (value residual), y los residuales de atencion por bloques sustituyen la suma acumulada clasica por una mezcla softmax aprendida entre el embedding, las salidas de bloques de 4 capas anteriores y la suma parcial del bloque actual. Se aplica RMSNorm antes de cada subcapa y los embeddings de entrada y salida no estan atados. El vocabulario es de 49.152 tokens.

El entrenamiento partio de cero, sin pesos preentrenados. El agente ejecuto seis oleadas de pilotos mientras tokenizaba 83.000 millones de tokens, y despues entreno el MoE de 4,3B en tres etapas sobre las 16 H100, promediando los pesos de las dos ultimas. En total se consumieron 32.200 millones de tokens en 24 horas de computo. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en ingles, con soporte de prompt de continuacion y token de inicio de documento.
- Razonamiento basico y modelado de lenguaje general derivado del entrenamiento from-scratch sobre 32,2B tokens.
- Capacidad multilingue limitada: solo se declara ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento explicito (thinking mode), vision ni audio.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla de la generacion de texto.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags).

## Casos de uso

- Investigacion sobre entrenamiento autonomo de LLM: el modelo sirve como referencia reproducible para estudiar que arquitecturas y decisiones toma un agente bajo un presupuesto fijo de 16 H100 durante 24 horas, comparando ejecuciones del mismo benchmark.
- Experimentos de arquitectura MoE a pequena escala: con 4,33B totales y 0,99B activos, permite validar variantes como residuales de atencion por bloques o compuertas sigmoides por cabeza en un entorno controlado y con pesos publicos.
- Generacion de texto en ingles para tareas de continuacion y completado: el modelo puede usarse para autocompletar documentos o generar parrafos de forma local, aunque su calidad esta acotada por los 32,2B tokens de entrenamiento.
- Evaluacion de tecnicas de tokenizacion: el agente tokenizo 83.000 millones de tokens antes de entrenar, por lo que el modelo y su tokenizer son utiles para analizar el impacto de decisiones de tokenizacion en el resultado final.
- Reproduccion de resultados de PreTrainBench: al estar publicada la traza completa del agente y la pagina de la ejecucion, el modelo permite replicar el analisis del run `1120-133756-ee57` y compararlo con otras semillas.
- Docencia y divulgacion: como ejemplo didactico de un transformer MoE moderno con codigo propio (`modeling_atlas.py`) y pesos abiertos, sirve para explicar GQA, QK-norm, routing sigmoide y residuales de valor con un modelo manejable.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderacion estandar) | 0,728 |
| Test BPB (pesos iguales, validacion) | 0,765 |
| Few-shot benchmarks v3 | 36,6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son las reportadas por el autor en la model card y corresponden a las metricas propias de PreTrainBench.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB.
- En cuantizacion de 8 bits cabria en torno a 4,5 GB de pesos; en 4 bits, alrededor de 2,5 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: H100 o A100 para inferencia en bfloat16 sin cuantizar; una RTX 4090 (24 GB) es suficiente para bfloat16 y para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas con 16 GB o mas en bfloat16; en 8 GB solo con cuantizacion agresiva.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere Transformers 5 para el tokenizer); no se documenta soporte oficial de vLLM, llama.cpp, Ollama o TGI, y la presencia de codigo propio dificulta su integracion en esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Gemini 4 Neon seed 1 | 4,33B | 0,99B | 8.192 | no disponible | Entrenado from-scratch por un agente en 24 h sobre 16 H100 |
| Qwen2.5-3B | 3,1B | denso | 32.768 | Apache 2.0 | Modelo denso con contexto mucho mayor y benchmarks publicos |
| Phi-3-mini | 3,8B | denso | 4.096 (128K en variante) | MIT | Entrenado con datos filtrados de alta calidad |
| OLMo-7B | 6,9B | denso | 2.048 | Apache 2.0 | Modelo totalmente abierto con datos y recetas publicas |

La comparacion es orientativa: los modelos alternativos son densos, con licencias claras y resultados de benchmarks publicados, mientras que Gemini 4 Neon es un artefacto de investigacion sin licencia declarada ni evaluaciones estandar. No se dispone de datos para comparar rendimiento en tareas como MMLU o HumanEval.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara capacidad multilingue.
- Contexto limitado a 8.192 tokens, inferior al de modelos contemporaneos de tamano similar.
- Entrenado con solo 32,2B tokens, muy por debajo de los billones usados en modelos de produccion, lo que limita su conocimiento factual y aumenta el riesgo de alucinacion.
- No se publican resultados de benchmarks estandar, por lo que su calidad real en tareas practicas es dificil de evaluar.
- La licencia no esta disponible: no se puede asumir uso comercial permitido.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar `modeling_atlas.py` y `configuration_atlas.py` antes de usarlo en produccion.
- El tokenizer necesita Transformers 5 y exige anteponer el token de inicio a cada documento.
- Es un artefacto de un benchmark de agentes, no un modelo optimizado para despliegue; no se documentan sesgos especificos ni evaluaciones de seguridad.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para pipelines de agentes complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/gemini-4-neon-seed1-1120-133756-ee57
- Pagina de la ejecucion: https://pretrainbench.org/run/1120-133756-ee57
- Benchmark PreTrainBench: https://pretrainbench.org
- Traza del agente: https://huggingface.co/datasets/PreTrainBench/traces
