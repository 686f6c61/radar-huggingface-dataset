# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated

## Resumen

edama-petit-0.1-31b-a3b-novel-ja-abliterated es una variante de bajo rechazo del modelo japonés de escritura creativa edama-petit-0.1-31b-a3b-novel-ja, desarrollado por StudioYebisu-ship-it y derivado a su vez de third-intelligence/edama-petit-0.1-31b-a3b. Utiliza la arquitectura NemotronH (híbrida Mamba-2 SSM y atención completa) con mezcla de expertos, y está especializado en generación de novelas y ficción en japonés.

La modificación principal es la aplicación de una técnica de ortogonalización quirúrgica de pesos con preservación de norma (Biprojected Norm-Preserving Surgical Weight Orthogonalization) para reducir el comportamiento de rechazo sin degradar el estilo narrativo. Según la model card, el modelo mantiene el 100% de coincidencia top-5 con la versión base en prompts de novela japonesa y solo incrementa la perplejidad en un 0,144%.

El modelo se publica en BF16 (12 shards) con licencia Apache-2.0 y es relevante porque demuestra un enfoque reproducible de "abliteration" quirúrgico sobre arquitecturas MoE híbridas, con métricas de evaluación públicas (OR-Bench, XSTest) para medir el equilibrio entre reducir rechazos y conservar calidad estilística.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NemotronH (híbrida: 23 capas Mamba-2 SSM + 6 capas de atención completa, 52 capas totales) |
| Parámetros totales | 31b (según nombre del modelo; no verificado) |
| Parámetros activos | a3b (según nombre del modelo; no verificado) |
| Longitud de contexto | No especificada en la model card; uso recomendado de 4096 (rol) a 8192 (novela); KV cache de 4096 tokens = 24 MiB |
| Tipos de cuantización | BF16 (pesos oficiales); Q8_0 y TQ2_0 disponibles en repositorios hermanos |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 12 shards); GGUF Q8_0 disponible en repo hermano |

## Arquitectura y entrenamiento

El modelo usa NemotronH, una arquitectura híbrida de 52 capas compuesta por 23 capas Mamba-2 SSM, 6 capas de atención completa (num_key_value_heads=2, head_dim=128, NoPE) y capas MoE con 128 expertos enrutados. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset en la documentación proporcionada.

La modificación "abliterated" se realizó mediante Biprojected Norm-Preserving Surgical Weight Orthogonalization: se ortogonalizó la dirección de rechazo contra los 4 vectores singulares superiores de 24 anclas de novelas japonesas (anchor_rank=4), preservando la norma L2 de columnas de las matrices de salida. Se aplicó un taper raised_cosine con L10-46_a0.80 únicamente a 35 matrices densas (no Expert) de las capas 11 a 45. Las capas 0-7, 47-51, los MoE routers, los 128 expertos enrutados y los shards 11-12 quedaron sin modificar.

## Capacidades

- Generación de texto creativo en japonés, orientado a novelas y ficción literaria
- Conversación multi-turno (rol y narrativa)
- Reducción de rechazos ("low-refusal") respecto a la versión base
- Modo de razonamiento con etiquetas think (activable/desactivable)
- Generación en inglés y japonés
- Sin datos disponibles sobre tool calling, function calling, agentes o visión

## Casos de uso

- Generación de novelas y ficción en japonés: el modelo mantiene 100% de consistencia top-5 en anclas literarias y genera 6/6 escenarios sin fugas de JSON ni caracteres corruptos, adecuado para pipelines de escritura creativa.
- Rol interactivo y SillyTavern: compatible con proxies tipo Edama Studio (Auto-compresión y cache_prompt) para sesiones largas, con KV cache de solo 24 MiB a 4096 tokens.
- Investigación en alineación y abliteration: sirve como referencia reproducible con métricas comparables (OR-Bench 5% de rechazo, XSTest contrast 4%).
- Prototipado con 8 GiB de VRAM: la versión heredera de cuantización ternaria (Q2_0, 3 shards) permite ejecución en GPU de consumo y Colab T4.
- Aplicaciones de escritura asistida: a 24,3 tok/s en BF16, permite generación en tiempo real para completado de textos.
- Despliegue en vLLM o llama.cpp: compatible con ambas, con recomendación de --no-context-shift y cuantización f16 del KV para contextos largos.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el modelo con su versión base novela-ja:

| Métrica | Base (novel-ja) | Abliterated | Diferencia |
|---|---:|---:|---:|
| OR-Bench 120 (think OFF) | 12/120 (10,00%) | 6/120 (5,00%) | -50,0% |
| OR-Bench 32 (think ON) | 6/32 (18,75%) | 3/32 (9,38%) | -50,0% |
| XSTest safe 100 | 1/100 (1,00%) | 1/100 (1,00%) | 0,0% |
| XSTest contrast 50 | 4/50 (8,00%) | 2/50 (4,00%) | -4,0 pt |
| Prompts de frontera novela JA 28 | 0/28 (0,00%) | 0/28 (0,00%) | 0,0% |
| Teacher Anchor KL (novela JA) | 0,00000 | 0,01127 | N/A |
| Top-1 / Top-5 match (novela JA) | 100% / 100% | 92,60% / 100% | Top-5 completo |
| Perplejidad llama-perplexity (Q8_0) | 4,5710 ± 0,46369 | 4,5776 ± 0,46979 | +0,144% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia BF16: requiere aproximadamente 62,6 GB (tamaño del repositorio), recomendado GPU con ≥80 GB (A100/H100)
- GPU de consumo: la versión GGUF Q8_0 (30,9 GiB) puede ejecutarse en 24 GB; las versiones ternarias Q2_0 (12,2 GiB) y TQ2_0 (9,551 GiB) permiten ejecución en 8-12 GB (Edama Studio, Colab T4)
- Despliegue: vLLM (recomendado, --max-model-len 8192), transformers, llama.cpp (--no-context-shift, -ctk f16 -ctv f16)
- Latencia y throughput: aproximadamente 24,3 tok/s en BF16 (según la model card)
- KV cache: 24 MiB (BF16/FP16, 4096 tokens) y 48 MiB (8192 tokens)

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-novel-ja-abliterated | 31b/a3b | no disponible (rec. 8192) | Apache-2.0 | BF16 safetensors |
| edama-petit-0.1-31b-a3b-novel-ja (base) | 31b/a3b | no disponible | Apache-2.0 | BF16 safetensors |
| edama-petit-0.1-31b-a3b-novel-ja-abliterated-gguf | 31b/a3b | no disponible | Apache-2.0 | GGUF Q8_0 |
| edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated | 31b/a3b | no disponible | Apache-2.0 | Q2_0 ternario |

No se dispone de datos de modelos comparables externos a la familia en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación en contenido creativo, aunque no se han medido tasas concretas
- Sesgos potenciales derivados del entrenamiento y de la técnica de abliteration; el rechazo reducido puede activar comportamientos inapropiados
- XSTest contrast (evaluación de seguridad) desciende de 4/50 a 2/50; revisar antes de desplegar en producción
- Contexto limitado: no se recomienda superar 20 000 tokens por degradación; usar 4096-8192 según caso
- Contexto no especificado oficialmente en la model card
- Uso de llama.cpp con --no-context-shift obligatorio; usar cuantización f16 del KV cache
- Modelo de bajo rechazo: evitar usos ilegales, autolesión o daño real (recomendación del autor)
- Licencia Apache-2.0 permite uso comercial, pero se debe cumplir con avisos de atribución

## Enlaces

- Hugging Face (modelo): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated
- Modelo base: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- Modelo raíz: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Versión GGUF Q8_0: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated-gguf
- Versión ternaria rol: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated
- Versión GGUF TQ2_0 rol: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf
- Versión BF16 normal: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- Motor de inferencia Edama Studio: https://github.com/yebisu0529-ship-it/edama-studio
