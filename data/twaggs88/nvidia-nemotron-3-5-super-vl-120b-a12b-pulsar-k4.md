# twaggs88/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-pulsar-k4

## Resumen

NVIDIA Nemotron 3.5 Super VL 120B-A12B es un modelo multimodal de NVIDIA (familia Nemotron-H) que combina una arquitectura híbrida Mamba2 + atención con mezcla de expertos (MoE) y una torre de visión C-RADIO ViT-H/16. Esta ficha describe una compilación no oficial publicada por el usuario twaggs88: un contenedor listo para servir del modelo base BF16, cuantizado a EXL3 4.0 bpw e integrado con el motor de inferencia pulsar para DGX Spark (GB10).

El paquete incluye además el drafter LiLiCorr de NVIDIA en NVFP4 (W4A16) para decodificación especulativa, que sustituye a la cabeza MTP no incluida, y la torre de visión en BF16 tal como la distribuye NVIDIA. El resultado ocupa unos 61 GB (58 GB de pesos del modelo de lenguaje) y no requiere descargas adicionales.

Es relevante porque demuestra que un modelo de 124,45B parámetros con 12B activos y ventana de contexto de hasta 1.048.576 tokens puede servirse en hardware de consumo profesional (DGX Spark) con una pérdida de fidelidad frente a BF16 medida y acotada. El autor lo marca explícitamente como experimental: el soporte de Nemotron-H en pulsar es reciente y tiene errores conocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + atención con MoE (Nemotron-H), más torre de visión C-RADIO ViT-H/16 con pixel shuffle y proyector mlp1 |
| Parametros totales | 124,45B (upstream); el recuento automático de Hugging Face da 62.983.004.362 porque cuenta los bytes empaquetados de EXL3 como parámetros |
| Parametros activos | 12B (denominación A12B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuración de servicio del autor: `--ctx 1048576`) |
| Tipos de cuantizacion | EXL3 4.0 bpw en lineales del decodificador; EXL3 6 bpw en la cabeza de salida; BF16 en normas, convoluciones, parámetros SSM, router y embeddings (sesgo de selección del router en F32); drafter LiLiCorr en NVFP4 W4A16; torre de visión en BF16 |
| Idiomas soportados | no disponible (no se declaran en la información proporcionada) |
| Licencia | OpenMDW License Agreement 1.1 (openmdw-1.1); compilación no oficial, no afiliada ni respaldada por NVIDIA |
| Formato de pesos | safetensors empaquetados en contenedor pulsar (EXL3); repo de 127,8 GB, contenedor de 61 GB |
| Libreria de inferencia | pulsar (rama `dev`, commit 309ed8fd o posterior para entrada de imagen) |
| Modalidad | image-text-to-text (solo imágenes; vídeo no soportado) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Nemotron-H: un transformer híbrido que intercala capas Mamba2 (modelo de espacio de estados) con capas de atención, y sustituye las capas densas por mezcla de expertos con 124,45B parámetros totales y 12B activos por token. El modelo incorpora una cabeza MTP (multi-token prediction) en el release original de NVIDIA, que esta compilación no incluye: en su lugar se emplea el drafter LiLiCorr de NVIDIA, un block drafter en NVFP4 (W4A16) que propone tokens que el modelo principal verifica, de modo que la distribución de salida sigue siendo la del modelo. La torre de visión es C-RADIO ViT-H/16 con pixel shuffle y proyector mlp1, en BF16 y con unos 1,7 GB.

Los detalles de entrenamiento (número de tokens, composición del dataset, fases de RLHF/DPO) no están disponibles en la información proporcionada; la model card remite a la documentación original de NVIDIA (`NVIDIA_MODEL_CARD.md`, `bias.md`, `explainability.md`, `privacy.md` y `safety.md`), que se conserva sin cambios en el repositorio. La innovación técnica destacable de esta compilación es el pipeline de cuantización: los pesos EXL3 se generaron con exllamav3 1.6.2 (250 × 2048 filas de calibración, codebook `mul1`) y se reempaquetaron byte a byte en el contenedor de pulsar, con `SHA256SUMS` cubriendo cada shard. La decodificación especulativa con drafter NVFP4 y la gestión de KV en disco (`--kv-disk-space-mb 65536`) permiten sostener contextos de un millón de tokens en un GB10.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat y tokenizador originales de NVIDIA.
- Razonamiento con modo thinking activado por defecto (etiquetas think en la plantilla).
- Comprensión de imágenes: entrada vía `image_url` (OpenAI chat completions, con URL `data:`) o bloque `image` (mensajes Anthropic); PNG y JPEG decodificados en el servidor.
- Razonamiento multi-paso y soporte de agentes gracias a la ventana de contexto de hasta 1.048.576 tokens.
- Decodificación especulativa con drafter LiLiCorr para reducir latencia sin alterar la distribución de salida.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible en la información proporcionada.
- Sin soporte de vídeo ni de audio.

## Casos de uso

- Análisis de documentos largos con imágenes intercaladas: informes financieros, contratos o expedientes con gráficos y tablas se pueden procesar en una sola petición gracias al contexto de hasta 1.048.576 tokens, evitando pipelines de troceado y recuperación.
- Asistencia técnica sobre capturas de pantalla: el modelo recibe una imagen PNG/JPEG vía `image_url` y responde en conversación multi-turno, adecuado para soporte de producto o diagnóstico de errores de interfaz.
- Agentes autónomos de investigación: la ventana de contexto extendida permite mantener el historial completo de herramientas y observaciones sin resumir, y el modo thinking por defecto favorece el razonamiento multi-paso.
- Despliegue en estaciones DGX Spark: el contenedor de 61 GB con drafter incluido se sirve con un único comando (`pulsar-server -m ... --drafter lilicorr`), lo que facilita prototipos en hardware de sobremesa con GPU GB10.
- Evaluación de cuantizaciones en investigación: el repositorio publica la metodología de comparación KL frente a BF16 (suite de 48 conversaciones, top-64 logprobs con vLLM), útil como referencia para estudiar el impacto de EXL3 4.0 bpw frente a NVFP4.
- Procesamiento por lotes de imágenes con texto asociado: clasificación y descripción de capturas o figuras en pipelines internos, con la torre de visión en BF16 y sin dependencias externas de descarga.
- Extracción de información de formularios escaneados en formato imagen, combinando la entrada visual con generación de texto estructurado en la misma petición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica una evaluación de fidelidad de la cuantización frente a los logits de referencia en BF16 (vLLM, top-64 logprobs) sobre una suite de 48 conversaciones:

| Pesos | Tamano | KL de chat vs BF16 [IC 95%] | Coincidencia top-1 |
|---|---|---|---|
| NVFP4, solo pesos (A16) | 67 GB | 5,18e-2 [4,38; 5,96] | 94,78% |
| NVFP4 W4A16 | 67 GB | 5,64e-2 [4,72; 6,55] | 94,42% |
| NVFP4 W4A4 (modo de servicio por defecto de NVIDIA) | 67 GB | 6,55e-2 [5,47; 7,60] | 93,67% |
| EXL3 4.0 bpw (pesos de este contenedor) | 58 GB | 5,59e-2 [4,64; 6,52] | 93,89% |

Emparejado por conversación, EXL3 4.0 bpw queda aproximadamente un 15% más cerca de BF16 que NVFP4 en su modo W4A4 por defecto, empata con NVFP4 W4A16 y queda alrededor de un 8% más lejos que NVFP4 con activaciones sin cuantizar.

## Requisitos de hardware

- VRAM estimada: el contenedor completo ocupa 61 GB (58 GB de pesos EXL3 más unos 1,7 GB de torre de visión y el drafter NVFP4); el repo de origen son 127,8 GB.
- Hardware objetivo: NVIDIA DGX Spark con GPU GB10; el motor pulsar está diseñado para esa plataforma.
- GPU consumer: no hay datos de funcionamiento en RTX 4090 u otras GPU de consumo; el tamaño de 61 GB excede la VRAM de cualquier GPU consumer individual.
- Despliegue: `pulsar-server -m /ruta/al/repo --drafter lilicorr --host 0.0.0.0 --port 8000`, compilando pulsar desde la rama `dev` (commit 309ed8fd o posterior para entrada de imagen).
- Gestión de contexto: el autor sirve con `--ctx 1048576 --kv-disk-space-mb 65536`, lo que implica caché KV en disco de 64 GB.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este contenedor (pulsar, EXL3 4.0 bpw) | 124,45B totales / 12B activos | 1.048.576 tokens | EXL3 4.0 bpw + drafter NVFP4 | OpenMDW 1.1 | Hugging Face, 40 descargas, compilación no oficial |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 | 124,45B totales / 12B activos | no disponible | BF16 | OpenMDW 1.1 | Hugging Face, oficial de NVIDIA |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-LiLiCorr | 124,45B totales / 12B activos | no disponible | NVFP4 (W4A16 / W4A4) | OpenMDW 1.1 | Hugging Face, oficial de NVIDIA, 67 GB |

No se dispone de datos de benchmarks estándar para comparar el rendimiento absoluto frente a modelos de otras familias; la única comparación cuantitativa publicada es la fidelidad KL frente a BF16 recogida en la sección anterior.

## Limitaciones y advertencias

- Compilación experimental: el soporte de Nemotron-H en pulsar es nuevo, tiene errores conocidos y el autor no la usa en producción.
- Compilación no oficial: no está afiliada ni respaldada por NVIDIA; cualquier garantía depende del autor del repositorio.
- Solo imágenes: no hay soporte de vídeo ni de audio.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe sin verificar con el modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las advertencias de la model card original de NVIDIA (`safety.md`).
- Sesgos: no documentados en esta compilación; se remite a `bias.md` del modelo base.
- Licencia OpenMDW 1.1: es necesario revisar sus términos antes de uso comercial; el repositorio incluye una copia en `LICENSE`.
- La cuantización EXL3 4.0 bpw introduce una desviación medible frente a BF16 (KL 5,59e-2, coincidencia top-1 del 93,89%), superior a la de NVFP4 con activaciones sin cuantizar.
- Dependencia de la rama `dev` de pulsar: la API y el comportamiento pueden cambiar sin aviso.
- Requiere hardware DGX Spark (GB10); no hay evidencia de funcionamiento en otras GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/twaggs88/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-pulsar-k4
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Drafter LiLiCorr NVFP4 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4-LiLiCorr
- Motor de inferencia pulsar: https://github.com/tylerwagler/pulsar
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
