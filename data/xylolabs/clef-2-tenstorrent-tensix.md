# Xylolabs/clef-2-Tenstorrent-Tensix

## Resumen

Clef-2-Tenstorrent-Tensix es una version cuantizada del modelo multimodal Cloudflare/clef-2, empaquetada en formato de tiles nativo para aceleradores Tenstorrent Tensix (Blackhole y Wormhole). La publica Xylolabs, un proyecto comunitario no afiliado a Tenstorrent Inc., y su proposito es hacer ejecutable el modelo base sobre hardware de inferencia de bajo consumo energetico mediante cuantizacion en bloque de punto flotante (BFP4 y BFP8) generada con su herramienta tensix-bfp-gptq.

El repositorio contiene pesos empaquetados en dos variantes (`bfp4-packed/` y `bfp8-packed/`) con formato `tensix-bfp-tiles` v1, mientras que componentes criticos como `joint_head.safetensors`, `model.visual.*`, normas, routers y `embed_tokens` se mantienen en BF16. El modelo base es un modelo image-text-to-text de la familia Qwen4, con una cabeza tipada `JointSchemaHead` para decisiones estructuradas.

Su relevancia radica en que demuestra inferencia de un modelo multimodal de gran tamano sobre 4 chips Blackhole p300c (TT-QuietBox 2) con 189,4 W de consumo y 2,416 J/token, manteniendo una concordancia del 100% en la suite de decisiones tipadas y una fidelidad top-1 del 86-92% frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen4; pesos empaquetados en tiles Tensix BFP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 y BFP8 (bloques de punto flotante, formato `tensix-bfp-tiles` v1); componentes auxiliares en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados por tiles (`bfp4-packed/`, `bfp8-packed/`); `joint_head.safetensors` en BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint `Cloudflare/clef-2` (revision `0fe0dd3481`) realizada con la herramienta tensix-bfp-gptq de Xylolabs. No se trata de un reentrenamiento: la cuantizacion convierte los pesos del transformer en tiles BFP4 o BFP8 con reescalado por bloque, mientras preserva en BF16 la cabeza conjunta (`joint_head.safetensors`), la torre visual (`model.visual.*`), las capas de normalizacion, los routers y la matriz de embeddings (`embed_tokens`). Esta separacion busca evitar degradacion en las partes mas sensibles del modelo multimodal.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable es el formato de empaquetado `tensix-bfp-tiles` v1 y el runner `tensix-runner`, que permite ejecutar el modelo sobre 4 chips Tenstorrent Blackhole p300c con paralelismo tensor TP4 sobre `FABRIC_1D_RING`, decodificacion plana sin MTP y kernels trazados (`ttnn 0.83.0`).

## Capacidades

- Generacion de texto multimodal: pipeline `image-text-to-text`, con torre visual en BF16 para entrada de imagenes.
- Decisiones estructuradas tipadas mediante `JointSchemaHead`: la model card reporta 49/49 (100,0%) de concordancia en una suite de 20 registros y 49 preguntas.
- Razonamiento y generacion de texto en chat, evaluado con divergencia KL frente a BF16 en WikiText-2, chat y texto held-out.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: desplegar el modelo sobre TT-QuietBox 2 (4 x Blackhole p300c) usando `tensix-runner`, aprovechando el bajo consumo (189,4 W) y la eficiencia energetica (2,416 J/token) para entornos con restricciones de potencia.
- Clasificacion y decision estructurada: emplear `JointSchemaHead` para tareas de decision tipada donde se requiere salida con esquema fijo, con concordancia del 100% frente a BF16 en la suite reportada.
- Evaluacion de cuantizacion: usar las dos variantes (`bfp4-packed/` y `bfp8-packed/`) para comparar el compromiso precision-tamano en pipelines de investigacion sobre cuantizacion en bloque de punto flotante.
- Despliegue en bordes con presupuesto termico: escenarios de inferencia local donde el limite de 180 W TDP por chip y el consumo total de 189,4 W permiten operar sin refrigeracion de datacenter.
- Procesamiento de imagenes y texto en lote pequeno: con batch 1 y throughput de 67-68 tok/s en decodificacion, adecuado para aplicaciones interactivas de baja concurrencia.
- Prototipado de modelos Qwen4 en hardware alternativo: validar flujos de transformers sobre acceleradores Tensix antes de migrar a produccion.

## Benchmarks y rendimiento

Precision frente a BF16 (medida en NVIDIA H200, PyTorch, `transformers 5.27.0`):

| Carpeta | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Decision agree | Decision KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 81,086 GB | 0,049692 | 91,52% | 0,066466 | 0,042026 | 92,68% | 49/49 (100,0%) | 0,000289 |
| `bfp4-packed/` | 64,577 GB | 0,139474 | 86,28% | 0,160347 | 0,133590 | 87,20% | 49/49 (100,0%) | 0,001802 |

Rendimiento en 4 x Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, TP4 `FABRIC_1D_RING`, batch 1, decodificacion plana sin MTP, kernels trazados, `ttnn 0.83.0`, solo ruta de texto):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d1536 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 4 (TP4) | 1.357 | 67,54 | 68,55 | 189,4 | 2,416 |

## Requisitos de hardware

- VRAM/espacio en disco: `bfp8-packed/` ocupa 81,086 GB y `bfp4-packed/` 64,577 GB; el repo completo pesa 145,4 GB.
- Hardware objetivo: 4 x Tenstorrent Blackhole p300c (TT-QuietBox 2), con TP4 sobre `FABRIC_1D_RING`.
- GPU consumer: no aplica; el formato `tensix-bfp-tiles` esta disenado para acceleradores Tensix, no para CUDA.
- Opciones de despliegue: `tensix-runner` (requiere commit `ce67aea` o posterior) y la guia del Model Zoo de Xylolabs.
- Latencia y throughput: pp512 de 1.357 tok/s; decodificacion de 67,54 tok/s a d0 y 68,55 tok/s a d1536 en batch 1; 189,4 W y 2,416 J/token.
- No se dispone de datos de despliegue en vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/clef-2-Tenstorrent-Tensix (bfp4) | no disponible | no disponible | tensix-bfp-tiles v1 | apache-2.0 | 4 x Blackhole p300c |
| Xylolabs/clef-2-Tenstorrent-Tensix (bfp8) | no disponible | no disponible | tensix-bfp-tiles v1 | apache-2.0 | 4 x Blackhole p300c |
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | safetensors BF16 | no disponible | GPU NVIDIA (referencia) |

No se dispone de datos de parametros ni contexto para construir una comparativa mas detallada con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la evaluacion se limita a divergencia KL y concordancia top-1 frente a BF16.
- Limitaciones de idioma: no se especifican idiomas soportados.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero se debe revisar `LICENSE` y `NOTICE` del repositorio.
- Los benchmarks de rendimiento en Blackhole cubren solo la ruta de texto; no hay datos de la ruta visual en hardware Tensix.
- La decodificacion se midio sin MTP (multi-token prediction); el throughput real con MTP no esta reportado.
- El proyecto es comunitario y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Requiere `tensix-runner` en commit `ce67aea` o posterior; versiones anteriores pueden no ser compatibles con el formato de tiles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix/blob/main/accuracy-by-size.csv
