# oneiron-dev/Qwen3.5-2B-DSpark-GGUF

## Resumen

Qwen3.5-2B-DSpark-GGUF es una conversión a formato GGUF de los modelos draft de decodificación especulativa DSpark v2 para el modelo objetivo Qwen/Qwen3.5-2B. Lo publica el usuario oneiron-dev bajo licencia Apache 2.0, partiendo de los safetensors BF16 de rasyosef/Qwen3.5-2B-DSpark-v2, que no contaba con builds GGUF oficiales. No es un modelo generativo autónomo, sino un modelo borrador (draft model) que se carga junto al modelo objetivo para acelerar la inferencia mediante decodificación especulativa en llama.cpp.

La relevancia de esta ficha es práctica: el autor reporta un incremento de throughput de 1,567x sobre el modelo objetivo en solitario (662,14 tok/s frente a 422,45 tok/s) en una RTX 4090 con MT-Bench, manteniendo cero divergencias greedy de gran margen. Esto convierte al drafter en una pieza útil para servir Qwen3.5-2B en producción con llama.cpp sin cambios en el cliente ni parches en el motor.

El modelo incorpora innovaciones específicas del drafter DSpark: block_size de 8, cuatro capas de ventana deslizante de 2048 tokens, un vocabulario draft nativo de 32.000 tokens (d2t), una cabeza Markov de rango 256 y una cabeza de confianza. El repo ocupa 3,5 GB e incluye variantes BF16 sin pérdida y cuantizaciones Q8_0, Q4_K_M, Q4_K_S, Q4_0 y Q3_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificacion especulativa (DSpark v2); block_size 8, 4 capas de ventana deslizante de 2048, cabeza Markov rango 256, cabeza de confianza |
| Parametros totales | 347.068.929 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 2048 por capa; contexto de servicio recomendado 4096 en el ejemplo del autor |
| Tipos de cuantizacion | BF16 (sin perdida), Q8_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_M; cabezas output de 32.000 filas en Q4_0, Q4_K, Q6_K y Q8_0; markov_w1 en F16 |
| Idiomas soportados | Ingles (segun metadatos; hereda el comportamiento del modelo objetivo Qwen3.5-2B) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa construido sobre la base de Qwen3.5-2B. La arquitectura DSpark v2 introduce un vocabulario draft nativo de 32.000 tokens (d2t) que reduce el coste de las cabezas de predicción, una cabeza Markov de rango 256 para modelar dependencias entre tokens propuestos y una cabeza de confianza que estima la probabilidad de aceptación de cada token. Emplea block_size de 8 y cuatro capas con ventana deslizante de 2048 tokens, lo que limita el coste de atención durante el borrador.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El autor indica que la conversión se realizó directamente desde los safetensors BF16 de rasyosef/Qwen3.5-2B-DSpark-v2 a GGUF sin pérdida, y que las variantes cuantizadas preservan markov_w1 en F16 para mantener la calidad de la cabeza Markov. La innovación técnica principal es la integración con el flag `--spec-type draft-dspark` de llama.cpp upstream, que permite cargar el drafter con `-md` sin modificar el motor ni el cliente.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa: propone tokens que el modelo objetivo Qwen3.5-2B verifica, con hasta 3,00 tokens aceptados por paso en la variante ganadora.
- Funciona como modelo borrador, no como generador autónomo: requiere un modelo objetivo Qwen3.5-2B en GGUF cargado en paralelo.
- Compatible con llama.cpp upstream que soporte `qwen35` y `--spec-type draft-dspark`.
- Soporta decodificación greedy y muestreo no greedy (T=1.0, top_p=0.95, top_k=20), con 1,386x de aceleración reportada en muestreo.
- Rendimiento especialmente alto en matemáticas (2,115x), extracción (1,829x) y coding (1,620x) según el desglose por categorías del autor.
- Capacidades multilingües: limitadas al inglés según los metadatos; el comportamiento en otros idiomas depende del modelo objetivo.
- No soporta tool calling, agentes ni visión por sí mismo; esas capacidades residen en el modelo objetivo.

## Casos de uso

- Servicio de chat de baja latencia: cargar el drafter junto a Qwen3.5-2B-Q4_K_M en llama-server con `-md` permite servir conversaciones multi-turno a 662 tok/s en RTX 4090, reduciendo el tiempo hasta el primer token percibido en produccion.
- Generación de código en pipelines de CI/CD: el desglose por categorías muestra 683,85 tok/s en coding (1,620x), adecuado para autocompletado y generación de tests en herramientas internas.
- Procesamiento por lotes de extracción de datos: con 773,02 tok/s en extracción (1,829x), resulta útil para tareas de parsing y estructurado de documentos en volumen.
- Razonamiento matemático asistido: la categoría math alcanza 894,20 tok/s (2,115x), lo que lo hace apropiado para asistentes de resolución de problemas con verificación del modelo objetivo.
- Despliegue en una sola GPU consumer: el pico de VRAM medido es de 3128 MiB con objetivo Q4_K_M, drafter y caché KV q8_0, por lo que cabe en GPUs de 8 GB o más.
- Evaluación comparativa de estrategias de decodificación: sirve como referencia para medir el impacto de DSpark frente a `ngram-mod` (1,585x) o al drafter oficial v1 (1,081x) en un mismo hardware.
- Prototipado de agentes conversacionales: aunque el drafter no implementa tool calling, acelera el modelo objetivo en tareas de razonamiento multi-paso (706,26 tok/s, 1,673x) dentro de bucles de agente.

## Benchmarks y rendimiento

Resultados del autor en RTX 4090 con llama.cpp upstream, 80 prompts MT-Bench, decodificación greedy, caché KV q8_0 y ajustes `--spec-draft-n-max 5 --spec-draft-p-min 0`:

| Arm | tok/s ponderado | vs Plain | vs v1 Q8_0 | Long. aceptada | VRAM pico (MiB) | Div. gran margen |
|---|---:|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frío) | 422,45 | baseline | — | — | — | — |
| ngram-mod | 417,87 | 0,989x | — | — | — | — |
| DSpark v1 Q8_0 oficial | 612,83 | 1,451x | baseline | 2,85 | 3348 | — |
| DSpark v2 Q4_0_DS2 + cabeza Q4_0 32K | 662,14 | 1,567x [1,497; 1,645] | 1,081x | 3,00 | 3128 | 0 |
| DSpark v2 Q4_K_S_DS2 + cabeza Q4_0 32K | 659,44 | 1,561x | 1,076x | 3,00 | 3130 | 0 |
| DSpark v2 Q4_K_M_DS2 + cabeza Q4_0 32K | 655,42 | 1,552x | 1,069x | 3,01 | 3136 | 0 |
| DSpark v2 Q3_K_M_DS2 + cabeza Q4_0 32K | 655,53 | 1,552x | 1,070x | 3,00 | 3110 | 0 |
| DSpark v2 Q8_0_DS2 (cabeza Q8_0, markov F16) | 645,00 | 1,527x | 1,052x | 2,90 | 3262 | 0 |
| DSpark v2 BF16 (sin perdida) | 606,87 | 1,437x | 0,990x | 2,90 | 3528 | 0 |

Desglose por categoría de la variante ganadora (Q4_0_DS2 + cabeza Q4_0 32K):

| Categoría | tok/s ponderado | vs Plain | Long. aceptada |
|---|---:|---:|---:|
| coding | 683,85 | 1,620x | 3,12 |
| extraction | 773,02 | 1,829x | 3,58 |
| humanities | 537,25 | 1,272x | 2,38 |
| math | 894,20 | 2,115x | 4,25 |
| reasoning | 706,26 | 1,673x | 3,23 |
| roleplay | 553,56 | 1,310x | 2,46 |
| stem | 609,22 | 1,443x | 2,73 |
| writing | 705,68 | 1,668x | 3,24 |

Muestreo no greedy (T=1.0, top_p=0.95, top_k=20, 16 prompts): objetivo en solitario 422,58 tok/s; drafter ganador 585,82 tok/s (1,386x, 2,64 de longitud aceptada). No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval o GSM8K, ya que el drafter no se evalúa como modelo generativo.

## Requisitos de hardware

- VRAM estimada: 3128 MiB de pico con objetivo Qwen3.5-2B-Q4_K_M, drafter Q4_0_DS2 y caché KV q8_0; el objetivo solo consume 1812 MiB y el drafter añade 1316 MiB.
- GPU recomendadas: RTX 4090 (hardware de las mediciones), A100 y H100 para mayor concurrencia; cualquier GPU consumer con 8 GB o más debería alojar la configuración medida.
- Cabe en GPU consumer: sí, con 8 GB de VRAM o superior usando objetivo Q4_K_M y drafter Q4_0_DS2.
- Opciones de despliegue: llama.cpp upstream con soporte `qwen35` y `--spec-type draft-dspark`; llama-server con `-md` para cargar el drafter; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 662,14 tok/s ponderado en RTX 4090 con MT-Bench greedy; 585,82 tok/s con muestreo T=1.0; el autor reporta una dispersión de solo 0,03% entre ejecuciones en frío.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput (RTX 4090, MT-Bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSpark v2 Q4_0_DS2 (este) | 347 M | ventana 2048, servicio 4096 | 662,14 tok/s (1,567x) | Apache 2.0 | GGUF en HF |
| DSpark v1 Q8_0 oficial (rasyosef) | no disponible | no disponible | 612,83 tok/s (1,451x) | Apache 2.0 | GGUF en HF |
| ngram-mod (llama.cpp) | no aplica | no aplica | 417,87 tok/s (0,989x) | no aplica | integrado en llama.cpp |
| Objetivo Qwen3.5-2B sin drafter | no disponible | no disponible | 422,45 tok/s (baseline) | Apache 2.0 | GGUF en HF (unsloth) |

## Limitaciones y advertencias

- No es un modelo generativo: sin un objetivo Qwen3.5-2B cargado en paralelo no produce salida útil.
- Requiere llama.cpp upstream con soporte `qwen35` y `--spec-type draft-dspark`; versiones anteriores no cargarán el drafter.
- Los benchmarks proceden de un único hardware (RTX 4090), un único conjunto de 80 prompts y una sola ejecución por brazo, aunque con orden A/B/B/A y dos líneas base en frío.
- El ajuste `--spec-draft-n-max 5 --spec-draft-p-min 0` se seleccionó sobre un conjunto de desarrollo sintético de 8 prompts, lo que puede no generalizar a otros dominios.
- Idiomas: metadatos solo en inglés; el rendimiento en castellano depende del modelo objetivo y no está medido.
- El autor no documenta sesgos, tasas de alucinación ni comportamiento en contextos largos más allá de la ventana deslizante de 2048 por capa.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de las cifras.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo Qwen3.5-2B por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-2B-DSpark-GGUF
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen3.5-2B
- Safetensors de origen del drafter: https://huggingface.co/rasyosef/Qwen3.5-2B-DSpark-v2
- GGUF del objetivo usados en el ejemplo: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Drafter v1 oficial: https://huggingface.co/rasyosef/Qwen3.5-2B-DSpark-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
