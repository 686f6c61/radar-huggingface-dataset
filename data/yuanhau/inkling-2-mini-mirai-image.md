# yuanhau/Inkling-2-Mini-Mirai-Image

## Resumen

Inkling-2-Mini-Mirai-Image es una cuantizacion de 2 bits del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario yuanhau. El modelo base es un transformer MoE con capacidad de entrada de imagen y texto (pipeline image-text-to-text), y esta version aplica una tecnica de cuantizacion con trellis (QTIP-style, 16-bit shift-register) combinada con rotaciones de Kronecker-Hadamard y destilacion con reconocimiento de cuantizacion (QAD) para recuperar parte de la calidad perdida por la compresion agresiva.

La relevancia practica esta en el tamano: el checkpoint original ocupa 19,53 GB y estas variantes lo reducen a 8,92 GB (S) y 7,28 GB (XS), es decir, entre 2,19 y 2,68 veces mas pequenas, manteniendo el encoder visual intacto para que la entrada de imagen siga funcionando. El autor reporta mejoras medibles tras QAD: en la variante S, la KL de validacion baja de 0,3679 a 0,3346 y la concordancia top-1 sube de 57,19% a 59,49%; en la XS, la KL baja de 0,6248 a 0,3773 y el top-1 sube de 43,73% a 53,94%.

El modelo se distribuye con un wheel de plugin de vLLM adaptado (inkling2_s-0.1.0) y esta pensado para servir en GPUs NVIDIA Ampere o superiores (sm_80+). La licencia es Apache 2.0, heredada del modelo base. No se especifican los idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: thinkingmachines/Inkling-2-Mini); cuantizacion trellis QTIP-style con rotaciones Kronecker-Hadamard |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se detalla el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits; variante S a 2,0/2,5 bpw, variante XS a 1,5/2,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios del pipeline trellis con plugin vLLM (wheel inkling2_s-0.1.0); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) y capacidad multimodal, con un encoder visual bajo el prefijo `model.visual.*` que se preserva intacto en la cuantizacion. Sobre ese base, esta version aplica una cuantizacion post-entrenamiento de tipo trellis con codificacion por registros de desplazamiento de 16 bits (estilo QTIP), combinada con rotaciones de Kronecker-Hadamard (`H_256 ⊗ Q_9` y `H_128 ⊗ Q_9`) para reducir la varianza de cuantizacion. El autor incluye un encoder trellis beam-Viterbi en CUDA propio.

Tras la cuantizacion se aplica destilacion con reconocimiento de cuantizacion (QAD) contra el modelo profesor, lo que recupera calidad de forma notable, especialmente en la variante XS. La metodologia esta inspirada en trymirai/Qwen4-35B-A3B-S. El proceso de cuantizacion, la destilacion QAD y el wheel del plugin vLLM fueron realizados por "Gemini 4 Neon" y ejecutados en Modal. No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Entrada multimodal de imagen y texto: el encoder visual se conserva, por lo que acepta imagenes ademas de texto.
- Razonamiento sobre el modelo base MoE (capacidades heredadas de thinkingmachines/Inkling-2-Mini, no detalladas en la informacion disponible).
- Servicio mediante vLLM con plugin especifico (inkling2_s), lo que habilita inferencia de alto throughput.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, thinking mode, audio ni cobertura multilingue especifica.

## Casos de uso

- Despliegue multimodal en GPUs de gama media: con 8,92 GB (S) o 7,28 GB (XS), el modelo cabe en GPUs consumer con 12-16 GB de VRAM, permitiendo prototipos de vision-lenguaje sin infraestructura de datacenter.
- Servicio de alto throughput con vLLM: el plugin inkling2_s permite servir la variante S en produccion con batching continuo, adecuado para APIs de chat con imagenes.
- Investigacion en cuantizacion extrema: sirve como referencia reproducible de trellis + QAD a 2 bits, util para estudiar el equilibrio entre bpw y degradacion de calidad (KL y top-1 reportados).
- Evaluacion comparativa de tecnicas de compresion: las dos variantes (S y XS) permiten medir el impacto de bajar de 2,0/2,5 bpw a 1,5/2,0 bpw sobre las mismas tareas.
- Clasificacion y descripcion de imagenes en entornos con recursos limitados: el encoder visual preservado permite tareas image-to-text en hardware modesto.
- Fine-tuning ligero o adaptacion sobre el modelo cuantizado: util para experimentar con destilacion adicional o adaptadores sobre un checkpoint reducido.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son metricas de validacion frente al profesor (KL sobre top-64 tokens y concordancia top-1), no benchmarks estandar como MMLU o HumanEval.

| Variante | bpw | Tamano | Val KL (antes → despues QAD) | Top-1 (antes → despues QAD) |
|---|---|---|---|---|
| S | 2,0 / 2,5 | 8,92 GB | 0,3679 → 0,3346 | 57,19% → 59,49% |
| XS | 1,5 / 2,0 | 7,28 GB | 0,6248 → 0,3773 | 43,73% → 53,94% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- GPU con arquitectura NVIDIA Ampere o superior (sm_80+): obligatorio por el kernel CUDA del encoder trellis.
- VRAM estimada: aproximadamente 9-10 GB para la variante S (pesos de 8,92 GB mas overhead de inferencia) y 7,5-8,5 GB para la XS (pesos de 7,28 GB).
- GPUs recomendadas: A100, H100, L40S para produccion; RTX 3090, RTX 4090, RTX A6000 para uso en consumer/prosumer.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con holgura, y en GPUs de 12-16 GB para la variante XS con contexto moderado.
- Despliegue: vLLM con el wheel inkling2_s-0.1.0 incluido en el repo; no se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Mirai-Image (S/XS) | no disponible (MoE) | no disponible | 2 bits trellis + QAD | Apache 2.0 | Hugging Face, plugin vLLM |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (MoE) | no disponible | sin cuantizar (19,53 GB) | Apache 2.0 | Hugging Face |
| trymirai/Qwen4-35B-A3B-S | 35B totales / 3B activos (segun nombre) | no disponible | 2 bits trellis | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoria (modelos multimodales cuantizados a 2 bits) no esta disponible mas alla de las referencias citadas por el autor.

## Limitaciones y advertencias

- Cuantizacion a 2 bits: aunque QAD recupera calidad, la concordancia top-1 con el profesor es del 59,49% (S) y 53,94% (XS), lo que implica divergencia sustancial respecto al modelo original en la distribucion de tokens.
- La variante XS parte de una KL de 0,6248 antes de QAD, indicando degradacion severa previa a la destilacion; su calidad final es inferior a la S.
- Dependencia de un plugin vLLM especifico (inkling2_s-0.1.0) y de GPUs sm_80+; no hay soporte documentado para otros runtimes ni para hardware anterior a Ampere.
- No se documentan sesgos, idiomas soportados ni comportamiento de alucinacion especifico en la informacion disponible.
- El autor figura como usuario individual (yuanhau) y el proceso se atribuye a "Gemini 4 Neon"; no hay validacion independiente de las metricas reportadas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de produccion.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuanhau/Inkling-2-Mini-Mirai-Image
- Rama XS: https://huggingface.co/yuanhau/Inkling-2-Mini-Mirai-Image/tree/XS
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencia de metodologia: https://huggingface.co/trymirai/Qwen4-35B-A3B-S
