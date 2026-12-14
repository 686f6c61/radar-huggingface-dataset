# timbuksu/Qwen4-35B-A3B-MXFP8-Calibrated

## Resumen

Qwen4-35B-A3B-MXFP8-Calibrated es una cuantización en formato MXFP8 del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario timbuksu en Hugging Face. Se trata de una conversión de precisión reducida (FP8 con escalas por bloque) que busca preservar al máximo la calidad del modelo original en BF16 mientras reduce el espacio en disco y los requisitos de memoria. El repositorio incluye dos variantes modulares que comparten los mismos shards de expertos enrutados, la tabla PLE oficial en FP8 y los shards mantenidos en BF16.

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con arquitectura qwen4_moe, que combina atención dispersa QSA, recurrencia GDN y una tabla de embeddings por capa (PLE). La cuantización se ha realizado con una metodología de calibración basada en GPTQ con Hessian por bloques y búsqueda óptima de exponentes E8M0, buscando minimizar la pérdida cuadrática intra-bloque en lugar de aplicar un simple redondeo (RTN).

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desplegar un modelo MoE de gran tamaño en hardware con soporte FP8, manteniendo una divergencia KL reducida respecto al profesor BF16. El repositorio tiene 63,3 GB, 120 descargas y licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de inferencia existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE con atencion dispersa QSA, recurrencia GDN y Per-Layer Embedding PLE) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (variante A3B sugiere ~3B activos, dato no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (E4M3 + escalas E8M0 por bloque de 32), FP8_E4M3_GLOBAL para PLE, BF16 para capas no cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato ModelOpt MIXED_PRECISION) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos por capa en las capas 0 a 39, atención dispersa QSA (con escalas KV calibradas en FP8) y recurrencia GDN. Incluye además una tabla Per-Layer Embedding (PLE) oficial en FP8_E4M3_GLOBAL de 19,07 GiB, capas densas en L0–L3, indexadores, embeddings, lm_head, visión y MTP. La cuantización mantiene en BF16 estos componentes críticos y cuantiza a MXFP8 los expertos enrutados y, en la variante `main`, también las proyecciones densas de L4–L39.

El proceso de calibración utilizó un corpus de 1.048.576 tokens en 384 secuencias con cuatro buckets de longitud (32×8192, 96×4096, 128×2048, 128×1024), compuesto por chat general en inglés (30,2%), código multilingüe (29,6%), razonamiento STEM/CoT (21,3%), prosa técnica de contexto largo (10,1%), function calling multi-turno (6,7%) y razonamiento en chino/CJK (2,1%). Se aplicó GPTQ con Hessian por bloques de 32, Cholesky en FP64 con amortiguamiento diagonal del 1% y búsqueda óptima de exponentes E8M0 sobre {e_ceil, e_ceil-1, e_ceil-2}. La calibración es secuencial capa por capa (L0–L39), propagando las salidas cuantizadas de los expertos para que las capas posteriores se adapten al error acumulado. Se observó una reducción media de la pérdida Hessiana frente a RTN MXFP8 del 62,58% en gate_proj, 61,95% en up_proj y 35,28% en down_proj.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modos de esfuerzo de razonamiento xhigh, high, low y off.
- Generación de código multilingüe, incluyendo instrucciones y feedback filtrado.
- Razonamiento matemático y STEM con cadenas de pensamiento (CoT).
- Soporte de tool calling y function calling, con emisión de etiquetas tool_call nativas.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Procesamiento de contexto largo, calibrado específicamente en documentos coherentes de hasta 8192 tokens.
- Soporte multilingüe parcial (inglés, chino/CJK y código multilingüe en el corpus de calibración).
- Modo thinking nativo con etiquetas think verificadas durante la calibración.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo, aprovechando su calibración en chat general y su ventana de contexto extendida para mantener el hilo de la conversación.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas, gracias a su entrenamiento en código multilingüe y function calling.
- Asistentes de razonamiento STEM: útil para resolver problemas matemáticos y de ciencia con cadenas de pensamiento, activando el modo thinking para tareas que requieren varios pasos.
- Análisis de documentos técnicos largos: su calibración en prosa técnica de arXiv y su contexto extendido permiten resumir o extraer información de artículos y manuales.
- Agentes autónomos multi-paso: la combinación de tool calling, razonamiento y contexto largo lo hace adecuado para orquestar agentes que consultan APIs y ejecutan acciones encadenadas.
- Procesamiento de imágenes con texto: al ser un modelo image-text-to-text, puede describir imágenes, responder preguntas sobre ellas o extraer información visual en flujos documentales.
- Despliegue en infraestructura con aceleración FP8: su formato MXFP8 permite servirlo en GPUs con soporte FP8 (por ejemplo, Blackwell) reduciendo el uso de memoria frente a BF16.

## Benchmarks y rendimiento

Los datos disponibles comparan la calidad de la cuantización frente al profesor BF16 exacto, no frente a otros modelos. Se evaluó en un panel held-out de 65.536 tokens y 6 dominios, con divergencia KL de vocabulario completo (248.320 tokens), acuerdo Top-1% y perplejidad, sobre NVIDIA RTX PRO 6000 Blackwell (SM120).

| Metrica | RTN MXFP8 | main (calibrado) | bf16-dense |
|---|---|---|---|
| KLD media 6 dominios | 0,15482 | 0,14348 (-7,3%) | 0,12957 (-16,3%) |
| KLD mediana 6 dominios | 0,00999 | 0,00834 (-16,5%) | 0,00638 (-36,1%) |
| KLD P95 6 dominios | 0,6112 | 0,5616 (-8,1%) | 0,4931 (-19,3%) |
| Top-1% 6 dominios | 90,52% | 91,05% (+0,53 pp) | 91,74% (+1,22 pp) |
| WikiText-2 KLD media | 0,04546 | 0,04302 (-5,4%) | 0,03531 (-22,3%) |
| WikiText-2 mediana KLD / Top-1% | 0,01447 / 91,85% | 0,01264 / 92,24% | 0,00987 / 92,92% |
| WikiText-2 PPL (BF16: 6,0288) | 6,0385 (+0,0096) | 6,0244 (dato truncado en la model card) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamaño del repositorio es de 63,3 GB, por lo que se requiere al menos esa cantidad de memoria para cargar todos los pesos en FP8/BF16, más overhead de activaciones.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (SM120) fue la utilizada para la evaluación; se espera compatibilidad con GPUs con soporte FP8 (H100, H200, B200 y familia Blackwell).
- Cabe en GPU consumer: no disponible; el tamaño del repositorio supera la VRAM de la mayoría de GPUs consumer actuales.
- Opciones de despliegue: al estar en formato ModelOpt MIXED_PRECISION con safetensors, requiere runtimes compatibles con MXFP8 (por ejemplo, TensorRT-LLM o vLLM con soporte FP8). No se mencionan integraciones con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD media 6 dominios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP8-Calibrated (main) | no disponible | no disponible | 0,14348 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-MXFP8-Calibrated (bf16-dense) | no disponible | no disponible | 0,12957 | apache-2.0 | Hugging Face |
| eidonix/Qwen4-35B-A3B-MXFP8 (RTN) | no disponible | no disponible | 0,15482 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16 profesor) | no disponible | no disponible | referencia (PPL WikiText-2 6,0288) | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantización introduce una divergencia respecto al profesor BF16; la variante `main` reduce la KLD media un 7,3% frente a RTN, pero no es idéntica al modelo original.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La model card no especifica la longitud de contexto soportada ni los idiomas oficiales; el soporte multilingüe se limita a lo observado en el corpus de calibración.
- Riesgo de alucinación inherente al modelo base; la cuantización puede amplificar errores en dominios poco representados en la calibración (por ejemplo, lenguas distintas del inglés y el chino).
- La variante `main` cuantiza las proyecciones densas de L4–L39, lo que puede afectar más a la calidad que la variante `bf16-dense`; esta última ocupa más memoria.
- El formato MXFP8 requiere hardware y runtimes compatibles; no es directamente usable en GPUs sin soporte FP8.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base Qwen/Qwen4-35B-A3B para uso comercial.
- El repositorio tiene pocas descargas (120) y ningún like, por lo que su validación por la comunidad es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-Calibrated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FLARE gb202-fast: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-FLARE/tree/gb202-fast
- Variante WARMIND DUO FLARE gb202-fast: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-WARMIND-DUO-FLARE/tree/gb202-fast
- Variante FLARE gb202: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-FLARE/tree/gb202
- Variante WARMIND DUO FLARE gb202: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-WARMIND-DUO-FLARE/tree/gb202
- Referencia RTN comparada: https://huggingface.co/eidonix/Qwen4-35B-A3B-MXFP8
