# Xylolabs/Speed-2-Decider-NVFP4

## Resumen

Speed-2-Decider-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo Speed-2-Decider, un Mixture-of-Experts (MoE) ligero entrenado desde cero por sKT-Ai-Labs para tomar decisiones tipadas: dado un estado y un conjunto de opciones etiquetadas, selecciona la opcion optima y devuelve probabilidades calibradas. Xylolabs publica este build en formato ModelOpt con block size 16, convertido desde la clase propietaria `Speed2CausalLM` al layout estandar `MixtralForCausalLM`, lo que permite servirlo directamente con vLLM.

El artefacto pesa 0.625 GB y esta disenado para ocupar poco mas de 0.6 GB de pesos, con una cache inferior a 0.1 GB para un contexto de 2K tokens, de modo que cabe en GPUs de 8 GB. No es un modelo conversacional generalista: su perplexity en texto ordinario es alta incluso en BF16 y no responde preguntas factuales como "cual es la capital de un pais". Su valor reside en tareas de seleccion entre opciones, filtrado y enrutamiento, donde su coste de inferencia es muy bajo.

La relevancia actual viene por dos motivos. Primero, demuestra que un modelo de decision especializado y muy pequeno puede servir en produccion con un consumo de memoria minimo. Segundo, la version NVFP4 mantiene un 87.57% de top-1 frente a BF16 y una KL media de 0.0258, con 161 de 180 decisiones identicas a BF16, lo que facilita desplegar en hardware NVIDIA con soporte FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, exportado al layout `MixtralForCausalLM` |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se debe inferir a partir del tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | 2K tokens (se cita una cache de menos de 0.1 GB para ese contexto; no se documenta el maximo) |
| Tipos de cuantizacion | NVFP4 (W4A16), formato ModelOpt, block size 16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (library: transformers) |

## Arquitectura y entrenamiento

El modelo base es un MoE entrenado desde cero para decisiones tipadas. En esta version los expertos estan cuantizados a NVFP4, mientras que las embeddings, la atencion y los routers permanecen sin cuantizar. La matriz de embeddings y el `lm_head` comparten un unico peso, igual que en el original. La cuantizacion es solo de pesos (W4A16): este fichero no incluye escalas de activacion, y las capas que vLLM fusiona comparten una unica escala. El autor indica que las capas fusionadas por vLLM mantienen una escala comun y que, con activaciones de 4 bits adicionales, la perplexity en DGX Spark empeora hasta 496.8 / 2128.6 y el acuerdo con BF16 baja a 154 de 180.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El prompt esperado sigue la plantilla de seccion `### User:` con estado, bloque `Options:` con pares etiqueta-valor y cierre `### Assistant:`, y la inferencia de probabilidad se hace sumando log-probabilidades de los identificadores de cada etiqueta y normalizando con softmax.

## Capacidades

- Seleccion tipada entre opciones: dado un estado y una lista `Options:`, devuelve la opcion elegida.
- Probabilidades calibradas por opcion mediante suma de log-probabilidades y softmax normalizado.
- Razonamiento de decision de un solo paso orientado a decisiones binarias o multicategoria.
- Compatible con text-generation-inference y endpoints.
- Cuantizacion FP4 para despliegue en hardware NVIDIA compatible.
- No soporta tool calling, function calling ni agentes multi-paso segun la informacion disponible.
- No es un modelo conversacional generalista ni de conocimiento factual: responde a decisiones, no a preguntas abiertas.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Filtrado y enrutamiento de solicitudes: dado un estado del ticket y un conjunto de etiquetas posibles, seleccionar destino (ventas, soporte, facturacion) con probabilidad calibrada para umbralizar decisiones de baja confianza.
- Politicas de reembolso automatizadas: el propio ejemplo de la model card evalua "Should we refund?" con opciones booleanas; sirve para decidir reembolsos en un sistema de atencion al cliente con coste de inferencia minimo.
- Moderacion y clasificacion de contenido: eligiendo entre categorias predefinidas con probabilidades comparables para ordenar la revision humana.
- Automatizacion de flujos con ramas explicitas: sustituir reglas if/else por un clasificador entrenado que elija la siguiente accion en un pipeline de negocio.
- Enrutamiento de prompts en arquitecturas multi-modelo: decidir entre varios modelos o herramientas candidatas antes de invocar al siguiente componente.
- Toma de decisiones embebida en dispositivos: con 0.625 GB de pesos y menos de 0.1 GB de cache para 2K de contexto, cabe en GPUs consumer de 8 GB y en plataformas como NVIDIA DGX Spark, lo que permite desplegarlo muy cerca del usuario final.
- Evaluacion de alternativas con A/B testing: obtener distribuciones de probabilidad por opcion para medir preferencia entre variantes de una pregunta o accion.

## Benchmarks y rendimiento

Metricas frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas reservadas de 512 tokens, con las escalas de vLLM.

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL reservado | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 0.625 GB | 0.03104 | 0.02728 | 0.01907 | 0.02580 | 87.57% |

| Servido en vLLM | Redondeo | Perplexity WikiText-2 | Perplexity reservado |
|---|---|---:|---:|
| Xylolabs NVFP4, NBA DGX Spark | solo pesos | 489.74 | 2026.85 |
| BF16, NVIDIA DGX Spark | - | 485.50 | 2000.30 |

Concordancia en 180 preguntas de decision en vLLM: la version NVFP4 elige la misma opcion que BF16 en 161 casos. Con activaciones de 4 bits ademas de los pesos, la perplexity en DGX Spark fue 496.8 y 2128.6 y el acuerdo bajo a 154 de 180.

Nota: la model card aclara que la perplexity elevada en texto ordinario es esperable, porque el modelo esta entrenado para decisiones y no para continuar texto.

## Requisitos de hardware

- Pesos: 0.625 GB; cache para 2K de contexto por debajo de 0.1 GB.
- Memoria recomendada: planificar una GPU de 8 GB sumando los buffers de vLLM.
- Caben en GPU consumer: si, cualquier tarjeta con al menos 8 GB de VRAM (por ejemplo, gama RTX 4060/4070/4080/4090 y similares) segun el calculo del autor.
- Probado en NVIDIA DGX Spark (memoria compartida entre CPU y GPU), con `--gpu-memory-utilization 0.8`.
- Requiere hardware NVIDIA con soporte FP4 para ejecutar el formato NVFP4.
- Despliegue recomendado: vLLM con `vllm serve Xylolabs/Speed-2-Decider-NVFP4 --quantization modelopt_fp4`. Tambien existen builds GGUF, MLX 8/6/4/3-bit y el modelo base en BF16 para Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Licencia | Disponibilidad |
|---|---|---|---|
| Speed-2-Decider-NVFP4 (este) | Build NVFP4 W4A16 de 0.625 GB; Top-1 87.57% frente a BF16 | Apache-2.0 | Hugging Face (Xylolabs) |
| sKT-Ai-Labs/Speed-2-Decider | Modelo base original, clase `Speed2CausalLM`, BF16 | Apache-2.0 | Hugging Face (sKT-Ai-Labs) |
| Xylolabs/Speed-2-Decider-GGUF | Misma familia en GGUF | Apache-2.0 | Hugging Face |
| Xylolabs/Speed-2-Decider-MLX-8/6/4/3-bit | Misma familia en MLX para Apple silicon | Apache-2.0 | Hugging Face |

No se dispone de datos publicados que comparen este modelo con otras familias de modelos de decision de terceros; el benchmark disponible solo compara la version NVFP4 contra su BF16 de referencia.

## Limitaciones y advertencias

- No es un modelo generalista: no responde preguntas factuales ni mantiene conversaciones abiertas. Su prompt debe seguir la plantilla con estado y bloque `Options:`.
- Perplexity alta incluso en BF16 (485.50 en WikiText-2); no usar como modelo de generacion de texto libre.
- Cuantizacion solo de pesos: si se anaden activaciones FP4 la calidad baja (Top-1 154/180 y perplexities 496.8 / 2128.6).
- Requiere hardware con soporte NVFP4; en caso contrario hay que usar los formatos GGUF, MLX o BF16.
- Los pesos se reemplazaron el 2026-12-22; descargar de nuevo si la copia local es anterior a esa fecha.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Riesgo de alucinacion: no aplica en el sentido habitual (el modelo restringe la salida a opciones), pero las probabilidades calibradas solo deben umbralizarse con evaluacion propia en el dominio de destino.
- Licencia Apache-2.0, permisiva para uso comercial, con la obligacion de conservar el aviso de copyright/atribucion. Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.
- El modelo base usa `trust_remote_code=True`; este build se ha convertido a `MixtralForCausalLM` para evitar codigo personalizado.
- El recuento de parametros del repo no esta verificado: no inferir tamano de modelo ni VRAM a partir de esa cifra.

## Enlaces

- [Hugging Face: Xylolabs/Speed-2-Decider-NVFP4](https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4)
- [Modelo base: sKT-Ai-Labs/Speed-2-Decider](https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider)
- [Build GGUF: Xylolabs/Speed-2-Decider-GGUF](https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF)
- [Build MLX 8-bit](https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-8bit)
- [Build MLX 6-bit](https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-6bit)
- [Build MLX 4-bit](https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-4bit)
- [Build MLX 3-bit](https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit)
- [Guia de ejecucion del Model Zoo](https://modelzoo.xylolabs.com/m/speed-2-decider-nvfp4/)
- [vLLM](https://github.com/vllm-project/vllm)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [BENCHMARKS.md](./BENCHMARKS.md)
- [accuracy-by-size.csv](./accuracy-by-size.csv)
- [NOTICE](./NOTICE)
