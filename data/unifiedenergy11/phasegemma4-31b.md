# unifiedenergy11/PhaseGemma4-31B

## Resumen

PhaseGemma4-31B es una distribucion GGUF generada por el usuario unifiedenergy11 que empaqueta los pesos cuantizados Q4_K_M de Google Gemma 4 31B-it (licencia Apache-2.0) junto con un parche de motor propio llamado PhaseAttn Engine v7.0, orientado a reducir el consumo de memoria de la clave-valor (KV cache) durante la inferencia de contexto largo. El modelo tiene 30.697.345.596 parametros (aproximadamente 31B) en formato denso, con una arquitectura de 60 capas que combina 50 capas de atencion SWA-1024 y 10 capas globales de contexto completo.

El objetivo principal es hacer viable una ventana de 262.144 tokens (256K) en una GPU de consumo de 24 GB, reduciendo la KV cache desde 21,172 GiB en FP16 hasta 2,020 GiB en modo Flagship y 1,166 GiB en modo Extreme 1,125-bit E8, segun las cifras declaradas por el autor. No se ha reentrenado ni modificado ningun peso: el GGUF es identico a nivel de bytes al de unsloth/gemma-4-31B-it-GGUF, y todas las mejoras de memoria y rendimiento provienen del parche sobre llama.cpp con backend Vulkan.

Es relevante porque propone una ruta alternativa de compresion de KV cache especifica para Gemma 4 (fusion algebraica K=V aprovechando que las dimensiones NoPE son invariantes bajo RoPE), pero los resultados publicados proceden de un unico autor y una unica plataforma, por lo que deben tratarse como una propuesta experimental mas que como un estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida: 50 capas SWA-1024 (ventana local 1024) y 10 capas globales de contexto completo; NeoX Proportional RoPE sobre 128 de 512 dimensiones por cabecera |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Pesos en GGUF Q4_K_M (imatrix); KV cache en FP16, phase_q3 (~3,25 bits), phase_q2 (~2,25 bits) y phase_e8 (~1,125 bits) |
| Idiomas soportados | Ingles y multilingue (segun etiquetas del Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con repo de 18,3 GB |
| Modelo base | google/gemma-4-31B-it |
| Cabeceras KV en capas globales | n_head_kv = 4, head_dim = 512 |
| Tamano de pesos | 17,065 GiB (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo no introduce un entrenamiento propio: hereda los pesos de google/gemma-4-31B-it en su variante instruct (it) y los redistribuye en GGUF Q4_K_M cuantizado con imatrix, procedente de unsloth/gemma-4-31B-it-GGUF. La arquitectura subyacente de Gemma 4 31B es un transformer denso de 60 capas con atencion hibrida: 50 capas usan ventana local deslizante de 1024 tokens y 10 capas (índices 5, 11, 17, 23, 29, 35, 41, 47, 53 y 59) operan sobre el contexto completo con n_head_kv = 4 y head_dim = 512. En esas capas globales, k_eq_v es verdadero (no existe un tensor attn_v.weight separado) y RoPE de tipo NeoX Proportional solo rota 128 de las 512 dimensiones por cabecera, dejando 384 dimensiones NoPE exactas con rope_freqs = 1e+30.

Las innovaciones declaradas se aplican exclusivamente en la inferencia, mediante el parche PhaseAttn Engine v7.0 para llama.cpp con backend Vulkan y CPU:

- Fusion algebraica K=V: al plegar la escala aprendida de la norma de K sobre Q en las 384 dimensiones NoPE (Q_nope^T K_nope = (Q_nope * gamma_K,nope)^T V_nope), se unifica K y V en un unico buffer alineado H64 de 640 dimensiones por cabecera, con un recorte sin perdida de 1,60x en la KV cache antes de cuantizar.
- Cuantizacion especifica de la KV cache con tres modos (phase_q3, phase_q2, phase_e8) y control independiente de las capas SWA.
- Frontera FP16 post-restauracion: tras cargar un archivo .phasepkt en una GPU en blanco, la memoria de trabajo FP16 se activa en el primer token, fusionando el archivo comprimido con la memoria viva.
- Ecualizacion MMSE de la temperatura de la clave (arch_k_gain = 1,4704 por defecto), que evita que el frente FP16 sin comprimir ahogue al archivo E8 atenuado.

## Capacidades

- Generacion de texto conversacional y razonamiento de proposito general, heredados de Gemma 4 31B-it.
- Manejo de contextos largos de hasta 262.144 tokens con KV cache comprimido.
- Recuperacion de informacion en contexto largo tipo needle-in-a-haystack: el autor reporta 10/10 de recuperacion de needles a 16K tras restaurar .phasepkt en modo 1,125-bit E8 (0/10 sin la correccion de la frontera FP16).
- Paridad de programacion ciega de 22/24 (91,67%) frente a FP16 de referencia en la prueba del autor, con 25,5 s menos de tiempo de reloj total.
- Capacidad multilingue segun las etiquetas del Hub; el contenido de la model card solo detalla datos en ingles.
- Flujo de trabajo con archivos .phasepkt para persistir y restaurar el estado de KV comprimido y continuar generaciones sin re-prefill.
- Ejecucion en llama.cpp con backend Vulkan (probado en AMD Radeon 8060S) y modo CPU.
- No se describen capacidades de vision, audio, tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Analisis de documentacion extensa: procesar manuales, normativa o contratos de cientos de miles de tokens en una sola sesion, aprovechando la ventana de 256K y la KV cache comprimida (2,020 GiB en Flagship, 1,166 GiB en Extreme) para caber en una GPU de 24 GB.
- Revisión de codigo en repositorios grandes: la paridad de programacion 22/24 y la reduccion de memoria permiten cargar un repositorio entero como contexto en local y mantener conversaciones de seguimiento sin reenviar el contexto completo.
- Persistencia de sesiones con .phasepkt: guardar el estado comprimido de una conversacion de 16K-256K y restaurarlo en otra GPU en blanco, evitando un re-prefill completo; util en entornos de laboratorio o en flujos de trabajo por turnos largos.
- Investigacion sobre cuantizacion de KV cache: el parche y los modos phase_q3, phase_q2 y phase_e8 constituyen una plataforma concreta para comparar perdidas de fidelidad frente a FP16 en tareas de recuperacion y programacion.
- Inferencia local en estacion de trabajo Grafica: con 17,065 GiB de pesos Q4_K_M y una KV cache reducida, el modelo cabe en GPU de consumo de 24 GB, lo que permite ejecucion privada sin servicios en la nube.
- Evaluacion comparativa de long-context: usar el flujo de needles a 16K y las pruebas de logprob para medir la degradacion introducida por distintos modos de cuantizacion de KV en un mismo modelo base.
- Entorno educativo: mostrar de forma tangible como la estructura de RoPE de Gemma 4 (384 dimensiones NoPE de 512) admite reutilizacion entre K y V, con un parche de llama.cpp como ejemplo documento.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a una AMD Radeon 8060S con Vulkan 1.4. Todos proceden de la model card y de los receipts declarados por el autor; no hay verificacion independiente.

| Metrica | Stock FP16 | Flagship phase_q2 | Extreme 1,125-bit E8 |
|---|---|---|---|
| KV global 256K | 20,00 GiB (20.480 MiB) | no disponible en el extracto | no disponible en el extracto |
| KV SWA 1K | 1.200 MiB | no disponible en el extracto | no disponible en el extracto |
| Total KV 256K | 21,172 GiB | 2,020 GiB (según resumen) | no disponible en el extracto (0,928 GiB global citado en otra seccion) |
| Reduccion total / global | 1,00x / 1,00x | 10,48x / 11,22x | 18,16x / 21,56x |
| VRAM total con Q4_K_M | 38,237 GiB | 19,085 GiB | no disponible |
| Logprob 'London' 1.901 tokens | -0,000076 | no disponible en el extracto | no disponible en el extracto |

Otras metricas declaradas:

| Metrica | Resultado |
|---|---|
| Paridad de programacion ciega | 22/24 (91,67%) frente a FP16 |
| Recuperacion de needles a 16K con .phasepkt | 10/10 exactos (7/10 completos) con arch_k_gain = 1,4704 |
| Recuperacion sin frontera FP16 post-restauracion | 0/10 |
| Ahorro de tiempo total | 25,5 s menos que Stock FP16 |
| Decodificacion en vivo a 32K | 7,48 t/s (90,12% de Stock FP16) |
| PVFP16 logprob con Q_nope/K_nope plegados | -0,000060 (K=V FP16) y -0,000066 (K=V + W512) vs -0,000076 de referencia |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos estándar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada con pesos Q4_K_M (17,065 GiB): ~19,085 GiB en modo Flagship con KV de 256K; ~17,993 GiB en modo Extreme con KV global de 0,928 GiB (calculado a partir de los datos del autor).
- Cabe en una GPU de consumo de 24 GB (el autor indica "24 GB consumer GPU"), siempre que se disponga de los 17 GiB de pesos mas la KV comprimida; no cabe en GPUs de 16 GB con esta cuantizacion.
- GPU probada: AMD Radeon 8060S con Vulkan 1.4. No se mencionan NVIDIA ni otras GPU en la informacion disponible.
- Backends: llama.cpp con parche PhaseAttn Engine v7.0 (Vulkan y CPU). No se indica soporte para vLLM, TGI ni Ollama.
- Decodificacion a 32K: 7,48 t/s en la plataforma probada por el autor. No hay datos de latencia ni throughput para otros contextos o hardware.
- La carga de 17 GiB de pesos en una GPU de 24 GB deja un margen reducido; conviene reservar memoria para el framework y para el archivo .phasepkt al restaurar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| PhaseGemma4-31B (esta ficha) | ~30,7B | 256K | Apache-2.0 | GGUF en Hugging Face (0 descargas, 0 likes) | Datos del autor; sin comparacion independiente |
| google/gemma-4-31B-it | 31B | no disponible | Apache-2.0 | Modelo base oficial | Referencia para las pruebas del autor (Stock FP16) |
| unsloth/gemma-4-31B-it-GGUF | 31B | no disponible | Apache-2.0 | GGUF oficial | Los pesos son byte-identicos a los de esta ficha |
| phaseattn v7.0 (parche) | n/a | n/a | no disponible | Parche en el repositorio del autor | Metricas declaradas por el autor |

La comparativa se limita al propio linaje del modelo: no hay modelos alternativos de la misma categoria evaluados en la informacion disponible.

## Limitaciones y advertencias

- Resultados declarados por el autor en una unica plataforma (AMD Radeon 8060S con Vulkan 1.4); no hay replicacion independiente ni verificacion externa.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face, y fue creado y actualizado el mismo dia, lo que reduce la confianza en su madurez.
- El modelo no se ha reentrenado: la calidad base es la de Gemma 4 31B-it, pero las cifras de memoria y velocidad dependen por completo de aplicar el parche PhaseAttn v7.0 sobre una version concreta de llama.cpp (referencia de parche indicada: 1579b0254).
- La cuantizacion a 1,125 bits en modo E8 puede causar colapso en repeticiones si la frontera FP16 no esta activa: el propio autor documenta 0/10 de acierto en ese escenario.
- Los archivos .phasepkt dependen de detalles de implementacion (alineacion H64, front_cell_id, arch_k_gain) y pueden no ser portables entre versiones del parche o del modelo.
- La model card solo documenta pruebas en ingles; no hay datos de rendimiento multilingue ni de sesgos.
- El uso comercial y la redistribucion estan permitidos por Apache-2.0, pero el parche debe evaluarse con la misma licencia y verificacion por parte del usuario.
- No hay datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de comportamiento de tool calling o agentes.
- Al tratarse de una cuantizacion Q4_K_M con KV cache comprimida, se espera una degradacion en tareas de razonamiento y en contextos muy densos en informacion, aunque el autor no reporta esas comparaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unifiedenergy11/PhaseGemma4-31B
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- GGUF de referencia (unsloth): https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- Parche declarado por el autor en el repositorio: ./llamacpp/phaseattn_llamacpp_vulkan_v7_1579b0254.patch
- Receipts de benchmarks declarados: ./receipts/phaseattn_v7_gemma4_receipt.json
- Imagen de portada: ./assets/phase_gemma4_cover.png
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
