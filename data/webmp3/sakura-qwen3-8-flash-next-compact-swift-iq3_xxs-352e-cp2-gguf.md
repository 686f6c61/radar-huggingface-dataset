# webmp3/Sakura-Qwen3.8-Flash-Next-Compact-Swift-IQ3_XXS-352E-CP2-GGUF

## Resumen

Sakura Qwen3.8-Flash-Next Compact Swift IQ3_XXS 352E CP2 es una cuantizacion experimental en formato GGUF de un modelo Mixture-of-Experts derivado de Qwen/Qwen3.8-Flash-Next, pasando por el fine-tune UkisAI Swift 1.5 y una poda previa a 352 expertos. La publica el usuario webmp3 como release independiente de la comunidad, sin vinculacion oficial con Qwen ni con UkisAI. El paquete reduce el modelo principal de 58,19 GiB a 43,88 GiB (un 24,6% menos) manteniendo los 352 expertos enrutados de la fuente Sakura K352, y anade un adaptador MTP de 2,44 GiB.

Su relevancia es practica: demuestra que es posible ejecutar un MoE de 139,2 mil millones de parametros totales en hardware de memoria unificada (AMD Strix Halo con 64 GB UMA) mediante un runtime Vulkan propio, con 34,90 token/s de mediana en una prueba corta con MTP2. No obstante, el formato requiere un loader especifico y no es compatible con las instrucciones genericas de lanzamiento que Hugging Face muestra por defecto; se trata de un artefacto de investigacion con validacion limitada de calidad y contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp`, 48 capas, Mixture-of-Experts |
| Parametros totales | 139.175.502.720 (139,2 B) segun metadatos del Hub |
| Parametros activos | 10 expertos activos de 352 enrutados (numero de parametros activos no disponible) |
| Longitud de contexto | 32.000 tokens de capacidad en el perfil incluido (un slot) |
| Tipos de cuantizacion | IQ3_XXS (cuantizacion principal); KV cache Q8_0 en el perfil por defecto |
| Idiomas soportados | en, de |
| Licencia | swift-open-license-v1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF en dos shards (43,88 GiB) mas adaptador MTP separado (2,44 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-Flash-Next, una arquitectura MoE de 48 capas con 512 expertos enrutados en origen. La cadena de derivacion documentada es: base Qwen3.8-Flash-Next, fine-tune UkisAI Swift 1.5, cuantizacion GSQ-RCO GGUF de UkisAI, una version Sakura K352 IQ3 (ya no disponible) que retenia 352 de los 512 expertos, y finalmente esta conversion Compact CP2 v1. La conversion modifica la representacion de la tabla de lookup por capa y reduce el peso en disco un 24,6% respecto a la fuente Sakura K352.

Se conservan las 16 cabezas de lookup y los 352 expertos enrutados, con 10 activos por token. El paquete incluye un adaptador MTP (multi-token prediction) que anade 2,44 GiB y se usa en el perfil de arranque por defecto con MTP2. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO en el linaje. La innovacion tecnica destacable es el formato propietario `qwen4exp` con un runtime Vulkan a medida, compilado de forma nativa para CPU x64 con AVX-512, que no es compatible con llama.cpp estandar ni con otros loaders GGUF genericos.

## Capacidades

- Generacion de texto conversacional en ingles y aleman.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-Flash-Next (sin evaluacion publicada en esta conversion).
- Ejecucion MoE con 10 expertos activos de 352, orientada a eficiencia en memoria unificada.
- Decodificacion con MTP (multi-token prediction) para acelerar la generacion; 34,90 token/s de mediana en la prueba corta con MTP2.
- Capacidad de contexto de 32.000 tokens en el perfil de un slot incluido.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Strix Halo: es el escenario validado por el autor; con 64 GB UMA, Windows x64 y Vulkan se obtienen 34,90 token/s con MTP2, lo que permite usar el modelo como asistente conversacional local sin GPU dedicada.
- Experimentacion con cuantizaciones MoE agresivas: el paquete sirve para estudiar el impacto de retener 352 de 512 expertos y de comprimir a IQ3_XXS en la calidad de salida y en el uso de memoria.
- Investigacion de runtimes personalizados: el formato `qwen4exp` y el loader Vulkan incluido son un caso de estudio para desarrolladores que evaluan backends alternativos a llama.cpp en hardware AMD.
- Pruebas de decodificacion especulativa con MTP: el adaptador MTP incluido permite medir ganancias de throughput frente a decodificacion autoregresiva estandar en un MoE grande.
- Evaluacion de latencia en memoria unificada: util para comparar el rendimiento de un MoE de 139,2 B en UMA frente a configuraciones con VRAM discreta, midiendo el consumo real de proceso GPU (unos 39,79 GiB tras el calentamiento).
- Generacion de texto en ingles y aleman en entornos de escritorio Windows: el perfil de un slot y 32K de contexto cubre tareas de resumen, redaccion y conversacion multirrotacion en esos dos idiomas.
- Banco de pruebas para politicas de offload y cache: el lanzador con cache desactivada incluido permite estudiar el equilibrio entre memoria, contexto y velocidad bajo presion de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento medido es la velocidad de generacion: 34,90 token/s de mediana en una prueba corta con MTP2 sobre AMD Strix Halo (Radeon 8060S, 64 GB UMA, Windows x64, Vulkan). No hay cifras de MMLU, HumanEval, GSM8K ni de otros conjuntos.

## Requisitos de hardware

- Memoria: el autor midio unos 39,79 GiB de memoria de proceso GPU tras el calentamiento con el perfil por defecto; el tamano en disco (43,88 GiB mas 2,44 GiB de MTP) no equivale a memoria de ejecucion.
- Hardware validado: AMD Strix Halo, Radeon 8060S, 64 GB UMA, Windows x64, con el runtime Vulkan suministrado.
- GPU dedicadas de 24 o 32 GB: el perfil por defecto no esta validado; requeririan ajustes de offload y contexto no probados.
- GPU NVIDIA, Intel y otras AMD Radeon en Windows: no probadas; no se incluye build CUDA.
- CPU: build nativo x64 con AVX-512; no se incluye build portable AVX2. Ejecucion solo en CPU no medida ni cualificada.
- Sistemas operativos: solo se suministran binarios Windows x64; Linux, macOS y Windows on ARM no tienen binario nativo en el paquete.
- Almacenamiento: reservar al menos 46,32 GiB para modelo mas MTP, mas el runtime y archivos auxiliares; se recomienda SSD por la lectura perezosa de la tabla.
- Despliegue: runtime propietario con lanzadores START.cmd incluidos (perfil por defecto y perfil con cache desactivada); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 34,90 token/s de mediana en la prueba corta con MTP2; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura Qwen3.8-Flash-Next Compact Swift IQ3_XXS 352E CP2 | 139,2 B totales, 10 expertos activos de 352 | 32K en el perfil incluido | 34,90 token/s (MTP2, Strix Halo) | swift-open-license-v1.0 | GGUF en dos shards, runtime Vulkan propio |
| Sakura K352 IQ3 (fuente) | 139,2 B totales, 352 expertos | no disponible | no disponible | no disponible | Ya no disponible |
| UkisAI Swift 1.5 Qwen3.8-Flash-Next GSQ-RCO GGUF | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | no disponible | Pesos completos en Hugging Face |

## Limitaciones y advertencias

- Formato experimental con runtime propietario: las instrucciones genericas de lanzamiento GGUF de Hugging Face no garantizan compatibilidad; es obligatorio usar el runtime y el START.cmd suministrados.
- Validacion limitada: el propio autor indica que las pruebas de calidad y de contexto son escasas; no hay benchmarks publicados.
- Riesgo de alucinacion: no evaluado en esta conversion; al tratarse de una cuantizacion agresiva IQ3_XXS con poda de expertos, la degradacion de calidad respecto al base no esta cuantificada.
- Cobertura idiomatica reducida: solo ingles y aleman; el castellano no figura entre los idiomas declarados.
- Contexto limitado a 32K en el perfil incluido, muy por debajo de lo habitual en modelos de este tamano.
- Restricciones de licencia: swift-open-license-v1.0 con etiqueta `other`; no se detallan en la informacion disponible los terminos de uso comercial, por lo que deben revisarse en el archivo LICENSE del repositorio.
- Dependencia de hardware: solo validado en Strix Halo con 64 GB UMA y Windows x64; no hay garantias de velocidad, contexto maximo ni memoria en otras configuraciones.
- Requiere CPU con AVX-512 y binarios Windows x64; no hay soporte nativo para Linux, macOS ni ARM.
- Presion de memoria: en configuraciones con menos memoria unificada puede ser necesario el lanzador con cache desactivada y ajustes de offload no probados.
- Sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Compact-Swift-IQ3_XXS-352E-CP2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fine-tune UkisAI Swift 1.5: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Cuantizacion GSQ-RCO GGUF de UkisAI: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Licencia (referenciada en la model card): LICENSE dentro del repositorio del modelo
