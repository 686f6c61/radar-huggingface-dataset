# poiretclement/equimo

## Resumen

Equimo es un repositorio de artefactos de modelos preentrenados convertidos para su uso con el framework Equimo, desarrollado por Clément Poiret (usuario `poiretclement` en Hugging Face). No se trata de un modelo único, sino de una colección de checkpoints de distintas familias (visión, audio, tabular y lenguaje) adaptados al formato y a la API de Equimo, una herramienta de código abierto publicada en GitHub.

El repositorio agrupa once familias de modelos con licencias heterogéneas: AST (audio), ConvNeXt y ConvNeXt V2 (visión), DINOv2 y DINOv3 (visión autosupervisada), EUPE, LingBot-Vision, SAM 3.1 (segmentación), SigLIP 2 (visión-lenguaje), T0-alpha (lenguaje) y TabPFN-3 (datos tabulares). El tamaño del repositorio, 240,7 GB, refleja la acumulación de múltiples checkpoints en un único espacio.

Su relevancia es práctica: centraliza en un solo repositorio los pesos convertidos para que los usuarios de Equimo puedan descargarlos sin tener que realizar la conversión manualmente. Cada familia conserva su licencia original, por lo que el usuario debe verificar los términos upstream antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: transformers de visión (ConvNeXt, DINOv2/v3, SigLIP 2), audio (AST), segmentación (SAM 3.1), tabular (TabPFN-3) y lenguaje (T0-alpha) |
| Parametros totales | no disponible (depende de cada checkpoint; el repositorio agrupa 124 artefactos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (cada familia mantiene su licencia upstream: BSD 3-Clause, Apache 2.0, CC BY-NC 4.0, DINOv3 License, FAIR Noncommercial Research License v1, SAM License, TABPFN-3 License v1.0) |
| Formato de pesos | no disponible (artefactos convertidos para el framework Equimo) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: es un contenedor de conversiones. Cada familia incluida corresponde a una arquitectura distinta y a un proceso de entrenamiento distinto, documentado en su modelo upstream. Las familias de visión incluyen ConvNeXt (CNN moderno), ConvNeXt V2 (con masked autoencoder), DINOv2 y DINOv3 (autosupervisión con destilación), SigLIP 2 (contrastivo visión-lenguaje) y SAM 3.1 (segmentación promptable). En audio figura AST, un transformer con parches espectrograma. En tabular, TabPFN-3, un transformer prior-fitted para clasificación y regresión de tablas pequeñas. En lenguaje, T0-alpha, un encoder-decoder entrenado con multitarea prompt-based.

No se dispone de información sobre el proceso de conversión, el número de tokens de entrenamiento, la composición de los datasets ni si hubo fases de RLHF o DPO, ya que esos detalles pertenecen a cada modelo upstream y no se detallan en la model card. La innovación destacable es la unificación de formatos bajo el ecosistema Equimo, que permite cargar checkpoints de distintas modalidades con una API común.

## Capacidades

- Visión por computador: clasificación de imágenes y extracción de features con ConvNeXt, ConvNeXt V2, DINOv2, DINOv3 y LingBot-Vision.
- Segmentación de imágenes: SAM 3.1 permite segmentación promptable con cajas o puntos.
- Visión-lenguaje: SigLIP 2 ofrece representaciones conjuntas imagen-texto para búsqueda y clasificación zero-shot.
- Audio: AST realiza clasificación de eventos sonoros sobre espectrogramas (AudioSet).
- Datos tabulares: TabPFN-3 soporta clasificación y regresión sobre tablas pequeñas sin entrenamiento adicional (in-context learning).
- Lenguaje: T0-alpha permite tareas de generación y clasificación zero-shot mediante prompts multitarea.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Búsqueda multimodal de imágenes: usar SigLIP 2 para generar embeddings conjuntos de imagen y texto y construir un índice de búsqueda semántica sobre catálogos de producto.
- Segmentación en pipelines de anotación: SAM 3.1 permite generar máscaras a partir de puntos o cajas para acelerar el etiquetado de datasets de visión.
- Extracción de features para clasificación downstream: DINOv2 o DINOv3 como backbone congelado para entrenar clasificadores ligeros sobre dominios específicos.
- Clasificación de eventos acústicos: AST para monitorización de audio ambiental, detección de anomalías sonoras o etiquetado de archivos de audio.
- Predicción sobre datos tabulares: TabPFN-3 para prototipado rápido de modelos de scoring de crédito, churn o previsión de demanda sobre tablas de pocas filas.
- Tareas de lenguaje zero-shot: T0-alpha para clasificación de textos y generación controlada en entornos de investigación donde no se requiere un LLM conversacional.
- Prototipado con Equimo: cargar varios de estos checkpoints con la misma API para comparar modalidades en un mismo pipeline experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas propias; los resultados de referencia deben consultarse en las fichas upstream de cada familia (AST, ConvNeXt, DINOv2/v3, SigLIP 2, SAM 3.1, TabPFN-3, T0-alpha).

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del checkpoint concreto. Los modelos de visión pequeños (ConvNeXt atto, SigLIP 2 base) caben en GPUs consumer de 8-12 GB; los backbones grandes (DINOv3, SAM 3.1) pueden requerir 24 GB o más.
- GPU recomendadas: no disponible. Para inferencia de los checkpoints pequeños basta una RTX 3060/4070; para los grandes se recomienda A100 o H100.
- Cabe en GPU consumer: sí para las variantes pequeñas de ConvNeXt, DINOv2 y SigLIP 2; no confirmado para SAM 3.1 ni DINOv3 de mayor tamaño.
- Opciones de despliegue: el repositorio está pensado para el framework Equimo (https://github.com/clementpoiret/equimo). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Equimo (este repo) | Colección multimodal convertida | Variable por familia | no disponible | Mixta (por familia) | Hugging Face, 240,7 GB |
| Repositorios upstream individuales (p. ej. `facebook/dinov2`, `google/siglip2-base-patch16-256`) | Modelos originales | Variable | Variable | Las originales | Hugging Face |
| timm (PyTorch Image Models) | Colección de backbones de visión | Variable | no aplica | Apache 2.0 mayoritariamente | GitHub / PyPI |

La comparación directa no es posible porque Equimo no es un modelo, sino un agregador de conversiones. Frente a los repositorios upstream, la ventaja es la integración con el framework Equimo; la desventaja es que las licencias y versiones pueden quedar desactualizadas respecto al origen.

## Limitaciones y advertencias

- No es un modelo único: cualquier evaluación de rendimiento debe hacerse por familia y por checkpoint concreto.
- Licencias heterogéneas: varias familias (ConvNeXt V2, EUPE, DINOv3, SAM 3.1, TabPFN-3) tienen licencias no comerciales o con restricciones; el uso comercial requiere revisar cada término upstream.
- Riesgo de desactualización: la propia model card advierte de que las licencias upstream pueden evolucionar y las copias incluidas pueden quedar obsoletas.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas: al no ser un modelo generativo único, estas advertencias dependen de cada checkpoint.
- Compatibilidad limitada: los artefactos están convertidos para Equimo; no se garantiza su uso directo con otras herramientas.
- Tamaño del repositorio elevado (240,7 GB), lo que complica la descarga completa; se recomienda descargar solo los checkpoints necesarios.
- Cero descargas registradas en el momento de la consulta, lo que implica poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/poiretclement/equimo
- Framework Equimo (GitHub): https://github.com/clementpoiret/equimo
- Incidencias y pull requests: https://github.com/clementpoiret/equimo/issues
- AST model: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- ConvNeXt checkpoints: https://huggingface.co/timm/convnext_atto.d2_in1k
- ConvNeXt V2: https://github.com/facebookresearch/ConvNeXt-V2
- DINOv2: https://github.com/facebookresearch/dinov2
- DINOv3: https://github.com/facebookresearch/dinov3
- EUPE: https://github.com/facebookresearch/EUPE
- LingBot-Vision: https://huggingface.co/collections/robbyant/lingbot-vision
- SAM 3.1: https://github.com/facebookresearch/sam3
- SigLIP 2 model: https://huggingface.co/google/siglip2-base-patch16-256
- T0-alpha model: https://huggingface.co/theforecastingcompany/t0-alpha
- TabPFN-3 model: https://huggingface.co/Prior-Labs/tabpfn_3
