# SkootrAI/MiniCPM5-15B-A2.5B-premix

## Resumen

MiniCPM5-15B-A2.5B-premix es una cuantizacion mixta no oficial del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer disperso de tipo MoE desarrollado por OpenBMB y ModelBest. El empaquetado lo realiza SkootrAI (Skootr) y combina el modelo base con el drafter especulativo DSpark en un unico fichero de pesos de 8,70 GB, partiendo de los 30,87 GB en BF16 originales. El resultado es una reduccion de aproximadamente 3,5x en el espacio en disco y en los requisitos de memoria.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo MoE de 15B parametros totales con 2,5B parametros activos, lo que lo situa en la franja de eficiencia computacional alta por token generado. Por otro, ilustra un formato de pesos propietario, `.2sw`, que solo funciona con el motor de inferencia 2stroke del mismo autor, y que no es compatible con GGUF, Safetensors ni MLX. Esta restriccion es el dato mas importante para cualquier evaluacion tecnica.

El paquete incluye el drafter DSpark de 5 capas para decodificacion especulativa y el predictor de prefetch LES 2.0 de OpenBMB (35,4 MB), pensado para streaming de expertos desde NVMe en equipos con memoria unificada limitada. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (base MiniCPM5-15B-A2.5B) |
| Parametros totales | 15B (aproximado, segun nombre del modelo base) |
| Parametros activos | 2,5B (aproximado, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos MoE en NF4_g64 (4-bit) con imatrix de 4 dominios; atencion, expertos compartidos, MLP densa y cabeza de salida en q8 group-128; embeddings en q4 group-32 host-mapped; routers y norms en BF16/FP32; drafter en NVFP4 + q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.2sw` (exclusivo del motor 2stroke); no es GGUF, Safetensors ni MLX |

Otros datos del empaquetado: 160 expertos MoE con top-16 activos, 39.577 tensores, SHA-256 `ab00ccb7...46363`, tamano total 8,70 GB (8,11 GiB), de los cuales 1,11 GiB son pesos densos (1,35 GiB con el drafter), 6,53 GiB son expertos MoE enrutados y la tabla de embeddings va mapeada en host.

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) dispersa: 160 expertos por capa con enrutamiento top-16, mas expertos compartidos y una MLP densa. Los 15B parametros totales se reducen a unos 2,5B activos por token, lo que explica el throughput relativamente alto observado en el benchmark de decodificacion. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original; esos datos corresponden a la model card de openbmb/MiniCPM5-15B-A2.5B, que no se ha proporcionado.

La innovacion tecnica de este empaquetado concreto esta en la cuantizacion mixta por tipo de tensor: los expertos enrutados (la mayor parte del peso) van en NF4 de 4 bits con escalas de 64 elementos en formato F8_E4M3 y una imatrix calibrada en cuatro dominios (codigo, matematicas, WikiText-2 y UltraChat), mientras que las partes mas sensibles a la precision (atencion, expertos compartidos, cabeza de salida) se mantienen en 8 bits. Ademas se incluye el drafter DSpark de 5 capas para decodificacion especulativa y el predictor LES 2.0 de OpenBMB para prefetch de expertos desde almacenamiento NVMe, ambos opcionales y activados mediante flags (`--spec` y modo LRU respectivamente).

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas (no se detalla la lista de idiomas soportados).
- Razonamiento y generacion de codigo: la evaluacion de calidad reportada incluye dominios especificos de codigo y matematicas con divergencia KL baja frente a BF16.
- Decodificacion especulativa integrada mediante el drafter DSpark, que acelera la generacion cuando la tasa de aceptacion de borradores es alta.
- Streaming de expertos desde NVMe con el predictor LES 2.0, que permite ejecutar el modelo en equipos con memoria unificada muy limitada (probado en Apple A18 Pro con 8 GB).
- Servidor compatible con la API de OpenAI (`/v1`) a traves del motor 2stroke, con interfaz web de chat integrada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible; el pipeline declarado es unicamente text-generation.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo alta: con 8,70 GB en disco y cuantizacion de 4/8 bits, el modelo cabe en GPUs con 12-16 GB de VRAM, lo que permite ejecutar un MoE de 15B en hardware de gama alta de consumo en lugar de requerir un servidor con A100.
- Inferencia en hardware Apple Silicon: los benchmarks reportados en M1 Ultra (64 GB unificados) alcanzan 90,4 tok/s en decodificacion plana y hasta 102,8 tok/s con especulacion, lo que hace viable usarlo como asistente local en Mac Studio o MacBook Pro de gama alta.
- Servicio de API compatible con OpenAI: el motor 2stroke expone `/v1` con el identificador `minicpm5-15b-a2.5b`, de modo que se puede sustituir un endpoint remoto por uno local sin cambiar el codigo cliente.
- Prototipado de agentes y pipelines de codigo: el dominio de codigo es el que mejor conserva la calidad tras la cuantizacion (KL 0,0638, top-1 94,67%, dPPL +0,67%), por lo que es adecuado para generacion de codigo en entornos de desarrollo con requisitos de privacidad.
- Evaluacion de tecnicas de cuantizacion mixta: el paquete incluye una evaluacion de 32.736 tokens en cuatro dominios frente a BF16, lo que lo convierte en un caso de estudio util para investigadores que comparan esquemas NF4+q8 con imatrix.
- Ejecucion en dispositivos con memoria muy limitada mediante streaming NVMe: el modo LRU con LES 2.0 permite correr el modelo en un Apple A18 Pro con 8 GB, a 6,5 tok/s en decodificacion plana, util para pruebas de concepto en movilidad.
- Benchmarking de motores de inferencia: las cifras de prefill (hasta 7.124 tok/s en pp2048 sobre RTX PRO 6000 Blackwell) sirven como referencia para comparar 2stroke con vLLM, llama.cpp u otros motores sobre el mismo modelo base.

## Benchmarks y rendimiento

Calidad frente a BF16 (32.736 tokens evaluados, ventanas de 1.024 tokens):

| Dominio | KL | Top-1 agree | Top-5 agree | PPL BF16 | PPL premix | dPPL |
|---|---:|---:|---:|---:|---:|---:|
| Codigo | 0,0638 | 94,67% | 99,77% | 1,6976 | 1,7090 | +0,67% |
| Matematicas | 0,0273 | 94,99% | 99,87% | 2,6926 | 2,7345 | +1,55% |
| WikiText-2 | 0,0379 | 90,85% | 99,83% | 10,8413 | 11,0505 | +1,93% |
| UltraChat | 0,0242 | 93,46% | 99,91% | 4,7870 | 4,8003 | +0,28% |
| Global | 0,0383 | 93,49% | 99,84% | - | - | +1,11% |

Throughput en 2stroke (v2026.12.11, temperatura 0, KV cache turbo4 de 4 bits):

| Hardware | pp512 | pp2048 | Decode plano | Decode especulativo |
|---|---:|---:|---:|---:|
| RTX PRO 6000 Blackwell (96 GB) | 6.645 tok/s | 7.124 tok/s | 341,5 tok/s | 327,1-354,7 tok/s |
| Radeon AI PRO R9700 (32 GB) | 2.726 tok/s | 2.774 tok/s | 137,0 tok/s | 134,6-136,0 tok/s |
| Apple M1 Ultra (64 GB) | 1.326 tok/s | 1.413 tok/s | 90,4 tok/s | 95,9-102,8 tok/s |
| Strix Halo iGPU | 1.691 tok/s | 1.735 tok/s | 44,5 tok/s | 47,8-66,1 tok/s |
| Apple A18 Pro (8 GB, NVMe LRU) | 96,6 tok/s | 146,5 tok/s | 6,5 tok/s | 6,2-6,3 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; solo se reportan metricas de divergencia frente al modelo BF16 y de throughput del motor.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8,7 GB para los pesos en disco; en GPU dedicada se necesita ademas espacio para el KV cache (turbo4 de 4 bits en los benchmarks) y buffers de activacion, por lo que 12-16 GB de VRAM es un objetivo realista.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para maximo throughput; Radeon AI PRO R9700 (32 GB) como alternativa AMD; cualquier GPU consumer con 12-16 GB o mas deberia poder cargar los pesos, aunque no se han publicado mediciones en RTX 4090 o similares.
- Cabe en GPU consumer: si, previsiblemente en RTX 4080/4090, RTX 3090 y modelos con 16 GB o mas, dado el tamano de 8,7 GB; no hay cifras publicadas para estas tarjetas.
- Memoria unificada: probado en Apple M1 Ultra (64 GB) y en Strix Halo; en Apple A18 Pro con 8 GB funciona solo mediante streaming NVMe con el predictor LES 2.0.
- Opciones de despliegue: exclusivamente el motor 2stroke (CLI `2stroke pull`, `2stroke chat`, `2stroke serve`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el prefill en pp2048 varia entre 146,5 tok/s (A18 Pro con streaming) y 7.124 tok/s (RTX PRO 6000 Blackwell).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-premix (este) | 15B | 2,5B | no disponible | `.2sw` | Apache 2.0 | Solo motor 2stroke; 8,70 GB |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | 15B | 2,5B | no disponible | Safetensors | Apache 2.0 | 30,87 GB; compatible con vLLM, TGI, etc. |
| openbmb/MiniCPM5-15B-A2.5B-DSpark | 15B | 2,5B | no disponible | Safetensors | Apache 2.0 | Variante con drafter especulativo |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion mas directa es con el modelo base sin cuantizar: misma arquitectura y licencia, pero el premix reduce el tamano 3,5x a costa de una perdida de calidad medida de +1,11% en perplejidad global y de quedar atado al motor 2stroke. Frente a otros MoE de la misma franja (por ejemplo, variantes de la familia Mixtral o Qwen-MoE) no hay datos en la informacion proporcionada para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Dependencia total del motor 2stroke: el fichero `.2sw` no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni transformers. Migrar a otro motor exige volver al modelo base en BF16 o a otra cuantizacion.
- Cuantizacion no oficial: el empaquetado lo realiza SkootrAI, no OpenBMB ni ModelBest; no hay garantia de soporte ni de mantenimiento a largo plazo.
- Perdida de calidad medible: +1,11% de perplejidad global y top-1 agree del 93,49% frente a BF16; el dominio de WikiText-2 es el mas afectado (+1,93%).
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como cualquier modelo generativo, requiere validacion en produccion.
- Sesgos conocidos: no disponible; la model card no documenta evaluaciones de sesgo.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del ingles.
- Longitud de contexto: no disponible; no se puede planificar el uso en conversaciones multi-turno largas sin consultar la model card del modelo base.
- Tool calling y function calling: no confirmados en la informacion disponible; verificar antes de disenar agentes.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantizacion no oficial conviene revisar los terminos del modelo base y del motor 2stroke por separado.
- Fecha del empaquetado: creado en diciembre de 2026, sin descargas ni likes; no hay evidencia de uso en produccion ni de validacion independiente de las cifras reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SkootrAI/MiniCPM5-15B-A2.5B-premix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante con drafter: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Motor de inferencia 2stroke: https://github.com/SkootrAI/2stroke
- Script de instalacion: https://skootr.ai/2stroke.sh
- Sitio del empaquetador: https://skootr.ai
