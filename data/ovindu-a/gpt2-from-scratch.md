# ovindu-a/gpt2-from-scratch

## Resumen

`ovindu-a/gpt2-from-scratch` es un modelo GPT-2 de pequeno tamano entrenado desde pesos aleatorios por el autor independiente ovindu-a sobre el corpus de noticias Reuters del dataset `ingeniumacademy/reuters_articles`. No es un fine-tuning de GPT-2 preentrenado: la model card indica explicitamente que parte de inicializacion aleatoria y se entrena para prediccion del siguiente token sobre el texto compuesto por titular, salto de linea y cuerpo de cada articulo. El resultado es un modelo causal de 30.713.856 parametros con 6 capas, 6 cabezas de atencion y dimension de embedding 384, una configuracion muy proxima a GPT-2 small en esqueleto pero con contexto reducido a 256 tokens.

Su relevancia es fundamentalmente didactica y experimental: sirve como referencia reproducible de un pipeline completo de entrenamiento (tokenizer propio, dataset, barrido de configuraciones de anchura y numero de cabezas, metricas de perdida y perplejidad en validacion y test) ejecutado en una unica GPU de consumo, una NVIDIA GeForce RTX 4070 Ti SUPER, en 402,8 segundos para el run principal de 5 epocas. El repositorio incluye ademas cuatro runs alternativos con mas cabezas y anchuras mayores, lo que permite comparar el efecto de escalar `n_embd` y `n_head` manteniendo el resto de hiperparametros.

No debe confundirse con un modelo de proposito general: su vocabulario, distribucion de datos y ventana de contexto estan acotados al dominio Reuters en ingles, y su perplejidad de test (53,16) refleja un modelo pequeno y un corpus limitado, no un asistente conversacional. Es util para estudiar dinamicas de entrenamiento, validar infraestructura y como baseline en tareas de modelado de lenguaje sobre noticias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (causal LM) |
| Parametros totales | 30.713.856 (modelo principal); hasta 250.257.408 en el run `exp6_12H_1536d` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; el run principal ocupa 122,9 MB en fp32) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

Configuracion del modelo principal: 6 capas (`n_layer`), 6 cabezas (`n_head`), 384 dimensiones de embedding (`n_embd`), 64 dimensiones por cabeza. Parametros no de embedding: 10.647.552; el embedding representa el 65% del total.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atencion causal y objetivo de modelado de lenguaje autorregresivo, implementado sobre `GPT2LMHeadModel` de la libreria transformers. Se entrena desde cero (sin inicializacion desde GPT-2) sobre el dataset `ingeniumacademy/reuters_articles`, usando el tokenizer `ingeniumacademy/gpt2-reuters-tokenizer`. La secuencia de entrada combina el titular del articulo, un salto de linea y el cuerpo, con una longitud de contexto de 256 tokens. El run principal se entrena durante 5 epocas y alcanza una perdida de validacion de 4,1704 (perplejidad 64,74) y una perdida de test de 3,9734 (perplejidad 53,16). No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa.

El repositorio incluye un barrido de configuraciones que aísla el efecto de la anchura y el numero de cabezas. En la parte A se mantienen 64 dimensiones por cabeza y se varia el numero de cabezas (6, 8 y 12), dando lugar a embeddings de 384, 512 y 768 dimensiones. En la parte B se usan 128 dimensiones por cabeza con 8 y 12 cabezas, produciendo embeddings de 1024 y 1536 dimensiones. El mejor resultado de validacion del barrido corresponde a `exp4_12H_768d` (82,66 M de parametros, perdida de validacion 3,9518, perplejidad 52,03) y el mejor de test a `exp4_12H_768d` (perdida 3,7819, perplejidad 43,9), mientras que `exp6_12H_1536d` (250,26 M de parametros) empeora en validacion (perdida 4,1545) pese a su mayor capacidad, lo que sugiere sobreajuste o insuficiencia de datos para ese tamano.

## Capacidades

- Generacion de texto autorregresiva en ingles, orientada a continuaciones de estilo periodistico (titulares y cuerpo de noticias).
- Modelado del lenguaje causal: calculo de verosimilitud y perplejidad sobre texto de dominio Reuters.
- Condicionamiento por titulo: al entrenarse con el formato "titular + salto de linea + cuerpo", puede generar un cuerpo a partir de un titular dado.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- Capacidad multilingue practicamente nula: solo ingles, y con el vocabulario especifico del tokenizer Reuters.
- No incluye modo thinking, vision, audio ni ninguna modalidad adicional.
- No se documenta soporte de plantillas de chat ni de tokens especiales de instruccion.

## Casos de uso

- Estudio de dinamicas de entrenamiento desde cero: el repositorio permite reproducir el pipeline completo (tokenizer, dataset, entrenamiento y evaluacion) en una sola GPU de consumo, con tiempos de 166 a 1746 segundos segun configuracion, lo que lo hace util en docencia y cursos de deep learning.
- Baseline para modelado de lenguaje en dominio noticias: sirve como referencia de perplejidad (53,16 en test) frente a la que medir fine-tunings o modelos mayores sobre el mismo corpus Reuters.
- Generacion de titulares o continuaciones de noticias sinteticas: dado un titular, el modelo puede producir un cuerpo breve coherente con el estilo Reuters, util para aumentar datos en experimentos controlados.
- Ablacion de hiperparametros de arquitectura: los runs `exp3` a `exp6` permiten analizar como varian perdida y perplejidad al escalar `n_embd` y `n_head` con presupuesto fijo de epocas, sin necesidad de montar el experimento desde cero.
- Validacion de infraestructura de entrenamiento: con 30,7 M de parametros y 122,9 MB en fp32, es un banco de pruebas rapido para verificar scripts de entrenamiento, logging, checkpoints y evaluacion antes de escalar a modelos mayores.
- Demostraciones educativas de generacion de texto: al ser un modelo pequeno y rapido, puede desplegarse en notebooks o entornos locales para ilustrar decodificacion greedy, top-k y top-p sobre un modelo causal real.
- Analisis de tokenizer de dominio: el uso de un tokenizer especifico de Reuters permite estudiar el impacto de la tokenizacion en la perplejidad y en la longitud efectiva de las secuencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta perdida y perplejidad de validacion y test para cada run:

| Run | Epocas | Parametros | Perdida val | Perplejidad val | Perdida test | Perplejidad test |
|---|---|---|---|---|---|---|
| baseline_6L_5ep | 5 | 30.713.856 | 4,1704 | 64,74 | 3,9734 | 53,16 |
| exp1_6L_2ep | 2 | 30.713.856 | 4,7752 | 118,53 | 4,5487 | 94,51 |
| exp2_2L_5ep | 5 | 23.616.000 | 4,3069 | 74,21 | 4,1058 | 60,69 |
| exp3_8H_512d | 5 | 45.670.400 | 4,0500 | 57,40 | 3,8627 | 47,59 |
| exp4_12H_768d | 5 | 82.661.376 | 3,9518 | 52,03 | 3,7819 | 43,90 |
| exp5_8H_1024d | 5 | 129.089.536 | 3,9738 | 53,19 | 3,8086 | 45,09 |
| exp6_12H_1536d | 5 | 250.257.408 | 4,1545 | 63,72 | 3,9726 | 53,12 |

## Requisitos de hardware

- VRAM para inferencia: el run principal en fp32 ocupa 122,9 MB de pesos, por lo que cabe holgadamente en cualquier GPU con 1 GB o mas de VRAM. El run mayor (`exp6_12H_1536d`) ocupa 1001 MB en fp32.
- GPU recomendadas: cualquier GPU moderna, incluida una RTX 3050 de 8 GB o una GTX 1650 de 4 GB. El entrenamiento reportado se hizo en una NVIDIA GeForce RTX 4070 Ti SUPER.
- Cabe en GPU de consumo: si, en todas las GPU de consumo actuales, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers (referencia), text-generation-inference (el modelo esta etiquetado como compatible con endpoints), y en general cualquier runtime que cargue safetensors de GPT-2. No se documenta soporte de GGUF ni de llama.cpp en la model card.
- Latencia y throughput: no disponibles de forma explicita. A modo de referencia, el entrenamiento del run principal (5 epocas) completo en 402,8 segundos en una RTX 4070 Ti SUPER, lo que da una idea del orden de magnitud del coste computacional, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ovindu-a/gpt2-from-scratch | 30,7 M (hasta 250,3 M en runs) | 256 | Reuters (ingles) | no disponible | safetensors | Entrenado desde cero, perplejidad test 53,16 |
| GPT-2 small (OpenAI) | 124 M | 1024 | WebText (ingles) | MIT (pesos publicos) | safetensors, GGUF | Modelo de referencia generalista, muy superior en cobertura |
| distilgpt2 (Hugging Face) | 82 M | 1024 | OpenWebText destilado de GPT-2 | Apache 2.0 | safetensors, GGUF | Destilado, mas rapido, calidad generalista |
| exp4_12H_768d (mismo repo) | 82,7 M | 256 | Reuters | no disponible | safetensors | Mejor perplejidad de test del barrido (43,90) |

La comparacion con GPT-2 small y distilgpt2 es solo orientativa: aquellos estan entrenados sobre corpus web mucho mayores y con contexto de 1024 tokens, mientras que este modelo esta especializado en Reuters y limitado a 256 tokens. No se dispone de benchmarks estandar para comparar directamente.

## Limitaciones y advertencias

- Modelo de muy pequeno tamano (30,7 M de parametros) y contexto de solo 256 tokens: inadecuado para conversaciones largas, documentos extensos o razonamiento complejo.
- Entrenado exclusivamente sobre noticias Reuters en ingles: el vocabulario y el estilo estan sesgados al dominio periodistico y a la linea editorial del corpus. Puede reproducir sesgos presentes en las noticias de entrenamiento.
- Riesgo alto de alucinacion y de generar texto factualmente incorrecto: la perplejidad de test (53,16) indica un modelo con alta incertidumbre sobre el siguiente token.
- Capacidad multilingue practicamente nula; no debe usarse para castellano ni otros idiomas.
- La licencia no esta disponible en la model card, lo que impide confirmar si se permite uso comercial. Se recomienda contactar con el autor antes de cualquier uso en produccion.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad.
- El tokenizer es especifico del corpus Reuters (`ingeniumacademy/gpt2-reuters-tokenizer`), por lo que el rendimiento fuera de ese dominio puede degradarse de forma acusada.
- El modelo no incluye plantilla de chat ni instrucciones: no es un modelo alineado para seguir ordenes.
- Los runs con mayor numero de parametros (`exp5`, `exp6`) no mejoran la perplejidad de validacion respecto a `exp4`, lo que sugiere que el corpus es insuficiente para aprovechar esa capacidad adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ovindu-a/gpt2-from-scratch
- Dataset de entrenamiento: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizer: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
