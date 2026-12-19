# raulwesche/NemoChonk-Flash-422B-A24B-EXL3-3.0bpw

## Resumen

NemoChonk-Flash-422B-A24B-EXL3-3.0bpw es una cuantizacion EXL3 de 3,0 bits por peso (bpw) del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario raulwesche. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 422.000 millones de parametros totales y 24.000 millones activos por token, disenado para despliegue en configuraciones de dos nodos NVIDIA DGX Spark (GB10 / SM121).

El checkpoint reduce el peso del modelo base a 195,50 GB mediante cuantizacion trellis EXL3 con codebook `mul1` y `K=3`, aplicada exclusivamente a los 18.432 expertos MoE enrutados (36 capas x 512 expertos x `w1`/`w2`). El tronco del modelo (embeddings, LM head, capas GDP, Sparse-MQA con indexador DSA, expertos compartidos, routers y conexiones residuales anchas) se mantiene en BF16. La relevancia actual radica en que permite servir un modelo de 422B parametros en hardware de gama Spark con un error relativo de holdout medido del 12,39 % de media en las 36 capas MoE.

La ficha describe una cuantizacion comunitaria, no un modelo original: las capacidades, el entrenamiento y los benchmarks corresponden al modelo base de Mistral AI, del que no se dispone de informacion detallada en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 36 capas Shortcut Latent MoE, 40 capas Gated Delta Product, 12 capas Sparse-MQA con indexador DSA y residual ancha de 3 flujos |
| Parametros totales | 422B (modelo base) |
| Parametros activos | 24B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3,0 bpw (`K=3`, codebook `mul1`, Hadamard `suh`/`svh`); tronco en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (47 shards: 36 de expertos enrutados + 11 de tronco) |

Datos adicionales de la cuantizacion: 512 expertos por capa, top-10, calibracion Hessiana sobre 256 x 512 tokens, tamano total del checkpoint de 195,50 GB, tokenizer Tekken v15 BPE con 262.144 tokens (conversion exacta a `tokenizer.json`), `params.json` nativo de Mistral y `quant_receipt.json` por capa.

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas Shortcut Latent MoE (36 capas, 512 expertos, top-10), capas Gated Delta Product (40), capas Sparse-MQA con indexador DSA (12) y conexiones residuales anchas de 3 flujos. Esta mezcla de mecanismos de atencion dispersa, capas de estado recurrente (GDP) y MoE con enrutado disperso apunta a un modelo hibrido orientado a eficiencia en inferencia con contexto potencialmente largo, aunque no se dispone de datos sobre la longitud de contexto efectiva ni sobre el numero de tokens de entrenamiento.

No hay informacion en la documentacion proporcionada sobre la composicion del dataset de entrenamiento, si se aplico RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones de decodificacion especulativa. La cuantizacion EXL3 utiliza cuantizacion trellis con codebook `mul1` de ExLlamaV3 (turboderp) y rotaciones Hadamard `suh`/`svh`; la calibracion se realizo con 256 secuencias de 512 tokens mediante informacion de Hessian. El error relativo de holdout en las 36 capas MoE es de 12,39 % de media (minimo 5,32 %, maximo 16,91 %) sin reintentos.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base; no se detallan en la documentacion disponible.
- Codigo y matematicas: no disponible.
- Vision: no disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no listados).
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Servicio de inferencia en dos nodos NVIDIA DGX Spark (GB10 / SM121): el checkpoint esta construido especificamente para este entorno mediante el motor de serving REXL3, que implementa EXL3 para SM121. Es el caso de uso principal y el unico documentado explicitamente.
- Despliegue de un MoE de 422B con huella reducida: al mantener solo 24B parametros activos y cuantizar los 18.432 expertos enrutados a 3,0 bpw, permite ejecutar el modelo en 195,50 GB de pesos, viable en configuraciones multi-nodo con memoria agregada.
- Evaluacion comparativa de cuantizacion: el checkpoint incluye `quant_receipt.json` por capa y metricas de error de holdout, lo que permite auditar la calidad de la cuantizacion frente al modelo base en BF16.
- Investigacion sobre cuantizacion trellis EXL3: util para estudiar el impacto de `K=3` con codebook `mul1` y rotaciones Hadamard en modelos MoE de gran escala.
- Integracion en pipelines de Mistral: al incluir `params.json`, `tekken.json`, `config.json` y `tokenizer.json` compatibles, puede integrarse en flujos que esperen formatos nativos de Mistral o de Hugging Face.
- Experimentacion con arquitecturas hibridas MoE + GDP + Sparse-MQA: el modelo base combina tres mecanismos distintos, lo que lo hace relevante para estudiar el comportamiento de atencion dispersa y capas recurrentes a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es el error relativo de holdout de la cuantizacion en las 36 capas MoE: media 12,39 %, minimo 5,32 %, maximo 16,91 %.

## Requisitos de hardware

- VRAM estimada: 195,50 GB de pesos en disco; en inferencia se requiere al menos esa cantidad de memoria agregada mas overhead de KV cache y activaciones.
- GPU recomendadas: dos nodos NVIDIA DGX Spark (GB10 / SM121), configuracion objetivo del checkpoint.
- Consumer GPU: no cabe en una GPU de consumo individual (RTX 4090 con 24 GB, por ejemplo); requeriria multiples GPU de gama alta o memoria agregada multi-nodo.
- Opciones de despliegue: motor REXL3 para SM121 (referenciado en la model card); ExLlamaV3 (EXL3) como formato subyacente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-EXL3-3.0bpw | 422B / 24B | no disponible | EXL3 3,0 bpw | other | Hugging Face (78 descargas, 0 likes) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | no disponible | BF16 (base) | no disponible | Hugging Face (modelo base) |
| Otras cuantizaciones EXL3 del mismo base | 422B / 24B | no disponible | EXL3 (varios bpw) | no disponible | no disponible |

No se dispone de datos sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria de 3,0 bpw, no un modelo oficial de Mistral AI; el error relativo de holdout del 12,39 % de media implica degradacion respecto al modelo base en BF16.
- La licencia es "other": no se detallan los terminos para uso comercial; es necesario consultar la licencia del modelo base y del checkpoint antes de usarlo en produccion.
- Los idiomas soportados no estan listados.
- La longitud de contexto no esta documentada.
- No hay informacion sobre sesgos, riesgo de alucinacion ni capacidades de tool calling o agentes.
- El despliegue esta orientado a dos nodos DGX Spark (SM121) con el motor REXL3; no se documentan alternativas de serving.
- El repositorio tiene 78 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.
- El modelo base es una "Preview", lo que sugiere que puede no ser una version final estable.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/raulwesche/NemoChonk-Flash-422B-A24B-EXL3-3.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- ExLlamaV3 (turboderp): no disponible en la informacion proporcionada
- REXL3: no disponible en la informacion proporcionada
