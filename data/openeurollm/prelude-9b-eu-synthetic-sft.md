# openeurollm/Prelude-9B-EU-Synthetic-SFT

## Resumen

Prelude 9B EU Synthetic SFT es una colección de 18 checkpoints de ajuste supervisado (SFT) construidos sobre un modelo base de 9.000 millones de parámetros denominado Prelude, desarrollado por el colectivo openeurollm. El objetivo del experimento es medir el efecto de mezclar datos de instrucciones en inglés con datos multilingües europeos (sintéticos, traducidos o reales) durante el ajuste fino, comparando cada configuración contra una línea base entrenada solo en inglés. El modelo parte del checkpoint `prelude-anneal300b-256k-rope20m-cont`, usa la arquitectura Qwen3ForCausalLM y un tokenizador de 256.000 entradas derivado de Qwen3.

La relevancia de esta ficha reside en su carácter metodológico: no es un modelo final orientado a producción, sino un conjunto de ablaciones controladas sobre cómo afecta la composición del dataset de SFT al rendimiento multilingüe. Cubre 35 lenguas europeas (incluidas las peninsulares catalán, euskera, gallego y español) y entrena con 1.936.222 ejemplos por mezcla durante dos épocas, con secuencias empaquetadas de hasta 32.768 tokens.

El nombre "Prelude" hace referencia al modelo base previo al ajuste, y "256k" al tamaño del vocabulario. El repositorio ocupa 327,4 GB e incluye pesos, tokenizador, plantilla de chat, configuración y registros de experimento por rama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, Qwen3ForCausalLM |
| Parametros totales | 9B (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en entrenamiento (empaquetado); contexto nativo del base no confirmado |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos en bfloat16) |
| Idiomas soportados | 35 lenguas europeas: en, bg, bs, ca, cs, da, de, el, es, et, eu, fi, fr, ga, gl, hr, hu, is, it, ka, lt, lv, mk, mt, nl, no, pl, pt, ro, sk, sl, sq, sr, sv, tr, uk |
| Licencia | no disponible |
| Formato de pesos | safetensors (via transformers, bfloat16) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3ForCausalLM, un transformer causal decoder-only con atención estándar. El checkpoint base `prelude-anneal300b-256k-rope20m-cont` sugiere un proceso de annealing sobre 300.000 millones de tokens con un tokenizador de 256.000 entradas (el de Qwen3) y RoPE extendido a 20 millones, lo que apunta a una ventana de contexto nativa amplia. El ajuste SFT se realizó con TRL y DeepSpeed ZeRO-2 durante dos épocas, en bfloat16, con secuencias empaquetadas de hasta 32.768 tokens, batch efectivo de 32, learning rate 8e-5 y semilla 42. Los checkpoints se exportaron con Transformers 5.19.0.

El núcleo del experimento es la comparación de 18 mezclas de datos. Cada mezcla contiene 1.936.222 ejemplos, con proporciones de inglés del 100 %, 75 % o 50 %, y el resto repartido entre conjuntos multilingües: EU12 sintético, EU35 sintético, EU12 traducido o EU12 real. Las fuentes de datos en inglés son Dolci y Excellent Instruct. Los ejemplos multilingües se reparten de forma aproximadamente equitativa entre las lenguas seleccionadas. No se documenta en la información disponible si hubo RLHF, DPO o etapas de preferencia posteriores al SFT.

## Capacidades

- Generación de texto conversacional multi-turno mediante plantilla de chat incluida en cada rama.
- Instrucciones y seguimiento de tareas en 35 lenguas europeas, con especial énfasis en las 12 lenguas del conjunto EU12 (checo, alemán, griego, español, finés, francés, italiano, neerlandés, polaco, rumano, sueco y ucraniano).
- Razonamiento general y respuesta a preguntas derivados del ajuste SFT sobre Dolci y Excellent Instruct.
- Capacidad multilingüe evaluable por rama: cada checkpoint permite medir el equilibrio entre rendimiento en inglés y en lenguas europeas.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido con etiquetas think en la información disponible.
- No se documenta una longitud de contexto de inferencia distinta de la usada en entrenamiento.

## Casos de uso

- Investigación sobre mezcla de datos multilingües: comparar las 18 ramas para aislar el efecto de la proporción de inglés (100 %, 75 %, 50 %) y del tipo de dato europeo (sintético, traducido, real) sobre el rendimiento por lengua.
- Evaluación de transferencia entre lenguas: usar las ramas EU12 y EU35 para medir si el ajuste con datos sintéticos en lenguas de bajos recursos (euskera, gallego, irlandés, maltés) degrada o mejora el inglés.
- Generación de texto en lenguas europeas de nicho: desplegar una rama EU35 para asistentes de redacción en euskera, catalán o gallego, donde los modelos comerciales suelen tener cobertura limitada.
- Atención al cliente multilingüe en la UE: usar una rama con 50 % de inglés y 50 % de datos EU12 para conversaciones multi-turno con contexto de hasta 32.768 tokens, adecuado para hilos largos de soporte.
- Base para ajuste posterior específico de dominio: partir de una rama con buen equilibrio inglés/lengua objetivo y aplicar SFT adicional sobre datos propios (legal, sanitario, administración pública).
- Reproducción de experimentos académicos: el repositorio incluye `experiments.json` y `experiment.json` por rama con ajustes y recuentos de tokens, lo que facilita replicar el pipeline con TRL y DeepSpeed ZeRO-2.
- Estudio de sesgos en datos sintéticos: comparar las ramas sintéticas frente a las traducidas y reales para detectar artefactos introducidos por la traducción automática o la generación sintética.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 18-20 GB solo para pesos de un modelo de 9B, más overhead de activaciones y caché KV; con contexto de 32.768 tokens la caché KV puede añadir varios GB según el número de cabezas.
- Cuantización: el repositorio no publica versiones GGUF, AWQ ni GPTQ; para reducir VRAM habría que convertir los pesos a 8 o 4 bits con herramientas externas (llama.cpp, bitsandbytes, AutoAWQ).
- GPU recomendadas: A100 40 GB u 80 GB, H100 80 GB para inferencia en bfloat16 con contexto largo; en consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 ajustadamente, y RTX 3090/4080 con cuantización a 8 bits.
- Despliegue: transformers (probado por el autor con Transformers 5.19.0), vLLM y TGI para serving de alto throughput; llama.cpp u Ollama solo tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prelude 9B EU Synthetic SFT | 9B | 32.768 en entrenamiento | 35 lenguas europeas | no disponible | Hugging Face (18 ramas) |
| Qwen3 8B | 8B (aprox.) | no disponible en esta ficha | multilingüe amplio | no disponible en esta ficha | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128.000 | multilingüe (8 oficiales) | licencia comunitaria Llama | Hugging Face, Ollama |
| Gemma 2 9B Instruct | 9B | 8.192 | multilingüe amplio | licencia Gemma | Hugging Face, Ollama |

La comparación directa es limitada: Prelude se distribuye como conjunto de ablaciones de investigación, no como un instructivo final con benchmarks publicados. Frente a Llama 3.1 8B y Gemma 2 9B, su principal diferencia es la cobertura explícita de 35 lenguas europeas y la documentación del efecto de la mezcla de datos; en contra, carece de licencia declarada y de resultados de evaluación publicados.

## Limitaciones y advertencias

- No se declara licencia en el repositorio: el uso comercial queda sin marco legal claro hasta que el autor lo especifique.
- El modelo es un artefacto de investigación con 18 ramas; no hay una versión "recomendada" ni benchmarks que permitan elegir la mejor configuración sin evaluar por cuenta propia.
- Los datos multilingües incluyen conjuntos sintéticos y traducidos, lo que puede introducir artefactos de traducción automática, alucinaciones sistemáticas y sesgos de estilo en lenguas de bajos recursos.
- No se documenta alineación posterior (RLHF/DPO), por lo que el riesgo de respuestas tóxicas, sesgadas o no alineadas con instrucciones de seguridad es mayor que en modelos instructivos comerciales.
- El contexto de entrenamiento es de 32.768 tokens; no se confirma que el modelo mantenga calidad más allá de esa longitud pese al RoPE extendido del base.
- Riesgo de alucinación estándar en modelos de 9B sin evaluación de fidelidad publicada.
- El tamaño del repositorio (327,4 GB) implica que descargar todas las ramas es costoso; conviene usar `revision` para bajar solo el checkpoint deseado.
- La fecha de creación del repositorio (noviembre de 2026) y el uso de Transformers 5.19.0 indican que requiere versiones recientes de la librería; entornos con Transformers 4.x pueden no cargar los pesos.

## Enlaces

- Repositorio principal: https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT
- Rama r01 (Dolci 100 % inglés): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r01-dolci100-english
- Rama r02 (Dolci 75 % + EU12 sintético): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r02-dolci75-synthetic-eu12
- Rama r03 (Dolci 75 % + EU35 sintético): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r03-dolci75-synthetic-eu35
- Rama r04 (Dolci 75 % + EU12 traducido): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r04-dolci75-translated-eu12
- Rama r05 (Dolci 75 % + EU12 real): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r05-dolci75-real-eu12
- Rama r06 (Dolci 50 % + EU12 sintético): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r06-dolci50-synthetic-eu12
- Rama r07 (Dolci 50 % + EU35 sintético): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r07-dolci50-synthetic-eu35
- Rama r08 (Dolci 50 % + EU12 traducido): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r08-dolci50-translated-eu12
- Rama r09 (Dolci 50 % + EU12 real): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r09-dolci50-real-eu12
- Rama r10 (Excellent Instruct 100 % inglés): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r10-excellent100-english
- Rama r11 (Excellent 75 % + EU12 sintético): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r11-excellent75-synthetic-eu12
- Rama r12 (Excellent 75 % + EU35 sintético): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r12-excellent75-synthetic-eu35
- Rama r13 (Excellent 75 % + EU12 traducido): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r13-excellent75-translated-eu12
- Rama r14 (Excellent 75 % + EU12 real): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r14-excellent75-real-eu12
- Rama r15 (Excellent 50 % + EU12 sintético): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r15-excellent50-synthetic-eu12
- Rama r16 (Excellent 50 % + EU35 sintético): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r16-excellent50-synthetic-eu35
- Rama r17 (Excellent 50 % + EU12 traducido): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r17-excellent50-translated-eu12
- Rama r18 (Excellent 50 % + EU12 real): https://huggingface.co/openeurollm/Prelude-9B-EU-Synthetic-SFT/tree/r18-excellent50-real-eu12
