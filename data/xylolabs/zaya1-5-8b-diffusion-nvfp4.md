# Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4

## Resumen

ZAYA1.5-8B-Diffusion-NVFP4 es una cuantizacion en NVFP4 (formato de 4 bits con escalas de grupo) del modelo Zyphra/ZAYA1.5-8B-Diffusion, realizada por Xylolabs. El modelo original, desarrollado por Zyphra, es un modelo de lenguaje de 8.000 millones de parametros con arquitectura MoE (Mixture of Experts) y atencion CCA (Cross-Channel Attention), disenado para generacion de texto y con soporte de decodificacion especulativa mediante cabezas de borrador (draft heads).

La version cuantizada ocupa 8,79 GB repartidos en tres shards y utiliza el formato `compressed-tensors` nvfp4-pack-quantized, pensado para su despliegue en vLLM. Los expertos MoE enrutados se cuantizan a FP4 con grupos de 16, mientras que las cabezas de borrador, la atencion CCA, los routers, las escalas residuales y los embeddings atados permanecen en BF16. La cuantizacion busca reducir el peso en memoria sin degradar significativamente la fidelidad respecto al checkpoint original en BF16.

Su relevancia radica en que permite ejecutar un modelo MoE de 8B con decodificacion especulativa en entornos con memoria limitada, manteniendo una fidelidad medida mediante divergencia KL frente al modelo BF16 (KL media de 0,054543 en configuracion W4A16). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atencion CCA y cabezas de borrador para decodificacion especulativa |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, `compressed-tensors` nvfp4-pack-quantized), con W4A16 y W4A4; expertos MoE en grupo-16 FP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 8,79 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 8.000 millones de parametros con atencion CCA (Cross-Channel Attention) y cabezas de borrador (`draft-heads.safetensors`, 1,34 GB) que habilitan decodificacion especulativa mediante el metodo `single_forward`. Esta cuantizacion mantiene en BF16 los componentes sensibles: la atencion CCA, los routers, las escalas residuales, los embeddings atados y las cabezas de borrador, mientras que los expertos MoE enrutados se cuantizan a FP4 con escalas de grupo de 16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de la cuantizacion remite a la model card original de Zyphra, que no se incluye en la informacion proporcionada. La innovacion principal de esta version es la cuantizacion NVFP4 optimizada para vLLM, que reduce el peso a 8,79 GB con una perdida de fidelidad medida (KL media de 0,054543 en W4A16 frente a 0,124800 de una cuantizacion RTN NVFP4 equivalente).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte de tool calling / function calling mediante el parser `zaya` en vLLM (`--enable-auto-tool-choice --tool-call-parser zaya`).
- Soporte de modo razonamiento mediante el parser `zaya` (`--reasoning-parser zaya`).
- Decodificacion especulativa con cabezas de borrador (`--speculative-config '{"method": "single_forward"}'`).
- Arquitectura MoE con enrutamiento de expertos.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con soporte de tool calling, permitiendo integrar consultas a sistemas externos (pedidos, cuentas) mediante function calling en vLLM.
- Generacion de codigo asistida en produccion: el soporte de tool calling y el parser de razonamiento permiten integrarlo en pipelines de CI/CD o asistentes de codigo que invocan herramientas externas.
- Agentes multi-paso: el modo razonamiento y la decodificacion especulativa con cabezas de borrador facilitan cadenas de razonamiento largas con menor latencia por token.
- Despliegue en entornos con VRAM limitada: al ocupar 8,79 GB en NVFP4, el modelo puede servirse en GPUs de gama alta con memoria moderada, donde la version BF16 no cabria con holgura.
- Servicio de chat conversacional en vLLM: el modelo esta empaquetado especificamente para `vllm serve`, con parsers de herramientas y razonamiento ya integrados.
- Evaluacion de cuantizacion y fidelidad: util como referencia para comparar tecnicas de cuantizacion NVFP4 (W4A16 frente a W4A4) frente a metodos RTN en modelos MoE.
- Prototipado de aplicaciones con decodificacion especulativa: las cabezas de borrador permiten experimentar con `single_forward` para reducir la latencia de generacion.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente al checkpoint BF16 (posiciones 256..510) en WikiText-2, Chat y textos held-out:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 8,79 GB | 0,063732 | 88,02% | 0,044575 | 91,56% | 0,055323 | 88,80% | 0,054543 | 6/7 |
| Xylolabs NVFP4 (W4A4) | 8,79 GB | 0,141838 | 82,39% | 0,119266 | 86,25% | 0,160739 | 81,65% | 0,140614 | 6/7 |
| RTN NVFP4 mismo tamano (W4A16) | 8,79 GB | 0,110525 | 84,40% | 0,107922 | 86,85% | 0,155951 | 81,87% | 0,124800 | - |
| RTN NVFP4 mismo tamano (W4A4) | 8,79 GB | 0,189201 | 79,65% | 0,181218 | 82,91% | 0,258029 | 77,71% | 0,209483 | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 8,79 GB en disco (3 shards); en vLLM en NVFP4 se requiere memoria adicional para KV cache y overhead de ejecucion, no cuantificada en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita; el formato NVFP4 esta pensado para GPUs con soporte de FP4 (arquitecturas recientes de NVIDIA), segun el ecosistema de `compressed-tensors` y vLLM.
- Cabe en consumer GPU: no disponible (depende del soporte FP4 de la GPU concreta).
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4 --enable-auto-tool-choice --tool-call-parser zaya --reasoning-parser zaya --speculative-config '{"method": "single_forward"}'`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4 | 8B (MoE, cuantizado NVFP4) | no disponible | Mean KL 0,054543 (W4A16) frente a BF16 | Apache 2.0 | Hugging Face |
| Zyphra/ZAYA1.5-8B-Diffusion (BF16) | 8B (MoE) | no disponible | Referencia BF16 | Apache 2.0 | Hugging Face |
| RTN NVFP4 mismo tamano (W4A16) | 8B (MoE, cuantizado NVFP4) | no disponible | Mean KL 0,124800 | no disponible | no disponible |
| RTN NVFP4 mismo tamano (W4A4) | 8B (MoE, cuantizado NVFP4) | no disponible | Mean KL 0,209483 | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad respecto al BF16: la KL media es 0,054543 en W4A16 y 0,140614 en W4A4, con caida de top-1 hasta el 82,39% en W4A4 frente al 88,02% en W4A16.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Los componentes en BF16 (cabezas de borrador, atencion CCA, routers, escalas residuales, embeddings atados) mantienen mayor huella de memoria que si se cuantizaran.
- El formato NVFP4 requiere soporte de hardware y software especifico (vLLM con `compressed-tensors`); no es portable a todos los backends de inferencia.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar los archivos LICENSE y NOTICE del repositorio.
- El modelo base tiene una revision concreta (`78515d40`); cambios en el upstream no se reflejan automaticamente en esta cuantizacion.
- El modelo esta pensado para generacion de texto; no se documentan capacidades de vision, audio ni otras modalidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Revision upstream: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion/tree/78515d407392a24f39c3791254ec3e149de85153
- Detalles de benchmarks: BENCHMARKS.md (en el repositorio)
- CSV de precision por tamano: accuracy-by-size.csv (en el repositorio)
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
