# soketlabs/EKA-1

## Resumen

EKA-1 es un modelo de lenguaje de tipo texto especializado en matematicas, codigo y razonamiento (MCR), desarrollado por Soket Labs en el marco de Project EKA con el respaldo y la financiacion de la IndiaAI Mission. Se trata de un modelo hibrido con arquitectura de mezcla de expertos (MoE) que suma 26.300 millones de parametros totales, de los cuales solo 3.600 millones estan activos por token, lo que le permite ofrecer la capacidad de un modelo grande con un coste de inferencia propio de uno mucho mas pequeno.

Su diseno esta orientado al contexto largo: opera de forma eficiente con una ventana de 65.536 tokens y su ventaja de velocidad frente a modelos de tamano similar crece a medida que aumenta la longitud del contexto, gracias a que la mayor parte de sus capas son bloques Mamba-2 con estado de tamano fijo independiente de la entrada. Incorpora ademas un tokenizador Unigram de 256.000 entradas pensado para lenguas morfologicamente ricas, como las indias y del Sur Global.

La relevancia actual del modelo radica en su arquitectura RASLNet (Recursive Attentive Sparse Latent Network), que combina Mamba-2, MoE latente y Multi-Latent Attention (MLA) en un unico decodificador, y en su entrenamiento sobre 8,93 billones de tokens en total. La fase de aprendizaje por refuerzo (RL) aun no se ha completado, segun indica el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RASLNet (hibrida: Mamba-2 + MoE latente + MLA), 52 capas |
| Parametros totales | 26.300.483.392 (26,3B) |
| Parametros activos | 3,6B por token |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | BF16, Q8_0 y Q5_K_M (GGUF) |
| Idiomas soportados | No disponible (tokenizador optimizado para lenguas indias y del Sur Global) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

Otros datos de configuracion: tamano oculto 2.688, funcion de activacion SiLU, vocabulario de 256.000 entradas con embeddings y cabecera LM no atados, dimension de estado Mamba-2 de 128, precision BF16.

## Arquitectura y entrenamiento

RASLNet es una arquitectura de decodificador que intercala tres tipos de bloques complementarios a lo largo de 52 capas: 23 capas Mamba-2 (procesamiento eficiente de secuencias con estado de tamano fijo), 23 capas de MoE latente (activacion condicional de parametros mediante computo disperso de expertos) y 6 capas con Multi-Latent Attention (modelado contextual basado en atencion). El orden de capas descrito por el autor es `MEMEM*EMEMEM*EMEMEM*EMEMEM*EMEMEM*EMEMEMEM*EMEMEMEME`, donde M es un mezclador Mamba-2, E un bloque feed-forward MoE latente y el asterisco un bloque de atencion MLA. Cada capa incluye un unico bloque primario con pre-normalizacion y conexion residual.

El entrenamiento se desarrollo en varias fases: 6,52 billones de tokens de preentrenamiento, seguidos de 629.990 millones de tokens de mid-training y annealing (7,15 billones combinados) y 1,78 billones de tokens adicionales de ajuste fino supervisado (SFT), hasta un total de 8,93 billones de tokens. El autor indica explicitamente que la fase de aprendizaje por refuerzo (RL) esta pendiente y se abordara en una proxima version. El tokenizador Unigram de 256.000 entradas segmenta las palabras de lenguas aglutinantes y con sandhi por fronteras morfologicas naturales (raices, marcas de caso, terminaciones verbales), lo que mejora la representacion del texto indico.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento matemático, generacion de codigo y tareas de razonamiento (el modelo se define como MCR: Math, Code, Reasoning).
- Procesamiento de contexto largo de hasta 65.536 tokens con coste de inferencia estable gracias a las capas Mamba-2.
- Soporte de tool calling / function calling: la receta de vLLM habilita `--enable-auto-tool-choice` con parser de herramientas.
- Razonamiento en varios pasos con salida de razonamiento separada de la respuesta final (parser de razonamiento en vLLM).
- Capacidades multilingues orientadas a lenguas indias y del Sur Global gracias al tokenizador morfologico.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y editores mediante una API compatible con OpenAI servida por vLLM, con soporte de tool calling para invocar funciones externas y ejecutar tareas de refactorizacion o generacion de tests.
- Razonamiento matematico asistido: resolucion de problemas paso a paso con salida de razonamiento separada, util en plataformas educativas o herramientas de calculo simbolico que necesitan trazabilidad del proceso.
- Atencion al cliente automatizada: gestion de conversaciones multiturno con contexto largo (65.536 tokens) que permite mantener el historial completo de una sesion sin truncamientos agresivos.
- Analisis de documentos extensos: resumen y extraccion de informacion de contratos, informes o articulos que superan la ventana tipica de modelos de su tamano, aprovechando la eficiencia de Mamba-2 en secuencias largas.
- Procesamiento de lenguas indias: transcripcion, resumen y generacion de texto en idiomas aglutinantes donde el tokenizador morfologico reduce la fragmentacion y mejora la fidelidad de la representacion.
- Agentes autonomos con multiples pasos: el soporte de tool calling y de razonamiento multi-paso permite construir agentes que planifican, invocan APIs y sintetizan resultados dentro de un mismo bucle.
- Despliegue en hardware de consumo: las versiones GGUF Q5_K_M y Q8_0 permiten ejecutar el modelo con llama.cpp en equipos con GPU consumer, aunque requieren una compilacion con soporte para la arquitectura `eka`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 26,3B parametros ocupan aproximadamente 52,6 GB de pesos, por lo que se necesita al menos una GPU de 80 GB (A100, H100) o varias en tensor-parallel. Las cuantizaciones GGUF reducen el requisito: Q8_0 ronda los 28 GB y Q5_K_M aproximadamente 18-19 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16 con contexto completo; RTX 4090 (24 GB) puede alojar Q5_K_M o Q8_0 parcialmente, con posible offload a CPU.
- Cabe en GPU consumer: si, en cuantizaciones Q5_K_M y Q8_0 mediante llama.cpp, siempre que la compilacion soporte la arquitectura `eka`.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), vLLM (requiere hotpatch sobre vLLM 0.31.0 y backend TRITON_MLA hasta que se integre el soporte nativo), llama.cpp (GGUF, con build personalizada).
- Latencia y throughput: no disponibles. La receta de vLLM recomienda `--gpu-memory-utilization 0.90`, `--max-model-len 65536` y desactivar el sampler de FlashInfer (`VLLM_USE_FLASHINFER_SAMPLER=0`).

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EKA-1 | 26,3B | 3,6B | 65.536 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos comparables que permitan una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- La fase de aprendizaje por refuerzo (RL) no se ha completado; el autor la anuncia para una proxima version, lo que puede afectar a la calidad de alineacion y al comportamiento en tareas de razonamiento complejo.
- Riesgo de alusionacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- El soporte nativo de vLLM esta en curso: el despliegue actual exige aplicar un hotpatch sobre vLLM 0.31.0 y usar el backend TRITON_MLA.
- llama.cpp upstream no incluye soporte para la arquitectura `eka`; es necesaria una compilacion especifica.
- No se detallan los idiomas soportados oficialmente; el enfasis del tokenizador esta en lenguas indias y del Sur Global, y el rendimiento en otras lenguas no esta documentado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de fase RL aconseja validacion propia antes de producción.
- El repositorio ocupa 150,4 GB, lo que condiciona el almacenamiento y la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soketlabs/EKA-1
- Versiones GGUF: https://huggingface.co/soketlabs/EKA-1-GGUF
- Web del proyecto: https://soket.ai/project-eka
- Acceso anticipado a futuras versiones: https://soket.ai/early-access
- Informe tecnico: https://soket.ai/reports/eka-1-technical-report.pdf
