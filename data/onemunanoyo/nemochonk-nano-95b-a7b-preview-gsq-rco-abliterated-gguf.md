# onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-Abliterated-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-Abliterated-GGUF es una version modificada de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 95.192.439.439 parametros totales, publicada por el usuario onemunanoyo. El modelo deriva de ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF y aplica una edicion de pesos conocida como "abliteration" sobre las cuantizaciones GGUF ya existentes del modelo base, transfiriendo las modificaciones desde una referencia BF16_MXFP4 previamente editada.

La edicion afecta unicamente a 34 tensores densos 2D: 17 tensores `attn_output.weight` y 17 tensores `ffn_latent_up.weight`. El resto de componentes, incluidos los expertos enrutados, la cabeza MTP, las cabeceras y las escalas de cuantizacion, se mantienen intactos. El objetivo de la abliteration es reducir la tasa de rechazos del modelo (refusals) sin recuantizar, preservando al maximo la estructura original.

El modelo se distribuye en cinco cuantizaciones, desde IQ3_S hasta IQ2_XXS, con tamanos que van de 28.141.301.344 a 39.965.122.144 bytes, lo que permite ejecutarlo en GPU de consumo mediante llama.cpp. Es relevante como caso practico de edicion post-entrenamiento sobre cuantizaciones GGUF de un MoE de gran tamano, aunque el autor advierte explicitamente de que la build esta "Untested": solo se ha verificado la integridad de ficheros y no se han evaluado generacion, PPL ni KLD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), etiqueta `moe` y `mistral` |
| Parametros totales | 95.192.439.439 |
| Parametros activos | No disponible (el identificador sugiere ~A7B, activos no confirmados en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS (esquema GSQ-RCO con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts de 95.192.439.439 parametros totales derivado de la familia NemoChonk-Nano de ISTA-DASLab, con etiquetas que apuntan a base Mistral y a arquitectura MoE. La model card detalla la estructura de tensores modificados: 17 bloques con tensor `attn_output.weight` y 17 bloques con tensor `ffn_latent_up.weight`, lo que confirma una red de 17 capas con atencion y feed-forward con proyeccion latente. Tambien se menciona una cabeza MTP (multi-token prediction) y expertos enrutados, ambos preservados sin cambios.

Las cuantizaciones de origen son del tipo GSQ-RCO con matriz de importancia (`imatrix`), generadas previamente por ISTA-DASLab. La abliteration se transfirio desde una referencia BF16_MXFP4 editada por el mismo autor del repositorio, aplicando solo los deltas de los 34 tensores densos 2D sobre cada cuantizacion GGUF. No se proporcionan datos de entrenamiento, numero de tokens, composicion del dataset, ni procesos de RLHF o DPO en la informacion disponible. El autor declara que no se ha evaluado la generacion de texto, la tasa de rechazo ni las metricas de perplexity o KLD de las builds resultantes.

## Capacidades

- Generacion de texto conversacional en formato GGUF para llama.cpp.
- Capacidad de reduccion de rechazos (abliteration) sobre el comportamiento original del modelo base.
- Soporte de expertos enrutados propios de arquitectura MoE.
- Cabeza MTP (multi-token prediction) presente en los tensores, aunque no validada en estas builds.
- Posible soporte multimodal mediante ficheros `mmproj` separados disponibles en el repositorio upstream (no incluidos en este repo).
- Soporte de tool calling, function calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de abliteration sobre modelos MoE de gran tamano: el repositorio permite comparar directamente contra la referencia BF16_MXFP4 editada y contra las cuantizaciones sin editar del repositorio upstream, usando las mismas metricas.
- Despliegue local en GPU de consumo: las cuantizaciones IQ2_XXS (28,1 GB) e IQ2_XS (31,1 GB) permiten cargar un MoE de 95B parametros totales en equipos con 24-48 GB de VRAM usando llama.cpp con offload parcial.
- Investigacion sobre edicion selectiva de tensores en modelos cuantizados: los 34 tensores editados (atencion y proyeccion latente del FFN) sirven como caso de estudio de que capas modifican el comportamiento de rechazo.
- Pruebas de inferencia con llama.cpp en branches recientes con soporte NemoChonk: el modelo actua como banco de pruebas para validar la carga de MoE cuantizado con esquema GSQ-RCO.
- Pipelines de evaluacion de seguridad: al ser una build abliterated, es util para medir diferencias de refusal rate frente a la version original en tareas de red teaming.
- Integracion en entornos de investigacion que requieran modelos conversacionales de gran capacidad con licencia open weight tipo Mistral, siempre que se asuma la falta de validacion publicada.
- Uso con ficheros `mmproj` del repo upstream para experimentar con entrada multimodal en el mismo esquema de cuantizacion, pendiente de validar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la build esta "Untested" y que no se han evaluado generacion de texto, tasa de rechazo, perplexity (PPL) ni KLD. Solo se ha verificado integridad de ficheros (bytes no editados, invarianza de escalas y SHA-256).

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 28 GB (IQ2_XXS) y 40 GB (IQ3_S) solo para pesos, mas overhead de contexto y buffers de llama.cpp; con KV cache y offload parcial las necesidades reales son mayores.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX A6000 48 GB para carga completa; RTX 4090 24 GB o RTX 3090 24 GB solo con offload parcial a CPU.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones IQ2_XS o IQ2_XXS y offload parcial, asumiendo latencias mayores.
- Opciones de despliegue: llama.cpp (obligatorio por formato GGUF y soporte NemoChonk reciente); vLLM, TGI y Ollama no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles; dependen de la build de llama.cpp, de la cuantizacion y del hardware.
- Requiere ficheros `mmproj` y `mtp` separados del repositorio upstream ISTA-DASLab para funcionalidades asociadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-Abliterated-GGUF (este) | 95.192.439.439 totales | No disponible | No evaluado (Untested) | mistral-5-ecosystem-open-weight-license | Hugging Face, GGUF, 5 cuantizaciones |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95.192.439.439 | No disponible | Baseline sin editar; sin benchmarks en la informacion | No disponible en la informacion | Upstream, con `mmproj` y `mtp` |
| onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF | 95.192.439.439 | No disponible | Referencia editada en BF16_MXFP4 | No disponible en la informacion | Repositorio del autor |
| onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95.192.439.439 | No disponible | Referencia base en BF16_MXFP4 | No disponible en la informacion | Repositorio del autor |

## Limitaciones y advertencias

- Build marcada como "Untested": no hay evaluacion de generacion, refusal rate, PPL ni KLD; cualquier uso en produccion requiere validacion propia.
- La abliteration puede degradar calidad de texto, introducir alucinaciones adicionales o eliminar salvaguardas de seguridad; no se ha medido su impacto en estas cuantizaciones.
- Las cuantizaciones IQ2_S, IQ2_XS e IQ2_XXS son de precision muy baja (2 a 3 bits por peso), lo que agrava las perdidas de calidad frente al BF16_MXFP4 de referencia.
- Licencia "mistral-5-ecosystem-open-weight-license": es una licencia "other" con condiciones especificas; debe revisarse el fichero LICENSE antes de cualquier uso comercial.
- Idiomas soportados y contexto no documentados, por lo que no se debe asumir comportamiento multilingue ni ventanas largas.
- Requiere una build reciente de llama.cpp con soporte especifico para NemoChonk; versiones antiguas pueden no cargar el modelo.
- Los ficheros `mmproj` y `mtp` no estan incluidos en este repositorio y deben obtenerse del upstream; sin ellos no hay capacidades multimodales o MTP funcionales.
- El autor no documenta sesgos conocidos; el uso para red teaming debe contemplar riesgos de contenido inapropiado derivados de la abliteration.

## Enlaces

- Repositorio principal: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-Abliterated-GGUF
- Modelo base upstream: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Referencia BF16_MXFP4 base: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Referencia BF16_MXFP4 editada: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF
- Licencia: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-Abliterated-GGUF/blob/main/LICENSE
