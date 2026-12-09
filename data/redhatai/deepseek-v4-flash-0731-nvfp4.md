# RedHatAI/DeepSeek-V4-Flash-0731-NVFP4

## Resumen

DeepSeek-V4-Flash-0731-NVFP4 es una version cuantizada en precision mixta del modelo DeepSeek-V4-Flash-0731, publicada por RedHatAI. Se trata de un checkpoint optimizado para inferencia eficiente con vLLM, que combina cuantizacion NVFP4 (FP4 de NVIDIA) en las capas lineales de los expertos enrutados del MoE con cuantizacion FP8 por bloques en las proyecciones de atencion, el indexador de atencion y las capas de expertos compartidos. El resultado es un modelo de 156.004.046.782 parametros (unos 156 mil millones) con un footprint de repositorio de 340,1 GB.

El modelo base es DeepSeek-V4-Flash-0731, un transformer de tipo Mixture-of-Experts (arquitectura DeepseekV4ForCausalLM) orientado a generacion de texto, razonamiento y codigo agentico. La version de RedHatAI no modifica la arquitectura ni el entrenamiento, sino que aplica compresion de pesos y activaciones mediante LLM Compressor y exporta el resultado en formato compressed-tensors, listo para servirse con vLLM 0.28.0 y validado en RHOAI 3.5.1 y RHAIIS 3.6.0-fast.2.

Su relevancia actual radica en que permite desplegar un modelo de gran tamano con requisitos de memoria y ancho de banda notablemente reducidos frente al checkpoint original en BF16, manteniendo una recuperacion de calidad cercana al 100 % en las evaluaciones publicadas (GPQA Platinum, SWE-bench Verified, Terminal-Bench 2.1 y DeepSWE 1.1). Es una pieza pensada para entornos de produccion con GPUs NVIDIA Blackwell o posteriores que soporten NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekV4ForCausalLM (transformer Mixture-of-Experts) |
| Parametros totales | 156.004.046.782 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones de expertos enrutados, group size 16); FP8 block 128x128 (pesos de atencion, indexador q_b_proj y expertos compartidos); activaciones FP8 dinamicas; capas no objetivo en precision original |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamano del repositorio | 340,1 GB |
| Fecha de publicacion | 2026-09-23 |
| Version | 1.0 |
| Desarrollador de la cuantizacion | RedHatAI |
| Modelo base | deepseek-ai/DeepSeek-V4-Flash-0731 |

## Arquitectura y entrenamiento

La arquitectura subyacente es DeepseekV4ForCausalLM, un transformer con capas de mezcla de expertos (MoE) en las que solo un subconjunto de expertos se activa por token. La model card no detalla el numero de expertos, el numero de expertos activos por token ni la dimension oculta, por lo que esos datos figuran como no disponibles. La entrada y la salida son exclusivamente texto.

Esta version concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento. Los expertos enrutados emplean NVFP4 con grupo de 16 tanto en pesos como en activaciones; las proyecciones de atencion seleccionadas, el indexador de atencion (`q_b_proj`) y los expertos compartidos usan FP8 con cuantizacion por bloques de 128x128 y activaciones FP8 cuantizadas dinamicamente. Las capas fuera de esos objetivos conservan su precision original. El proceso se realizo con LLM Compressor y el checkpoint se exporta en el formato compressed-tensors del ecosistema vLLM. No se especifican en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni innovaciones de decodificacion mas alla del parser de razonamiento `deepseek_v4` que vLLM expone para el modelo.

## Capacidades

- Generacion de texto y razonamiento de uso general, con evaluacion publicada en GPQA Platinum (86,15 % en la version cuantizada).
- Razonamiento agentico y codificacion: resultados publicados en SWE-bench Verified (0,716), Terminal-Bench 2.1 (0,764) y DeepSWE 1.1 (0,513), lo que indica capacidad para tareas de ingenieria de software multi-paso.
- Soporte de tool calling / function calling: la configuracion de vLLM incluye `--enable-auto-tool-choice` y `--tool-call-parser deepseek_v4`.
- Modo de razonamiento: vLLM expone `--reasoning-parser deepseek_v4`, lo que implica que el modelo base genera trazas de razonamiento (etiquetas think) que el servidor separa de la respuesta final.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; la model card declara entrada y salida solo de texto.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con infraestructura de serving tipo endpoint gestionado.

## Casos de uso

- Agentes de codificacion en produccion: el modelo puede integrarse en pipelines de CI/CD o en asistentes de IDE que resuelven issues y aplican parches, apoyandose en su rendimiento en SWE-bench Verified y en el soporte de tool calling configurado en vLLM.
- Automatizacion de tareas de terminal y shell: con un 0,764 en Terminal-Bench 2.1, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa en entornos sandbox.
- Razonamiento cientifico y QA de dominio: su 86,15 % en GPQA Platinum lo hace util para asistentes de investigacion que responden preguntas de nivel doctorado en fisica, quimica y biologia, con trazas de razonamiento auditables.
- Servicio de inferencia a gran escala con vLLM: el checkpoint esta disenado para despliegue con tensor parallelism 8 y expert parallelism, lo que encaja en clusters con GPUs NVIDIA que soporten NVFP4 y busquen reducir coste por token frente al modelo en BF16.
- Backend de asistentes conversacionales multi-turno: al ser un modelo de texto con modo de razonamiento y parser dedicado, puede sostener conversaciones largas y separar el razonamiento interno de la respuesta visible al usuario.
- Evaluacion y benchmarking interno de infraestructura: util para equipos que comparan la recuperacion de calidad de la cuantizacion NVFP4 frente al modelo base antes de adoptarla en produccion, usando los mismos benchmarks publicados.
- Sustitucion de modelos propietarios en entornos on-premise: al distribuirse como safetensors en compressed-tensors, puede alojarse en infraestructura propia sin depender de APIs externas, siempre que la licencia del modelo base lo permita (no disponible en esta ficha).

## Benchmarks y rendimiento

| Benchmark | Base (DeepSeek-V4-Flash-0731) | NVFP4 (esta version) | Recuperacion |
|---|---|---|---|
| GPQA Platinum | 84,34 % | 86,15 % | 102,15 % |
| Terminal-Bench 2.1 | 0,798 | 0,764 | 95,74 % |
| DeepSWE 1.1 | 0,469 | 0,513 | 109,38 % |
| SWE-bench Verified | 0,738 | 0,716 | 97,02 % |
| Media agentica | 0,6683 | 0,6643 | 99,40 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 340,1 GB, por lo que la inferencia requiere al menos ese orden de memoria agregada entre GPUs; el reparto exacto depende del tensor parallelism y del tamaño de la KV cache.
- GPUs recomendadas: la configuracion publicada usa `--tensor-parallel-size 8`, es decir, 8 GPUs en paralelo. NVFP4 requiere GPUs NVIDIA con soporte de FP4 (generacion Blackwell o posterior); no es compatible con arquitecturas anteriores.
- GPU de consumo: no cabe en una GPU consumer individual; el tamano del checkpoint y la necesidad de NVFP4 descartan RTX 4090 y similares.
- Opciones de despliegue: vLLM 0.28.0 (validado), RHOAI 3.5.1 y RHAIIS 3.6.0-fast.2. El formato compressed-tensors esta pensado para vLLM; no se menciona soporte de llama.cpp, Ollama ni TGI.
- Flags de serving relevantes: `--enable-expert-parallel`, `--kv-cache-dtype fp8`, `--reasoning-parser deepseek_v4`, `--enable-auto-tool-choice`, `--tool-call-parser deepseek_v4`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| RedHatAI/DeepSeek-V4-Flash-0731-NVFP4 | 156,0 B | NVFP4 + FP8 block | no disponible | no disponible | safetensors (compressed-tensors) |
| deepseek-ai/DeepSeek-V4-Flash-0731 (base) | no disponible | BF16 (original) | no disponible | no disponible | safetensors |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar esta version con su modelo base: misma arquitectura y parametros, pero con cuantizacion mixta NVFP4/FP8 y una recuperacion media del 99,40 % en benchmarks agenticos. No se dispone de datos de modelos alternativos de la misma categoria para establecer una comparativa adicional.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: la recuperacion media en tareas agenticas es del 99,40 %, con caidas notables en Terminal-Bench 2.1 (95,74 %) y SWE-bench Verified (97,02 %). En GPQA y DeepSWE la version cuantizada supera al base, lo que puede reflejar ruido de evaluacion y no debe interpretarse como mejora real.
- Requiere hardware NVIDIA con soporte NVFP4; no es desplegable en GPUs anteriores a Blackwell ni en CPU.
- El checkpoint depende de vLLM y del formato compressed-tensors; no hay evidencia de compatibilidad con otros motores de inferencia.
- Licencia no disponible: antes de uso comercial es imprescindible verificar la licencia del modelo base deepseek-ai/DeepSeek-V4-Flash-0731, ya que esta ficha no la recoge.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue sin evaluacion propia.
- Longitud de contexto no disponible: conviene consultar la model card del modelo base antes de disenar aplicaciones con contextos largos.
- Riesgo de alucinacion inherente a los modelos generativos; el modo de razonamiento con etiquetas think no elimina este riesgo y requiere validacion en produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- El nombre del repositorio incluye el sufijo NVFP4, pero el comando de serving de la model card usa `DeepSeek-V4-Flash-0731-NVFP4-FP8-BLOCK`; conviene verificar el identificador exacto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/DeepSeek-V4-Flash-0731-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- README del repositorio: https://huggingface.co/RedHatAI/DeepSeek-V4-Flash-0731-NVFP4/blob/main/README.md
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
