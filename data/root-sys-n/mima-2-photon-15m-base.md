# root-sys-n/Mima-2-Photon-15m-Base

## Resumen

Mima 2 Photon Base es un modelo de lenguaje de tipo transformer decoder-only de 17,40 millones de parametros totales (15,77 millones no-embedding), desarrollado por el usuario root-sys-n y publicado bajo licencia Apache 2.0. Se trata de un modelo base puro, es decir, unicamente ha pasado por la fase 1 de preentrenamiento sobre 655 millones de tokens en turco durante 10.000 pasos, sin haber recibido ajuste supervisado (SFT) ni alineamiento posterior. Su proposito es servir como peso inicial limpio para que otros desarrolladores realicen sus propios experimentos de SFT, DPO, tool calling o cuantizacion consciente del entrenamiento (QAT).

El modelo forma parte de la familia Mima 2 Photon, que incluye variantes como el modelo afinado Mima 2 Photon 15M y la version ternaria. La arquitectura incorpora innovaciones poco habituales en modelos de este tamano, como GQA con ratio 5:1, QK-Norm, convoluciones cortas de kernel 4, logit soft-cap y una capa de embedding de dimension reducida (96 frente a d_model de 320). El vocabulario es un BPE turco de 16.384 tokens.

Es relevante ahora porque los modelos de menos de 20 millones de parametros estan cobrando interes como bancos de pruebas para investigacion en eficiencia, destilacion y tecnicas de entrenamiento de bajo coste, y porque el autor publica resultados de un benchmark propio (Mima-TR-MicroBench) que permite comparar el modelo base con alternativas del mismo rango de tamano. No obstante, el modelo solo soporta turco y su utilidad practica en produccion es muy limitada sin un ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA 5:1, QK-Norm, ShortConv (k=4), SwiGLU, logit soft-cap 30.0 |
| Parametros totales | 17,40 M |
| Parametros activos | No aplica (no es MoE) |
| Parametros no-embedding | 15,77 M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona QAT como linea de investigacion futura, no como artefacto publicado) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio figura con 0.0 GB y no se detalla el formato) |
| Capas | 16 |
| d_model | 320 |
| d_ff | 768 (SwiGLU) |
| Dimension de embedding | 96 (embedding de cuello estrecho) |
| Vocabulario | 16.384 BPE turco |
| Tokens de entrenamiento | 655 M (10.000 pasos) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas con d_model de 320 y d_ff de 768 con activacion SwiGLU. Emplea atencion con grupos de consulta (GQA) en proporcion 5:1, normalizacion de queries y claves (QK-Norm), y una convolucion corta de kernel 4 (ShortConv) integrada en el bloque. La capa de embedding esta deliberadamente comprimida a 96 dimensiones frente a las 320 del modelo, lo que reduce el recuento de parametros asociados al vocabulario de 16.384 tokens. La salida aplica un logit soft-cap de 30.0 para estabilizar la distribucion de logits.

El entrenamiento consistio en una unica fase de preentrenamiento con 655 millones de tokens en turco durante 10.000 pasos, usando una combinacion de optimizadores Muon y AdamW. No se aplico SFT, RLHF ni DPO, por lo que el modelo no esta alineado ni sigue instrucciones. El autor no detalla la composicion exacta del corpus de entrenamiento ni la longitud de contexto utilizada durante el preentrenamiento.

## Capacidades

- Generacion de texto en turco: continuacion de secuencias y modelado de lenguaje autoregresivo basico.
- Capacidades emergentes limitadas de razonamiento y sentido comun, segun el benchmark del autor (48,0 % en logica y sentido comun, 54,0 % en conocimiento general).
- Aritmetica y manejo de unidades muy limitado (31,0 % en la categoria correspondiente).
- No soporta tool calling ni function calling de forma nativa, ya que no ha recibido SFT.
- No soporta agentes ni razonamiento multi-paso de forma fiable.
- Multilingue: no, unicamente turco.
- No dispone de modo thinking, vision ni audio.
- Capacidad de instrucciones medida en el MicroBench v2.0: 56,0 %, pero sin alineamiento real, por lo que no debe interpretarse como seguimiento de instrucciones fiable.

## Casos de uso

- Investigacion en preentrenamiento de bajo coste: sirve como punto de partida reproducible para estudiar el efecto de Muon + AdamW, QK-Norm o ShortConv en modelos de menos de 20 M de parametros, con un coste computacional minimo.
- Punto de partida para SFT en turco: el autor lo presenta explicitamente como peso base limpio para que terceros apliquen ajuste supervisado sobre tareas concretas (clasificacion, extraccion, resumen) sin heredar sesgos de alineamiento.
- Experimentos de DPO y alineamiento: al no tener SFT previo, es un sustrato adecuado para comparar tecnicas de preferencia en modelos pequenos y medir su impacto con curvas controladas.
- Investigacion en QAT (quantization-aware training): el modelo, con solo 17,40 M de parametros, permite iterar rapidamente en tecnicas de cuantizacion ternaria o de baja precision, como sugiere la existencia de la variante Mima 2 Photon Ternary.
- Benchmarking de tokenizadores turcos: su vocabulario BPE de 16.384 tokens y su embedding comprimido a 96 dimensiones permiten estudiar el equilibrio entre cobertura lexica y coste de parametros en lenguas aglutinantes como el turco.
- Educacion y divulgacion: util para demostrar el funcionamiento interno de un transformer (GQA, soft-cap, embeddings estrechos) en entornos docentes con recursos muy limitados, ejecutable en CPU.
- Prototipado de completado de texto turco en entornos embebidos: por su tamano, puede desplegarse en dispositivos con poca memoria para tareas de autocompletado simple, siempre que se acepte su baja calidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en Mima-TR-MicroBench (n = 500) y MicroBench v2.0 (8 dimensiones):

| Categoria (n=100) | Mima 2 Photon Base (16L · 15M) | Mima 1.5 Pico (7L · 15M) |
|---|---|---|
| Turco: lengua y ortografia | 61,0 % | 39,0 % |
| Conocimiento general basico | 54,0 % | 34,25 % |
| Logica y sentido comun | 48,0 % | 26,5 % |
| Comprension lectora | 41,0 % | 43,25 % |
| Aritmetica y unidades | 31,0 % | 28,0 % |
| General (acc_sent_norm) | 47,0 % (Val PPL: 64,45) | 34,2 % |

| Modelo | General | Reading | Knowledge | Reasoning | Instructions | Conversation | Honesty | Consistency | Generation |
|---|---|---|---|---|---|---|---|---|---|
| Cortex 0.70M | 26,4 % | 26,0 % | 35,0 % | 22,0 % | 17,0 % | 0,0 % | 20,0 % | 68,0 % | 23,0 % |
| Quark-Loop 3.99M | 39,6 % | 40,0 % | 27,0 % | 20,0 % | 18,0 % | 4,0 % | 100,0 % | 79,0 % | 29,0 % |
| Mima 2 Photon Base 15M | 25,0 % | 38,0 % | 43,0 % | 20,0 % | 56,0 % | 0,0 % | 0,0 % | 4,0 % | 39,0 % |
| Mima 2 Photon 15M | 46,1 % | 51,0 % | 38,0 % | 30,0 % | 13,0 % | 100,0 % | 100,0 % | 3,0 % | 34,0 % |
| Mima 2 Photon Ternary | 31,4 % | 47,0 % | 22,0 % | 20,0 % | 10,0 % | 6,0 % | 100,0 % | 26,0 % | 20,0 % |

No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible. Los datos anteriores proceden de un benchmark propio del autor, por lo que deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (17,40 M de parametros); en la practica cabe en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria (GTX 1050, RTX 3050, RTX 4090, A100, H100); el modelo no aprovecha la capacidad de GPUs de gama alta.
- Cabe en GPU consumer: si, en todas las generaciones recientes e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama, transformers de Hugging Face, o cualquier runtime compatible con el formato de pesos publicado (no confirmado en la model card).
- Latencia y throughput estimados: no disponibles. Por su tamano, la latencia por token deberia ser de pocos milisegundos en GPU moderna y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | General (MicroBench v2.0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mima 2 Photon Base 15M | 17,40 M totales | no disponible | 25,0 % | Apache 2.0 | Hugging Face |
| Mima 2 Photon 15M (afinado) | 17,40 M totales | no disponible | 46,1 % | no especificada en la informacion | Hugging Face |
| Mima 2 Photon Ternary | 17,40 M (ternario) | no disponible | 31,4 % | no especificada | Hugging Face |
| Mima 1.5 Pico | 15 M | no disponible | 34,2 % (benchmark anterior) | no especificada | Hugging Face |
| Quark-Loop 3.99M | 3,99 M | no disponible | 39,6 % | no especificada | Hugging Face |
| Cortex 0.70M | 0,70 M | no disponible | 26,4 % | no especificada | Hugging Face |

La comparativa se limita a los modelos incluidos en el benchmark del propio autor. No se dispone de datos frente a modelos de referencia de mayor tamano o de otras familias.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones de forma fiable; el 56,0 % en la dimension de instrucciones del MicroBench no equivale a un modelo instruct.
- Solo turco: no tiene capacidad multilingue; su uso en castellano u otros idiomas producira resultados degenerados.
- Riesgo alto de alucinacion: con 655 M de tokens de entrenamiento y 17,40 M de parametros, el conocimiento factual es muy limitado (54,0 % en conocimiento general basico).
- Consistencia muy baja en el benchmark v2.0 (4,0 %), lo que indica respuestas inestables entre ejecuciones.
- Sin datos publicados sobre longitud de contexto, formato de pesos ni composicion del dataset, lo que dificulta la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de SFT y la baja calidad hacen desaconsejable su uso directo en produccion.
- El repositorio figura con 0.0 GB, por lo que conviene verificar que los pesos esten efectivamente disponibles antes de integrarlo en un pipeline.
- Los benchmarks son propios del autor, con n = 500 y sin validacion externa; no son comparables con MMLU, HumanEval u otros estandares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/root-sys-n/Mima-2-Photon-15m-Base
- Variante afinada: https://huggingface.co/root-sys-n/Mima-2-Photon-15m
- Perfil del autor: https://huggingface.co/root-sys-n
