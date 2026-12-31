# SynastriaNetworks/Peixoto-Mini-Base

## Resumen

Peixoto Mini Base es un modelo de lenguaje de tipo looped transformer de 100,6 millones de parametros, desarrollado por Synastria Networks. Ha sido entrenado desde cero para estudiar el efecto de la recurrencia en modelos compactos: seis de sus 18 bloques densos comparten pesos entre pasadas, de modo que con cuatro pasadas el modelo aplica 36 bloques por token. Emplea un vocabulario de 32.768 tokens (tokenizer Ayvu), dimension 640, SwiGLU de 1.792, RoPE, RMSNorm y GQA con 10 cabezas de consulta y 2 de clave/valor, con pesos de salida compartidos con los embeddings.

El modelo es exclusivamente un modelo de generacion de texto (modelo de base) sin ajuste para dialogo ni seguimiento de instrucciones. Esta orientado a portugues, aunque la model card declara tambien ingles, espanol y guarani. Su relevancia radica en que documenta una arquitectura experimental con contexto de 4.096 tokens y resultados de evaluacion comparados con Pythia 70M, GPT-2 y GPT-2 Portuguese, lo que permite analizar el coste y beneficio de la recursion en modelos pequenos.

El checkpoint distribuido corresponde al experimento EXP006, entrenado con unos 2.000 millones de tokens en la fase EXP005 y otros 500 millones en la continuacion EXP006. El repositorio ocupa 0,4 GB y los pesos se distribuyen en FP32 en formato safetensors, con codigo personalizado (`custom_code`) que requiere `trust_remote_code=True` en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer denso (18 bloques, 6 centrales con pesos compartidos entre pasadas; 36 bloques efectivos por token con 4 pasadas) |
| Parametros totales | 100.629.120 |
| Parametros activos | No aplica (no es MoE; la model card indica que el checkpoint no contiene especialistas MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (checkpoint distribuido en FP32) |
| Idiomas soportados | Portugues, ingles, espanol, guarani (jopar а presente en el corpus de entrenamiento) |
| Licencia | No disponible |
| Formato de pesos | safetensors (FP32), modelo transformers con codigo personalizado |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso con mecanismo de recurrencia por pasadas: 18 bloques en total, de los cuales los seis centrales reutilizan los mismos pesos en cada pasada. El numero de pasadas (`loops`) es configurable entre 1 y 4, con 4 como valor por defecto; con cuatro pasadas se ejecutan 36 aplicaciones de bloque por token. Las dimensiones internas son 640 de modelo, 1.792 de capa SwiGLU, RoPE para posiciones, RMSNorm para normalizacion y atencion GQA con 10 cabezas de consulta y 2 cabezas de clave/valor. La proyeccion de salida comparte pesos con la matriz de embeddings y el vocabulario consta de 32.768 tokens mediante el tokenizer Ayvu. La implementacion de referencia recalcula el contexto completo en cada paso y no usa cache KV.

El entrenamiento consta de dos fases documentadas. EXP005 utilizo aproximadamente 2.000 millones de tokens con una mezcla objetivo de 55 % portugues, 25 % ingles, 17 % espanol, 2 % guarani y 1 % jopar а, a partir de fuentes como GigaVerbo V2, FineWeb-Edu, FineWeb2-HQ, FineWeb2, Paraguay-HQ y KuatIA. EXP006 continuo el preentrenamiento con unos 500 millones de tokens adicionales y una mezcla planificada de 45 % Wikipedia en portugues, ingles y espanol, 26 % FineMath-4+, 4 % aritmetica sintetica, 5 % Cosmopedia y 20 % reutilizacion del corpus anterior. El entrenamiento empleo de una a cuatro pasadas en ciclos balanceados. No se documenta uso de RLHF ni de DPO.

## Capacidades

- Generacion de texto autoregresiva (completado de texto), sin ajuste para dialogo ni instrucciones.
- Modelado de lenguaje multilingue limitado a portugues, ingles, espanol y guarani.
- Razonamiento elemental y modelado de conocimiento general (evaluado en ARC, HellaSwag, WinoGrande, PIQA, LAMBADA y BLiMP).
- Aritmetica basica cubierta mediante datos sinteticos y FineMath-4+.
- Control de profundidad computacional configurable mediante el parametro `loops` (1 a 4 pasadas).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.
- Contexto de 4.096 tokens, sin cache KV en la implementacion de referencia.

## Casos de uso

- Investigacion sobre recurrencia en transformers: el modelo permite contrastar directamente el efecto de 1, 2, 3 y 4 pasadas sobre el mismo checkpoint y comparar con lineas base como Pythia o GPT-2 en tareas de evaluacion estandar.
- Investigacion linguistica en guarani y jopar а: con FLORES GN en 2,2794 bits por byte frente a 4,1276 de GPT-2 y 4,2117 de GPT-2 Portuguese, el modelo es util como linea base de modelado de texto para idiomas con pocos recursos.
- Experimentos academicos de escalado de profundidad efectiva: el diseno de 18 bloques con 6 compartidos permite estudiar si aumentar el numero de pasadas compensa frente a incrementar parametros en regimen de ~100M.
- Evaluacion de modelos de base previos al ajuste: sirve para comparar tecnicas de postentrenamiento (instruction tuning, SFT, DPO) sobre un backbone pequeno y reproductible por hash de commit.
- Generacion de texto controlada en entornos de investigacion: completado de prompts sobre tematica portuguesa o espanola en tareas sin requisitos de precision, como generacion de continuaciones o pruebas de tokenizacion con Ayvu.
- Analisis de coste computacional de la recursion: al permitir `loops` variable, puede medirse el compromiso exacto entre latencia, consumo de memoria y calidad en un modelo de 100M.

## Benchmarks y rendimiento

Resultados seleccionados del experimento EXP007, en evaluacion zero-shot y con cuatro pasadas para Peixoto. Los porcentajes indican exactitud bruta; FLORES-200 mide bits por byte en el conjunto devtest (valores menores son mejores y evalua modelado de texto, no traduccion).

| Benchmark | Peixoto Mini 4x | Pythia 70M | GPT-2 | GPT-2 Portuguese |
|---|---:|---:|---:|---:|
| ARC-Easy | 39,06 % | 29,92 % | 44,36 % | 26,60 % |
| ARC-Challenge | 18,77 % | 19,80 % | 18,69 % | 18,26 % |
| HellaSwag | 27,21 % | 26,35 % | 28,88 % | 26,91 % |
| WinoGrande | 48,78 % | 50,20 % | 50,28 % | 49,09 % |
| PIQA | 55,93 % | 55,28 % | 63,38 % | 53,21 % |
| LAMBADA | 19,10 % | 4,66 % | 30,64 % | 7,70 % |
| BLiMP | 74,31 % | 62,73 % | 82,19 % | 54,13 % |
| Belebele PT | 23,11 % | 23,00 % | 22,89 % | 22,89 % |
| FLORES PT | 1,1969 | 2,8541 | 2,8738 | 1,1957 |
| FLORES ES | 1,2595 | 2,6155 | 2,3798 | 2,5138 |
| FLORES EN | 1,3463 | 1,8489 | 1,1532 | 2,4216 |
| FLORES GN | 2,2794 | 5,5629 | 4,1276 | 4,2117 |

El protocolo utiliza una ventana de hasta 1.024 tokens segun el tokenizer, puntuacion por log-probabilidad y acierto exacto de la ultima palabra en LAMBADA. La model card advierte que Peixoto obtiene menos del 25 % de exactitud en Belebele en portugues (tarea de cuatro alternativas), que las diferencias pequenas no demuestran superioridad estadistica y que no se realizo una auditoria completa de solapamiento entre entrenamiento y benchmarks.

## Requisitos de hardware

- VRAM estimada: el checkpoint en FP32 de 100,6 millones de parametros ocupa aproximadamente 0,4 GB; en FP16 o BF16 rondaria 0,2 GB. A ello se suma el coste de recomputar el contexto en cada paso sin cache KV, que escala de forma cuadratica con la longitud de la ventana de atencion.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo; no requiere aceleradores de centro de datos, aunque H100 o A100 aceleran los experimentos con ventanas largas o barridos de `loops`.
- Cabe en GPU de consumo: si, en cualquier RTX, GTX o incluso CPU para ventanas cortas, con la cautela de la ausencia de cache KV en la implementacion de referencia.
- Opciones de despliegue: transformers 4.56.2 con `trust_remote_code=True` (unico camino documentado), torch 2.8.0, tokenizers 0.22.2 y safetensors. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors mas el codigo personalizado lo hacen dependiente de la implementacion de referencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card senala que aumentar `loops` incrementa el coste computacional y que el contexto se recalcula en cada paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Resultado destacado |
|---|---|---|---|---|
| Peixoto Mini Base | 100,6 M | 4.096 | No disponible | LAMBADA 19,10 %; BLiMP 74,31 %; FLORES PT 1,1969 |
| Pythia 70M | ~70 M | No disponible en la informacion | No disponible en la informacion | LAMBADA 4,66 %; BLiMP 62,73 % |
| GPT-2 | 124 M | 1.024 | No disponible en la informacion | PIQA 63,38 %; LAMBADA 30,64 %; FLORES EN 1,1532 |
| GPT-2 Portuguese | ~124 M | 1.024 | No disponible en la informacion | FLORES PT 1,1957; BLiMP 54,13 % |

La comparativa se limita a los datos publicados en la model card: las licencias de las lineas base no se detallan en la informacion proporcionada y los contextos de Pythia 70M no se citan.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta una evaluacion de sesgos; el corpus procede de datos web (FineWeb2, FineWeb-Edu, GigaVerbo, Wikipedia) y de material sintetico, por lo que puede reflejar los sesgos de esas fuentes.
- Riesgo de alucinacion: la model card indica explicitamente que el modelo puede inventar informacion, repetir texto y errar calculos.
- Limitaciones de contexto e idioma: la ventana es de 4.096 tokens, pero el protocolo de evaluacion emplea ventanas de hasta 1.024 tokens; las metricas de FLORES muestran un desempeno notablemente peor en guarani (2,2794) frente a portugues (1,1969) o espanol (1,2595). El modelo puede mezclar idiomas.
- No es un modelo de instrucciones: no recibio ajuste para dialogo ni seguimiento de instrucciones, por lo que no debe usarse como asistente sin postentrenamiento.
- Limitaciones de la arquitectura: la implementacion de referencia recalcula el contexto y no usa cache KV; el modelo declara codigo personalizado, lo que obliga a revisar el repositorio antes de ejecutarlo con `trust_remote_code=True`. Aumentar `loops` puede reducir la exactitud en ciertas tareas.
- Restricciones de licencia: no disponibles; la ausencia de una licencia explicita impide asumir permitidos el uso comercial o la redistribucion.
- Caveats metodologicos: Belebele PT por debajo del 25 %, diferencias pequenas en benchmarks sin significancia estadistica demostrada y ausencia de auditoria completa de solapamiento entre entrenamiento y evaluacion.
- Experimental: es un modelo de investigacion (checkpoint EXP006), sin soporte documentado de despliegue en servidores de inferencia optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/SynastriaNetworks/Peixoto-Mini-Base
- Tokenizer Ayvu: https://huggingface.co/SynastriaNetworks/Ayvu
- Codigo de ejemplo y model card completa: https://huggingface.co/SynastriaNetworks/Peixoto-Mini-Base
