# vcruz305/LFM3-VL-2B-SAGE-REXL3-8.00bpw

## Resumen

LFM3-VL-2B-SAGE-REXL3-8.00bpw es una cuantizacion multimodal en formato EXL3/REXL3 de 8,00 bits por peso del modelo LiquidAI/LFM3-VL-2B, publicada por el usuario vcruz305. El modelo subyacente es un modelo nativo de texto e imagen (pipeline `image-text-to-text`) con arquitectura `Lfm3VlForConditionalGeneration`: un decodificador hibrido de 24 capas mas una torre de vision hibrida de 14 capas, con una ventana de contexto de 128.000 tokens. Incorpora 1.317.435.904 parametros de pesos completos segun los metadatos del Hub.

La relevancia de este paquete reside en que reduce el checkpoint a 2,45 GiB en un unico shard `model.safetensors`, lo que permite ejecutar un modelo multimodal de contexto largo en GPUs de consumo de 8, 16 o 24 GB. Segun la model card, la cuantizacion mantiene un 99,70 % de acuerdo top-1 y una divergencia KL media de 0,000075 frente al checkpoint original en float64. El metodo de cuantizacion, denominado SAGE, es propio del autor y no ha sido publicado.

Se distribuye bajo la LFM Open License v1.0, la misma que el modelo fuente, y esta orientado a despliegue con la libreria `exllamav3` (familia REXL3/EXL3), no a llama.cpp ni a GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm3VlForConditionalGeneration` (decodificador hibrido de 24 capas + torre de vision hibrida de 14 capas, nativamente multimodal texto/imagen/video) |
| Parametros totales | 1.317.435.904 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | EXL3 con precision mixta SAGE a 8,00 bits por peso; valores `K` de trellis variables por tensor, autodescriptivos en carga |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (EXL3/REXL3, un unico shard `model.safetensors` de 2.634.978.492 B / 2,45 GiB) |

Datos adicionales del paquete: tamano total del repo 2,7 GB; libreria `exllamav3`; requiere `custom_code` (incluye `configuration_lfm3*.py`, `modeling_lfm3*.py`, `lfm3_conv.py` y `*_processing_lfm3_vl.py`); cache KV en BF16 de 12.288 B/token (12 KiB/token) para el trunk, y 22.528 B/token si se anade el drafter DFlash-2 de 5 capas; estado fijo de ventana deslizante/convolucion de ~3 MiB por slot y cache de caracteristicas de vision de ~0,25-0,50 GiB.

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido multimodal: 24 capas de decodificador hibrido y una torre de vision hibrida de 14 capas, con atencion completa solo en 6 de las 24 capas de texto (`num_key_value_heads = 4`, `head_dim = 128`). Este diseno de atencion parcialmente completa es lo que reduce el coste del cache KV a 12 KiB/token en BF16 y hace viable un contexto de 128.000 tokens en VRAM modesta. El modelo procesa de forma nativa texto, imagen y video, y utiliza componentes convolucionales (archivo `lfm3_conv.py`) y de ventana deslizante con estado fijo.

Sobre el entrenamiento no hay informacion disponible en la model card: no se detallan numero de tokens, composicion del dataset, uso de RLHF o DPO, ni fases de post-entrenamiento. La cuantizacion SAGE es un metodo de precision mixta propio del autor para EXL3, no publicado, que asigna distintos valores de `K` de trellis por tensor; los kernels leen `K` de cada tensor al cargar. Existe un drafter companion DFlash-2 de 6 bpw y bidireccional, pensado para decodificacion especulativa, aunque su rendimiento medido no aparece en la informacion proporcionada.

## Capacidades

- Generacion de texto y procesamiento multimodal de imagen y video en una misma pila (`image-text-to-text`), con torre de vision hibrida dedicada.
- Razonamiento multiturno y conversacional, con plantilla de chat (`chat_template.jinja`) y processor multimodal propio.
- Contexto largo de 128.000 tokens, adecuado para documentos extensos o secuencias de imagenes.
- Multilingue en 16 idiomas: ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Decodificacion especulativa mediante el drafter DFlash-2 opcional (modelo separado, no incluido en este shard).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso explicito: no disponible en la informacion proporcionada.
- Modo thinking o capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion y analisis de imagenes en produccion con VRAM limitada: el modelo cabe en 8 GB (2,45 GiB de pesos) y puede atender tareas de image-to-text ligeras sin GPU de datacenter.
- Procesamiento de documentos largos con imagenes intercaladas: los 128.000 tokens de contexto permiten ingerir informes, manuales o expedientes con figuras y tablas en una sola pasada, con coste KV de 12 KiB/token.
- Asistente multimodal multilingue: los 16 idiomas declarados permiten atender consultas de usuario con soporte de espanol, frances, aleman, arabe, chino, japones, etc., sobre una sola implementacion.
- Analisis de video en pipeline: al ser nativamente multimodal en video, puede integrarse en flujos de inspeccion o etiquetado de clips, aunque el cache de caracteristicas de vision de 0,25-0,50 GiB debe dimensionarse.
- Despliegue co-residente en DGX Spark: la model card documenta una receta de dos modelos en una sola DGX Spark GB10 (LFM3-VL-2B REXL3 junto a un modelo lead de 30B), util para entornos con un solo acelerador.
- Aceleracion mediante drafter DFlash-2: en escenarios de generacion larga, el drafter de 5 capas (459,4 MiB) permite decodificacion especulativa con un coste adicional de KV de 10.240 B/token.
- Evaluacion o investigacion de tecnicas de cuantizacion: el paquete expone metricas de fidelidad (99,70 % top-1, KLD 0,000075) que sirven de referencia para comparar metodos EXL3 de precision mixta.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente al checkpoint fuente (`LiquidAI/LFM3-VL-2B`), calculadas con logits en float64 y vocabulario completo:

| Metrica | Valor |
|---|---|
| Top-1 Agreement | 99,70 % |
| Mean KLD | 0,000075 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La seccion de evaluaciones del modelo upstream se menciona en la model card, pero su contenido no se reproduce en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: pesos de 2,45 GiB (2,90 GiB con el drafter DFlash-2). Con contexto de 64K en BF16, la model card estima ~4,7 GiB sin drafter y ~5,8 GiB con drafter en 8 GB; con contexto completo de 128K, ~5,5 GiB sin drafter y ~7,2 GiB con drafter.
- GPU recomendadas: 16 GB o superior para contexto completo de 128K con multiples slots; 24 GB o DGX Spark para 128K multislot con drafter y ejecucion co-residente con otro modelo. Con 8 GB se opera a 64K-128K con margen ajustado.
- GPU de consumo: si cabe en GPUs de 8 GB, 16 GB y 24 GB, segun la tabla de la model card.
- Opciones de despliegue: libreria `exllamav3` (EXL3/REXL3) con el PR de soporte REXL3#250 para la familia LFM3 y vision; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-SAGE-REXL3-8.00bpw (este) | 1.317.435.904 | 128.000 | EXL3/REXL3 8,00 bpw, safetensors | LFM Open License v1.0 | Hugging Face, libreria exllamav3 |
| LiquidAI/LFM3-VL-2B (fuente) | no disponible en la ficha (mismos pesos) | 128.000 | Peso completo (precision original) | LFM Open License v1.0 | Hugging Face |
| vcruz305/LFM3-VL-2B-DFlash2-EXL3-6bpw-h4-bidir (drafter) | no disponible | no disponible | EXL3 6 bpw, bidireccional | LFM Open License v1.0 (heredada) | Hugging Face, 459,4 MiB |

No se dispone de datos de otros modelos comparables de la misma categoria y tamano en la informacion proporcionada, ni de resultados de benchmarks que permitan comparar rendimiento frente a alternativas. Las diferencias verificables se limitan al formato de cuantizacion, el tamano en disco y la fidelidad declarada.

## Limitaciones y advertencias

- El metodo de cuantizacion SAGE es propietario y no publicado: no puede auditarse ni reproducirse la asignacion de precision por tensor.
- La fidelidad se ha medido con logits en float64 y acuerdo top-1 (99,70 %) y KLD (0,000075), pero no con benchmarks de tarea; la degradacion en tareas concretas (vision, generacion larga, idiomas no latin) no esta cuantificada.
- Requiere `custom_code` y la libreria `exllamav3`, con el PR REXL3#250 para soporte de la familia LFM3, vision, DFlash-2 y prefill FP8; no es compatible con runtimes estandar como llama.cpp o Ollama.
- La licencia LFM Open License v1.0 es de tipo "other": las condiciones de uso comercial deben consultarse en el archivo `LICENSE`, no se detallan en la informacion proporcionada.
- La model card no documenta sesgos, tasa de alucinacion, degradacion por idioma ni limites practicos del contexto de 128.000 tokens; deben considerarse no evaluados.
- El rendimiento en 8 GB exige vigilar el cache KV (12 KiB/token en BF16) y el cache de vision (0,25-0,50 GiB), que compiten por VRAM con los pesos.
- Soporte de tool calling y de agentes no confirmado en la documentacion disponible.
- El drafter DFlash-2 es un artefacto separado; sin el no hay decodificacion especulativa y el throughput puede ser menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vcruz305/LFM3-VL-2B-SAGE-REXL3-8.00bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Drafter companion: https://huggingface.co/vcruz305/LFM3-VL-2B-DFlash2-EXL3-6bpw-h4-bidir
- Receta de despliegue (dos modelos en una DGX Spark): https://github.com/vcruz305/TWOMODELS-ONESPARK-Muse-Glimmer-1.5-and-LFM3-REXL3
- PR de soporte REXL3: https://github.com/REXL3/REXL3/pull/250
- Referencia arXiv citada en las etiquetas del Hub: arxiv:2612.00514
