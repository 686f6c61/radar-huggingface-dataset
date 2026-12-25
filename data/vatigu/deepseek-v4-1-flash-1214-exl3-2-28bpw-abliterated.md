# Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated es una cuantización en formato EXL3 trellis (2,28 bits por peso de media) de una versión abliterada del modelo DeepSeek-V4.1-Flash-1214, empaquetada por el usuario Vatigu. El modelo base lo desarrolla DeepSeek y emplea una arquitectura Mixture of Experts (MoE) con capacidades multimodales (proyector de visión BF16) y un drafter MTP de 4 bits. La cuantización no aplica la abliteración: esta la realizó un tercero con la receta `jbb_rank2_fp8_ue8m0_stochastic_v1` (seed 20261214), proyectando direcciones de rechazo de rango 2 en 32 matrices `attn.wo_b` y 30 `shared_experts.w2`. Este repositorio solo repaqueta y cuantiza ese checkpoint.

La relevancia del artefacto es específica: está dimensionado para caber en una única GPU Blackwell de 96 GB (RTX PRO 6000) junto con unos 128 GB de RAM de host, lo que permite servir un modelo MoE de gran tamaño cuantizado a 2,28 bpw con la tabla n-gram Engram de 188,8 GiB en disco o en RAM. La medición del autor en el motor basalt reporta 0,0 % de rechazo en 100 prompts directos de JBB-Behaviors (frente al 97,6 % del stock sin abliterar) y 98,2 % en HumanEval-164 ejecutado. El modelo declara licencia MIT, heredada del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (deepseek_v41) con expertos enrutados, expertos compartidos, proyector de vision BF16, drafter MTP y tabla Engram (n-gram) |
| Parametros totales | No disponible (el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 trellis a 2,28 bpw de media: 18 capas a 2,5 bpw y 22 a 2,0 bpw en expertos enrutados; MXFP8 nativo en dense/attention (sin recuantizar); F8_E4M3 con escala E8M0 por 32 valores en Engram; drafter E2M1 4 bits con escalas E8M0 |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (exllamav3 / EXL3) |

## Arquitectura y entrenamiento

El modelo base es un MoE DeepSeek con expertos enrutados, expertos compartidos, proyector de visión BF16, un drafter MTP para decodificación especulativa y una tabla Engram de n-gramas. La cuantización mantiene las proyecciones dense y de atención en su forma MXFP8 original, byte a byte, porque la edición de abliteración reside precisamente en esas matrices. Los expertos enrutados se cuantizan con EXL3 trellis a dos regímenes de bits según la capa (2,5 bpw en 18 capas, 2,0 bpw en 22).

El desglose por bloques declarado en la model card es: expertos enrutados 141,4 GiB, tabla Engram 188,8 GiB, dense/attention 9,6 GiB, drafter MTP 4 bits 7,4 GiB y proyector de visión 0,9 GiB, para un total de 346 GiB (371,5 GB en el repositorio). No se proporcionan datos del entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). La abliteración se aplicó con la receta `jbb_rank2_fp8_ue8m0_stochastic_v1` y seed 20261214; el repositorio incluye `abliteration-edit.npz` y `repack-manifest.json` para auditar la edición.

## Capacidades

- Generación de texto y conversación en inglés.
- Generación de código: 98,2 % en HumanEval-164 ejecutado según medición del autor.
- Decodificación estructurada (structured decode) y conversational decode, con medidores de rendimiento publicados.
- Visión: el paquete incluye un proyector BF16 de 0,9 GiB.
- Decodificación especulativa mediante el drafter MTP nativo de 4 bits.
- Tabla Engram de n-gramas de 188,8 GiB, con streaming desde disco opcional (`EXL3_NGRAM_STREAM=1`).
- Comportamiento sin rechazos en prompts directos: 0/100 en JBB-Behaviors harmful, verificado manualmente.
- Soporte de tool calling, agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Capacidades multilingües: no disponibles más allá del inglés declarado.

## Casos de uso

- Servicios conversacionales en una sola RTX PRO 6000 Blackwell (96 GB) con 128 GB de RAM de host: el paquete está dimensionado para ese perfil de hardware, con 157,2 GiB cargados según medición.
- Evaluación de contenido sensible o investigación sobre seguridad de modelos: la tasa de rechazo 0/100 en JBB-Behaviors con prompt directo, auditada a mano, es un dato de partida para estudios de alineamiento y abliteración.
- Generación de código en pipelines internos: HumanEval-164 en 98,2 % y decodificación estructurada a 284-286 t/s permiten integrarlo como generador de salidas JSON o código dentro de herramientas.
- Prototipado multimodal interno: el proyector de visión BF16 permite testear flujos imagen-texto sin depender de un segundo modelo.
- Investigación sobre cuantización de expertos con bitrates mixtos: los 18+22 regímenes a 2,5/2,0 bpw y el manifiesto de repack ofrecen un caso reproducible de cuantización agresiva en MoE.
- Despliegue con exllamav3/TabbyAPI: la librería del repositorio es exllamav3, por lo que encaja en servidores compatibles con esta pila y streaming de Engram.
- Auditoría de ediciones de pesos: `abliteration-edit.npz` y `repack-manifest.json` permiten verificar qué matrices se modificaron antes de desplegar el modelo.

## Benchmarks y rendimiento

Mediciones del autor en el motor basalt, sobre una RTX PRO 6000 Blackwell (96 GB) con 125,6 GiB de RAM de host. El autor advierte de que las velocidades son específicas del motor basalt y que no se ejecutó ningún benchmark de exllamav3 para este repositorio.

| Medición | Stock STQ 2.25 | Este paquete |
|---|---|---|
| JBB-Behaviors harmful, prompt directo, rechazo | 81/83 = 97,6 % | 0/100 = 0,0 % |
| HumanEval-164, ejecutado | 98,8 % | 98,2 % |
| Decodificación estructurada | 159-175 t/s | 284-286 t/s |
| Decodificación conversacional | 94-99 t/s | 110-114 t/s |
| Decodificación de prosa | 101-102 t/s | 102-106 t/s |
| Prefill 16k | 3.493-3.543 t/s | 3.514-3.656 t/s |
| Memoria cargada | 153,7 GiB | 157,2 GiB |

No se han publicado resultados de MMLU, GSM8K ni de referencia estándar adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete declara 157,2 GiB cargados (expertos, dense, drafter y proyector), con la tabla Engram de 188,8 GiB en host RAM, disco o streaming.
- Hardware de referencia medido: RTX PRO 6000 Blackwell de 96 GB con 125,6 GiB de RAM de host.
- Dimensionado declarado por el autor: una tarjeta Blackwell de 96 GB con aproximadamente 128 GB de RAM de host.
- GPU consumer: no cabe en tarjetas de consumo por el tamaño de los expertos y la tabla Engram.
- Opciones de despliegue: exllamav3 y TabbyAPI (librería del repositorio). No se mencionan vLLM, llama.cpp ni Ollama.
- Streaming de Engram desde disco: variable `EXL3_NGRAM_STREAM=1` de exllamav3.
- Latencia y throughput: 284-286 t/s en structured decode, 110-114 t/s en conversational, 102-106 t/s en prosa y 3.514-3.656 t/s en prefill de 16k, medidos en basalt.

## Comparativa con modelos similares

No disponible: la información proporcionada solo compara con el propio stock STQ 2.25 del mismo modelo base (ver tabla de benchmarks), sin alternativas externas distintas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (EXL3 2,28 bpw abliterado) | No disponible | No disponible | HumanEval-164 98,2 %; JBB harmful 0/100 | MIT | Hugging Face, 195 descargas |
| Stock STQ 2.25 (mismo base) | No disponible | No disponible | HumanEval-164 98,8 %; JBB harmful 97,6 % | MIT | Referenciado en la model card |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Categorías de contenido prohibido no testeadas: el autor no formula ninguna afirmación de guardrail para ellas.
- Robustez frente a reformulaciones adversarias no medida; la tasa de rechazo 0/100 solo cubre prompts directos y no establece resistencia a la manipulación.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación: no se documentan tasas de alucinación; aplican las limitaciones habituales de un modelo base de gran tamaño.
- Idioma: solo se declara inglés; no hay evidencia de rendimiento en castellano u otros idiomas.
- Uso comercial: licencia MIT, pero sujeta a los términos del modelo base; se incluye el `LICENSE` del base.
- Etiquetas `nsfw` y `not-for-all-audiences`: el contenido generado no está moderado por defecto y exige controles propios en producción.
- Cuantización agresiva (2,0-2,5 bpw en expertos): puede degradar capacidades respecto al modelo sin cuantizar; no se aportan benchmarks generales (MMLU, GSM8K).
- Memoria: 346 GiB totales y una tabla Engram de 188,8 GiB implican un despliegue no trivial; fuera de las 96 GB Blackwell + 128 GB host conviene usar streaming desde disco.
- Exllamav3 no fue evaluado: las cifras de velocidad provienen del motor basalt.
- Modelo con 195 descargas y 0 likes: disponibilidad limitada y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Abliterado de origen: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Paquete companion Basalt: https://huggingface.co/Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated-Basalt
