# PreTrainBench/gpt-6.3-astra-seed2

## Resumen

GPT-6.3 Astra (seed 2) es un modelo de lenguaje de tipo mixture-of-experts (MoE) disperso de 5,81 mil millones de parametros totales, de los cuales 1,31 mil millones se activan por token, entrenado desde cero por un agente llamado GPT-6.3 Astra (Codex, reasoning max) en el marco del benchmark PreTrainBench. El entrenamiento se realizo en una configuracion fija de 16 GPU H100 (dos maquinas de 8 H100) durante 22,7 horas, procesando 59,1 mil millones de tokens y sin usar pesos preentrenados. El modelo emplea una arquitectura decoder-only con 28 capas, anchura de 2.048, atencion multi-cabeza con QK-norm y RoPE parcial, y capas feed-forward con activacion squared-ReLU.

El modelo es relevante como caso de estudio de automatizacion del diseno y entrenamiento de arquitecturas: un agente selecciono la arquitectura MoE tras comparar ocho pilotos pequenos y seis comparaciones mayores en media hora, y gestiono el entrenamiento completo con recuperaciones de checkpoint. Su contexto es de 8.192 tokens, su vocabulario de 65.536 tokens y esta orientado exclusivamente al ingles. Se distribuye con codigo propio (`RiverForCausalLM`) que requiere `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts disperso decoder-only, 28 capas, anchura 2.048, atencion multi-cabeza (16 cabezas de 128, 16 cabezas KV), QK-norm sin ganancias aprendidas, RoPE base 10.000 en la mitad de dimensiones por cabeza, squared-ReLU, RMSNorm sin ganancias (eps 1e-6) |
| Parametros totales | 5.805.760.908 (5,81B) |
| Parametros activos | 1,31B por token (24 capas MoE con 16 expertos de 3.072, top-2 enrutados; primeras 4 capas FFN densas de 6.144) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16 y float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (bfloat16 y float32), con archivos de codigo `configuration_river.py` y `modeling_river.py` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con mezcla de expertos dispersa. Las primeras 4 capas feed-forward son densas (anchura 6.144) y las 24 restantes contienen 16 expertos de 3.072 cada una, con un router que selecciona 2 expertos por token mediante puntuaciones sigmoideas mas un sesgo de equilibrio de carga; los dos pesos se escalan para sumar 1,5. La atencion usa 16 cabezas de 128 dimensiones y 16 cabezas key-value, con QK-norm sin ganancias aprendidas y escalado de puntuaciones por 1,4 sobre la raiz cuadrada de 128. RoPE se aplica con base 10.000 sobre la mitad de las dimensiones de cada cabeza. No hay sesgos ni dropout. Existe una segunda tabla de embeddings de token, compartida por todas las capas, que se suma a los valores de atencion mediante una compuerta aprendida por cabeza; los embeddings de entrada, de valor y la cabeza de salida no comparten pesos.

El entrenamiento se realizo desde cero sobre 59,1 mil millones de tokens en 22,7 horas con 16 GPU H100. A partir del paso 15.020, las capas de expertos de los bloques 4 a 9 se reubican como segundas ramas feed-forward despues de los bloques 18 a 23, dejando los bloques 4 a 9 solo con atencion. En entrenamiento se uso atencion de longitud variable de FlashAttention-3 para mantener cada documento aislado. El agente realizo ocho pilotos pequenos y seis comparaciones mayores en media hora, volvio a checkpoints anteriores tres veces por problemas de enrutamiento o perdida, y entrego una media movil de sus ultimos pesos. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de 8.192 tokens.
- Razonamiento y respuesta a preguntas few-shot (puntuacion de 37,6 en el benchmark v3 de PreTrainBench).
- Modelado de lenguaje con perplejidad medida en bits por byte (BPB) de 0,712 en la ponderacion estandar y 0,754 con pesos iguales en validacion.
- Capacidad de enrutamiento disperso por token (top-2 de 16 expertos) para reducir el coste computacional por token.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Investigacion sobre automatizacion del diseno de arquitecturas: el modelo y su traza asociada sirven para estudiar como un agente elige y entrena una arquitectura MoE desde cero bajo restricciones fijas de computo, comparando decisiones de enrutamiento y recuperacion de checkpoints.
- Evaluacion de tecnicas de enrutamiento MoE: las capas con 16 expertos y top-2, con sesgo de equilibrio de carga, permiten analizar el impacto de politicas de enrutamiento en la perdida y en la utilizacion de expertos.
- Experimentos de reordenacion de capas: la reubicacion de expertos de los bloques 4 a 9 tras los bloques 18 a 23 a partir del paso 15.020 ofrece un caso concreto para estudiar el efecto de mover ramas feed-forward en modelos decoder-only.
- Benchmarking de modelos entrenados desde cero: con 59,1B tokens y 16 H100 durante 22,7 horas, sirve como linea base reproducible para comparar recetas de entrenamiento a escala media.
- Estudio de embeddings de valor compartidos: la segunda tabla de embeddings sumada a los valores de atencion mediante compuerta por cabeza es un mecanismo poco comun que puede evaluarse en tareas de modelado de lenguaje.
- Docencia y prototipado en modelado de lenguaje: al publicarse codigo propio (`RiverForCausalLM`) y pesos en bfloat16/float32, permite inspeccionar una implementacion MoE completa con atencion QK-norm y RoPE parcial.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Test BPB (ponderacion estandar) | 0,712 |
| Test BPB (pesos iguales, validacion) | 0,754 |
| Few-shot benchmarks (v3) | 37,6 |
| Tokens entrenados | 59,1B |
| Parametros totales / activos | 5,81B / 1,31B por token |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,81B parametros totales, en bfloat16 los pesos ocupan aproximadamente 11,6 GB, y en float32 aproximadamente 23,2 GB, a lo que hay que sumar la cache KV para 8.192 tokens de contexto.
- GPU recomendadas: el entrenamiento se realizo en 16 H100; para inferencia se requiere al menos una GPU con memoria suficiente para los pesos mas la cache KV (por ejemplo, A100 40/80 GB o H100).
- Cabe en GPU de consumo: no disponible; con pesos en bfloat16 (~11,6 GB) podria caber en GPU de 16 GB o mas solo si la implementacion y la cache KV lo permiten, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unica via documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo es un MoE de 5,81B parametros totales y 1,31B activos con contexto de 8.192 tokens y licencia no disponible; no se han encontrado alternativas documentadas en la busqueda.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Contexto limitado a 8.192 tokens, inferior a modelos actuales con ventanas de 32K o mayores.
- Entrenado con 59,1B tokens, un volumen moderado para 5,81B parametros, lo que puede limitar el rendimiento en tareas complejas.
- Riesgo de alucinacion no evaluado; no se publican benchmarks estandar de razonamiento, codigo o matematicas.
- Requiere `trust_remote_code=True` y ejecutar codigo propio del repositorio (`configuration_river.py`, `modeling_river.py`), lo que implica riesgos de seguridad en produccion.
- El modelo proviene de un experimento automatizado con recuperaciones de checkpoint por fallos de enrutamiento o perdida; la estabilidad del enrutamiento en produccion no esta documentada.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para flujos agenticos sin evaluacion previa.
- El tokenizador requiere anteponer el token de inicio a cada documento.

## Enlaces

- Hugging Face: https://huggingface.co/PreTrainBench/gpt-6.3-astra-seed2
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Pagina del run: https://pretrainbench.org/run/1213-155205-8c42
- PreTrainBench: https://pretrainbench.org
