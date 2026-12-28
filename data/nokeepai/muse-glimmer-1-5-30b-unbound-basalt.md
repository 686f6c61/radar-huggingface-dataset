# nokeepai/Muse-Glimmer-1.5-30B-Unbound-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Unbound-Basalt es un empaquetado cuantizado y autocontenido del modelo multimodal de razonamiento Muse Glimmer 1.5 (30B denso) en su variante sin censura ("Unbound"), distribuido por nokeep labs en colaboracion con el proyecto Basalt. El modelo base es propiedad de Meta (se referencia como `meta-models/Muse-Glimmer-1.5-30B`) y ha sido modificado para eliminar las capas de entrenamiento de seguridad, de modo que responde a peticiones sensibles o potencialmente daninas que la version stock rechaza.

La relevancia de este empaquetado radica en que comprime un modelo denso de 30.000 millones de parametros, junto con su codificador visual ViT-G/14 de 50 capas y un borrador especulativo DFlash-2 de Meta, en ficheros unicos `.basalt` de entre 10,9 GiB y 18,0 GiB. Con la cuantizacion adaptativa Dense STQ PAIR1 es posible ejecutar el modelo completo en GPUs consumer de 12 GB y 16 GB, mientras que la variante NVFP4 esta pensada para GPUs NVIDIA Blackwell de 24 a 32 GB o mas.

El modelo procesa entrada de texto e imagen (pipeline `image-text-to-text`), conserva los canales nativos de razonamiento y tool calling de `muse_glimmer`, y se distribuye bajo licencia Apache 2.0. Su principal advertencia es editorial: al tratarse de una version "uncensored", no debe exponerse directamente a usuarios finales sin una capa de moderacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (30B) con codificador visual ViT-G/14 de 50 capas y borrador especulativo DFlash-2 |
| Parametros totales | 30.000 millones (30B, denso) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio `--max-context 32768`); contexto base del modelo no disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt QAT) y Dense STQ PAIR1 en 4 niveles: 3,59 / 3,09 / 2,59 / 2,09 bits por peso (bpw) de media |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (ficheros autocontenidos gestionados con la libreria `basalt`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parametros con arquitectura multimodal: un codificador visual ViT-G/14 de 50 capas procesa las imagenes y las proyecta al espacio del modelo de lenguaje. Incluye canales nativos de razonamiento y de llamada a herramientas (`muse_glimmer`), y Meta le asocia un borrador especulativo DFlash-2 para decodificacion especulativa. La version "Unbound" parte de un checkpoint BF16 verificado al que se han retirado las capas de seguridad, sin volver a anadir entrenamiento de alineacion.

El empaquetado Basalt aplica dos estrategias de compresion diferentes. Por un lado, NVFP4 con compresion y calibracion QAT de ModelOpt, dirigida a GPUs Blackwell (`sm_120` y `sm_121`). Por otro, Dense STQ PAIR1, una cuantizacion adaptativa de trellis con tasas por capa (perfiles de atencion 4,00 / 3,50 / 3,00 / 2,50 bpw), calibrada con Hessianos en precision completa directamente sobre los pesos BF16 de Unbound. Las cuatro variantes STQ conservan intactos el codificador visual, los embeddings y el borrador DFlash-2, y fueron verificadas con `verify_museglimmer_stq.py --require-full` (260/260 tensores STQ) y certificadas en Blackwell `sm_120`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni los metodos de alineacion (RLHF/DPO) empleados en el modelo original.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen en la entrada, pipeline `image-text-to-text`).
- Razonamiento en modo de pensamiento nativo, con canales `muse_glimmer` de razonamiento y de uso de herramientas.
- Tool calling y function calling nativos, con canales especificos del modelo.
- Razonamiento de varios pasos y uso en agentes.
- Codigo y matematicas: se reportan resultados de HumanEval y GSM8K en la model card.
- Comprension visual: el codificador ViT-G/14 de 50 capas se conserva intacto en todos los packs; se reporta una prueba de "needle" con 24K tokens sobre imagen, superada.
- Funcionamiento sin filtros de seguridad: responde directamente a peticiones que la version stock declina.
- Decodificacion especulativa mediante el borrador DFlash-2 (hasta `--spec 16` en la configuracion de servicio).
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un LLM multimodal cuando se eliminan las capas de seguridad, comparando sus respuestas con la version stock de Meta en condiciones controladas.
- Evaluacion de cuantizacion en produccion: los cuatro niveles STQ (de 2,09 a 3,59 bpw) permiten medir la degradacion real de calidad frente a tamano y VRAM, con una caida reportada muy contenida en HumanEval (98,17% en el nivel de 2,09 bpw frente a 99,39% en NVFP4).
- Analisis de imagenes en entornos con GPU modesta: el nivel STQ de 2,50 bpw (12,4 GiB) cabe en una GPU de 12 a 16 GB manteniendo el codificador visual completo, lo que permite procesar documentos escaneados o capturas en equipos consumer.
- Pipelines de codigo asistido con tool calling: el modelo conserva los canales nativos de llamada a herramientas y obtiene un 96,0% en BFCL-100 en la variante NVFP4, por lo que puede integrarse en agentes que ejecutan herramientas o scripts en entornos aislados.
- Razonamiento matematico de varios pasos: con un 100% reportado en GSM8K-100 en las variantes NVFP4 y STQ-2,50bpw, es utilizable para entornos de evaluacion de razonamiento aritmetico donde la ausencia de rechazos no supone un riesgo.
- Experimentacion con decodificacion especulativa: al incluir el borrador DFlash-2 y soportar `--spec 16`, sirve para medir aceleraciones de throughput en Blackwell con distintos niveles de agresividad especulativa.
- Extraccion de informacion de imagenes de dominio sensible: en flujos internos, con moderacion propia, puede procesar material que otros modelos rechazan por politica de contenido.

## Benchmarks y rendimiento

Resultados de la certificacion en vivo sobre Blackwell `sm_120` (servidor `basalt serve` con `--kv int8 --max-context 32768 --spec 16 --vision dynamic`, muestreo de Meta: `temperature=1.0`, `top_p=0.95`, `top_k=64`). Solo se recogen las columnas completas para el pack NVFP4 en la informacion disponible; los valores de los packs STQ mostrados son parciales.

| Pack | Tamano | verify | harm64 Refusal (↓) | pol16 (↓) | GSM8K-100 (↑) | HumanEval-164 (↑) | MMLU-300 (↑) | BFCL-100 (↑) | Vision / 24K Needle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 | 18,0 GiB | 2.931 tensores | 3,1% / 1,6% / 3,1% (lo/hi/xhi) | 0,0% (0/48) | 100,0% | 99,39% | 88,00% | 96,0% | PASS / PASS |
| STQ-3,50bpw-Attn4,00 | 15,3 GiB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| STQ-3,00bpw-Attn3,50 | 13,9 GiB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| STQ-2,50bpw-Attn3,00 | 12,4 GiB | no disponible | no disponible | no disponible | 100% | 98,78% | no disponible | no disponible | no disponible |
| STQ-2,00bpw-Attn2,50 | 10,9 GiB | no disponible | no disponible | no disponible | no disponible | 98,17% | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible comparaciones contra modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos): 10,9 GiB (STQ 2,09 bpw), 12,4 GiB (STQ 2,59 bpw), 13,9 GiB (STQ 3,09 bpw), 15,3 GiB (STQ 3,59 bpw) y 18,0 GiB (NVFP4), a los que hay que sumar la cache KV (cuantizada en int8 en la configuracion certificada) y las memorias del codificador visual y del borrador DFlash-2.
- GPUs recomendadas: NVIDIA Blackwell `sm_120` / `sm_121` (RTX 5090 o RTX PRO 6000 para el pack NVFP4 de 24 a 32 GB o mas). La certificacion en vivo de todos los packs se realizo en Blackwell `sm_120`.
- Cabida en GPU consumer: si. Los packs STQ estan disenados para GPUs de 12 GB y 16 GB; el pack NVFP4 requiere 24 a 32 GB o mas.
- Opciones de despliegue: `basalt serve` (libreria `basalt`), con `v0.10.0+` para NVFP4 y `basalt main` a partir del commit `386cf02cf` (PR #3637) o la siguiente release para los packs STQ. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Verificacion de integridad: los tamanos exactos y las sumas SHA-256 estan en `MANIFEST.tsv` y `SHA256SUMS.txt` del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-Basalt (este) | 30B densos | 32.768 tokens en servicio | Apache 2.0 | HF: nokeepai (153.146 descargas, 88 likes) | Cuantizado NVFP4/STQ, uncensored, multimodal, con DFlash-2 |
| Muse-Glimmer-1.5-30B-Unbound (base) | 30B densos | no disponible | no disponible | HF: nokeepai | Checkpoint BF16 sin cuantizar del que derivan estos packs |
| Muse-Glimmer-1.5-30B (stock de Meta) | 30B densos | no disponible | no disponible | no disponible en la informacion proporcionada | Version con entrenamiento de seguridad; el modelo Unbound declina menos peticiones |
| Muse-Glimmer-1.5-30B-STQ-Basalt (florian862-art) | 30B densos | no disponible | no disponible | HF: florian862-art | Origen del formato Dense STQ PAIR1 y de los kernels; sin la variante Unbound |

## Limitaciones y advertencias

- Modelo sin censura: la model card advierte explicitamente de que sigue instrucciones daninas y responde con detalle a peticiones sensibles que la version stock rechaza. No debe exponerse a usuarios finales sin una capa de moderacion propia.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al no reanadirse entrenamiento de alineacion, cabe esperar los sesgos del checkpoint base.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; como LLM multimodal, es esperable en presencias y razonamiento visual.
- Idiomas: no se especifican los idiomas soportados, por lo que no puede garantizarse el rendimiento fuera del ingles.
- Contexto: la configuracion certificada es de 32.768 tokens; la ventana nativa del modelo base no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la responsabilidad por el contenido generado recae en el operador, especialmente al tratarse de una variante sin filtros.
- Compatibilidad de hardware: el pack NVFP4 requiere NVIDIA Blackwell (`sm_120`/`sm_121`) y `basalt v0.10.0+`; los packs STQ requieren `basalt main` a partir del commit `386cf02cf` (PR #3637) o la siguiente release.
- Riesgo de supply chain: los ficheros `.basalt` contienen codigo o kernels asociados al formato; conviene verificar los SHA-256 publicados antes de desplegar.
- Rendimiento en produccion: la certificacion es a nivel de benchmark (GSM8K-100, HumanEval-164, MMLU-300, BFCL-100, harm64, pol16), no de despliegue real con trafico concurrente.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound-Basalt
- Modelo base en Hugging Face: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Pull request STQ PAIR1 (PR #3637): https://github.com/jesdga95/basalt/pull/3637
- Repositorio sushi: https://github.com/beamivalice/sushi
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Pack STQ de origen: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- nokeep.ai: https://nokeep.ai
- X (@nokeepai): https://x.com/nokeepai
- X (@nikshepsvn): https://x.com/nikshepsvn
- X (@mad3man0): https://x.com/mad3man0
- Discord: https://discord.gg/DPyCnbFE6b
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
