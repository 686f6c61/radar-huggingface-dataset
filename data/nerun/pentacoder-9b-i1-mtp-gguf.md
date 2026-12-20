# nerun/PentaCoder-9B-i1-MTP-GGUF

## Resumen

PentaCoder-9B-i1-MTP-GGUF es un repositorio de cuantizaciones GGUF del modelo PentaCoder-9B de pragmaticcs, un merge basado en Qwen3.5-9B orientado a generacion de codigo y flujos agenticos. El autor, nerun, aplica cuantizacion con imatrix (esquema i1) y anade un bloque MTP (Multi-Token Prediction) extraido de Qwen/Qwen3.5-9B original para habilitar decodificacion especulativa dentro de llama.cpp mediante `--spec-type draft-mtp`, sin necesidad de cargar un modelo borrador separado.

La relevancia principal del repositorio no esta en el modelo base, sino en la ingenieria de despliegue: al injertar el bloque MTP (`blk.32.*`) tensor a tensor en cada archivo GGUF, el borrador comparte `token_embd` y `output` con el modelo principal, de modo que el coste adicional es de unos 246,6 MiB por archivo (hasta Q8_0) o 464,1 MiB en el BF16, mucho menor que mantener un draft model independiente en VRAM.

El modelo incluye plantilla de chat mejorada para Qwen 3.x (de Olivia Rossi) con razonamiento CoT multinivel, ejecucion agentica de herramientas en doble formato y heuristicas de recuperacion de errores. El repositorio ocupa 337,5 GB e incluye proyectores de vision (mmproj) tomados de mradermacher/Qwen3.5-9B-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B) con bloque MTP injertado |
| Parametros totales | no disponible (el nombre indica 9B; recuento sin verificar) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (imatrix / esquema i1) |

## Arquitectura y entrenamiento

El modelo base es PentaCoder-9B, un merge de Qwen3.5-9B realizado por pragmaticcs, sin informacion publicada en este repositorio sobre el proceso de merge, los datos de entrenamiento ni si hubo RLHF o DPO. El repositorio de nerun no entrena ningun componente: cuantiza los pesos originales con imatrix y copia tensor a tensor el bloque MTP (`blk.32.*`) desde Qwen/Qwen3.5-9B original.

El bloque MTP fue entrenado sobre Qwen3.5-9B y no sobre PentaCoder-9B, por lo que actua como cabezal borrador generico. El autor reporta tasas de aceptacion de aproximadamente 0,70-0,80 en sus pruebas, lo que permite acelerar la generacion en llama.cpp con decodificacion especulativa. Los archivos hasta Q8_0 usan un donante MTP de 8 bits (246,6 MiB adicionales); el BF16 usa un donante BF16 (464,1 MiB adicionales). Se requiere llama.cpp b12977 (v1.1.1) o superior para cargar los archivos.

## Capacidades

- Generacion de texto y razonamiento con modo Chain-of-Thought multinivel segun la plantilla de chat incluida.
- Generacion de codigo y tareas de programacion en contexto agentico.
- Ejecucion agentica de herramientas en doble formato (tool calling / function calling).
- Heuristicas automaticas de recuperacion de errores en la plantilla de chat.
- Capacidades de vision mediante proyectores mmproj incluidos (procedentes de mradermacher/Qwen3.5-9B-GGUF, no del merge).
- Decodificacion especulativa nativa con MTP embebido (`--spec-type draft-mtp` en llama.cpp).
- Conversacion multi-turno con eliminacion estricta de desperdicio de tokens.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion en local: con cuantizaciones Q4_K_M (5,5 GiB) o Q5_K_M (6,3 GiB) cabe en GPU de consumo de 8-12 GB y permite autocompletado y generacion de codigo sin conexion, aprovechando el MTP para reducir latencia.
- Agentes de codigo autonomos: el soporte de tool calling en doble formato y las heuristicas de recuperacion de errores lo hacen adecuado para pipelines que ejecutan herramientas (compiladores, linters, tests) en bucle multi-paso.
- Integracion en CI/CD: el modelo puede revisar diffs, sugerir parches o generar tests dentro de pipelines, desplegado con llama.cpp o servidores compatibles con GGUF.
- Atencion al cliente tecnica: la plantilla CoT y la eliminacion de desperdicio de tokens (el autor reporta un 15% menos de tokens por respuesta que Qwopus3.5-9B-v3) reducen coste por consulta en conversaciones multi-turno.
- Analisis de imagenes con texto (capturas, diagramas, errores de consola): los proyectores mmproj incluidos habilitan entrada multimodal en llama.cpp.
- Prototipado rapido en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ2/IQ3 (3,4-4,9 GiB) permiten inferencia en CPU o en GPUs con poca VRAM.
- Evaluacion comparativa de decodificacion especulativa: el bloque MTP embebido sirve como caso de estudio para medir aceptacion de drafts y throughput frente a draft models separados.

## Benchmarks y rendimiento

El autor publica resultados propios en el benchmark 3L2Mark (https://nerun.github.io/3L2Mark/leaderboard.html), con las siguientes afirmaciones cualitativas y cuantitativas:

| Metrica | Valor reportado |
|---|---|
| Posicion en 3L2Mark (variantes Qwen3.5-9B) | Segunda, detras de Unloop |
| Diferencia con Qwopus3.5-9B-v3 | 3,7 puntos (dentro del margen de error de 4 puntos) |
| Tokens por respuesta frente a Qwopus3.5-9B-v3 | 15% menos |
| Frecuencia de bucle (looping) | 2,55 veces la de Qwopus3.5-9B-v3 |
| Frecuencia de "overthinking" | Un tercio de la de Qwopus3.5-9B-v3 |
| Tokens medios sin bucle ni overthinking | 4054 frente a 8120 de Qwopus3.5-9B-v3 |
| Puntuacion sin bucle ni overthinking | 56,3 frente a 48,9 (7,4 puntos de diferencia) |
| Tasa de aceptacion del MTP | ~0,70-0,80 |

El autor senala que NVIDIA Nemotron 3.5 Bolt es el modelo mas fuerte en codigo en la clase 8-9B. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de archivo, sin contar contexto KV): IQ2_XS 3,4 GiB; IQ2_S 3,5 GiB; IQ2_M 3,7 GiB; Q2_K 3,9 GiB; IQ3_XXS 4,0 GiB; IQ3_XS 4,2 GiB; IQ3_M 4,4 GiB; Q3_K_L 4,9 GiB; IQ4_XS 5,1 GiB; Q4_K_S 5,2 GiB; Q4_K_M 5,5 GiB; Q5_K_S 6,1 GiB; Q5_K_M 6,3 GiB; Q6_K 7,1 GiB; Q8_0 9,1 GiB; BF16 17,1 GiB.
- Cabe en GPU de consumo: las cuantizaciones IQ2 a Q4_K_M caben en tarjetas de 6-8 GB; Q5 y Q6 en tarjetas de 8-12 GB; Q8_0 requiere 12-16 GB; BF16 requiere 24 GB o mas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090 para Q6/Q8_0; A100/H100 solo si se busca BF16 o maximo paralelismo.
- Opciones de despliegue: llama.cpp b12977 (v1.1.1) o superior obligatorio para cargar los archivos; decodificacion especulativa con `--spec-type draft-mtp`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles numericamente; el autor indica que el MTP acelera la generacion con aceptacion ~0,70-0,80 y que el modelo genera un 15% menos de tokens por respuesta que Qwopus3.5-9B-v3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PentaCoder-9B-i1-MTP (este) | 9B (sin verificar) | no disponible | 2º en 3L2Mark entre variantes Qwen3.5-9B; 56,3 sin bucle/overthinking | apache-2.0 | GGUF en HF |
| Unloop (variante Qwen3.5-9B) | 9B | no disponible | 1º en 3L2Mark segun el autor | no disponible | no disponible |
| Qwopus3.5-9B-v3 | 9B | no disponible | 3,7 puntos por debajo en 3L2Mark; 48,9 sin bucle/overthinking | no disponible | no disponible |
| NVIDIA Nemotron 3.5 Bolt (E4B) | 4B activos (MoE, segun el nombre) | no disponible | El mejor en codigo de la clase 8-9B segun el autor | no disponible | GGUF en HF (unsloth) |

## Limitaciones y advertencias

- El bloque MTP fue entrenado sobre Qwen3.5-9B, no sobre PentaCoder-9B; la aceptacion (~0,70-0,80) es inferior a la de un draft head especifico del modelo.
- Requiere llama.cpp b12977 (v1.1.1) o superior; versiones anteriores pueden fallar al cargar (error de tensor ausente).
- El recuento de parametros del repositorio no esta verificado; el tamano "9B" procede del nombre y no debe usarse para inferir VRAM sin consultar los tamanos de archivo.
- El modelo tiende a entrar en bucles 2,55 veces mas que Qwopus3.5-9B-v3, aunque con menos "overthinking"; en produccion conviene fijar limites de tokens y deteccion de repeticion.
- Los proyectores de vision (mmproj) proceden de mradermacher/Qwen3.5-9B-GGUF, no del merge PentaCoder; la calidad multimodal puede no corresponder al modelo base.
- La plantilla de chat cambio entre versiones del repositorio (v22.5 de Froggeric en la version anterior, plantilla de Olivia Rossi restaurada el 2026-12-18); verificar la version descargada.
- No hay informacion publicada sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- Licencia apache-2.0 permite uso comercial, pero deben respetarse las condiciones de los componentes derivados (Qwen3.5-9B, proyectores de mradermacher, plantilla de chat de Olivia Rossi).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nerun/PentaCoder-9B-i1-MTP-GGUF
- Modelo base: https://huggingface.co/pragmaticcs/PentaCoder-9B
- Qwen3.5-9B original: https://huggingface.co/Qwen/Qwen3.5-9B
- Plantilla de chat mejorada: https://huggingface.co/OliviaRossi/Improved-Chat-Template-for-Qwen-3.x
- Plantilla anterior (Froggeric): https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Proyectores de vision: https://huggingface.co/mradermacher/Qwen3.5-9B-GGUF
- Benchmark 3L2Mark: https://nerun.github.io/3L2Mark/leaderboard.html
- NVIDIA Nemotron 3.5 Bolt GGUF: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
