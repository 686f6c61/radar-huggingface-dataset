# RomyR911/capung-1m-id

## Resumen

CAPUNG-1M-ID es el primer checkpoint público de CAPUNG, un proyecto de modelos de lenguaje en indonesio entrenados desde cero. Lo desarrolla RomyR911 y se publica como modelo de investigación de escala muy reducida: un Transformer decoder-only de 4 capas y 4 cabezas con `d_model=128`, entre 1,08 y 1,35 millones de parámetros según el tokenizador empleado (2.048 o 4.096 tokens de vocabulario). Su ventana de contexto es de 256 tokens.

El modelo se entrena sobre 60.000 cuentos infantiles indonesios del dataset `farrelmahaztra/Dongeng` (licencia MIT) combinados con tareas sintéticas D2 generadas localmente. No es un modelo conversacional, no está ajustado a instrucciones y no funciona como asistente generalista en indonesio; su utilidad es experimental: validar recetas de entrenamiento, tokenizadores BPE y protocolos de evaluación reproducibles con muy pocos recursos (una sola GPU T4 de Kaggle en FP32).

Su relevancia actual es metodológica: el autor publica resultados con tres semillas, intervalos de dispersión, una compuerta de evaluación pre-registrada (`eval/gate_e1h3_3seed.json`) y una comparación explícita entre familias de checkpoints. Es un ejemplo de trazabilidad experimental aplicada a modelos minúsculos, con el que se puede estudiar el efecto del tamaño de vocabulario y del número de pasos sobre la perplejidad en bits por byte (BPB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2, 4 capas, 4 cabezas, `d_model=128`, MLP GELU 4x, embeddings posicionales aprendidos, embeddings atados, dropout 0 |
| Parametros totales | 1.083.648 (vocabulario 2.048); 1.345.792 (vocabulario 4.096); 788.736 no pertenecientes a embeddings en ambos casos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | MIT (codigo y pesos); datos Dongeng bajo MIT |
| Formato de pesos | PyTorch (checkpoints en el repositorio; tamano de repo 0.0 GB) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer causal estandar de 4 capas y 4 cabezas con `d_model=128`, activacion GELU en un MLP de expansion 4x, embeddings posicionales aprendidos y ponderaciones de embedding atadas entre entrada y salida. El dropout es 0. Dos tokenizadores byte-level BPE con respaldo de bytes sin perdida: `dongeng_bpe_2048` (2.048 tokens) y `dongeng_bpe_4096` (4.096 tokens). El contexto de entrenamiento e inferencia es de 256 tokens.

Datos y entrenamiento: 60.000 historias del dataset `farrelmahaztra/Dongeng` (MIT) mas tareas sinteticas D2 generadas localmente. La familia E1h-3seed se entrena en dos etapas: la etapa 2 replica la receta sobre el checkpoint base `E1g_mix25_bpe4096_s0` con tres semillas nuevas (`s0`, `s1`, `s2`), 1.500 pasos cada una, batch 16, bloque de 256 tokens (6,144 millones de tokens por semilla) y mezcla 50% Dongeng / 50% ventanas D2, en una GPU T4 de Kaggle en FP32. El conjunto de evaluacion fuera de dominio son 6.593 extractos de Wikipedia CC-BY-SA, usados solo como diagnostico de BPB. No se documenta RLHF ni DPO.

Resultado comparado (media de 3 semillas):

| Run | Tokenizer / contexto | Parametros | Dongeng test BPB | Wiki BPB (diagnostico) | D2 neural (1.500 muestras) | D2 hybrid-hitung (1.500 muestras) |
|---|---|---|---|---|---|---|
| E1e `stage2_mix50` (3 semillas, referencia) | BPE 2048 / 256 | 1.083.648 | 0,937517 ± 0,003284 | 3,986663 ± 0,041946 | 71,18% ± 4,06 pp | 91,02% ± 3,97 pp |
| E1h-3seed (3 semillas, base 4.096) | BPE 4096 / 256 | 1.345.792 | 0,865627 ± 0,000186 | 3,846417 ± 0,007869 | 70,51% ± 0,10 pp | 90,31% ± 0,10 pp |
| E1h-3seed frente a E1e | ratio / delta | +262.144 | 0,9233x | 0,9648x | −0,67 pp | −0,71 pp |

Valores por semilla de E1h-3seed:

| Semilla | Valid BPB | Dongeng test BPB | Wiki BPB | D2 neural | D2 hybrid-hitung | Train (s) | Tokens/s |
|---|---|---|---|---|---|---|---|
| s0 | 0,85996 | 0,86554 | 3,85406 | 70,40% | 90,20% | 31,03 | 197.993,3 |
| s1 | 0,85979 | 0,86584 | 3,83834 | 70,53% | 90,40% | 31,27 | 196.493,9 |
| s2 | 0,85966 | 0,86550 | 3,84685 | 70,60% | 90,33% | 30,75 | 199.789,5 |
| Media | 0,859803 | 0,865627 | 3,846417 | 70,51% | 90,31% | 31,02 | 198.092,2 |

La compuerta pre-registrada se supera con la decision `lolos_gate_3seed_stage2_4096_lanjut_keputusan_baseline` (`passes_gate: true`): ratio de BPB valido 0,9259 (umbral ≤ 1,01), ratio de BPB de test en Dongeng 0,9233 (umbral ≤ 1,00), delta de precision D2 hybrid-hitung −0,71 pp (umbral ≥ −3,0 pp), 3/3 semillas emparejadas pasan el ratio de BPB de test y 2/3 pasan el delta de hybrid-hitung. La semilla `s2` incumple el umbral emparejado (−3,74 pp), de modo que la promocion del checkpoint a linea base canonica no es automatica: la referencia sigue siendo E1e `stage2_mix50` con `dongeng_bpe_2048`.

La familia heredada de 2.048 tokens incluye, entre otros, los siguientes resultados:

| Run | Tokenizer / contexto | Parametros | Tokens de entrenamiento por semilla | Dongeng test BPB | Wiki BPB | D2 neural (1.500 muestras) | D2 hybrid-hitung (1.500 muestras) |
|---|---|---|---|---|---|---|---|
| E1b `B1_task` | BPE 512 / 128 | 870.656 | 12,288 M | No evaluado | No evaluado | 82,40% | No ejecutado |
| E1c `B1_mix` (1 semilla) | BPE 512 / 128 | 870.656 | 12,288 M | 1,07201 | 4,14783 | 79,80% | No ejecutado sobre 1.500 |
| E1d media ± desv. (3 semillas) | BPE 2048 / 256 | 1.083.648 | 12,288 M | 0,9642 ± 0,0028 | 3,9061 ± 0,0373 | 46,51% ± 8,18 pp | 66,36% ± 8,17 pp |
| E1e media ± desv. (3 semillas) | BPE 2048 / 256 | 1.083.648 | 18,432 M totales (6,144 M en etapa 2) | 0,9375 ± 0,0033 | 3,9867 | No disponible en el extracto | No disponible en el extracto |

El tokenizador de 4.096 tokens reduce el numero de tokens de Dongeng alrededor de un 11,9% en los flujos de entrenamiento y prueba, y el entrenamiento de la etapa 2 tarda unos 31 s por semilla en T4. Los autores advierten de que las desviaciones de E1h-3seed cubren solo la varianza de semilla de la etapa 2 (las tres comparten la misma base), mientras que las de E1e incluyen varianza de base y de etapa 2, por lo que no son directamente comparables.

## Capacidades

- Generacion de texto causal en indonesio sobre dominios muy acotados (cuentos infantiles y cadenas sinteticas), con 256 tokens de contexto.
- Modelado de lenguaje a nivel de caracter/byte mediante BPE con respaldo de bytes sin perdida, util para medir BPB y perplejidad.
- Ejecucion de tareas sinteticas D2 de manipulacion de cadenas y aritmetica simple (evaluadas como `D2 neural` y `D2 hybrid-hitung`).
- No es un modelo de chat ni esta ajustado a instrucciones.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- Multilingue: solo indonesio; no hay evaluacion en otros idiomas.
- No tiene modo de pensamiento, vision ni audio.

## Casos de uso

- Investigacion reproducible de escalado de tokenizador: comparar dos vocabularios BPE (2.048 y 4.096) sobre el mismo corpus y medir el efecto en BPB de test con desviaciones de semilla, aprovechando que los tres entrenamientos de etapa 2 tardan unos 31 s cada uno en T4.
- Docencia y laboratorios de aprendizaje profundo: entrenar y evaluar un Transformer causal completo de 1,35 M de parametros en una sola GPU de consumo, con receta de dos etapas, compuerta pre-registrada y datos MIT.
- Validacion de tuberias de evaluacion (harness): verificar calculos de BPB, evaluacion de tareas D2 y comparativas entre familias de checkpoints antes de aplicarlos a modelos de mayor tamano.
- Generacion de continuaciones de cuentos infantiles en indonesio como demostracion cualitativa del ajuste al dominio Dongeng, siempre con etiquetado claro de que es un experimento de laboratorio.
- Diagnostico de fuga de dominio: usar el conjunto de 6.593 extractos de Wikipedia CC-BY-SA como medida fuera de dominio para detectar sobreajuste al corpus de cuentos.
- Base de partida para proyectos que planeen un piloto de mayor tamano: el autor indica un piloto de 100 M de parametros, todavia no entrenado, y este checkpoint sirve como referencia de linea base y de protocolo experimental.
- Pruebas de infraestructura ligera de inferencia en CPU o GPU pequena: el peso de 1,35 M de parametros permite empaquetar, serializar y servir el modelo en entornos muy restringidos para pruebas de extremo a extremo.

## Benchmarks y rendimiento

Los datos publicados no son benchmarks estandar (MMLU, HumanEval, GSM8K) sino metricas internas: BPB en Dongeng y Wikipedia, y precision en tareas sinteticas D2.

| Modelo / run | Tokenizer / contexto | Parametros | Dongeng test BPB | Wiki BPB | D2 neural | D2 hybrid-hitung |
|---|---|---|---|---|---|---|
| E1h-3seed (media 3 semillas) | BPE 4096 / 256 | 1.345.792 | 0,865627 ± 0,000186 | 3,846417 ± 0,007869 | 70,51% ± 0,10 pp | 90,31% ± 0,10 pp |
| E1e `stage2_mix50` (media 3 semillas) | BPE 2048 / 256 | 1.083.648 | 0,937517 ± 0,003284 | 3,986663 ± 0,041946 | 71,18% ± 4,06 pp | 91,02% ± 3,97 pp |
| E1d (media 3 semillas) | BPE 2048 / 256 | 1.083.648 | 0,9642 ± 0,0028 | 3,9061 ± 0,0373 | 46,51% ± 8,18 pp | 66,36% ± 8,17 pp |
| E1c `B1_mix` (1 semilla) | BPE 512 / 128 | 870.656 | 1,07201 | 4,14783 | 79,80% | No ejecutado sobre 1.500 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor senala que E1h-3seed es un checkpoint de investigacion de 1.500 pasos y no convergido, no un modelo terminado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32, dado el tamano de 1,35 M de parametros y el contexto de 256 tokens; no se publican cifras exactas de VRAM.
- GPU recomendadas: el entrenamiento documentado se ejecuto en una T4 de Kaggle en FP32; para inferencia no se indican GPU concretas y el modelo es viable en CPU.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo y tambien en CPU, dado el reducido numero de parametros y la ventana de contexto de 256 tokens.
- Opciones de despliegue: los pesos se distribuyen en PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: en entrenamiento en T4 en FP32 se miden 198.092,2 tokens/s de media (rango de 196.493,9 a 199.789,5 tokens/s por semilla). No se publican cifras de latencia o throughput de inferencia.

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion disponible. El proyecto no publica comparacion con otros modelos de 1 M de parametros ni con asistentes indonesios de mayor tamano; la unica comparativa disponible es interna, entre sus propias familias de checkpoints (E1b, E1c, E1d, E1e y E1h) recogida en la tabla de benchmarks.

| Criterio | CAPUNG-1M-ID (E1h-3seed) | Alternativas de la misma categoria |
|---|---|---|
| Parametros | 1,35 M (vocabulario 4.096) | No disponible |
| Contexto | 256 tokens | No disponible |
| Rendimiento | Dongeng test BPB 0,8656; Wiki BPB 3,8464 | No disponible |
| Licencia | MIT | No disponible |
| Disponibilidad | Publicado en Hugging Face por RomyR911 (0 descargas, 1 like en el momento de la consulta) | No disponible |

## Limitaciones y advertencias

- No es un modelo de chat ni esta ajustado a instrucciones; no debe emplearse como asistente generalista en indonesio.
- Escala minima (1,08-1,35 M de parametros) y contexto de 256 tokens: la coherencia mas alla de unas decenas de tokens es muy limitada.
- Entrenado solo en indonesio y en un dominio restringido (cuentos infantiles y tareas sinteticas); el BPB fuera de dominio en Wikipedia (3,8464) es mas de cuatro veces el de Dongeng (0,8656), lo que indica fuerte desplazamiento de dominio.
- Riesgo alto de alucinacion fuera del dominio de entrenamiento y de degradacion de calidad al salir del corpus de cuentos.
- El checkpoint E1h-3seed no esta convergido (1.500 pasos), segun el propio autor, y la semilla `s2` incumple el umbral emparejado de D2 hybrid-hitung (−3,74 pp).
- La linea base canonica sigue siendo E1e `stage2_mix50` con `dongeng_bpe_2048`; no debe asumirse que E1h-3seed sea la referencia oficial.
- Las desviaciones publicadas de E1h-3seed solo cubren varianza de etapa 2 y no son directamente comparables con las de E1e.
- El repositorio figura con 0 descargas y 1 like, y el tamano de repo se informa como 0.0 GB, aunque se citan checkpoints en `checkpoints/capung_e1e_s0/`: conviene verificar la disponibilidad real de los ficheros de pesos antes de integrarlo.
- Licencia MIT en codigo, pesos y datos Dongeng: permite uso comercial, pero el propio aviso del autor, que califica el modelo como "legacy 1M research lab model", desaconseja su empleo en produccion.
- No se publica informacion sobre sesgos, filtros de seguridad ni evaluacion de comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RomyR911/capung-1m-id
- Dataset de entrenamiento: https://huggingface.co/datasets/farrelmahaztra/Dongeng
- Compuerta de evaluacion citada en la model card: `eval/gate_e1h3_3seed.json` (ruta relativa dentro del repositorio)
- Articulo arXiv 2305.07759: https://arxiv.org/abs/2305.07759
- Articulo arXiv 2504.09184: https://arxiv.org/abs/2504.09184
