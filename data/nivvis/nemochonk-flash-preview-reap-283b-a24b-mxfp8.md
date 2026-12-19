# nivvis/NemoChonk-Flash-Preview-REAP-283B-A24B-MXFP8

## Resumen

NemoChonk-Flash-Preview-REAP-283B-A24B-MXFP8 es una variante comprimida y cuantizada del modelo multimodal `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario nivvis en Hugging Face. El modelo original es un Mixture-of-Experts (MoE) de 422 000 millones de parametros totales con 24 100 millones activos; esta version aplica poda REAP del 34,38 % de los expertos enrutados (de 512 a 336 expertos en 36 capas MoE principales mas una capa MTP) y cuantiza el tronco no-experto a MXFP8 nativo, conservando los expertos enrutados empaquetados en MXFP4 sin recuantizacion.

El resultado ocupa aproximadamente 158,5 GiB en disco (9 shards) y unos 157,4 GiB de VRAM, lo que permite ejecutarlo con tensor-parallel de 2 en dos GPUs de 96 GB (RTX PRO 6000 Blackwell, H200 o B200) dejando margen para la cache KV. Es relevante porque demuestra una metodologia de poda mejorada (`weighted_ean_up_rms_sum`) que reduce la divergencia frente al profesor BF16 en comparacion con la poda REAP estandar, manteniendo un contexto de 262 144 tokens y capacidades multimodales (image-text-to-text) con soporte para mas de 50 idiomas.

La ficha se basa exclusivamente en la informacion publicada en la model card y los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con capas Gated DeltaNet y proyecciones latentes MoE; incluye capa MTP (multi-token prediction) y codificador de vision |
| Parametros totales | 282,7 B en el modelo de lenguaje; 292,0 B incluyendo vision y MTP |
| Parametros activos | 24,1 B |
| Longitud de contexto | 262 144 tokens (segun el comando de servicio vLLM) |
| Tipos de cuantizacion | MXFP8 nativo (`float8_e4m3fn` con escalas UE8M0 de potencias de dos) para el tronco no-experto; MXFP4 empaquetado para los expertos enrutados; BF16/FP32 para embeddings, `lm_head`, vision, routers, norms, conv1d y parametros GDP |
| Idiomas soportados | Mas de 50: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | Safetensors (9 shards, ~158,5 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 422 B de parametros totales y 24 B activos, disenado por Mistral. Incorpora capas Gated DeltaNet (una arquitectura de atencion lineal/SSM hibrida), proyecciones latentes MoE con `routed_expert_norm` y una proyeccion `W_up` de 1536 a 5632 dimensiones, ademas de una capa MTP para decodificacion especulativa y un codificador de vision. Esta variante aplica poda REAP (Router-weighted Expert Activation Pruning) sobre 36 capas MoE principales y la capa MTP, reduciendo los expertos enrutados de 512 a 336 (34,38 % de poda).

La innovacion principal es la funcion de puntuacion `weighted_ean_up_rms_sum`, que sustituye la media por token de REAP estandar (`sum / freq`) por la suma total de energia router-ponderada en el espacio Gram de `W_up`. Esta calibracion se realizo sobre 1,05 millones de tokens (512 x 2048) procedentes de 10 dominios (agentes de terminal, tool-use SWE-smith, ciberseguridad, codigo, matematicas/ciencia/codigo de Mixture-of-Thoughts, chat, C4 en ingles y multilingue), formateados con tokens nativos de Mistral v15. Los expertos enrutados se conservan en MXFP4 bit a bit sin recuantizacion, y el tronco no-experto se cuantiza a MXFP8 nativo en 422 capas lineales. No se mencionan detalles sobre RLHF, DPO ni el dataset de preentrenamiento del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Razonamiento configurable mediante el parametro `reasoning_effort` con valores `low`, `high` (por defecto) y `max`.
- Soporte de tool calling / function calling con parser nativo de Mistral (`--tool-call-parser mistral`) y `--enable-auto-tool-choice`.
- Modo de razonamiento con parser dedicado (`--reasoning-parser mistral`), que sugiere el uso de etiquetas think en la salida.
- Decodificacion especulativa mediante MTP (`num_speculative_tokens: 3`).
- Capacidades multilingues en mas de 50 idiomas.
- Soporte de agentes y razonamiento multi-paso, con dominios de calibracion que incluyen agentes de terminal y tool-use.
- Capacidad de vision integrada en el checkpoint (codificador de vision en BF16/FP32).
- Compatibilidad con vLLM mediante el fork de Mistral (`mistral/Mistral5-NemoChonk-Preview`).

## Casos de uso

- Atencion al cliente automatizada multilingue: el modelo gestiona conversaciones multi-turno con un contexto de 262 144 tokens y cobertura de mas de 50 idiomas, lo que permite mantener historiales largos y atender usuarios en su idioma sin modelos auxiliares.
- Generacion de codigo en produccion: con soporte de tool calling y parser de Mistral, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de parches y ejecucion de herramientas de build.
- Agentes de terminal y automatizacion SWE: los dominios de calibracion incluyen agentes de terminal y SWE-smith tool-use, por lo que el modelo esta ajustado para tareas de edicion de codigo y ejecucion de comandos en entornos controlados.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, puede extraer informacion de capturas, diagramas o documentos escaneados combinando vision y razonamiento.
- Asistentes de razonamiento matematico y cientifico: el modo `reasoning_effort` permite ajustar el coste computacional entre respuestas rapidas y cadenas de razonamiento extensas para problemas de matematicas o ciencia.
- Despliegue en infraestructura de 2 GPUs: con 157,4 GiB de VRAM y tensor-parallel de 2, es adecuado para entornos con dos H200, dos B200 o dos RTX PRO 6000 Blackwell, ofreciendo un modelo de 283 B con contexto largo en un nodo de 2 GPUs.
- Ciberseguridad y analisis de codigo malicioso: uno de los dominios de calibracion es ciberseguridad, lo que lo hace util para triaje de alertas y analisis de muestras en entornos aislados.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion (`eval_v3`, 73 728 tokens reservados, vocabulario completo de 262k) comparando variantes frente al profesor BF16:

| Variante | Poda % | Tronco MXFP8 | VRAM | JSD ↓ | KL ↓ | Top-1 ↑ | term JSD | swe JSD | math JSD | code JSD | c4en JSD | mult JSD |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base BF16 (E=512) | 0,0 % | ninguno | 240,6 GiB | 0,0000 | 0,0000 | 100,00 % | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| MXFP8 sin poda (`gdp_full`) | 0,0 % | `gdp_full` | 228,4 GiB | 0,0044 | 0,0253 | 96,35 % | 0,0008 | 0,0013 | 0,0004 | 0,0004 | 0,0014 | 0,0012 |
| REAP vanilla E=336 + MXFP8 | 34,4 % | `gdp_full` | 157,4 GiB | 0,0533 | 0,3653 | 82,99 % | 0,0100 | 0,0187 | 0,0052 | 0,0028 | 0,0651 | 0,1246 |
| Esta release (E=336, `weighted_ean_up_rms_sum`) | 34,4 % | `gdp_full` | 157,4 GiB | 0,0287 | 0,1730 | 88,52 % | 0,0044 | 0,0080 | 0,0025 | 0,0013 | 0,0322 | 0,0426 |

Segun la model card, `weighted_ean_up_rms_sum` reduce el JSD 1,86 veces y el KL forward 2,11 veces respecto a REAP vanilla en los 10 dominios, y la cuantizacion MXFP8 anade solo 0,0044 de JSD mientras ahorra 12,2 GiB. El checkpoint exportado se verifico con paridad bit-exacta (JSD=0,02868, KL=0,17304, top1=88,52 %) y con `mxfp8_scale_exponents()` de vLLM en las 502 tensores de escala. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 157,4 GiB en total; 78,7 GiB por GPU con TP=2, dejando unos 16,3 GiB por GPU para cache KV y CUDA graphs en dos GPUs de 96 GB.
- GPUs recomendadas: 2x RTX PRO 6000 Blackwell (192 GB), 2x H200 o 2x B200; el fork de vLLM soporta SM120 con un parche (`sm120.patch`) y CUDA 13.0+ para GPUs Blackwell de consumidor/estacion de trabajo (RTX 5090, RTX PRO 6000); las GPUs de centro de datos H100/H200/B200/GB200 no requieren el parche.
- No cabe en una GPU de consumidor individual (RTX 4090, RTX 5090); requiere al menos dos GPUs de 96 GB o dos RTX PRO 6000 Blackwell de 192 GB.
- Opciones de despliegue: vLLM mediante el fork `mistral/Mistral5-NemoChonk-Preview` (commit `16916ca`) con `--tokenizer-mode mistral`, `--config-format mistral`, `--load-format mistral`, `--tensor-parallel-size 2`, `--gpu-memory-utilization 0.92`, `--max-model-len 262144`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser mistral`, `--reasoning-parser mistral` y `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`. No se mencionan soportes para llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento frente al profesor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-Preview-REAP-283B-A24B-MXFP8 (esta release) | 282,7 B / 24,1 B (292,0 B con vision y MTP) | 262 144 | JSD 0,0287; KL 0,1730; Top-1 88,52 % | mistral-5-ecosystem-open-weight-license | Hugging Face, vLLM (fork Mistral) |
| NemoChonk-Flash-422B-A24B-Preview (base BF16) | 422 B / 24 B | no disponible en la informacion | Referencia (JSD 0,0000) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-Preview-REAP-73B-A7B | 73 B / 7 B | no disponible | no disponible | no disponible | Hugging Face |
| NemoChonk-Nano-Preview-REAP-77B-A7B | 77 B / 7 B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a las variantes de la misma familia NemoChonk citadas en la model card; no se dispone de datos de modelos externos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- La poda del 34,38 % de expertos introduce divergencia respecto al profesor BF16: JSD de 0,0287 y KL de 0,1730, con Top-1 del 88,52 % en la evaluacion publicada; no es equivalente al modelo sin poda.
- La cuantizacion MXFP8 del tronco anade 0,0044 de JSD incluso sin poda, por lo que la perdida de calidad es acumulativa entre poda y cuantizacion.
- El soporte de vLLM requiere un fork especifico de Mistral y un commit concreto; el vLLM upstream estandar no soporta Mistral 5 segun la model card.
- En GPUs SM120 (RTX 5090, RTX PRO 6000) es obligatorio aplicar `sm120.patch` y usar CUDA 13.0+; sin el parche no se habilitan Sparse-MQA ni el MoE MXFP4 empaquetado.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other"; deben revisarse los terminos del archivo LICENSE.md antes de uso comercial.
- No se publican datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 18 de diciembre de 2026; es una release reciente sin validacion comunitaria amplia.
- El contexto maximo de 262 144 tokens requiere reservar memoria KV adicional; con 16,3 GiB por GPU disponibles en TP=2, el contexto efectivo puede verse limitado segun la configuracion.
- No se dispone de informacion sobre el dataset de preentrenamiento del modelo base ni sobre procesos de alineacion (RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/nivvis/NemoChonk-Flash-Preview-REAP-283B-A24B-MXFP8
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Release hermana Nano 73B-A7B: https://huggingface.co/nivvis/NemoChonk-Nano-Preview-REAP-73B-A7B
- Release hermana Nano 77B-A7B: https://huggingface.co/nivvis/NemoChonk-Nano-Preview-REAP-77B-A7B
- Parche SM120: `sm120.patch` incluido en el repositorio de Hugging Face del modelo
- Licencia: `LICENSE.md` incluido en el repositorio de Hugging Face del modelo
