# niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

Dory2.0-4B es un modelo de lenguaje de 4.116.202.816 parametros (~4B) desarrollado por NVIDIA Labs, distribuido en este repositorio en versiones cuantizadas en formato GGUF por NIRU AI, un laboratorio independiente con sede en India. El modelo emplea una arquitectura hibrida "looped" (recurrente latente) que repite un bloque de 24 capas intermedias entre 14 capas de entrada y 14 capas de salida, permitiendo ajustar el computo por token sin cambiar los pesos.

El repositorio niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF ofrece 11 cuantizaciones (desde Q8_0 hasta Q2_K) con matriz de importancia (imatrix) generada sobre 307 tensores y 8.000 fragmentos, ademas de un binario precompilado de llama.cpp con soporte CUDA 7.5/T4. El modelo esta orientado a generacion de texto conversacional y despliegue en dispositivos de borde (edge AI), con una ventana de contexto de 256K tokens segun los badges de la model card.

Su relevancia radica en combinar un modelo base de NVIDIA con cuantizaciones de alta fidelidad (la Q8_0 conserva un 99,9% de cercania al BF16 segun KLD) y en la peculiaridad tecnica de la arquitectura recurrente, que requiere un fork especifico de llama.cpp mientras se integra upstream. A fecha de actualizacion (24-12-2026) acumula 10.237 descargas y 16 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida looped (recurrente latente): 14 capas de entrada + 24 capas intermedias repetidas + 14 capas de salida |
| Parametros totales | 4.116.202.816 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (segun badge de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Q2_K; imatrix incluida |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (tag Hub: other) |
| Formato de pesos | GGUF (safetensors / BF16 en el modelo base no cuantizado) |

## Arquitectura y entrenamiento

Dory2.0-4B utiliza una arquitectura hibrida "looped" o recurrente latente: el modelo ejecuta 14 capas de entrada, repite el mismo bloque de 24 capas intermedias y finaliza con 14 capas de salida. El numero de repeticiones se controla mediante el parametro `dory2.num_loops`: con `1` se procesan 52 capas por token (minimo computo), con `2` (valor recomendado por defecto) 76 capas por token, y con `4` (valor por defecto si no se sobrescribe) hasta el maximo de precision. Este mecanismo permite escalar el computo por token sin modificar los pesos ni el tamano del fichero.

No se dispone de informacion publicada en la documentacion proporcionada sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco detalla la funcion de atencion ni si el bloque recurrente emplea atencion lineal u otra variante. La cuantizacion de NIRU AI se ha generado con matriz de importancia (imatrix) sobre 307 tensores y 8.000 fragmentos con `k=2` y `v2_clean_cot`, evaluada mediante `llama-perplexity` con divergencia KL frente a logits BF16 de NVIDIA (BF16 PPL = 5,9385, 50 fragmentos, `n_ctx=512`, `dory2.num_loops=2`, CUDA 7.5 / T4).

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno (pipeline text-generation, tags "chat" y "conversational").
- Razonamiento con "thinking mode" implicito: la imatrix se construyo con `v2_clean_cot`, lo que sugiere entrenamiento o evaluacion sobre cadenas de pensamiento; la model card no detalla etiquetas think explicitas.
- Ajuste de computo por token mediante el parametro `dory2.num_loops` (1, 2 o 4), lo que permite intercambiar precision por velocidad.
- Ventana de contexto de 256K tokens segun la model card, adecuada para documentos largos.
- Despliegue en dispositivos de borde (edge AI) gracias a las cuantizaciones de 2 a 8 bits.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente conversacional local en portatiles o telefonos: con cuantizacion Q4_K_M (2,69 GB) o IQ3_M (2,11 GB), el modelo cabe en 4-8 GB de RAM y ofrece generacion de texto en ingles sin conexion a servidores externos, adecuado para aplicaciones de chat offline.
- Analisis de documentos largos en una sola pasada: la ventana de 256K tokens permite procesar manuales, informes tecnicos o libros completos sin fragmentacion, tal como declara la model card.
- Prototipado rapido con llama.cpp: los ficheros GGUF son directamente compatibles con `llama-cli` y `llama-server` (usando el binario precompilado incluido), lo que facilita montar una API local compatible con endpoints en minutos.
- Investigacion de arquitecturas recurrentes: el parametro `dory2.num_loops` permite estudiar el efecto del computo extra por token sobre la calidad sin reentrenar, util en proyectos academicos sobre recurrencia latente.
- Generacion de cuantizaciones personalizadas: la imatrix incluida (`Dory2.0-4B-imatrix.gguf`, 307 tensores, 8.000 fragmentos) sirve para que otros desarrolladores generen sus propias cuantizaciones con `llama-quantize --imatrix`.
- Evaluacion de calidad/tamano en pipelines de investigacion: la tabla de cercania KLD al BF16 (por ejemplo Q6_K con 99,5% y Q4_K_M con 95,2%) permite elegir el tamano optimo segun los requisitos de memoria del proyecto.
- Despliegue en hardware antiguo o de bajo coste: la version CUDA 7.5/T4 precompilada esta pensada para GPUs Tesla T4, frecuentes en entornos cloud economicos o laboratorios universitarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. La model card solo proporciona metricas de reconstruccion de cuantizacion:

| Cuantizacion | Tamano | Cercania a BF16 (KLD) | PPL frente a BF16 |
|---|---|---|---|
| Q8_0 | 4,39 GB | 99,9% (0,001293) | no disponible |
| Q6_K | 3,39 GB | 99,5% (0,005465) | no disponible |
| Q5_K_M | 3,03 GB | 98,6% (0,014558) | no disponible |
| Q4_K_M | 2,69 GB | 95,2% (0,049380) | no disponible |
| Q3_K_M | 2,19 GB | 88,3% (0,124182) | no disponible |
| IQ3_M | 2,11 GB | 87,6% (0,132209) | no disponible |
| IQ3_S | 1,94 GB | 85,5% (0,156475) | no disponible |
| Q3_K_S | 1,94 GB | 84,9% (0,164107) | no disponible |
| IQ3_XS | 1,92 GB | 84,7% (0,166161) | no disponible |
| Q2_K | 1,72 GB | 71,7% (0,332091) | no disponible |

BF16 de referencia: PPL = 5,9385 (50 fragmentos, `n_ctx=512`, `dory2.num_loops=2`, CUDA 7.5 / T4). La cercania se calcula como exp(-KLD) x 100%, es un indicador de similitud de probabilidades, no una medida de precision en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas 1-2 GB para el contexto (segun la model card). Para Q4_K_M: ~2,69 + 1-2 = 3,7-4,7 GB; para Q6_K: ~4,4-5,4 GB; para Q8_0: ~5,4-6,4 GB.
- GPU recomendadas: Tesla T4 (CUDA 7.5) segun el binario precompilado incluido; no se especifican otras GPUs en la documentacion.
- GPU de consumo: cabe en cualquier GPU consumer con 6-8 GB de VRAM usando Q4_K_M o inferiores (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090); en Q8_0 requiere ~6 GB y tambien cabe en RTX 3060/4070.
- Opciones de despliegue: llama.cpp (obligatorio fork `shan18/llama.cpp` rama `nemotron-academia`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`, o el binario precompilado `tools/llama-cpp-dory2-cuda75-c7a200958.tar.gz`); el soporte upstream en ggml-org/llama.cpp esta pendiente (issue `ggml-org/llama.cpp#32766`).
- Latencia y throughput estimados: no disponibles. El computo por token varia con `dory2.num_loops`: 52 capas/token con `num_loops=1`, 76 con `num_loops=2` y el maximo con `num_loops=4`.
- RAM/CPU: para ejecucion CPU-only no se proporcionan cifras, pero el tamano de fichero + 1-2 GB de contexto es la referencia indicada.

## Comparativa con modelos similares

No hay datos de benchmark publicados para Dory2.0-4B en la informacion disponible, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| NVIDIA Nemotron-Labs Dory2.0-4B (BF16) | ~4B | 256K | OpenMDW-1.1 | llama.cpp (fork), formatos originales | Modelo base sin cuantizar |
| niruai Dory2.0-4B GGUF (este repo) | ~4B | 256K | OpenMDW-1.1 | llama.cpp (fork + binario precompilado) | 11 cuantizaciones, imatrix incluida |
| Modelos 4B clasicos (por ejemplo Llama 3.2 3B, Phi-3.5-mini, Qwen2.5-3B) | 3-4B | 128K o menos | varian | llama.cpp upstream, vLLM, Ollama | Comparativa no disponible en la documentacion: no se aportan benchmarks |

Nota: no se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a alternativas de 3-4B; la comparativa propuesta es solo estructural.

## Limitaciones y advertencias

- Requiere un fork especifico de llama.cpp hasta que el soporte upstream (`ggml-org/llama.cpp#32766`) se integre en una release oficial: el GGUF estandar no funciona con compilaciones normales de llama.cpp.
- Idioma unico: solo ingles segun el campo `language`; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia OpenMDW-1.1 (etiquetada como `other` en el Hub): es necesario revisar los terminos del modelo base de NVIDIA antes de uso comercial; la model card enlaza la licencia en el repositorio nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B.
- La metrica de "cercania a BF16" basada en KLD no mide calidad en tareas: cuantizaciones con alto porcentaje pueden degradar igualmente la coherencia del texto.
- Q2_K presenta una cercania de solo 71,7% al BF16 y perdida de calidad notable, segun admite la model card ("expect noticeable quality loss").
- Las cuantizaciones IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS e IQ2_XXS no estan incluidas porque `llama-quantize` exige una entrada de imatrix para `loop_cond_down.weight` en esos formatos.
- El comportamiento del modelo cambia con `dory2.num_loops`: no fijar el valor puede dar resultados distintos segun la version del binario (el valor por defecto del GGUF es 4, mientras la recomendacion es 2).
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada, pero son inherentes a modelos de 4B y no hay datos de evaluacion publicados.
- El modelo ha sido cuantizado por un tercero (niruai), no por NVIDIA: no se garantiza paridad funcional completa con el original BF16 salvo la medida de KLD proporcionada.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base (GGUF oficial de NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Licencia OpenMDW-1.1: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Fork de llama.cpp con soporte Dory2.0: `shan18/llama.cpp`, rama `nemotron-academia`, commit `c7a2009584dce855eb7dece379010e89f1ceb521` (no se proporciona URL directa en la informacion disponible)
- Issue de soporte upstream: `ggml-org/llama.cpp#32766` (no se proporciona URL directa en la informacion disponible)
- Instagram de NIRU AI: https://www.instagram.com/niruailab
