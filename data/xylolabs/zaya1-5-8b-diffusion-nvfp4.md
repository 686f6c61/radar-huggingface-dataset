# Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4

## Resumen

ZAYA1.5-8B-Diffusion-NVFP4 es una version cuantizada en NVFP4 del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por Xylolabs. Se trata de un modelo de generacion de texto de arquitectura MoE (Mixture of Experts) con capacidades de decodificacion difusiva y autoespeculativa, disenado para decodificar con un prefijo de chat-asistente especifico. La cuantizacion convierte los 640 expertos MoE enrutados (8.05B parametros de experto) a FP4 E2M1 con escalas de bloque FP8 E4M3 de grupo 16, mientras que las capas de atencion CCA, routers, embeddings y las cabezas de borrador (`draft-heads.safetensors`) permanecen en BF16 sin perdida.

El modelo resuelve el problema de despliegue eficiente de un modelo MoE de ~8B parametros en GPUs con soporte NVFP4 (Blackwell), reduciendo el peso total a 8.79 GB manteniendo una fidelidad alta respecto al checkpoint BF16 original (KL media de 0.0545 en W4A16). Es relevante porque combina cuantizacion de baja precision con decodificacion especulativa difusiva, una tecnica poco comun en modelos open source, y se distribuye bajo licencia Apache 2.0 con soporte directo para vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion CCA (Compressed Convolutional Attention) y decodificacion difusiva autoespeculativa |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; 8.05B parametros de experto MoE segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, escalas FP8 E4M3 de grupo 16), `compressed-tensors` `nvfp4-pack-quantized`; resto en BF16 |
| Idiomas soportados | no disponible (corpus de calibracion bilingue segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 archivos: 2 de modelo + `draft-heads.safetensors`) |

## Arquitectura y entrenamiento

El modelo base ZAYA1.5-8B-Diffusion emplea una arquitectura MoE con 40 capas y 640 expertos enrutados, junto con capas de atencion CCA (Compressed Convolutional Attention) que combinan proyecciones y convoluciones. Incorpora un mecanismo de decodificacion difusiva autoespeculativa mediante `diffusion_markov_head` y `diffusion_output_layer`, almacenados en `draft-heads.safetensors` (1.34 GB) y copiados bit a bit en BF16 para preservar el borrador especulativo. Los routers MoE, escalas residuales, normas y embeddings tambien permanecen en BF16.

La cuantizacion se realizo con OBS/GPTQ sobre un corpus bilingue, evaluando tanto calibracion como evaluacion dentro de la plantilla de chat del modelo (`add_special_tokens=False`, `enable_thinking=False`), ya que ZAYA1.5-8B-Diffusion requiere el prefijo de chat-asistente (`<bos><|im_start|>system...<|im_start|>assistant\n`) para decodificar en distribucion. Los datos de entrenamiento originales (numero de tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con plantilla de chat especifica.
- Razonamiento y decodificacion autoespeculativa difusiva (borrador + verificacion).
- Soporte de tool calling y function calling via parsers `zaya` en vLLM (`--tool-call-parser zaya`).
- Soporte de modo razonamiento via parser `zaya` (`--reasoning-parser zaya`), con etiquetas think.
- Capacidades multilingues: no disponibles de forma explicita; el corpus de calibracion es bilingue.
- Arquitectura MoE con 640 expertos enrutados para eficiencia computacional.
- Compatible con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con plantilla de chat y tool calling, adecuado para integrarse en backends vLLM con parser `zaya`.
- Generacion de codigo asistida en pipelines: el soporte de function calling y modo razonamiento permite integrarlo en flujos de CI/CD para sugerencias y correcciones.
- Agentes multi-paso: la decodificacion autoespeculativa y el modo razonamiento facilitan tareas de planificacion y ejecucion de herramientas en varios pasos.
- Despliegue en GPU Blackwell con NVFP4: el peso de 8.79 GB permite servir el modelo en una sola GPU con soporte FP4, reduciendo coste de memoria frente al BF16.
- Evaluacion comparativa de cuantizacion: util como referencia para medir el impacto de NVFP4 frente a BF16 en tareas de chat y WikiText-2.
- Prototipado de decodificacion difusiva: el borrador especulativo en BF16 permite experimentar con tecnicas de drafting sin perdida de fidelidad.
- Servicio de texto en entornos con restricciones de VRAM: la reduccion a ~8.8 GB facilita el despliegue en GPUs de gama alta consumer con soporte FP4.

## Benchmarks y rendimiento

Datos de fidelidad frente al checkpoint BF16 (posiciones 256..510):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 8.79 GB | 0.063732 | 88.02% | 0.044575 | 91.56% | 0.055323 | 88.80% | 0.054543 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 8.79 GB | 0.141838 | 82.39% | 0.119266 | 86.25% | 0.160739 | 81.65% | 0.140614 | 6/7 |
| RTN NVFP4 (W4A16) mismo tamano | 8.79 GB | 0.110525 | 84.40% | 0.107922 | 86.85% | 0.155951 | 81.87% | 0.124800 | - |
| RTN NVFP4 (W4A4) mismo tamano | 8.79 GB | 0.189201 | 79.65% | 0.181218 | 82.91% | 0.258029 | 77.71% | 0.209483 | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8.79 GB de pesos en NVFP4; con overhead de KV cache y activaciones, se recomienda al menos 12-16 GB de VRAM.
- GPU recomendadas: GPUs con soporte NVFP4 (Blackwell, p. ej. B200/B100/RTX 50 series); el modelo esta pensado para vLLM con cuantizacion NVFP4.
- Cabe en consumer GPU: si, en GPUs consumer con soporte FP4 y >=16 GB de VRAM; en GPUs sin soporte NVFP4 no es directamente ejecutable.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4 --enable-auto-tool-choice --tool-call-parser zaya --reasoning-parser zaya --speculative-config '{"method": "single_forward"}'`). No se indica soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4 | 8.05B expertos MoE (total no verificado) | no disponible | NVFP4 (W4A16/W4A4) | Apache 2.0 | Hugging Face, vLLM |
| Zyphra/ZAYA1.5-8B-Diffusion (BF16) | mismo base | no disponible | BF16 | Apache 2.0 | Hugging Face |
| RTN NVFP4 mismo tamano | mismo base | no disponible | NVFP4 RTN | Apache 2.0 | referencia en benchmarks |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere el prefijo de chat-asistente (`<bos><|im_start|>system...<|im_start|>assistant\n`) para decodificar en distribucion; fuera de esa plantilla el rendimiento puede degradarse.
- La cuantizacion NVFP4 introduce perdida de fidelidad medible (KL media 0.0545 en W4A16; 0.1406 en W4A4), mayor en W4A4.
- Requiere hardware con soporte NVFP4 (Blackwell); no es ejecutable en GPUs sin FP4.
- El recuento de parametros no esta verificado; no se debe inferir VRAM a partir del tamano del repo.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; aplicar las precauciones habituales en produccion.
- Idiomas soportados no documentados; el corpus de calibracion es bilingue.
- Licencia Apache 2.0 permite uso comercial, pero se debe consultar `LICENSE` y `NOTICE` del repositorio.
- El modelo esta modificado por Xylolabs respecto al upstream (revision 78515d40); verificar compatibilidad con versiones de vLLM que soporten `ZayaForCausalLM` y `FusedMoE`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Revision upstream: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion/tree/78515d407392a24f39c3791254ec3e149de85153
- Repositorio Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark: BENCHMARKS.md (en el repositorio de Hugging Face)
- CSV de precision: accuracy-by-size.csv (en el repositorio de Hugging Face)
