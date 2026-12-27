# Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4

## Resumen
ZAYA1.5-8B-Diffusion-NVFP4 es una cuantizacion del modelo Zyphra/ZAYA1.5-8B-Diffusion publicada por Xylolabs, distribuida en formato NVFP4 mediante la libreria `compressed-tensors` y lista para cargarse con `transformers`. El modelo base pertenece a la familia ZAYA1.5 de Zyphra y combina una arquitectura de mezcla de expertos (MoE) enrutada con un mecanismo de atencion denominado CCA y un cabezal de difusion, segun se desprende de los componentes que el autor indica que permanecen en BF16 (cabezales de borrador, atencion CCA, routers, escalas residuales y embeddings atados). El paquete pesa 8,79 GB repartidos en dos shards mas un fichero `draft-heads.safetensors` de 1,34 GB.

La relevancia de esta ficha es practica: cuantiza los expertos MoE enrutados a FP4 con grupos de 16, manteniendo en BF16 las partes sensibles a la precision, y publica una comparativa de fidelidad frente al checkpoint BF16 original. La cuantizacion permite ejecutar un modelo de 8B en GPUs con soporte nativo de FP4 (arquitecturas Blackwell) con menor huella de memoria que el checkpoint BF16, a costa de una perdida medible en la distribucion de salida.

La licencia es Apache 2.0 y el repo se publico el 11 de diciembre de 2026, con actualizacion el 26 de diciembre de 2026. El modelo gestiona generacion de texto conversacional, aunque la model card no detalla los idiomas soportados ni la longitud de contexto nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atencion CCA y cabezal de difusion, segun los componentes declarados; detalles completos no disponibles |
| Parametros totales | No disponible (la nomenclatura indica 8B; el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4, `compressed-tensors nvfp4-pack-quantized`); expertos MoE enrutados en grupos de 16; W4A16 y W4A4; cabezales de borrador, atencion CCA, routers, escalas residuales y embeddings atados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards + `draft-heads.safetensors`), compatible con `transformers` |

## Arquitectura y entrenamiento
El modelo deriva de Zyphra/ZAYA1.5-8B-Diffusion en la revision `78515d40`. Segun la model card, la arquitectura combina expertos MoE enrutados, un mecanismo de atencion CCA, embeddings atados y un modulo de cabezales de borrador (`draft-heads`), lo que sugiere una componente de decodificacion especulativa o generacion por difusion integrada. Los expertos enrutados se cuantizan a FP4 con granularidad de grupo de 16, mientras que los routers, la atencion CCA, las escalas residuales, los embeddings atados y los cabezales de borrador se mantienen en BF16 para preservar la precision de las partes criticas.

Xylolabs aplica un esquema NVFP4 (`compressed-tensors nvfp4-pack-quantized`) sobre el checkpoint BF16. La model card no detalla los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF o DPO). Si documenta la metodologia de evaluacion de la cuantizacion: comparacion de la distribucion de salida del paquete NVFP4 frente al checkpoint BF16 en WikiText-2, un conjunto de chat y textos reservados, en las posiciones `256..510`, midiendo divergencia KL y agreement top-1, y frente a una cuantizacion RTN NVFP4 del mismo tamano como linea base.

## Capacidades
- Generacion de texto conversacional y de tipo chat, dado que el pipeline es `text-generation` y el modelo base es un modelo de lenguaje.
- Decodificacion con cabezales de borrador en BF16, lo que apunta a generacion autoregresiva acelerada o a una fase de refinamiento mediante el modulo de difusion.
- Razonamiento y generacion de codigo: no documentados de forma explicita en la model card; la capacidad existe por herencia del modelo base ZAYA1.5-8B-Diffusion, no confirmada en la informacion disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Capacidad especial: mezcla de arquitectura difusion/MoE, con cabezales de borrador separados en BF16.

## Casos de uso
- Despliegue en GPU con soporte nativo FP4 (Blackwell) para chat conversacional: el uso previsto de esta cuantizacion es ejecutar ZAYA1.5-8B-Diffusion en entornos donde la VRAM es limitante, aprovechando el formato NVFP4 y el soporte de `compressed-tensors`. La fidelidad medida frente al BF16 (top-1 de 88,02% en WikiText-2 en modo W4A16) permite estimar la degradacion antes de desplegar.
- Evaluacion comparativa de metodos de cuantizacion: el repo publica una linea base RTN NVFP4 del mismo tamano, util para validar pipelines de cuantizacion en investigacion de compresion de modelos.
- Integracion con runtimes de inferencia: aunque vLLM 0.35.0 no puede cargar este modelo ni el original de Zyphra, el repo incluye una guia de despliegue en Model Zoo orientada a vLLM; sirve como caso de prueba para builds o forks que anadan soporte a la arquitectura ZAYA1.5.
- Servidores de endpoints compatibles: la etiqueta `endpoints_compatible` indica que el modelo esta pensado para servir via un endpoint HTTP de generacion de texto.
- Prototipado en `transformers`: al ser cargable con la libreria estandar, se puede usar en notebooks y scripts para pruebas de generacion y perfilado de memoria.
- Flujo de cuantizacion con agentes de codigo: la model card incluye un prompt listo para que un agente de codigo descargue el modelo y siga las instrucciones de "Slowstart", lo que permite automatizar la puesta en marcha en entornos de desarrollo.

## Benchmarks y rendimiento
La model card publica la fidelidad frente al checkpoint BF16 en WikiText-2, Chat y textos reservados (posiciones `256..510`). La metrica es divergencia KL y agreement top-1, no exactitud en tareas tipo MMLU o HumanEval, de modo que los numeros miden fidelidad de cuantizacion, no rendimiento de tareas.

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 8,79 GB | 0,063732 | 88,02% | 0,044575 | 91,56% | 0,055323 | 88,80% | 0,054543 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 8,79 GB | 0,141838 | 82,39% | 0,119266 | 86,25% | 0,160739 | 81,65% | 0,140614 | 6/7 |
| Same-size RTN NVFP4 (W4A16) | 8,79 GB | 0,110525 | 84,40% | 0,107922 | 86,85% | 0,155951 | 81,87% | 0,124800 | - |
| Same-size RTN NVFP4 (W4A4) | 8,79 GB | 0,189201 | 79,65% | 0,181218 | 82,91% | 0,258029 | 77,71% | 0,209483 | - |

En la informacion disponible no se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Las unicas metricas disponibles son las de fidelidad de cuantizacion frente al BF16 y la comparativa contra RTN NVFP4.

## Requisitos de hardware
- El repo ocupa 8,79 GB en NVFP4 (dos shards) mas `draft-heads.safetensors` de 1,34 GB en BF16; el tamano del repo en Hugging Face es de 8,8 GB. La VRAM de inferencia debe cubrir pesos, KV cache y activaciones; no hay estimacion oficial en la informacion disponible.
- La ejecucion nativa en FP4 requiere hardware con soporte NVFP4 (arquitecturas Blackwell como B200). En GPUs sin soporte FP4 el formato se descarga en fp8 o bf16 de referencia, con mayor huella de memoria.
- GPUs recomendadas: no disponibles en la model card. Con support FP4 nativo, una B200 o B100 es el objetivo; en GPUs sin ese soporte no se documenta una configuracion recomendada.
- Cabe en consumer GPU: no confirmado; la model card no indica GPUs compatibles ni configuraciones de consumo.
- Opciones de despliegue: vLLM solo si se usa un build con soporte para la arquitectura ZAYA1.5 (vLLM 0.35.0 no puede cargar ni este modelo ni el original de Zyphra); tambien hay una variante GGUF con instrucciones de llama.cpp publicada por Xylolabs. La carga via `transformers` con `compressed-tensors` es el camino documentado.
- Latencia y throughput: no disponibles. La model card no publica datos de rendimiento.

## Comparativa con modelos similares
No hay datos de otros modelos de la misma categoria en la informacion disponible para comparar parametros, contexto, rendimiento y disponibilidad. Como referencias del mismo linaje, la model card menciona:

| Modelo | Relacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zyphra/ZAYA1.5-8B-Diffusion | Modelo base (BF16, no cuantizado) | safetensors BF16 | No disponible en la informacion | Hugging Face, revision `78515d40` |
| Xylolabs/ZAYA1.5-8B-Diffusion-GGUF | Variante GGUF del mismo modelo | GGUF | No disponible en la informacion | Hugging Face (Xylolabs) |
| Same-size RTN NVFP4 (linea base) | Cuantizacion de comparacion | NVFP4 W4A16 / W4A4 | - | Solo metricas en la model card |

## Limitaciones y advertencias
- La cuantizacion NVFP4 introduce degradacion medible: el modo W4A16 obtiene un mean KL de 0,054543 y top-1 de 88,02% en WikiText-2 frente al BF16; el modo W4A4 baja a mean KL 0,140614 y top-1 de 82,39%. La precision a baja en el modo W4A4.
- vLLM 0.35.0 no puede cargar este modelo ni el original de Zyphra; hay que usar un build con soporte especifico o la variante GGUF con llama.cpp.
- Los cabezales de borrador (`draft-heads.safetensors`, 1,34 GB) y la atencion CCA, routers, escalas residuales y embeddings atados se mantienen en BF16, de modo que la huella real en memoria es mayor que la de una cuantizacion completa.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue ni rendimiento en castellano.
- Longitud de contexto no disponible: no se pueden planificar casos de uso con contexto largo con datos verificados.
- La fidelidad se evalua solo en posiciones `256..510` de los textos de prueba, lo que limita la extrapolacion a generaciones largas.
- Sesgos, riesgo de alucinacion y restricciones de uso derivadas del modelo base: no detallados en la model card. La licencia es Apache 2.0, lo que permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del repo para las condiciones de redistribucion.
- La model card remite al modelo base para el comportamiento esperado; las capacidades de chat, razonamiento y codigo no estan verificadas en el paquete NVFP4.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Revision upstream: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion/tree/78515d407392a24f39c3791254ec3e149de85153
- Variante GGUF: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-GGUF
- Guia de despliegue en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/zaya1.5-8b-diffusion-nvfp4/
- Repo de vLLM: https://github.com/vllm-project/vllm
- Repo de la herramienta de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Estructura del modelo (`config.json`): https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4/blob/main/config.json
