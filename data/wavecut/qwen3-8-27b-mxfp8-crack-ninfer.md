# WaveCut/Qwen3.8-27B-MXFP8-CRACK-NInfer

## Resumen

Qwen3.8-27B-MXFP8-CRACK-NInfer es un artefacto cuantizado en formato propietario NInfer v3 del fine-tune comunitario dealignai/Qwen3.8-27B-MXFP8-CRACK, publicado por el usuario WaveCut. El modelo base es una variante de Qwen3.8-27B de 27.000 millones de parámetros con capacidad multimodal (texto e imagen) y un cabezal de propuesta MTP (multi-token prediction) para decodificación especulativa. El artefacto empaqueta el modelo en un único fichero `.ninfer` de 18.210.749.936 bytes (unos 18,2 GB) con cuantización groupwise int de 8 bits, pensado para ejecutarse en GPUs de consumo de la gama RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell.

La relevancia de este artefacto es doble: por un lado, permite ejecutar un modelo de 27B con visión y contexto largo en tarjetas de 24 GB de VRAM gracias a la cuantización a 8 bits y a una caché KV configurable; por otro, ejemplifica un ecosistema de inferencia alternativo (NInfer y su fork NInfer-all) que compite con vLLM o llama.cpp en el nicho de GPUs consumer. El artefacto solo funciona con NInfer-all, el fork del autor, y no con NInfer upstream, lo que condiciona su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) con capa MTP de decodificación especulativa; detalles completos no disponibles |
| Parametros totales | 27B (según nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (tamaño de la proposal head); en ejecución se recomienda `--max-context 32768` o `16384` |
| Tipos de cuantizacion | Groupwise int de 8 bits (origen MXFP8 E4M3 con escala UE8M0 por grupo de 32; capa MTP en MLX affine int8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 propietario (18.210.749.936 bytes, SHA-256 `3d1f5c434946696a004634a12276a0b48bebc92ba637408fdb4b372d255b4659`) |

## Arquitectura y entrenamiento

El artefacto se construye a partir del checkpoint dealignai/Qwen3.8-27B-MXFP8-CRACK, que almacena los pesos en dos esquemas empaquetados de 8 bits. El proceso de conversión descrito en la model card consistió en des-cuantizar a BF16 y renombrar tensores al layout oficial de Qwen3.8-27B antes de aplicar el conversor stock de NInfer. En concreto: los 582 tensores de texto y visión estaban en MXFP8 (4 valores FP8-E4M3 por palabra U32, con una escala UE8M0 por grupo de 32 elementos, fórmula `2^(b-127)`), y los 8 tensores de la capa MTP estaban en MLX affine int8 (códigos uint8 con escala y bias F16 por grupo de 128, `w = q*scale + bias`), fórmula verificada contra los pesos MTP oficiales de Qwen/Qwen3.8-27B con similitud coseno ≈ 1,0. Los renombrados aplicados incluyen `language_model.model.* → model.language_model.*`, `language_model.lm_head.* → lm_head.*` y los correspondientes a `vision_tower`.

El contenedor v3 incluye 1124 objetos (1118 tensores y 6 recursos de frontend) y 1422 bindings, con componentes de texto, visión y MTP, más un cabezal de propuesta de 131.072 filas para `--lm-head-draft`. No incorpora adaptador DFlash2. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el fine-tune original usó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional en modo greedy verificado (respuestas coherentes sin especulación y con MTP de 3 borradores).
- Capacidad multimodal de entrada imagen + texto (pipeline `image-text-to-text`): la model card confirma descripción correcta de una imagen de gráfica con `--vision`.
- Decodificación especulativa mediante MTP (multi-token prediction) con `--spec mtp --draft-tokens 3 --lm-head-draft`, más un cabezal de propuesta de 131.072 filas.
- Inferencia con caché KV configurable (`--kv-capacity auto`) y ventana de contexto ajustable por CLI (`--max-context`).
- Servidor compatible con APIs OpenAI y Anthropic (`ninfer-serve`, imagen Docker `ghcr.io/iamwavecut/ninfer-all`).
- Soporte de cuantización groupwise int de 8 bits optimizada para GPUs consumer (RTX 3090, 4090, 5090, RTX PRO 6000 Blackwell).
- No se documentan capacidades de tool calling, agentes multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Asistente multimodal en local para analizar gráficas y documentos: el artefacto procesa entradas de imagen y texto con `--vision`, y la model card confirma la descripción correcta de una gráfica de ejemplo, lo que lo hace apto para revisión de dashboards o informes en máquinas con una RTX 4090 o 5090.
- Servidor de chat compatible con OpenAI/Anthropic en una estación de trabajo: `ninfer-serve` expone `http://localhost:8080/v1` con contexto de 32.768 tokens, lo que permite conectar clientes existentes (SDKs de OpenAI, Anthropic, interfaces tipo chat) sin adaptar el código.
- Resumen y análisis de documentos largos: con 131.072 filas en el cabezal de propuesta y `--max-context 32768`, el modelo maneja conversaciones o documentos extensos en una sola pasada, útil para resúmenes técnicos o extracción de información de contratos e informes.
- Prototipado de inferencia especulativa: el artefacto incluye la capa MTP y el cabezal de borrador, por lo que sirve para evaluar el impacto de `--spec mtp --draft-tokens 3` en latencia frente a decodificación greedy sin especulación en GPUs de 24 GB.
- Evaluación de fine-tunes comunitarios: al estar construido sobre dealignai/Qwen3.8-27B-MXFP8-CRACK, permite comparar el comportamiento del fine-tune frente al Qwen3.8-27B oficial en tareas de texto y visión usando el mismo runtime.
- Despliegue en entornos con GPU Blackwell o Ampere: la imagen Docker está pensada para drivers CUDA 13 (580 o superior) y arquitecturas `86`, `89` o `120a`, cubriendo desde RTX 3090 hasta RTX PRO 6000 Blackwell en un único binario.
- Integración en pipelines de CI con `ghcr.io/iamwavecut/ninfer-all`: el contenedor y el fichero `.ninfer` con SHA-256 publicado permiten reproducir pruebas de inferencia de forma determinista en máquinas con NVIDIA Container Toolkit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única verificación reportada es un smoke test greedy en NInfer-all `master` sobre RTX 5090: respuestas coherentes sin especulación y con MTP de 3 borradores, y descripción correcta de una imagen de gráfica con `--vision`. No se aportan cifras de MMLU, HumanEval, GSM8K ni latencias o throughput medidos.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 18,2 GB; en tarjetas de 24 GB la model card indica que "cabe con una caché KV larga `rk4v4` o `rk8v4`", lo que deja aproximadamente 5-6 GB para caché KV y overhead del runtime.
- GPUs soportadas: RTX 3090 (Ampere, `sm_86`), RTX 4090 (Ada, `sm_89`), RTX 5090 (Blackwell, `sm_120a`) y RTX PRO 6000 Blackwell. El artefacto v2 anterior solo funcionaba en RTX 5090 con NInfer stock; el v3 está verificado en NInfer-all.
- Cabe en GPU consumer: sí, en RTX 3090, 4090 y 5090 de 24 GB con caché KV ajustada; no se documenta soporte para GPUs de menos de 24 GB.
- Opciones de despliegue: NInfer-all (rama `master` de `iamwavecut/ninfer-all`), imagen Docker `ghcr.io/iamwavecut/ninfer-all`, binarios `ninfer` (CLI) y `ninfer-serve` (servidor OpenAI/Anthropic). No es compatible con NInfer upstream, vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de sistema: driver NVIDIA de la rama CUDA 13 (580 o superior) y NVIDIA Container Toolkit para la imagen Docker; al compilar, `CMAKE_CUDA_ARCHITECTURES` debe fijarse a `86`, `89` o `120a`.
- Latencia y throughput: no disponibles. La model card solo indica que la especulación MTP con 3 borradores produce respuestas coherentes, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-27B-MXFP8-CRACK-NInfer (este) | 27B | 131.072 (proposal head); 32.768 en ejecución recomendada | `.ninfer` v3 / NInfer-all | Apache 2.0 | Hugging Face, 1.110 descargas, 1 like |
| dealignai/Qwen3.8-27B-MXFP8-CRACK (base) | 27B | no disponible | MXFP8 + MLX affine int8 / no disponible | no disponible en la información | Hugging Face (referenciado como base) |
| Qwen/Qwen3.8-27B (oficial) | 27B | no disponible | safetensors / ecosistema Qwen | no disponible en la información | Hugging Face (referenciado en la model card) |

La comparativa se limita a los tres modelos mencionados en la información proporcionada; no se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: el artefacto no funciona con NInfer upstream ni con otros runtimes (vLLM, llama.cpp, Ollama, TGI), lo que reduce la portabilidad y obliga a usar el fork del autor.
- Licencia Apache 2.0 declarada, pero el modelo base es un fine-tune comunitario de Qwen3.8-27B; conviene verificar las condiciones del modelo oficial de Qwen antes de uso comercial en producción.
- El fine-tune comunitario "CRACK" no documenta su dataset ni su proceso de alineación, por lo que el riesgo de sesgos y de alucinación no está caracterizado.
- Contexto efectivo: aunque el cabezal de propuesta tiene 131.072 filas, los ejemplos de ejecución usan `--max-context 32768` o `16384`; no se documenta el rendimiento real a 131.072 tokens.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe más allá del inglés observado en el smoke test.
- Requiere driver CUDA 13 (580 o superior) y GPU de al menos 24 GB; no hay soporte documentado para GPUs de menor VRAM ni para CPU.
- El proyecto NInfer-all depende de financiación personal del autor (alquiler de GPUs); la model card solicita patrocinadores, lo que supone un riesgo de continuidad del mantenimiento.
- El artefacto no incluye adaptador DFlash2, por lo que no se puede usar esa vía de aceleración.
- El SHA-256 y el tamaño del fichero están publicados, pero no se documenta verificación de integridad más allá del smoke test greedy en RTX 5090.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-27B-MXFP8-CRACK-NInfer
- Modelo base: https://huggingface.co/dealignai/Qwen3.8-27B-MXFP8-CRACK
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Documentación Docker de NInfer-all: https://github.com/iamwavecut/ninfer-all#docker
- Instrucciones de compilación de NInfer-all: https://github.com/iamwavecut/ninfer-all#building
- NInfer upstream: https://github.com/Neroued/ninfer
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all`
- Contacto del autor (patrocinio): https://selit.ski/#contact
