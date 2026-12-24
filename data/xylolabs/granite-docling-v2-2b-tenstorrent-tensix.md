# Xylolabs/granite-docling-v2-2b-Tenstorrent-Tensix

## Resumen

Granite-docling-v2-2b-Tenstorrent-Tensix es una exportación cuantizada del modelo de visión-lenguaje Granite Docling V2 2B de IBM, publicada por Xylolabs (proyecto comunitario no afiliado a Tenstorrent Inc.). El modelo original convierte la imagen de una página en DocLang, un lenguaje de marcado que registra tipo de elemento, posición (bounding box) y orden de lectura, además del contenido: encabezados, párrafos, listas, tablas con celdas combinadas, fórmulas LaTeX, código, imágenes con sus pies y texto impreso dentro de ellas, y cabeceras y pies de página.

Esta variante redistribuye los pesos en formato tile-packed para la arquitectura Tensix de Tenstorrent, en dos carpetas: `bfp8-packed/` (3,63 GB) y `bfp4-packed/` (2,80 GB), con 308 matrices empaquetadas y el resto de capas (embeddings, LM head, MLP de visión de anchura 4304, normas y sesgos) en BF16. Es relevante para quienes despliegan en chips Blackhole o Wormhole sin GPU y necesitan conversión de documentos estructurada; conviene advertir que el runtime de referencia, tensix-runner, solo soporta texto en este modelo y no lee imágenes ni documentos.

El modelo base tiene 2.000 millones de parámetros, licencia Apache-2.0 y pipeline image-text-to-text, con soporte de DocLang y multilingual (según la model card, notablemente por encima de Granite-Docling 258M en chino, japonés, coreano, hindi y ruso, entre otros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (VLM) con codificador de visión; pesos empaquetados para Tensix |
| Parametros totales | 2B (modelo base), 308 matrices empaquetadas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat8_b (bfp8), bfloat4_b (bfp4 activación-calibrado en decodificador de texto); BF16 para embeddings, LM head, MLP de visión de 4304 anchura, normas y sesgos |
| Idiomas soportados | No disponibles de forma explícita para esta exportación; la model card del modelo base cita soporte multilingüe (más allá del inglés: chino, japonés, coreano, hindi, ruso, entre otros) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, tile-packed Tensix (`bfp8-packed/`, `bfp4-packed/`); descomprimibles a BF16 con tensix-bfp-gptq |
| Tamaño del repo | 6,4 GB |
| Modelo base | ibm-granite/granite-docling-v2-2b (revisión 1188de9c73d1) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Granite Docling V2 2B es un VLM compacto que, a diferencia de versiones anteriores (SmolDocling-256M-preview y Granite-Docling 258M), incorpora decoding esctructural directo hacia DocLang: cada elemento generado incluye tipo, caja delimitadora y orden de lectura. La exportación de Xylolabs aplica empaquetado de tiles orientado a la arquitectura Tensix, con dos variantes de precisión: bfp8 en todas las matrices empaquetadas y una variante mixta bfp4 donde el decodificador de texto (192 matrices) usa bfloat4_b activación-calibrado y el bloque de visión/connector (116 matrices) permanece en bfloat8_b. El resto de capas se mantiene en BF16.

Los datos de entrenamiento del modelo base (número de tokens, mezcla del dataset, uso de RLHF/DPO) no se detallan en la información proporcionada. La model card cita informes técnicos (arXiv:2611.37727 y arXiv:2305.03393) como referencias de arquitectura y metodología. En la exportación cuantizada, las mediciones de fidelidad se hicieron en NVIDIA H200 con PyTorch 2.15.0+cu132 y TF32 desactivado, comparando contra BF16 en WikiText-2 (40x512), texto reservado (40x512) y un prompt de página DocLang.

## Capacidades

- Conversión de página en imagen a DocLang con tipo de elemento, caja delimitadora y orden de lectura.
- Extracción de encabezados, párrafos, listas, tablas con estructura completa de celdas (incluidas celdas combinadas y de cabecera), fórmulas LaTeX, código, cabeceras y pies de página.
- Lectura de imágenes: tipo, pie de imagen y texto impreso dentro de ellas; el prompt `[<detailed>]` añade descripción.
- Prompt selectivo: pedir solo tablas, solo fórmulas o solo texto con cajas, de forma que el modelo no decodifica el resto.
- Exportación del resultado a Markdown, HTML o JSON mediante docling-core.
- Capacidades multilingües (según la model card: especialmente chino, japonés, coreano, hindi y ruso).
- Soporte de tool calling / function calling: no disponible.
- Modo de razonamiento (thinking mode): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Digitalización de archivos corporativos: se pasa la imagen de cada página escaneada al modelo base y se obtiene DocLang que luego se exporta a Markdown o JSON para indexar en un buscador; el modelo devuelve estructura en lugar de texto plano.
- Extracción de tablas financieras: la selección por prompt permite pedir solo tablas, conservando la estructura de celdas y cabeceras, para volcarlas a bases de datos relacionales.
- Conversión de literatura científica a LaTeX: se seleccionan fórmulas y texto, obteniendo las expresiones en LaTeX con cajas de posición para reconstruir la maquetación.
- Digitalización de documentos multilingües: el soporte declarado para chino, japonés, coreano, hindi y ruso lo hace apropiado para corpus internacionales donde toolsing OCR occidentales rinden peor, según la model card.
- Evaluación de despliegue en hardware sin GPU: las exportaciones bfp8 y bfp4 están pensadas para ejecutarse en una única chip Blackhole con tensix-runner (v0.2.1 o posterior), lo que permite prototipar inferencia en Tensix; debe tenerse en cuenta que ese runtime solo soporta texto en esta exportación.
- Análisis estructural para accesibilidad: las cajas delimitadoras y el orden de lectura facilitan construir versiones accesibles de PDF con orden correcto de lectura y descripción de imágenes.

## Benchmarks y rendimiento

Fidelidad de la cuantización frente al modelo base en BF16 (medidas en NVIDIA H200):

| Carpeta | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 | DocLang tokens | Step-0 PCC |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp8-packed | 3,63 GB | 0,029164 | 92,26% | 0,014018 | 93,44% | 70/70 | 0,999787 |
| bfp4-packed | 2,80 GB | 0,252727 | 69,70% | 0,409505 | 68,81% | 66/70 | 0,990294 |

Resultados del modelo base citados en la model card (no reproducidos por la exportación): 95,8% de precisión de contenido 1 − NED agregada sobre 20.502 páginas de diez benchmarks, frente a un 23,3% de distancia de edición con Granite-Docling 258M, que baja a 4,2%. No hay más datos de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware

- VRAM estimada en GPU: no aplica directamente, porque los pesos están empaquetados para Tensix; el modelo base en BF16 rondaría unos 4 GB de pesos para 2B parámetros, mientras que las exportaciones bfp8 y bfp4 pesan 3,63 GB y 2,80 GB respectivamente.
- GPU recomendadas: la model card indica medidas realizadas en NVIDIA H200, pero el destino de estas exportaciones es un chip Blackhole; no se detallan requisitos para GPUs consumer.
- Cabe en GPU consumer: no se indica, aunque el tamaño de pesos sería compatible con GPUs de 8 GB en BF16 si se usa el modelo base descomprimido.
- Opciones de despliegue: tensix-runner v0.2.1 o posterior sobre Blackhole para inferencia (solo texto); tensix-bfp-gptq para verificar y desempaquetar a BF16 y usar con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-docling-v2-2b-Tenstorrent-Tensix (esta exportación) | 2B | No disponible | 92,26% top-1 en WikiText-2 con bfp8; 69,70% con bfp4 | Apache-2.0 | Hugging Face, repo Xylolabs |
| ibm-granite/granite-docling-v2-2b (base) | 2B | No disponible | 95,8% contenido 1 − NED en DocLang | Apache-2.0 | Hugging Face, repo IBM |
| ibm-granite/granite-docling-v2-500m | 500M | No disponible | No disponible | Apache-2.0 | Hugging Face, repo IBM |
| Granite-Docling 258M (predecesor) | 258M | No disponible | 23,3% de distancia de edición (vs 4,2% del V2 2B) | Apache-2.0 | Hugging Face, repo IBM |
| SmolDocling-256M-preview (predecesor) | 256M | No disponible | No disponible | No disponible | Hugging Face, repo docling-project |

## Limitaciones y advertencias

- tensix-runner solo soporta texto en esta exportación: no procesa imágenes ni documentos, por lo que no se puede usar directamente para conversión de páginas.
- La pérdida de fidelidad en bfp4 es considerable en texto (top-1 del 69,70% frente al 93,44% en held-out); bfp8 es la opción recomendada si la precisión importa.
- Riesgo de alucinación en OCR/VLM: contenidos confusos o manuscritos pueden generar texto inventado, especialmente en tablas complejas y fórmulas.
- El contexto no está documentado para esta exportación; documentos de muchas páginas requieren despliegue por página.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Licencia Apache-2.0, compatible con uso comercial, pero la exportación mantiene las obligaciones de atribución y aviso del modelo base.
- Sesgos lingüísticos: aunque se declara multilingüe, la fuerza fuera del inglés se documenta solo de forma cualitativa y sin métricas por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-2b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Informe técnico: https://arxiv.org/abs/2611.37727
- Referencia sobre arquitectura: https://arxiv.org/abs/2305.03393
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Docling: https://github.com/docling-project/docling
- Modelo hermano de 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- SmolDocling-256M-preview: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
