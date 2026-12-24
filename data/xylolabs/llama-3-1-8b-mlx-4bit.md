# Xylolabs/Llama-3.1-8B-MLX-4bit

## Resumen

Xylolabs/Llama-3.1-8B-MLX-4bit es una cuantizacion en 4/6 bits del modelo base meta-llama/Llama-3.1-8B, publicada por Xylolabs y empaquetada en formato MLX para su uso con la libreria `mlx-lm` en hardware de Apple (silicon). El modelo conserva los pesos base no ajustados por instrucciones (no es una variante instruct), por lo que esta pensado como modelo de generacion de texto de proposito general y como punto de partida para ajuste fino.

La relevancia de esta ficha radica en la tecnica de cuantizacion empleada: cuantizacion afin mixta de 4 y 6 bits con tamano de grupo 64, combinada con optimizacion de pesos de segundo orden en dos pasadas por capas (OBS, incluyendo `lm_head`). El resultado ocupa 4.64 GB en disco, frente a los 8.54 GB de la variante MLX de 8 bits del mismo autor, con una divergencia KL de 0.037686 en WikiText-2 y una coincidencia top-1 del 90.66% respecto al modelo BF16 de referencia.

El repo tiene 303 descargas y 0 likes en el momento de la consulta, con licencia Llama 3.1 Community License. Se trata, por tanto, de una publicacion reciente (diciembre de 2026) y de nicho, orientada a desarrolladores que quieran ejecutar un Llama 3.1 8B cuantizado en Mac con el minimo de memoria posible sin recurrir a GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1 8B, pesos base sin ajuste por instrucciones) |
| Parametros totales | 8B (segun el modelo base; no se detalla recuento propio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base, no confirmada aqui) |
| Tipos de cuantizacion | Mixta 4/6 bits afin, grupo 64: 6 bits en 8 capas `mlp.down_proj` y 8 capas `self_attn.v_proj`; 4 bits en el resto de lineales, embeddings y `lm_head`; escalas, sesgos y normas en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (formato MLX; libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo es una conversion a MLX de los pesos base de meta-llama/Llama-3.1-8B (version BF16, commit `d04e592b`), sin ajuste por instrucciones ni alineamiento adicional. La arquitectura subyacente es la de Llama 3.1 8B: transformer decoder de tipo denso con atencion con ventana deslizante y RoPE, aunque la model card no detalla estos hiperparametros de forma explicita. El autor no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO: esos datos pertenecen al modelo base y no se reproducen en esta ficha.

La innovacion tecnica destacable esta en el proceso de cuantizacion: cuantizacion afin mixta 4/6 bits con grupo de 64, donde se asignan 6 bits a 16 capas consideradas sensibles (8 `mlp.down_proj` y 8 `self_attn.v_proj`) y 4 bits al resto, manteniendo escalas, sesgos y normas en bfloat16. Posteriormente se aplica una optimizacion de pesos de segundo orden (OBS) en dos pasadas por capas, incluyendo `lm_head`, sobre secuencias de texto de 192 x 1024. El autor no especifica si el proceso se aplico tambien a ajuste adicional ni menciona tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas del modelo base (los idiomas concretos no se enumeran en la card).
- Modelo base sin ajuste por instrucciones: no incorpora un modo de dialogo ni seguimiento de instrucciones entrenado.
- Razonamiento, generacion de codigo, matematicas y conocimiento general heredados del Llama 3.1 8B base.
- Soporte de tool calling y function calling: heredado del modelo base, pero no verificado en esta cuantizacion.
- Soporte de agentes y razonamiento multi-paso: no garantizado; depende del modelo base y del formato de prompting.
- Capacidades multilingues: no disponibles de forma explicita en la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el modelo es unicamente de texto.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: la ventaja principal del formato MLX es que se ejecuta de forma nativa en el framework MLX de Apple, permitiendo generar texto en un portatil con 16 GB o 24 GB de memoria unificada usando un archivo de 4.64 GB.
- Prototipado de aplicaciones de texto en local sin GPU dedicada: el modelo puede integrarse en scripts con `mlx-lm` para pruebas de generacion, completado y experimentacion de prompts en entornos de desarrollo.
- Base para ajuste fino (fine-tuning) con LoRA/QLoRA: al conservar los pesos base sin instruct, es adecuado como punto de partida para adaptar el modelo a dominios concretos (juridico, medico, tecnico) en estacion de trabajo Apple.
- Evaluacion comparativa de tecnicas de cuantizacion: el autor publica curvas de divergencia KL y coincidencia top-1, lo que permite usar este checkpoint como referencia para estudiar el impacto de los 4 bits frente a 8 bits y BF16 en tareas de lenguaje.
- Generacion de texto offline y procesamiento por lotes en entornos sin conexion: util en escenarios de privacidad donde los datos no deben salir de la maquina local.
- Investigacion en eficiencia de memoria: para estudios academicos sobre cuantizacion mixta y optimizacion de segundo orden aplicada a modelos Llama, donde el tamaño reducido (4.64 GB) facilita experimentos repetibles.

## Benchmarks y rendimiento

Los benchmarks publicados por el autor se centran en fidelidad frente al modelo BF16 de referencia (meta-llama/Llama-3.1-8B@d04e592b, WikiText-2 con 80 chunks de 512 tokens y texto held-out con 40 chunks de 512 tokens, token BOS 128000 por chunk). No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Modelo | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 4.64 GB | 0.037686 | 90.66% | 0.025261 | 91.38% |
| Xylolabs MLX 8-bit | 8.54 GB | 0.000610 | 98.190% | 0.000529 | 98.390% |

La divergencia KL de 0.037686 en WikiText-2 y una coincidencia top-1 del 90.66% indican que la cuantizacion de 4 bits introduce una degradacion medible pero acotada frente al BF16. El autor publica el CSV completo (`accuracy-by-size.csv`) y un `BENCHMARKS.md` con rivales, aunque estos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- Vram/memoria estimada: el repo ocupa 4.7 GB y el modelo cuantizado 4.64 GB, por lo que se necesita al menos esa cantidad de memoria unificada disponible para cargar los pesos; con cache KV, activaciones y overhead de runtime, lo razonable es reservar en torno a 6-8 GB de memoria libre.
- GPU recomendadas: el formato MLX solo funciona en hardware de Apple (Apple Silicon: M1, M2, M3, M4 y sus variantes Pro, Max y Ultra) mediante el framework MLX. No es compatible con GPUs NVIDIA o AMD a traves de `mlx-lm`.
- ¿Cabe en consumer GPU? Si en Macs con Apple Silicon: cabe en equipos con 8 GB de memoria unificada (al limite), y de forma comoda en 16 GB o 24 GB. En GPU NVIDIA consumer (RTX 4090, etc.) el modelo no se ejecuta con MLX; seria necesario otro formato (GGUF seguro, o safetensors estandar).
- Opciones de despliegue: `mlx-lm==0.32.2` (comando `mlx_lm.generate` y API de Python). Tambien existe una version GGUF del mismo autor (`Xylolabs/Llama-3.1-8B-GGUF`) para llama.cpp/Ollama. No hay instrucciones oficiales de despliegue con vLLM o TGI en la model card.
- Latencia y throughput: no disponibles; el autor no publica cifras de rendimiento ni de velocidad de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-MLX-4bit | 8B (base) | no disponible | MLX safetensors, 4.64 GB | llama3.1 | Hugging Face |
| Xylolabs/Llama-3.1-8B-MLX-8bit | 8B (base) | no disponible | MLX safetensors, 8.54 GB | llama3.1 | Hugging Face |
| Xylolabs/Llama-3.1-8B-GGUF | 8B (base) | no disponible | GGUF | llama3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B (BF16) | 8B | no disponible | safetensors (BF16) | llama3.1 | Hugging Face |

Frente a la variante 8 bits del mismo autor, esta version sacrifica precision (KL 0.037686 frente a 0.000610; top-1 90.66% frente a 98.190%) a cambio de reducir el tamaño de 8.54 GB a 4.64 GB, casi a la mitad. Frente a la version GGUF cuantizada, la principal diferencia es el backend: MLX para Apple Silicon frente a llama.cpp para CPU y GPUs heterogeneas. Frente al modelo BF16 original, la cuantizacion reduce el impacto de memoria y permite cargar el modelo en equipos con menos RAM unificada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde correctamente a instrucciones estilo chat sin prompting especifico; no debe usarse como asistente conversacional listo para produccion.
- La licencia Llama 3.1 Community License no es una licencia open source clasica: incluye restricciones de uso comercial para empresas por encima de 700 millones de usuarios mensuales activos, condiciones de atribucion y debe cumplirse con el AUP (`USE_POLICY.md`).
- La cuantizacion de 4 bits introduce degradacion medible: KL de 0.037686 y coincidencia top-1 del 90.66% en WikiText-2 respecto al BF16. Para tareas sensibles a la precision, la variante de 8 bits es mas fiable.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion puede amplificar pequenos errores en tareas de razonamiento o codigo.
- Compatibilidad exclusiva con MLX y hardware de Apple: no funciona con GPUs NVIDIA/AMD con `mlx-lm`; para otros entornos hay que recurrir a la version GGUF.
- No se publica informacion sobre sesgos, idiomas soportados ni sobre el dataset de entrenamiento del modelo base.
- No ha sido verificado en produccion ni sometido a pruebas de seguridad publicadas por el autor.

## Enlaces

- [Xylolabs/Llama-3.1-8B-MLX-4bit (Hugging Face)](https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit)
- [Xylolabs/Llama-3.1-8B-MLX-8bit (Hugging Face)](https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit)
- [Xylolabs/Llama-3.1-8B-GGUF (Hugging Face)](https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF)
- [meta-llama/Llama-3.1-8B (modelo base, Hugging Face)](https://huggingface.co/meta-llama/Llama-3.1-8B)
- [Model Zoo run guide de Xylolabs](https://modelzoo.xylolabs.com/m/llama-3.1-8b-mlx-4bit/)
- [ml-explore/mlx-lm (repositorio GitHub)](https://github.com/ml-explore/mlx-lm)
- [XylolabsInc/tensix-bfp-gptq (repositorio GitHub)](https://github.com/XylolabsInc/tensix-bfp-gptq)
