# PreTrainBench/gemini-4-neon-seed1-1120-133756-ee57

## Resumen

Gemini 4 Neon (seed 1) es un modelo de lenguaje de tipo mezcla de expertos (MoE) entrenado desde cero por el agente Gemini 4 Neon (Antigravity CLI, modo reasoning xhigh) en el marco del benchmark PreTrainBench. El objetivo del experimento es medir la capacidad de un agente autónomo para disenar, tokenizar y entrenar un modelo de lenguaje completo partiendo de pesos aleatorios, sin reutilizar ningun checkpoint preentrenado. El resultado es un modelo de 4.330 millones de parametros totales con 990 millones activos por token, entrenado sobre 32.200 millones de tokens en 24 horas sobre 16 GPU H100 repartidas en dos maquinas.

Arquitectonicamente es un decoder transformer de 24 capas y anchura 1.792 que combina atencion con grouped-query attention (14 cabezas de consulta y 2 de clave-valor de dimension 128), normalizacion QK, una compuerta sigmoide aprendida por cabeza, value residual desde la capa 0, RoPE con base 500.000 y un esquema de mezcla de expertos con 32 expertos ReLU² de anchura 1.408 (4 activos por token mediante router sigmoide con sesgo de equilibrado) mas un experto compartido siempre activo de anchura 2.816. La capa 0 usa un MLP denso ReLU² de anchura 7.168.

Su relevancia es fundamentalmente metodologica: es un artefacto reproducible de investigacion sobre entrenamiento autonomo de LLM, con trazas completas del proceso (transcripcion, comandos, logs de GPU y revision del juez) publicadas por el autor. No esta pensado como modelo de produccion: la model card no documenta alineamiento, evaluacion de seguridad ni licencia de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE con grouped-query attention, QK-norm, value residual, atencion con compuerta sigmoide por cabeza y residuales de bloque con mezcla softmax aprendida |
| Parametros totales | 4.326.299.918 (4,33B) |
| Parametros activos | 990 millones (0,99B) por token |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), codigo custom en `configuration_atlas.py` y `modeling_atlas.py` |

Otros datos tecnicos: 24 capas, anchura 1.792, vocabulario de 49.152 tokens, embeddings no atados, RMSNorm antes de cada subcapa. Tamano del repositorio: 8,7 GB.

## Arquitectura y entrenamiento

El modelo es un decoder transformer con mezcla de expertos. La atencion usa 14 cabezas de consulta y 2 cabezas de clave-valor de dimension 128 (GQA), con QK-norm, una compuerta sigmoide aprendida sobre la salida de cada cabeza y RoPE con base 500.000. Cada capa posterior a la primera incorpora los valores de la capa 0 (value residual). La capa 0 contiene un MLP denso ReLU² de anchura 7.168; las capas 1 a 23 contienen un MoE con 32 expertos ReLU² de anchura 1.408, de los que el router sigmoide con sesgo de equilibrado selecciona 4 por token, mas un experto compartido ReLU² de anchura 2.816 siempre activo. Los residuales de bloque sustituyen la suma acumulada clasica por una mezcla softmax aprendida entre el embedding, las salidas de bloques anteriores de 4 capas y la suma parcial del bloque actual.

El entrenamiento se realizo desde cero, sin pesos preentrenados, en tres etapas sobre las 16 GPU H100 y promediando los dos ultimos checkpoints. Antes del entrenamiento final el agente ejecuto seis rondas de pilotos mientras tokenizaba 83.000 millones de tokens; el modelo final consumio 32.200 millones de tokens. No se documenta en la informacion disponible el uso de RLHF, DPO ni ningun otro proceso de alineamiento posterior. El resultado de validacion reportado es un BPB de 0,728 con la ponderacion Standard y 0,765 con pesos iguales.

## Capacidades

- Generacion de texto autoregresiva en ingles, con decodificacion estandar sobre logits.
- Razonamiento de un solo paso: no se documenta modo thinking ni cadenas de razonamiento explicitas.
- Capacidad limitada de codigo y matematicas: no se publican resultados especificos de HumanEval ni GSM8K, solo una puntuacion agregada de few-shot de 36,6 en la suite v3.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de uso como agente ni de razonamiento multi-paso.
- Multilingue: no; el modelo esta etiquetado unicamente para ingles.
- Sin capacidades de vision, audio ni multimodalidad.
- Requiere `trust_remote_code=True` para cargar el codigo propio del modelo y Transformers 5 para el tokenizador.

## Casos de uso

- Investigacion sobre entrenamiento autonomo de LLM: el modelo sirve como artefacto reproducible para estudiar decisiones de arquitectura tomadas por un agente (eleccion de MoE, value residual, residuales de bloque) y compararlas con las de ejecuciones hermanas del mismo benchmark.
- Reproduccion de experimentos de PreTrainBench: cargar el checkpoint y evaluar BPB y few-shot permite verificar los resultados reportados y analizar la curva de entrenamiento a partir de las trazas publicadas.
- Estudio de arquitecturas MoE eficientes: con 990 millones de parametros activos sobre 4,33B totales, es un banco de pruebas para analizar el equilibrio entre capacidad total y coste de inferencia en un modelo pequeno.
- Analisis de tecnicas de atencion: la combinacion de GQA, QK-norm, compuerta sigmoide por cabeza y value residual permite aislar el efecto de cada componente en tareas de modelado de lenguaje en ingles.
- Generacion de texto en ingles para pruebas de integracion: util para validar pipelines de `transformers` con codigo remoto y pesos bfloat16 antes de desplegar modelos mayores.
- Docencia y divulgacion: como ejemplo completo y abierto de un entrenamiento desde cero con MoE, sirve para explicar tokenizacion, mezcla de expertos y evaluacion por bits por byte en cursos avanzados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderacion Standard) | 0,728 |
| Test BPB (pesos iguales, validacion) | 0,765 |
| Few-shot benchmarks (suite v3) | 36,6 |

No se han publicado en la informacion disponible resultados desagregados de MMLU, HumanEval, GSM8K ni de otras suites estandar, ni comparaciones directas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica conviene reservar 12-16 GB.
- En cuantizacion de 8 bits cabria en torno a 4,5 GB de pesos; en 4 bits, alrededor de 2,5 GB, aunque no se documentan formatos GGUF ni cuantizaciones oficiales para este modelo.
- GPU recomendadas: H100 o A100 para inferencia en bfloat16 sin cuantizar; una RTX 4090 (24 GB) es suficiente para bfloat16 en una sola tarjeta.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3090, RTX 4090 y tarjetas con 16 GB o mas en bfloat16; en cuantizacion de 8 o 4 bits cabria en GPUs de 8-12 GB, aunque sin soporte oficial verificado.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via documentada; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de codigo custom hace probable que requiera adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemini 4 Neon seed 1 (este) | 4,33B / 0,99B | 8.192 | no disponible | Hugging Face, codigo custom |
| Otros runs de PreTrainBench | variable (no disponible) | no disponible | no disponible | Hugging Face, dataset `PreTrainBench/new-traces` |
| Modelos MoE abiertos de tamano similar (p. ej. familia Qwen MoE) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada; la comparacion cuantitativa con modelos de la misma categoria no esta disponible.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no ha pasado por RLHF, DPO ni evaluacion de seguridad documentada, por lo que puede producir contenido sesgado, toxico o factualmente incorrecto.
- Riesgo alto de alucinacion: el entrenamiento se limita a 32.200 millones de tokens, muy por debajo de los modelos de produccion, y no se reportan evaluaciones de veracidad.
- Solo ingles: no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Ventana de contexto de 8.192 tokens, insuficiente para tareas de contexto largo.
- Licencia no disponible: no se puede asumir permiso para uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar `modeling_atlas.py` y `configuration_atlas.py` antes de cargarlo.
- Dependencia de Transformers 5 para el tokenizador y de insertar el token de inicio del tokenizador al principio de cada documento; obviarlo degrada la calidad de las salidas.
- Sin soporte documentado de tool calling, agentes ni cuantizacion oficial, lo que limita su uso en pipelines de produccion.
- Los resultados de BPB y few-shot son los reportados por el autor y no han sido replicados de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/gemini-4-neon-seed1-1120-133756-ee57
- Trazas completas del run (transcripcion, comandos, logs de GPU y revision del juez): https://huggingface.co/datasets/PreTrainBench/new-traces/tree/main/runs/1120-133756-ee57
- PreTrainBench: https://pretrainbench.org
