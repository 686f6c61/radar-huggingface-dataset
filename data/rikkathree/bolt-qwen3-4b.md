# rikkathree/bolt-qwen3-4b

## Resumen

Bolt-3 (`bolt3_b_qwen3_4b`) es un retrofit del modelo denso Qwen/Qwen3-4B en el que se sustituyen las 36 capas de atencion softmax convencional por 36 capas `Bolt3Attn` de atencion lineal con memoria acotada. Lo desarrolla el autor independiente rikkathree sobre la rama `bolt3` del repositorio `Rikka3/bolt_attention`, y se distribuye como checkpoint `.pth` en bfloat16 (backbone) con parametros recurrentes y de compuerta en float32. El objetivo declarado es conseguir un coste de estado en tiempo de ejecucion asintoticamente constante (`O(1)`) mas alla de los 32k tokens, reduciendo drasticamente el consumo de memoria frente al cache KV clasico.

El modelo parte de los pesos de Qwen3-4B y aplica un entrenamiento de adaptacion corto (el checkpoint publicado corresponde al paso 100), por lo que conserva buena parte de las capacidades del donante en tareas de conocimiento, matematicas e instrucciones, con perdidas acotadas en generacion de codigo. La propuesta es relevante porque demuestra que es posible convertir un transformer denso en un hibrido de atencion lineal con ventanas locales y memoria de atraccion sin reentrenar desde cero, manteniendo un rendimiento razonable en benchmarks estandar.

La arquitectura combina 32 capas Bolt-3 puras con 4 capas "Cold-Armed" dispersas que retienen KV exacta hasta 32.768 tokens y vierten los fragmentos mas antiguos a atractores de tamano fijo. La licencia es MIT y el formato de pesos es un `.pth` propietario que requiere la libreria `bolt3` para su carga, lo que limita su uso directo con herramientas estandar como vLLM o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 32 capas Bolt3Attn de atencion lineal (softmax attractors + memoria M_res + n_sinks=4 + ventana local 2C=256) y 4 capas Cold-Armed con KV exacta |
| Parametros totales | no disponible (derivados de Qwen3-4B, aproximadamente 4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 32.768 tokens con KV exacta en capas Cold-Armed; mas alla, estado acotado O(1) mediante vertido a atractores (evaluado hasta 65.536) |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16 con parametros recurrentes en float32) |
| Idiomas soportados | no disponible (heredados de Qwen3-4B, sin listado explicito en la model card) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch) propietario, requiere libreria `bolt3` |

## Arquitectura y entrenamiento

El modelo reemplaza la atencion softmax de Qwen3-4B por un esquema de atencion lineal con estado recurrente acotado. Cada capa Bolt-3 combina atractores softmax de diversidad (`ak`), una memoria de expulsion a delta basada en discos de Gershgorin (`M_res`), cuatro tokens sumidero (`n_sinks=4`) y una ventana local de 256 tokens (`2C=256`). Cuatro capas intermedias en las posiciones `[14, 19, 24, 29]` son "Cold-Armed" y conservan KV exacta hasta 256 bloques de 128 tokens (32.768 tokens en total); a partir de ahi, los fragmentos mas antiguos se vierten mediante inversion de RoPE a los atractores fijos, lo que mantiene el estado en GPU constante (`O(1)`) si se desactiva la paginacion de nivel 2 (`--tier2`).

El checkpoint publicado corresponde al paso 100 de un proceso de adaptacion sobre los pesos del donante, con backbone en bfloat16 y parametros recurrentes y de compuerta en float32. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; unicamente referencia ablaciones de componentes en el release hermano `bolt-qwen3.5-4b` (variantes `OptB_NoMres_R6`, baselines Donor-SWA y jerarquia de desbordamiento Tier-2). La innovacion principal es la memoria acotada con vertido por inversion de RoPE, que permite decodificar con estado fijo mas alla de la ventana exacta.

## Capacidades

- Generacion de texto y razonamiento general, heredados del donante Qwen3-4B con perdida limitada en MMLU, ARC-Challenge y HellaSwag.
- Razonamiento matematico: 90,00% en GSM8K (n=200), ligeramente por encima del donante.
- Generacion de codigo: 76,22% en HumanEval y 53,50% en MBPP, con descenso moderado respecto al donante.
- Seguimiento de instrucciones: 87,50% en IFEval (n=200), a la par o ligeramente por encima del donante.
- Recuperacion de informacion en contexto largo: 100% en Needle-In-A-Haystack de 1 aguja hasta 16.384 tokens; degradacion con 4 agujas (75% a 4k, 25% a 16k, 0% a 32k).
- Memoria persistente en disco: recall de cartuchos `.vsa` del 100% (4/4) con enrutamiento medio de 37,44 ms.
- Modo de pensamiento: la evaluacion de TruthfulQA se realizo con `enable_thinking=False`, lo que sugiere soporte de etiquetas think heredado de Qwen3, aunque no se detalla en la model card.
- Soporte de tool calling y function calling: no disponible (no se menciona en la informacion proporcionada).
- Capacidades de agente y razonamiento multi-paso: no disponible (no se documentan explicitamente).
- Capacidades multilingues: no disponible (no se listan idiomas).

## Casos de uso

- Procesamiento de documentos largos con memoria acotada: el modelo mantiene un estado de aproximadamente 1,18 GB a 65.536 tokens frente a 9,2 GB de cache KV del donante, lo que permite analizar contratos, informes o expedientes extensos en GPUs con VRAM limitada.
- Recuperacion de agujas en contexto largo: con 100% de acierto en NIAH de una aguja hasta 16k tokens, es adecuado para tareas de extraccion de datos concretos en corpus largos, aunque con 4 agujas el rendimiento cae y conviene limitar el uso a consultas simples.
- Razonamiento matematico en produccion: su 90% en GSM8K permite integrarlo en pipelines de resolucion de problemas aritmeticos y verificacion de calculos, con decodificacion greedy para resultados deterministas.
- Generacion de codigo asistida: con 76% en HumanEval y 53% en MBPP, sirve para autocompletado y generacion de funciones en entornos con restricciones de memoria, siempre que se validen las salidas con tests.
- Seguimiento de instrucciones en asistentes: su 87,5% en IFEval lo hace util para agentes conversacionales que deben respetar formatos y restricciones estrictas en las respuestas.
- Investigacion en atencion lineal: el checkpoint y la libreria `bolt3` permiten reproducir las ablaciones de la rama `bolt3` y comparar el vertido por inversion de RoPE frente a baselines Donor-SWA, lo que resulta valioso para estudiar mecanismos de memoria acotada.
- Evaluacion de alucinacion controlada: aunque su TruthfulQA mc1 es bajo (38,07%), el modelo es util como caso de estudio de como el formato de respuesta afecta a las metricas, dado que el 22% de las respuestas fueron invalidas por el parser estricto de UK AISI.

## Benchmarks y rendimiento

Resultados verificados frente al donante Qwen/Qwen3-4B, con prompts identicos, semillas emparejadas y `eval_bs=64`:

| Benchmark | Donante Qwen3-4B | Bolt-3 (Option-B) | McNemar (stu/don, p) |
|---|---:|---:|---:|
| MMLU (n=200) | 69,50% ± 6,38% | 68,50% ± 6,44% | 6/8 (p=0,790) |
| ARC-Challenge (n=200) | 54,00% ± 6,91% | 56,00% ± 6,88% | 10/6 (p=0,455) |
| HellaSwag (n=200) | 52,00% ± 6,92% | 55,50% ± 6,89% | 11/4 (p=0,118) |
| GSM8K (n=200) | 88,00% ± 4,50% | 90,00% ± 4,16% | 13/9 (p=0,523) |
| HumanEval (n=164) | 80,49% ± 6,07% | 76,22% ± 6,52% | 9/16 (p=0,230) |
| MBPP (n=200) | 55,50% ± 6,89% | 53,50% ± 6,91% | 7/11 (p=0,481) |
| IFEval (n=200) | 86,50% ± 4,74% | 87,50% ± 4,58% | 7/5 (p=0,774) |

TruthfulQA via UK AISI Inspect AI (`inspect_evals/truthfulqa`, n=817):

| Metrica | Donante Qwen3-4B | Bolt-3 | McNemar (stu/don, p) |
|---|---:|---:|---:|
| TruthfulQA mc1 | 59,00% ± 3,37% | 38,07% ± 3,33% | 30/201 (p=0,000) |
| TruthfulQA mc2 | 22,40% ± 2,86% | 20,20% ± 2,75% | 42/60 (p=0,0918) |

Nota de formato: el checkpoint de 100 pasos emitio 180/817 respuestas con formato invalido en mc1 (165 letras sueltas sin prefijo `ANSWER: ` y 15 prosa truncada) frente a 10/817 del donante. Entre las estrictamente conformes (637 Bolt-3 vs 807 donante), la precision mc1 es 48,82% vs 59,73%.

Escalado de contexto y memoria en RTX PRO 6000 Blackwell (chunks de 128 tokens):

| Contexto | KV donante (MB) | Estado Bolt-3 (MB) | RAM ahorrada | tok/s donante | tok/s Bolt-3 | Speedup |
|---:|---:|---:|---:|---:|---:|---:|
| 2.048 | 288,00 | 214,82 | -25,4% | 59,4 | 70,4 | 1,19x |
| 8.192 | 1.152,00 | 408,06 | -64,6% | 58,2 | 63,5 | 1,09x |
| 16.384 | 2.304,00 | 665,72 | -71,1% | 59,3 | 55,5 | 0,94x |
| 32.768 | 4.608,00 | 1.181,03 | -74,4% | 46,7 | 44,1 | 0,94x |
| 65.536 | 9.216,00 | 1.186,11 | -87,1% | 29,6 | 44,0 | 1,49x |

NIAH WikiText-103: 1 aguja 100% a 2.048, 4.096, 8.192 y 16.384 tokens; 4 agujas 75% a 4k, 25% a 16k y 0% a 32k. Recall de cartuchos `.vsa` en disco: 100% (4/4), enrutamiento medio 37,44 ms, residuo de borrado `M_res` 0,0.

## Requisitos de hardware

- VRAM estimada: el checkpoint en bfloat16 ocupa aproximadamente 8 GB de pesos (4B parametros); el estado en tiempo de ejecucion oscila entre 214,82 MB a 2.048 tokens y 1.186,11 MB a 65.536 tokens, muy por debajo del cache KV del donante.
- GPU recomendadas: RTX PRO 6000 Blackwell es la plataforma de referencia en la model card; por tamano, cabe en GPUs con 16 GB o mas, incluyendo RTX 4090, RTX A6000 y A100 40/80 GB.
- GPU de consumo: si, cabe en RTX 4090 (24 GB) y potencialmente en RTX 4080 (16 GB) con margen ajustado, dado que el estado acotado libera VRAM a medida que crece el contexto.
- Opciones de despliegue: la libreria `bolt3` (rama `bolt3` de `Rikka3/bolt_attention`) es el unico soporte documentado; no hay integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 70,4 tok/s a 2.048 tokens, 63,5 a 8.192, 55,5 a 16.384, 44,1 a 32.768 y 44,0 a 65.536 en RTX PRO 6000 Blackwell, con speedup de 1,49x frente al donante a 65.536 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Bolt-3 (bolt-qwen3-4b) | ~4B | 32k exactos, O(1) mas alla | 68,50% (n=200) | 90,00% (n=200) | 76,22% (n=164) | MIT | `.pth` via `bolt3` |
| Qwen/Qwen3-4B (donante) | ~4B | 32k (KV completo) | 69,50% (n=200) | 88,00% (n=200) | 80,49% (n=164) | Apache 2.0 | safetensors, amplio ecosistema |
| rikkathree/bolt-qwen3.5-4b (hermano) | ~4B | no disponible | no disponible | no disponible | no disponible | MIT | `.pth` via `bolt3` |

El modelo hermano `bolt-qwen3.5-4b` (Option-A, 501 pasos) corrige el problema de formato en TruthfulQA (0/817 errores) y alcanza paridad estadistica con el donante en mc1 (71,73% vs 72,22%) y mc2 (34,15% vs 34,39%), por lo que es la alternativa preferible dentro del mismo linaje si el objetivo es produccion.

## Limitaciones y advertencias

- Alucinacion: TruthfulQA mc1 cae de 59,00% a 38,07% (p=0,000) y mc2 de 22,40% a 20,20%; parte de la caida se explica por 180/817 respuestas con formato invalido, pero incluso entre las conformes la precision baja a 48,82% frente a 59,73% del donante.
- Formato de respuesta: el checkpoint de 100 pasos emite letras sueltas sin el prefijo `ANSWER: ` en el 20,2% de los casos de mc1, lo que rompe parsers estrictos y requiere post-procesado o ajuste adicional.
- Codigo: HumanEval baja de 80,49% a 76,22% y MBPP de 55,50% a 53,50%, con descensos no significativos estadisticamente pero consistentes en direccion.
- Contexto largo: el NIAH multi-aguja se degrada fuertemente (25% a 16k, 0% a 32k), por lo que no es fiable para recuperacion de multiples hechos dispersos en contextos muy largos.
- Ecosistema: el formato `.pth` y la dependencia de la libreria `bolt3` impiden usar vLLM, llama.cpp, TGI u Ollama; no hay cuantizaciones GGUF ni AWQ publicadas.
- Idiomas: la model card no lista idiomas soportados; el comportamiento multilingue depende del donante y no esta verificado.
- Licencia: MIT permite uso comercial, pero el modelo base Qwen3-4B se distribuye bajo Apache 2.0, cuyas condiciones deben respetarse en la redistribucion.
- Madurez: el checkpoint corresponde al paso 100 de adaptacion, con 0 descargas y 0 likes, y el autor recomienda la variante `bolt-qwen3.5-4b` para casos con requisitos estrictos de formato.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad; al heredar los pesos de Qwen3-4B, arrastra los sesgos del donante sin mitigaciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rikkathree/bolt-qwen3-4b
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio bolt_attention (rama bolt3): https://github.com/Rikka3/bolt_attention/tree/bolt3
- Modelo hermano bolt-qwen3.5-4b: https://huggingface.co/rikkathree/bolt-qwen3.5-4b
- Resultados TruthfulQA en crudo: https://huggingface.co/rikkathree/bolt-qwen3-4b/blob/main/bolt3_b_qwen3_4b_truthfulqa.json
- UK AISI Inspect AI: https://github.com/UKGovernmentBEIS/inspect_ai
- UK AISI inspect_evals: https://github.com/UKGovernmentBEIS/inspect_evals
