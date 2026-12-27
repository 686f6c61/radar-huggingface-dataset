# xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-5bpw

## Resumen

SmolLM2-360M-Instruct-GLQ-trellis-3inst-5bpw es un checkpoint cuantizado del modelo de lenguaje compacto SmolLM2-360M-Instruct de Hugging Face (HuggingFaceTB), publicado por el usuario xv0y5ncu. Se ha generado con la herramienta GLQ, que aplica una cuantizacion de tipo trellis (TCQ, Trellis-Coded Quantization) con codebook estilo QTIP, variante sin tablas de busqueda (3INST) y una tasa uniforme de 5 bits por peso en todas las capas. El resultado ocupa 0.27 GiB de pesos cargados frente a los 0.31 GiB de la variante a 6 bpw, y mantiene una perplexidad en wikitext-2 de 12.834, tan solo un 0.78% por encima de la referencia en bf16 (12.735).

La relevancia de este checkpoint es practica: permite ejecutar un modelo de 360 millones de parametros en entornos con muy poca memoria, manteniendo el formato del modelo original y el chat template. Es un modelo de instrucciones pequeno, pensado para inferencia en dispositivo, prototipado rapido y despliegues de bajo coste. La familia SmolLM2 se entreno con 4 billones de tokens y demuestra mejoras notables sobre SmolLM1 en seguimiento de instrucciones, conocimiento y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia SmolLM2/Llama), cuantizacion trellis TCQ con codebook QTIP y variante 3INST |
| Parametros totales | 146.095.040 en los metadatos de pesos del Hub (base SmolLM2-360M de 360M parametros) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion (la evaluacion usada durante la cuantizacion emplea seqlen 2048) |
| Tipos de cuantizacion | GLQ trellis TCQ, 5 bits por peso, tasa uniforme en todas las capas, 3INST |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; libreria `trellis` (repo de 0.3 GB) |

## Arquitectura y entrenamiento

Sobre el modelo base: SmolLM2-360M-Instruct es un transformer autoregresivo de la familia SmolLM2, preentrenado con 4 billones de tokens sobre una mezcla diversa que incluye FineWeb-Edu, DCLM y The Stack, junto con conjuntos de datos filtrados. El ajuste de instrucciones se realizo mediante SFT con datasets publicos y propios (smol-smoltalk), seguido de Direct Preference Optimization (DPO) con UltraFeedback. El modelo base fue desarrollado por Hugging Face y su paper se referencia como arXiv:2502.02737.

La cuantizacion GLQ se aplica con la variante trellis (TCQ) y el codebook QTIP, sin tablas de busqueda (3INST), a 5 bits por peso de forma uniforme. El proceso se documento con los comandos `GLQ_TRELLIS_VARIANT=3inst glq-quantize --model HuggingFaceTB/SmolLM2-360M-Instruct --codebook trellis --bpw 5 --nsamples 128 --seqlen 2048`. Todas las variantes de la escalera (3, 4, 5 y 6 bpw) se cuantizaron, probaron y midieron en una sola sesion sobre una RTX PRO 6000 Blackwell con vLLM 0.27.1 y glq 0.8.8, con CUDA graphs completos, decodificacion de 256 tokens y muestra con chat template.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en un modelo de 360M de parametros.
- Tareas de reescritura de texto y resumen (soportadas por el modelo base Instruct).
- Razonamiento y conocimiento basico; el paper de SmolLM2 reporta mejoras frente a SmolLM1 en estas facetas.
- Capacidades multilingues: no disponibles en la informacion del modelo base.
- Soporte de function calling: el modelo base destaca que el soporte de function calling se asocia a la variante de 1.7B, no a la de 360M.
- Ejecucion con chat template estandar; el smoke test del checkpoint cuantizado produjo salida coherente con chat template.
- Sin capacidades de vision, audio ni modo thinking documentadas en la informacion disponible.

## Casos de uso

- Inferencia en dispositivo con memoria muy reducida: con 0.27 GiB de pesos cargados a 5 bpw, el modelo cabe en entornos con poca VRAM o incluso en CPU, adecuado para prototipado local.
- Experimentacion con cuantizacion trellis: util como referencia para comparar la relacion entre bits por peso, perplexidad y velocidad dentro de la escalera 3-6 bpw.
- Chat ligero de bajo coste: el modelo mantiene salida coherente con chat template y 16 ms de TTFT a batch 1, valido para asistentes simples en escenarios con restricciones de recursos.
- Generacion de texto a gran volumen: a B=32 alcanza 4.383 tokens/s agregados, lo que permite desplegar servicios de generacion masiva de texto corto en hardware modesto.
- Evaluacion de herramientas de cuantizacion: el checkpoint sirve para probar la integracion de GLQ con vLLM y validar la variante 3INST.
- Prototipos de resumen y reescritura: tareas que el modelo base Instruct soporta y que se pueden validar rapidamente con esta version cuantizada antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos medidos por el autor en una sesion unica sobre RTX PRO 6000 Blackwell (vLLM 0.27.1, glq 0.8.8, CUDA graphs completos, 256 tokens de decodificacion):

| Variante | Pesos cargados | Wikitext-2 PPL | SQNR medio de pesos | B=1 tok/s | B=32 tok/s agregado |
|---|---|---|---|---|---|
| bf16 (referencia) | — | 12.735 | — | — | — |
| 6 bpw | 0.31 GiB | 12.755 (+0.16%) | 33.20 dB | 264 | 4.466 |
| 5 bpw (este modelo) | 0.27 GiB | 12.834 (+0.78%) | 27.67 dB | 264 | 4.383 |
| 4 bpw | 0.24 GiB | 13.085 (+2.7%) | 22.04 dB | 303 | 6.478 |
| 3 bpw | 0.20 GiB | 14.173 (+11.3%) | 16.19 dB | 294 | 6.650 |

El TTFT fue de 16 ms a B=1 en todas las variantes. La perplexidad se midio teacher-forced en wikitext-2 (seqlen 2048, 128 ventanas no solapadas) a traves de vLLM, con la referencia bf16 ejecutada del mismo modo en la misma sesion; el autor advierte que estos valores no son comparables con series de PPL medidas con HF. No se ejecutaron evaluaciones de tareas a este tamano de modelo.

## Requisitos de hardware

- VRAM estimada: 0.27 GiB de pesos cargados a 5 bpw, mas el espacio de KV cache y activaciones; el modelo completo cabe ampliamente en cualquier GPU consumer.
- GPU recomendadas: la medicion se realizo en RTX PRO 6000 Blackwell; por el tamano del modelo, cualquier GPU consumer como RTX 4090 o superiores es suficiente, y tambien cabe en GPU integradas y CPU.
- Cabe en consumer GPU: si, practicamente en cualquier GPU actual.
- Opciones de despliegue: vLLM con `pip install glq vllm` y `vllm serve xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-5bpw --quantization glq`. La ruta de HF transformers no esta probada para este checkpoint.
- Latencia y throughput: TTFT de 16 ms a B=1; 264 tok/s a B=1 y 4.383 tok/s agregados a B=32 en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Wikitext-2 PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct bf16 | 360M | — | 12.735 | apache-2.0 | Hugging Face |
| Este checkpoint (5 bpw) | 146.095.040 en metadatos del Hub | GLQ trellis 3INST 5 bpw | 12.834 (+0.78%) | apache-2.0 | Hugging Face |
| Variante 6 bpw GLQ | 146.095.040 en metadatos del Hub | GLQ trellis 3INST 6 bpw | 12.755 (+0.16%) | apache-2.0 | Hugging Face |
| Variante 4 bpw GLQ | 146.095.040 en metadatos del Hub | GLQ trellis 3INST 4 bpw | 13.085 (+2.7%) | apache-2.0 | Hugging Face |
| Variante 3 bpw GLQ | 146.095.040 en metadatos del Hub | GLQ trellis 3INST 3 bpw | 14.173 (+11.3%) | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a un modelo de 360M; no se han publicado evaluaciones de tareas que lo cuantifiquen.
- Limitaciones de idioma y contexto: los idiomas soportados no estan disponibles; la ventana de contexto no se documenta en la informacion, aunque la evaluacion usa seqlen 2048.
- Restricciones de licencia: la licencia apache-2.0 permite uso comercial sin restricciones significativas, pero conviene revisar la licencia del modelo base (apache-2.0) y de los datasets empleados.
- Caveat de evaluacion: la PPL reportada se midio a traves de vLLM con una configuracion propia; el autor advierte que no debe mezclarse con series medidas con HF transformers.
- Ruta de runtime: la ruta de HF transformers no esta probada para este checkpoint; la unica validada es vLLM con glq >= 0.8.8.
- Rendimiento: las variantes de 5 y 6 bpw pagan una segunda etapa de RVQ apilada, lo que reduce el throughput frente a las de 4 y 3 bpw.
- No se ejecutaron evaluaciones de tareas a este tamano de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-5bpw
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Repositorio GLQ: https://github.com/cnygaard/glq
- Paper SmolLM2: https://arxiv.org/abs/2502.02737
- Repositorio SmolLM: https://github.com/huggingface/smollm
- Dataset SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraFeedback: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Alignment handbook: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
