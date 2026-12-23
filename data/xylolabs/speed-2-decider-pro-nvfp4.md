# Xylolabs/Speed-2-Decider-Pro-NVFP4

## Resumen

Speed-2-Decider-Pro-NVFP4 es una version cuantizada en NVFP4 (W4A16, formato ModelOpt con block size 16) del modelo Speed-2-Decider-Pro de sKT-Ai-Labs, publicada por Xylolabs. El modelo original es un Mixture-of-Experts ligero entrenado desde cero para un proposito muy especifico: la toma de decisiones tipadas. Dado un estado y un conjunto de opciones etiquetadas, el modelo selecciona la opcion optima y devuelve probabilidades calibradas sobre cada alternativa.

La relevancia de esta publicacion radica en dos aspectos. Por un lado, demuestra una tecnica de cuantizacion a 4 bits en pesos (NVFP4) aplicada a un MoE, con una degradacion medida y acotada frente al modelo BF16 original: KL media de 0,02608 y una tasa de coincidencia top-1 del 87,27 % sobre ventanas de 512 tokens. Por otro lado, la conversion a `MixtralForCausalLM` permite servir el modelo directamente con vLLM, algo que el modelo original no facilitaba al usar una arquitectura propia (`Speed2CausalLM`).

El repositorio ocupa 0,6 GB y esta pensado para despliegues con vLLM en hardware NVIDIA Blackwell, como una DGX Spark. No es un modelo de proposito general: segun la propia model card, no responde a preguntas generales como la capital de un pais.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Mixtral, convertida desde `Speed2CausalLM` a `MixtralForCausalLM` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, ModelOpt, block size 16); expertos cuantizados, embeddings/atencion/routers sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); existen variantes GGUF y MLX 3/4/6/8-bit en el mismo autor |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts ligero entrenado desde cero por sKT-Ai-Labs para decisiones tipadas. La model card indica que el modelo original usa una implementacion propia (`Speed2CausalLM`) y que la version de Xylolabs la convierte al esquema estandar `MixtralForCausalLM` para poder servirse con vLLM. Durante la conversion se unifican las matrices de embedding de entrada y `lm_head`: el modelo original mantenia dos matrices separadas de 262.162 filas, de las cuales 5.967 diferian ligeramente, y esta version usa la matriz de `lm_head` para ambas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion NVFP4 solo redondea los pesos; en la actualizacion del 22 de diciembre de 2026 se eliminaron las escalas de activacion porque redondear las activaciones degradaba la precision en GPUs Blackwell. Con activaciones a 4 bits adicionales, la perplejidad medida en DGX Spark fue de 491,0 y 2125,2, y la coincidencia con BF16 bajo a 165 de 180 preguntas de decision.

## Capacidades

- Toma de decisiones tipadas: dado un estado y un conjunto de opciones etiquetadas, devuelve la opcion seleccionada.
- Probabilidades calibradas: mediante el helper de la model card se obtienen probabilidades normalizadas sobre todas las opciones candidatas.
- Formato de prompt especifico con secciones `### User:` y `### Assistant:` y bloque `Options:`.
- Generacion de texto limitada al formato de decision; no es un modelo conversacional general.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Enrutamiento de decisiones de negocio: clasificar solicitudes como reembolsar o no reembolsar, aprobar o rechazar, con probabilidad calibrada para fijar umbrales de automatizacion.
- Triaje en atencion al cliente: seleccionar entre un conjunto cerrado de acciones (escalar, cerrar, pedir informacion) a partir del estado de la conversacion.
- Control de politicas en pipelines: decidir si una accion cumple las reglas de una organizacion antes de ejecutarla, usando las probabilidades para marcar casos ambiguos para revision humana.
- Sistemas de recomendacion con opciones discretas: elegir entre candidatos predefinidos con una puntuacion probabilistica comparable entre opciones.
- Automatizacion de workflows: seleccionar la siguiente etapa de un proceso a partir del estado actual, con la ventaja de que el modelo es pequeno (0,625 GB en NVFP4) y puede servirse en una sola GPU.
- Validacion de decisiones en produccion: comparar la opcion elegida por el modelo con la decision tomada por un sistema o un humano, aprovechando la coincidencia del 94,4 % (170 de 180) con BF16 como referencia.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (divergencia KL y coincidencia top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 0,625 GB | 0,03052 | 0,02821 | 0,01950 | 0,02608 | 87,27 % |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 485,3 | 2044,3 |
| BF16, NVIDIA DGX Spark | - | 481,7 | 2014,4 |

En 180 preguntas de decision evaluadas en vLLM, esta version elige la misma opcion que BF16 en 170 casos. La model card advierte de que la perplejidad sobre texto ordinario es alta incluso en BF16 porque el modelo esta entrenado para decisiones, no para lenguaje general.

## Requisitos de hardware

- El repositorio ocupa 0,6 GB y el archivo NVFP4 pesa 0,625 GB, por lo que cabe en cualquier GPU consumer con margen amplio de VRAM.
- Requiere GPU NVIDIA Blackwell para ejecutar NVFP4 de forma nativa; la model card cita una NVIDIA DGX Spark como entorno validado.
- Despliegue recomendado con vLLM: `vllm serve Xylolabs/Speed-2-Decider-Pro-NVFP4 --quantization modelopt_fp4`. El comando arranca en vLLM 0.35.0rc1.dev499.
- Existen variantes GGUF (para llama.cpp) y MLX en 3, 4, 6 y 8 bits para otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Speed-2-Decider-Pro-NVFP4 | no disponible | no disponible | NVFP4 (W4A16) | apache-2.0 | Version cuantizada, compatible con vLLM |
| sKT-Ai-Labs/Speed-2-Decider-Pro | no disponible | no disponible | BF16 | no disponible | Modelo base, arquitectura `Speed2CausalLM` |
| Xylolabs/Speed-2-Decider-Pro-GGUF | no disponible | no disponible | GGUF | apache-2.0 | Misma base, formato para llama.cpp |
| Xylolabs/Speed-2-Decider-Pro-MLX-8bit | no disponible | no disponible | MLX 8-bit | apache-2.0 | Misma base, orientado a Apple Silicon |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no responde a preguntas generales; su uso esta restringido a decisiones tipadas con opciones etiquetadas.
- La perplejidad sobre texto ordinario es alta incluso en BF16 (481,7 en WikiText-2), lo que refleja su especializacion.
- La coincidencia top-1 con BF16 es del 87,27 %, por lo que existe una degradacion medible frente al modelo original.
- La cuantizacion con activaciones a 4 bits adicionales reduce la coincidencia a 165 de 180 preguntas de decision.
- Requiere GPU Blackwell para el formato NVFP4; en otras GPUs sera necesario usar las variantes GGUF o MLX.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del formato de prompt esperado.
- La licencia apache-2.0 permite uso comercial, pero no se documentan restricciones adicionales del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Variante GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-pro-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
