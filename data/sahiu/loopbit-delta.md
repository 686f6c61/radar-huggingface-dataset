# Sahiu/LoopBit-Delta

## Resumen

LoopBit-Delta es un modelo de lenguaje experimental entrenado desde cero por el usuario Sahiu, publicado bajo licencia MIT en Hugging Face. Su interes no esta en la calidad de generacion —el entrenamiento es minimo, 65,5 millones de tokens— sino en la arquitectura: combina capas lineales ternarias nativas de 1,58 bits, un mezclador de secuencias SSM con recurrencia lineal de memoria constante y profundidad en bucle con pesos compartidos.

El objetivo declarado es demostrar un paradigma alternativo al transformer con cache KV creciente: ejecucion en CPU pura con un pico de RAM de 25,3 MiB para 12 capas efectivas y un estado de inferencia fijo de 2,57 MiB independientemente de la longitud de contexto. El checkpoint empaquetado en binario ocupa 18,46 MiB.

Es relevante ahora como prueba de concepto reproducible: con solo 43,4 millones de parametros unicos y un presupuesto de entrenamiento diminuto, el autor reporta perplejidades comparables a un transformer BF16 de 40,9 millones de parametros, con una huella de memoria cuatro veces menor. No es un modelo apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida custom: capas lineales ternarias 1,58-bit (BitLinear) + SSM con recurrencia lineal (GatedDeltaSSM) + transformer con pesos compartidos en bucle |
| Parametros totales | 43,4 M unicos (30.670.848 pesos ternarios) |
| Parametros activos | No es MoE; 4 bloques unicos reutilizados con R=3 bucles (12 capas efectivas) |
| Longitud de contexto | No disponible (el autor evalua hasta 65.536 tokens con estado constante) |
| Tipos de cuantizacion | Ternaria nativa {-1, 0, +1} empaquetada a 1,600 bits/peso; embeddings int8 con cuantizacion absmax |
| Idiomas soportados | No disponible (tokenizador ByteLevel BPE de 16.384 tokens) |
| Licencia | MIT |
| Formato de pesos | Binario propietario `.lbit` (18,46 MiB); el repo pesa 0,2 GB |

## Arquitectura y entrenamiento

LoopBit-Delta fusiona tres tecnicas. En primer lugar, capas lineales ternarias nativas BitLinear con valores {-1, 0, +1}, entrenadas con Straight-Through Estimator y cuantizacion de activaciones int8 absmax, sin cuantizacion post-hoc; la distribucion final es equilibrada (-1: 33,5 %, 0: 32,8 %, +1: 33,7 %) y los pesos se empaquetan a razon de 5 trits por byte (3^5 = 243 <= 255), equivalentes a 1,600 bits por peso. En segundo lugar, un mezclador de secuencias GatedDeltaSSM que sustituye la atencion softmax y el cache KV por una convolucion causal depthwise de kernel k=4 mas una recurrencia lineal multi-cabeza con normalizacion L2 y compuertas (S_t = alpha_t S_{t-1} + beta_t k_t tensor v_t), entrenada con un scan paralelo por chunks en GPU y con estado fijo de 2,57 MiB en inferencia. En tercer lugar, profundidad en bucle con pesos compartidos: solo 4 bloques unicos almacenados y R=3 iteraciones (12 capas efectivas), con embeddings por bucle aprendidos, compuertas de escala, una cabeza de halting adaptativa y supervision profunda en cada iteracion.

El entrenamiento se hizo desde cero en una AMD Instinct MI300X con 65,5 millones de tokens sobre un corpus mixto de FineWeb-Edu, codigo Python, razonamiento matematico de GSM8K, tool calling formato Hermes y JSON, e instrucciones Alpaca. El tokenizador es un ByteLevel BPE de 16.384 tokens. En la model card no se detallan tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en tareas basicas de continuacion y completado.
- Generacion de codigo Python a nivel elemental (el ejemplo publicado se limita a una inversion de cadena con slicing).
- Razonamiento matematico basico (perplejidad de 9,86 en el subconjunto de matematicas del corpus de evaluacion).
- Tool calling en formato JSON, con etiquetas think para trazar el razonamiento previo a la llamada a herramienta.
- Profundidad de razonamiento ajustable en tiempo de inferencia: cambiar R entre 1 y 4 modifica la profundidad efectiva sin cargar pesos adicionales.
- Ejecucion en CPU pura sin PyTorch ni GPU, con estado de memoria constante respecto a la longitud de contexto.
- Capacidades multilingues: no disponible; no hay datos ni corpus de entrenamiento multilingue declarados.

## Casos de uso

- Demostracion academica de cuantizacion ternaria nativa: LoopBit-Delta sirve para estudiar como el entrenamiento con Straight-Through Estimator converge a una distribucion ternaria equilibrada sin colapso post-hoc, ya que el checkpoint y el codigo de entrenamiento documentan el reparto exacto de trits.
- Investigacion sobre SSM y recurrencia lineal: su mezclador GatedDeltaSSM con estado fijo permite experimentar con alternativas a la atencion softmax en contextos largos (hasta 65.536 tokens evaluados) sin el coste de cache KV.
- Validacion de profundidad en bucle con pesos compartidos: la ablacion publicada (R=1 a R=4) reduce la perplejidad global un 21,1 % al pasar de R=1 a R=3 sin parametros adicionales, lo que lo convierte en una plataforma para replicar tecnicas de "pensar iterando".
- Pruebas de inferencia en entornos de recursos extremos: el runner C++ con OpenMP ocupa 25,3 MiB de pico y alcanza 33,41 tokens/s en 20 nucleos con R=3, adecuado para validar despliegue en dispositivos sin GPU.
- Prototipado de agentes con tool calling: los ejemplos de la model card muestran llamadas JSON delimitadas por etiquetas tool_call junto a etiquetas think, utiles para estudiar formatos de razonamiento y accion en modelos pequenos.
- Estudio de empaquetado binario de pesos: el formato .lbit a 1,600 bits por peso con 5 trits por byte es un caso practico para investigar almacenamiento y carga de modelos fuera del ecosistema de safetensors.

## Benchmarks y rendimiento

Comparacion controlada publicada por el autor (entrenamiento identico de 65,5 millones de tokens por modelo):

| Modelo | Arquitectura | Parametros unicos | Profundidad efectiva | Tamano de pesos | Estado a 65K de contexto | Perplejidad global | Texto | Codigo | Matematicas | Tool |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LoopBit-Delta | Ternaria 1,58-bit + SSM O(1) + 4x3 en bucle | 43,4 M | 12 | 18,46 MiB | 2,57 MiB (constante) | 12,27 | 60,47 | 8,91 | 9,86 | 4,45 |
| Baseline TF-4L | Transformer BF16 RoPE estandar | 40,9 M | 4 | 78,0 MiB | 768,0 MiB (O(T)) | 11,80 | 61,35 | 8,17 | 9,82 | 4,27 |
| Baseline TF-12L | Transformer BF16 RoPE estandar | 97,5 M | 12 | 186,0 MiB | 2.304,0 MiB (O(T)) | 11,17 | 56,19 | 7,47 | 9,00 | 4,20 |

Ablacion de profundidad en bucle (mismos pesos, sin RAM adicional):

| Bucles R | Profundidad efectiva | Perplejidad global | Codigo | Matematicas | Tool |
|---:|---:|---:|---:|---:|---:|
| 1 | 4 capas | 15,60 | 11,43 | 10,57 | 4,70 |
| 2 | 8 capas | 13,87 | 9,31 | 9,67 | 4,19 |
| 3 (entrenado) | 12 capas | 12,31 | 9,24 | 9,88 | 4,54 |
| 4 (extrapolado) | 16 capas | 14,12 | 9,53 | 9,91 | 4,44 |

Nota: la tabla comparativa del autor reporta perplejidad global de 12,27 para LoopBit-Delta con R=3, mientras que la ablacion indica 12,31 para la misma configuracion; la discrepancia no esta explicada en la model card.

Escalado de memoria constante (batch=1):

| Longitud de contexto | Estado LoopBit-Delta | Cache KV TF-4L | Cache KV TF-12L |
|---:|---:|---:|---:|
| 256 | 2,57 MiB | 3,00 MiB | 9,00 MiB |
| 1.024 | 2,57 MiB | 12,00 MiB | 36,00 MiB |
| 4.096 | 2,57 MiB | 48,00 MiB | 144,00 MiB |
| 16.384 | 2,57 MiB | 192,00 MiB | 576,00 MiB |
| 65.536 | 2,57 MiB | 768,00 MiB | 2.304,00 MiB |

No hay resultados publicados en benchmarks estandar como MMLU, HumanEval o GSM8K; las cifras anteriores son perplejidades sobre subconjuntos del propio corpus de evaluacion del autor.

## Requisitos de hardware

- VRAM para inferencia: 0 (el runner documentado es CPU pura con C++; no se publican pesos en safetensors ni GGUF para GPU).
- Memoria principal: 25,3 MiB de pico de proceso con R=3 (12 capas efectivas) y 23,6 MiB con R=1 (4 capas efectivas).
- GPU recomendadas: no aplica para el runner C++; el entrenamiento se realizo en una AMD Instinct MI300X y no se publican requisitos de entrenamiento reproducibles.
- Computadora de consumo: cabe en cualquier CPU, incluidos sistemas embebidos o de placa unica, dado el tamano de 18,46 MiB en disco.
- Opciones de despliegue: runner C++ propietario `infer_cpu.cpp` compilado con `g++ -O3 -march=native -fopenmp -std=c++17`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: con `OMP_NUM_THREADS=4`, 7,72 tokens/s con R=3 y 22,59 tokens/s con R=1; con 20 nucleos, 33,41 tokens/s con R=3 y 96,04 tokens/s con R=1.

## Comparativa con modelos similares

| Criterio | LoopBit-Delta | Baseline TF-4L | Baseline TF-12L |
|---|---|---|---|
| Parametros unicos | 43,4 M | 40,9 M | 97,5 M |
| Profundidad efectiva | 12 capas (4 bloques x R=3) | 4 capas | 12 capas |
| Cuantizacion | Ternaria nativa 1,58-bit | BF16 | BF16 |
| Tamano en disco | 18,46 MiB | 78,0 MiB | 186,0 MiB |
| Estado a 65K de contexto | 2,57 MiB constante | 768,0 MiB | 2.304,0 MiB |
| Perplejidad global | 12,27 | 11,80 | 11,17 |
| Perplejidad texto | 60,47 | 61,35 | 56,19 |
| Perplejidad codigo | 8,91 | 8,17 | 7,47 |
| Licencia | MIT | No disponible | No disponible |
| Disponibilidad | Publico en Hugging Face | Baseline interno del autor | Baseline interno del autor |

Los baselines no son checkpoints publicados sino controles del mismo experimento del autor, por lo que no hay modelos externos comparables con datos verificables. No se dispone de comparativas con BitNet b1.58 de Microsoft ni con SSM conocidos como Mamba en la informacion disponible.

## Limitaciones y advertencias

- Prototipo de investigacion: 43,4 M de parametros y 65,5 M de tokens de entrenamiento; no es un modelo apto para produccion ni para tareas abiertas.
- Riesgo alto de alucinacion y de incoherencia fuera de los dominios del corpus (FineWeb-Edu, codigo Python, GSM8K, tool calling Hermes, instrucciones Alpaca).
- Sin datos sobre sesgos; el corpus no esta documentado en composicion detallada ni en filtrado.
- Longitud de contexto no especificada como limite contractual: aunque la arquitectura soporta secuencias largas con estado constante, la calidad a esas longitudes no esta cuantificada.
- Idiomas: no disponible; el unico ejemplo publicado es en ingles.
- Ejemplos de generacion muy limitados (una funcion Python y una llamada JSON) y sin evaluacion en benchmarks estandar como MMLU o HumanEval.
- Licencia MIT: permite uso comercial, pero el formato de pesos `.lbit` y el runner C++ propietario limitan la interoperabilidad con herramientas del ecosistema.
- Inconsistencia numerica no explicada entre la perplejidad global de la tabla comparativa (12,27) y la de la ablacion (12,31) para R=3.
- Sin soporte documentado en runners estandar (vLLM, llama.cpp, Ollama, TGI); requiere compilar el codigo C++ del autor.
- Proyecto con 0 descargas y 0 likes en Hugging Face y creado en la misma fecha de consulta: sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sahiu/LoopBit-Delta
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
