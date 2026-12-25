# superbolt-labs/Qwen4-35B-A3B-MXFP8

## Resumen

SuperBolt MXFP8 es una compilación cuantizada en formato `MXFP8-W8A16` del modelo multimodal Qwen4-35B-A3B, publicada por superbolt-labs el 16 de diciembre de 2026. El modelo base, desarrollado por Qwen (Alibaba), es un MoE de 35 000 millones de parámetros totales con 3000 millones activos, 40 capas y una arquitectura híbrida 3:1 de Gated DeltaNet lineal más atención dispersa completa, además de una tabla de embeddings n-gram PLE de 20 000 millones de parámetros y un codificador de visión.

La build aplica cuantización selectiva de pesos a FP8 (activaciones en BF16, de ahí `W8A16`) preservando en precisión nativa 64 tensores identificados como atípicos mediante el perfilado interno "Model X-Ray" (890 tensores escaneados): `lm_head`, proyecciones `ba` de GDN, indexador de atención dispersa, capas de borde, torre de visión y las tablas PLE. El objetivo es ofrecer la ventaja de memoria de FP8 sin degradar el contexto largo ni la precisión en las partes sensibles del modelo.

Es relevante porque, con 76 GiB y 18 shards safetensors, permite ejecutar el modelo completo en una única GPU Blackwell de 96–128 GB (GB10/DGX Spark, RTX PRO 6000, H200) o en configuraciones multi-GPU `TP=2`/`TP=4` con hasta 1 000 000 tokens de contexto nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido transformer: 40 capas con ratio 3:1 de Gated DeltaNet lineal + atención dispersa completa, más codificador de visión y cabezas MTP especulativas (clase `Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 35B en el modelo base; 56 823 261 843 parámetros de pesos en el repo (incluye tabla PLE n-gram de 20B, codificador de visión y cabezas MTP) |
| Parametros activos | 3B (MoE con 256 expertos por capa) |
| Longitud de contexto | 1 000 000 tokens (nativo) |
| Tipos de cuantizacion | MXFP8-W8A16 (pesos FP8, activaciones BF16) con protección selectiva en BF16 de 64 tensores atípicos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards, 76 GiB; repo 81,2 GB), compatible con `transformers` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención lineal mediante Gated DeltaNet con atención dispersa completa en un esquema 3:1 a lo largo de 40 capas, con `hidden_size = 2048` y `head_dim = 256`. El MoE utiliza 256 expertos por capa con 3B parámetros activos de 35B. Se añade una tabla de embeddings n-gram PLE de 20B parámetros (10M entradas en la capa 2) que, gracias al offload a RAM del host o SSD, ocupa 0,0 GiB de VRAM; también incorpora un codificador de visión y unas cabezas MTP (Multi-Token Prediction) de 2B para decodificación especulativa. Los datos de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La innovación de esta build es el perfilado "Model X-Ray" (`superbolt_xray_manifest.json`): se escanean 890 tensores 2D y se detectan 64 con alta curtosis o alto crest (el más extremo, `layers.36.mlp.gate.weight`, con crest 146,7 y curtosis 2130,9). Esos tensores, junto a capas de borde, `lm_head`, proyecciones `ba` de GDN, indexador de atención dispersa, torre de visión y tablas PLE, se mantienen en BF16 nativo mientras el resto de pesos pasa a FP8. El autor respalda la conservación de capacidades de contexto largo con tests McNemar pareados (FP8 KV frente a referencia BF16). No se especifica si hubo fine-tuning adicional tras la cuantización; el modelo se presenta como cuantizado del base Qwen/Qwen4-35B-A3B.

## Capacidades

- Generación de texto y razonamiento en contexto largo: ventana nativa de 1 000 000 tokens.
- Procesamiento multimodal imagen-texto según `pipeline_tag: image-text-to-text` (codificador de visión integrado).
- Codificación y razonamiento sobre código y matemáticas (capacidades heredadas del modelo base; sin benchmarks publicados en la información disponible).
- Decodificación especulativa mediante cabezas MTP de 2B.
- Offload de la tabla PLE n-gram a RAM/SSD sin coste de VRAM.
- Compatibilidad con `transformers` (`Qwen4MoeForConditionalGeneration`) y etiqueta `endpoints_compatible`.
- Soporte multilingüe: no disponible (los idiomas no figuran en los metadatos).
- Tool calling, function calling y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento sobre documentos muy extensos: con 1M tokens de contexto nativo y KV cache FP8 verificado como no inferior en `AA-LCR`/`LongBench-v2`/`MRCR`, el modelo permite analizar libros completos, expedientes o bases de código en una sola pasada sin troceado agresivo.
- Análisis de imágenes con contexto textual largo: el pipeline `image-text-to-text` permite acompañar capturas, planos o informes escaneados con instrucciones y documentos de cientos de miles de tokens, útil en auditoría documental o soporte técnico.
- Despliegue en una única GPU Blackwell: en GB10/DGX Spark 128 GB o RTX PRO 6000 96 GB se sirve el modelo completo en MXFP8-W8A16 con margen para KV cache largo, lo que evita la infraestructura multi-GPU de un modelo denso de tamaño equivalente.
- Inferencia con memoria limitada en estaciones de trabajo: al offloadear la tabla PLE de 20B a RAM del host, la huella efectiva en GPU se reduce, adecuado para prototipado local de agentes con contexto largo.
- Servicio de baja latencia con decodificación especulativa: las cabezas MTP de 2B permiten generar varios tokens por paso y mejorar el throughput en entornos de inferencia con vLLM/SGLang o Hyperflare.
- Rutas de evaluación reproducible: el autor publica scripts `flare-mxfp8-gb10.sh` y configs en `superbolt-labs/recipes`, útiles para reproducir mediciones y comparar frente a las builds NVFP4/GGUF/EXL3 de la misma familia.

## Benchmarks y rendimiento

Datos publicados por el autor (tests McNemar pareados, α = 0,05, candidato FP8 KV frente a referencia BF16 nativa):

| Benchmark | N pareado | BF16 baseline | Candidato FP8 | Delta | p McNemar | Veredicto |
|---|---:|---:|---:|---:|---:|---|
| `AA-LCR` | 100 | 79,0% | 83,0% | +4,0 pp | 0,344 | No inferior |
| `LongBench-v2` | 108 | 64,8% | 60,2% | -4,6 pp | 0,302 | No inferior |
| `MRCR` (ratio medio) | 100 | 0,6756 | 0,6919 | +0,0163 | — | No inferior |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM: 76 GiB de pesos en disco (repo 81,2 GB) para MXFP8-W8A16; la tabla PLE de 20B puede quedar en RAM/SSD con 0,0 GiB de VRAM adicional.
- GPU unicagable recomendada: NVIDIA GB10 / DGX Spark 128 GB, RTX PRO 6000 Blackwell 96 GB o H200 141 GB, con margen para KV cache de hasta 1M tokens.
- Multi-GPU: configuraciones de 2× 48 GB (`TP=2`) o 4× 24–32 GB (`TP=4`), según el autor con precisión equivalente a BF16.
- Consumer GPU: no disponible en la información proporcionada si cabe en RTX 4090 u otras de 24 GB; la familia ofrece alternativas GGUF (24,0–55,9 GiB), NVFP4 (25–28 GiB) y EXL3 (8,6–24,4 GiB de VRAM activa) para ese rango.
- Despliegue: Hyperflare, vLLM, SGLang (target del repo); `transformers` como librería declarada; para llama.cpp/Ollama/LM Studio existe la build GGUF separada.
- Latencia y throughput: no disponibles de forma numérica; el autor prevé mejora por decodificación especulativa MTP, sin cifras publicadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| superbolt-labs/Qwen4-35B-A3B-MXFP8 | 35B / 3B activos (+20B PLE) | 1M | MXFP8-W8A16, 76 GiB | Apache 2.0 | HF, Hyperflare/vLLM/SGLang |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | 1M | BF16 nativo | Apache 2.0 | HF |
| superbolt-labs/Qwen4-35B-A3B-NVFP4 | 35B / 3B activos | no disponible | NVFP4 W4A4/W4A8/W4A16, 25–28 GiB | Apache 2.0 | HF, Hyperflare/TensorRT-LLM/vLLM (Blackwell) |
| superbolt-labs/Qwen4-35B-A3B-GGUF | 35B / 3B activos | no disponible | 7 tiers GGUF `SB-Q2_K_XL`–`Q8_0`, 24,0–55,9 GiB | Apache 2.0 | HF, llama.cpp/Ollama/LM Studio |
| superbolt-labs/Qwen4-35B-A3B-EXL3 | 35B / 3B activos | no disponible | EXL3 2,00–6,00 bpw, 8,6–24,4 GiB activos | Apache 2.0 | HF, ExLlamaV3/TabbyAPI |

Las cuatro builds de superbolt-labs comparten arquitectura y licencia; se diferencian en el formato, la huella de VRAM y el motor objetivo. La MXFP8 es la de mayor fidelidad (W8A16 con protección X-Ray) y la única con verificación McNemar publicada en contexto largo; NVFP4 y EXL3 priorizan reducción de memoria, y GGUF cubre despliegues CPU/mixtos.

## Limitaciones y advertencias

- Diseñada para GPU Blackwell con soporte FP8/MX; en hardware sin FP8 nativo la ventaja de memoria y velocidad puede no materializarse.
- Requiere al menos 76 GiB de pesos, más KV cache; no cabe en GPUs consumer de 24–32 GB sin recurrir a las builds NVFP4, GGUF o EXL3.
- Sesgos conocidos: no disponible en la información proporcionada; el modelo hereda los sesgos del base Qwen4-35B-A3B.
- Riesgo de alucinación: no cuantificado en la información disponible; el test McNemar solo compara fidelidad frente a BF16 en tareas de contexto largo.
- Idiomas soportados no declarados en los metadatos; no se garantiza cobertura multilingüe más allá de la del base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las restricciones propias del base Qwen4-35B-A3B antes de producción.
- `LongBench-v2` muestra una caída de 4,6 puntos porcentuales (no significativa con N=108); no es concluyente que sea neutra en todos los dominios.
- El perfilado X-Ray y los tests provienen del propio autor; no hay validación independiente publicada en la información disponible.
- La build no documenta tool calling, agentes ni modo thinking; no asumir estas capacidades sin verificar con el base.
- Etiquetas think: la model card no las menciona; no hay información sobre modo de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-MXFP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección de la familia de formatos: https://huggingface.co/collections/superbolt-labs/qwen4-35b-a3b-6b227bb4564af6bdbb6ea5bd
- Build GGUF: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-GGUF
- Build NVFP4: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-NVFP4
- Build EXL3: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-EXL3
- Repositorio de recetas de despliegue: https://github.com/superbolt-labs/recipes/tree/main/models/qwen/qwen4-35b-a3b
- Script `flare-mxfp8-gb10.sh`: https://github.com/superbolt-labs/recipes/blob/main/models/qwen/qwen4-35b-a3b/flare-mxfp8-gb10.sh
- Manifest X-Ray: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-MXFP8/resolve/main/superbolt_xray_manifest.json
