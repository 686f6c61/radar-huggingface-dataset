# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit

## Resumen
NemoChonk-Nano-95B-A7B-Preview-MLX-3bit es una cuantización a 3 bits en formato MLX del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por Xylolabs para ejecución en Apple Silicon. El modelo base es un Mixture-of-Experts (MoE) de 95,2B parámetros totales con 6,7B parámetros activos, desarrollado por Mistral AI en colaboración con NVIDIA (Nemotron Coalition). Esta versión cuantizada reduce el tamaño de los pesos a 48,16 GB, pensada para inferencia local en chips de Apple con memoria unificada.

La relevancia de esta ficha radica en que permite ejecutar un modelo de categoría frontera en hardware de Apple Silicon que normalmente requeriría una GPU de centro de datos (H100/H200). La cuantización 3-bit de Xylolabs preserva una alta fidelidad respecto al modelo nativo MXFP4 + BF16, con una divergencia KL media de 0,0374 y un 92,7% de acuerdo top-1. El modelo soporta entrada de texto e imagen con salida de texto, ventana de contexto de 1M tokens y esfuerzo de razonamiento configurable (low/high/max).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal (family mistral_large5) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 3-bit MLX (esta version); el modelo base usa MXFP4 |
| Idiomas soportados | ~50 idiomas (segun model card del base; lista detallada no disponible) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (MLX), repo de 48,2 GB |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal con arquitectura Mixture-of-Experts: 95,2B parámetros totales, de los cuales 6,7B están activos por token. Acepta entrada de texto e imagen y produce salida de texto. Utiliza el tokenizador n4-v6 con un vocabulario de aproximadamente 262k tokens. El modelo fue preentrenado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition; no se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación técnica destacable de esta publicación concreta es la cuantización 3-bit optimizada por Xylolabs para MLX: los pesos se almacenan en safetensors en un repositorio de 48,2 GB y se cargan mediante un loader Metal incluido en el propio repositorio (`mlx_mistral_large5`). Según la tabla de precisión publicada, esta versión 3-bit logra un KL medio de 0,0374 frente a MXFP4 + BF16 nativos, con un 92,7% de acuerdo top-1, lo que la sitúa entre la versión 2-bit (48,2 GB menos, KL 0,2322, 81,5% top-1) y la 4-bit (98,4% top-1, KL 0,0018).

## Capacidades
- Generación de texto y razonamiento de categoría frontera con solo 6,7B parámetros activos.
- Entrada multimodal: texto e imagen; salida de texto.
- Esfuerzo de razonamiento configurable por petición: low, high (por defecto), max.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agénticas extendidas.
- Soporte multilingüe (~50 idiomas según la model card del base).
- Casos de chat, copilotos, generación de código, resumen y traducción.
- Flujos agénticos y multi-paso aprovechando el contexto largo.
- Integración con MLX en Apple Silicon mediante Metal y el loader incluido.
- No se dispone de confirmación específica sobre tool calling/function calling en la información disponible.

## Casos de uso
- Asistente de chat local en Apple Silicon: ejecución de un modelo MoE de 95,2B (6,7B activos) con pesos 3-bit de 48,16 GB, adecuado para usuarios con Mac Studio o MacBook Pro de memoria unificada amplia que quieren un modelo frontera sin depender de la nube.
- Procesamiento de documentos muy largos: con 1M tokens de contexto, el modelo puede resumir, extraer información y responder preguntas sobre contratos, informes técnicos o libros completos sin trocear manualmente.
- Copilotos de código en local: generación y explicación de código en un entorno de desarrollo sobre macOS sin exponer código a servicios externos.
- Flujos agénticos multi-paso: sesiones largas con acumulación de contexto y razonamiento configurable en nivel max para tareas complejas.
- Análisis de documentos con imagen: entrada image-text-to-text permite procesar capturas, diagramas o páginas escaneadas y producir texto.
- Traducción multilingüe (~50 idiomas): traducción de contenido de usuario, documentación o interfaces en un pipeline local.
- Investigación y prototipado: puesta en marcha sin GPU de centro de datos; el modelo base es de categoría frontera, apto para experimentación y ajuste local.

## Benchmarks y rendimiento
Se publican métricas de calidad de la cuantización frente al modelo nativo MXFP4 + BF16 (KL y acuerdo top-1 en WikiText-2, Mistral v15 chat y prosa reservada):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Xylolabs MLX 2-bit | 32,48 GB | 0,2327 | 0,1762 | 0,2875 | 0,2322 | 81,5% |
| Xylolabs MLX 3-bit | 48,16 GB | 0,0352 | 0,0253 | 0,0518 | 0,0374 | 92,7% |
| Xylolabs MLX 4-bit | 56,62 GB | 0,0017 | 0,0013 | 0,0025 | 0,0018 | 98,4% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- Inferencia con esta versión 3-bit: pesos de 48,16 GB; se necesita una Mac con al menos ~64 GB de memoria unificada para cargar los pesos, con margen adicional para KV-cache y contexto activo (la ventana de 1M tokens exige más memoria según uso).
- El modelo base está pensado para 1x H100 o 1x H200 (FP8); esta cuantización MLX está orientada a Apple Silicon, no a CUDA.
- No cabe en GPUs de consumo estándar de 24 GB (RTX 4090) por tamaño de pesos.
- Despliegue: MLX con el loader Metal incluido (`mlx_mistral_large5`) y el tokenizador Mistral `tekken.json`; requieren `mlx`, `mistral-common` y `huggingface-hub`.
- Opciones CUDA o GGUF (vLLM, llama.cpp, Ollama, TGI) no están contempladas en esta publicación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-3bit | 95,2B totales / 6,7B activos | 1M tokens | 3-bit MLX | safetensors | Mistral 5 Ecosystem Open-Weight |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | 1M tokens | MXFP4 | no disponible | Mistral 5 Ecosystem Open-Weight |
| Xylolabs MLX 2-bit (misma familia) | 95,2B totales / 6,7B activos | 1M tokens | 2-bit MLX | safetensors | Mistral 5 Ecosystem Open-Weight |
| Xylolabs MLX 4-bit (misma familia) | 95,2B totales / 6,7B activos | 1M tokens | 4-bit MLX | safetensors | Mistral 5 Ecosystem Open-Weight |

No se dispone de modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias
- La cuantización a 3 bits introduce pérdida de fidelidad: KL medio de 0,0374 y acuerdo top-1 del 92,7% frente al modelo nativo; para tareas sensibles puede ser preferible la versión 4-bit.
- No está diseñado para diagnóstico médico, asesoramiento legal u otras decisiones de alto riesgo sin revisión humana.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso comercial que deben revisarse antes de producción (consultar LICENSE.md).
- Modelo etiquetado como "Preview": puede sufrir cambios o retiradas.
- Riesgo de alucinación inherente a modelos de lenguaje de categoría frontera, no cuantificado en la información disponible.
- Contexto de 1M tokens disponible, pero el coste de memoria KV-cache puede limitar su uso práctico en Mac con memoria justa.
- Las capacidades de tool calling/agentes no están confirmadas de forma explícita en la información disponible.
- Idiomas soportados "no disponibles" a nivel de esta publicación; la cifra de ~50 proviene de la model card del base y no está verificada aquí.
- La lista de benchmarks estándar no está publicada; el rendimiento solo se valida por métricas de cuantización.

## Enlaces
- Hugging Face (esta versión): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Versión 2-bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Versión 4-bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-nano-95b-a7b-preview-mlx-3bit/
- MLX (ml-explore): https://github.com/ml-explore/mlx
- Repositorio Xylolabs (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Detalles de benchmarks: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit/blob/main/BENCHMARKS.md
