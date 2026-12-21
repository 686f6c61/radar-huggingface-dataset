# Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4

## Resumen

ZAYA1.5-8B-Diffusion-NVFP4 es una version cuantizada en NVFP4 (formato de 4 bits de NVIDIA) del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por Xylolabs. El modelo base es un modelo de generacion de texto de 8.000 millones de parametros con arquitectura MoE (mixture of experts) y un componente de difusion, disenado por Zyphra. Esta variante cuantizada reduce el checkpoint a 8,79 GB repartidos en tres shards, pensada para servir con vLLM en GPUs que soporten FP4.

La relevancia de esta ficha radica en que muestra una cuantizacion W4A16/W4A4 con perdida de precision medida frente al checkpoint BF16 original: la variante W4A16 alcanza un KL medio de 0,0545 y un 88,02% de top-1 en WikiText-2, mientras que la W4A4 baja a 0,1406 de KL medio y 82,39% de top-1. Los expertos MoE enrutados usan FP4 con grupo 16, mientras que las cabezas de borrador (`draft-heads.safetensors`), la atencion CCA, los routers, las escalas residuales y los embeddings atados permanecen en BF16.

El modelo esta licenciado bajo Apache 2.0 y se distribuye en formato safetensors compatible con `transformers` y con el pipeline de `text-generation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componente de difusion y atencion CCA (segun model card) |
| Parametros totales | 8B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), `compressed-tensors` nvfp4-pack-quantized |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, 8,79 GB) + `draft-heads.safetensors` (1,34 GB en BF16) |

## Arquitectura y entrenamiento

El modelo base ZAYA1.5-8B-Diffusion emplea una arquitectura MoE con atencion CCA (probablemente atencion con compresion de contexto, aunque la model card no lo detalla) y un componente de difusion. La model card de esta variante cuantizada no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos corresponden al modelo upstream Zyphra/ZAYA1.5-8B-Diffusion, que no se ha incluido en la informacion disponible.

La innovacion tecnica destacable de esta variante es la cuantizacion NVFP4 con `compressed-tensors`: los expertos MoE enrutados se cuantizan a FP4 con grupo 16, mientras que las cabezas de borrador (usadas para decodificacion especulativa con `single_forward`), la atencion CCA, los routers, las escalas residuales y los embeddings atados se mantienen en BF16. La model card reporta dos configuraciones, W4A16 y W4A4, con metricas de fidelidad frente al checkpoint BF16.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y modo de pensamiento: la model card menciona un `reasoning-parser` de zaya en vLLM, lo que indica soporte de etiquetas think.
- Tool calling y function calling: la model card incluye `--enable-auto-tool-choice --tool-call-parser zaya` en el comando de despliegue.
- Decodificacion especulativa: soporta `speculative-config '{"method": "single_forward"}'` con las cabezas de borrador incluidas en el repo.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Servicio de chat conversacional en produccion: el modelo se sirve con vLLM usando el parser de tool calling y el parser de razonamiento de zaya, con decodificacion especulativa activada para reducir latencia en conversaciones multi-turno.
- Agentes con llamadas a herramientas: la combinacion de `--enable-auto-tool-choice` y `--tool-call-parser zaya` permite integrar el modelo en flujos de agentes que invocan APIs externas en varios pasos.
- Despliegue en GPUs con soporte FP4: al ocupar 8,79 GB en pesos cuantizados, el modelo cabe en GPUs de gama alta con memoria suficiente para el checkpoint y la cache KV, reduciendo el coste frente al BF16 completo.
- Razonamiento con modo de pensamiento: el `reasoning-parser` de zaya permite separar el razonamiento interno de la respuesta final, util en tareas de analisis y resolucion de problemas.
- Evaluacion de cuantizaciones: el repo incluye metricas KL y top-1 frente al BF16 en WikiText-2, Chat y textos held-out, lo que lo convierte en una referencia practica para comparar estrategias W4A16 frente a W4A4 y frente a RTN NVFP4.
- Prototipado de decodificacion especulativa: las cabezas de borrador en BF16 permiten probar el metodo `single_forward` en vLLM sin entrenar cabezas propias.

## Benchmarks y rendimiento

La model card reporta fidelidad frente al checkpoint BF16 (posiciones 256..510) en WikiText-2, Chat y textos held-out:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 8,79 GB | 0,063732 | 88,02% | 0,044575 | 91,56% | 0,055323 | 88,80% | 0,054543 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 8,79 GB | 0,141838 | 82,39% | 0,119266 | 86,25% | 0,160739 | 81,65% | 0,140614 | 6/7 |
| RTN NVFP4 (W4A16) mismo tamano | 8,79 GB | 0,110525 | 84,40% | 0,107922 | 86,85% | 0,155951 | 81,87% | 0,124800 | - |
| RTN NVFP4 (W4A4) mismo tamano | 8,79 GB | 0,189201 | 79,65% | 0,181218 | 82,91% | 0,258029 | 77,71% | 0,209483 | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint cuantizado ocupa 8,79 GB en disco; a eso hay que sumar la cache KV y el overhead de vLLM, no cuantificado en la informacion disponible.
- GPU recomendadas: GPUs con soporte de FP4 (familia NVIDIA Blackwell) para aprovechar NVFP4; la model card no especifica modelos concretos.
- Cabe en GPU consumer: no disponible; depende del soporte FP4 del hardware.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4 --enable-auto-tool-choice --tool-call-parser zaya --reasoning-parser zaya --speculative-config '{"method": "single_forward"}'`). No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-NVFP4 (Xylolabs) | 8B | no disponible | NVFP4 (W4A16/W4A4) | apache-2.0 | Hugging Face, vLLM |
| Zyphra/ZAYA1.5-8B-Diffusion (upstream) | 8B | no disponible | BF16 | apache-2.0 | Hugging Face |
| RTN NVFP4 mismo tamano | 8B | no disponible | NVFP4 (W4A16/W4A4) | no disponible | no disponible |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A4 introduce una perdida de fidelidad notable frente a W4A16: el KL medio pasa de 0,0545 a 0,1406 y el top-1 en WikiText-2 baja de 88,02% a 82,39%.
- Riesgo de alucinacion: no documentado en la model card; debe evaluarse en el caso de uso concreto.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; la model card no declara cobertura multilingue.
- Longitud de contexto: no disponible; no se puede garantizar el rendimiento en contextos largos.
- Requisitos de hardware: NVFP4 requiere hardware con soporte FP4 (Blackwell) y vLLM; no hay instrucciones para otros motores de inferencia.
- El recuento de parametros de 8B procede del nombre del modelo y no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse los ficheros LICENSE y NOTICE del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Revision upstream: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion/tree/78515d407392a24f39c3791254ec3e149de85153
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/zaya1.5-8b-diffusion-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
