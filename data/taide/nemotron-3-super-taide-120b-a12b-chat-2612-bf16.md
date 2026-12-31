# taide/Nemotron-3-Super-TAIDE-120B-A12B-Chat-2612-BF16

## Resumen

Nemotron-3-Super-TAIDE-120B-A12B-Chat-2612-BF16 es un ajuste fino conversacional (chat) del modelo base NVIDIA-Nemotron-3-Super-120B-A12B-Base-BF16, publicado por TAIDE (Taiwan AI Development Initiatives, el consorcio taiwanes de IA en open source). NVIDIA desarrolla el modelo original; TAIDE realiza el post-entrenamiento y la adaptacion lingüística para su ecosistema de idiomas.

El modelo resuelve el problema de disponer de un LLM conversacional de gran escala con arquitectura de mezcla de expertos (MoE) y coste de inferencia reducido, al activar solo una fraccion de sus parametros por token. Segun los metadatos del Hub, cuenta con 120.719.039.488 parametros totales y el sufijo "A12B" indica unos 12.000 millones de parametros activos por token, lo que lo situa en la categoria de modelos de 120B con coste de inferencia comparable a uno de 12B.

Es relevante en este momento porque combina la arquitectura Nemotron H de NVIDIA con un proceso de post-entrenamiento conversacional llevado a cabo por TAIDE, e incluye mejoras especificas para el idioma chino tradicional y el contexto taiwanes. El repositorio ocupa 241,5 GB y se distribuye bajo una licencia propia de TAIDE con acceso restringido (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (MoE híbrida, `nemotron_h`, con `custom_code`) |
| Parametros totales | 120.719.039.488 (~120,7B) |
| Parametros activos | ~12B (inferido del sufijo "A12B" del nombre; no disponible en metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (modelo publicado en BF16); no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | no disponible en los metadatos (TAIDE orienta el ajuste al chino tradicional y al contexto taiwanes) |
| Licencia | nemotron-version-taide-models-license-agreement (acceso restringido, gated) |
| Formato de pesos | safetensors (BF16, con codigo personalizado `custom_code`) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-Base-BF16`, de la familia Nemotron 3 de NVIDIA. La arquitectura declarada en los tags es `nemotron_h`, una variante hibrida de mezcla de expertos con codigo de modelado personalizado (`custom_code`), lo que exige confiar en el codigo remoto al cargarlo. El sufijo "A12B" del nombre indica una activacion de aproximadamente 12B parametros por token sobre un total de 120,7B, es decir, un ratio de activacion en torno al 10 %, tipico de diseños MoE.

El ajuste fino conversacional fue llevado a cabo por TAIDE (Taiwan AI Development Initiatives) a partir del modelo base de NVIDIA, tal como indica el campo `base_model`. El nombre incluye el sufijo "2612", que corresponde a la fecha de publicacion en el Hub (31 de diciembre de 2026). No se han publicado en la informacion disponible los datos concretos de entrenamiento: numero de tokens, composicion del dataset, si se empleo RLHF, DPO u otros metodos de preferencia, ni el procedimiento exacto de alineacion conversacional. Los tags incluyen dos referencias a arXiv (`arxiv:2503.01996` y `arxiv:2305.13860`), que corresponden a los articulos tecnicos asociados.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento, generacion de codigo y matematicas: capacidades esperables en un modelo Nemotron 3 de 120B, no documentadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: los idiomas soportados no estan disponibles en los metadatos; TAIDE esta orientado al chino tradicional y al contexto taiwanes.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.

## Casos de uso

- **Atencion al cliente en chino tradicional:** el modelo esta ajustado por TAIDE para conversaciones en el contexto taiwanes, por lo que sirve para agentes de soporte en ese idioma con estilo y terminologia local. Requiere desplegarse en infraestructura capaz de alojar los 120,7B parametros en BF16 o cuantizarlos.
- **Chatbot de empresa para Taiwan y area sinofona:** el ajuste conversacional del consorcio TAIDE lo hace adecuado para asistentes internos con necesidades de confidencialidad y adaptacion local, util en administraciones y empresas taiwanesas.
- **Generacion de codigo asistida:** clasificado como `text-generation` en modelos de 120B con activacion MoE de ~12B; se usaria en entornos con presupuesto de VRAM elevado y por lotes, integrado en asistentes de IDE o pipelines de revision.
- **Razonamiento multi-paso como backend de agentes:** el ratio de activacion reducido abarata la ejecucion de cadenas largas de llamadas a un modelo de gran capacidad, interesante para orquestadores de agentes que requieran calidad de 120B a coste de 12B.
- **Analisis y resumen de documentos largos:** si bien la ventana de contexto no esta publicada, el uso tipico en este tamano es el procesamiento de documentos extensos; debe validarse el limite real antes de produccion.
- **Evaluacion comparativa interna (benchmarking):** util como referencia de modelo TAIDE frente a Nemotron original de NVIDIA para medir el efecto del post-entrenamiento en tareas en chino tradicional.
- **Investigacion en calibracion y cuantizacion de MoE:** el modelo permite estudiar tecnicas de cuantizacion sobre una arquitectura MoE hibrida de 120B, aunque el repo solo publica BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM para inferencia en BF16:** alrededor de 242 GB solo para pesos (120,7B x 2 bytes), mas memoria para KV cache y overhead. Se necesita al menos un nodo con 8x H100 80GB o 4x A100 80GB con tensor parallelism en la practica.
- **Cuantizacion:** no se han publicado pesos cuantizados oficiales; en caso de cuantizar a 8 bits se estima ~120 GB de VRAM, y a 4 bits ~60-70 GB, aunque siempre con impacto en calidad y compatibilidad con `custom_code`.
- **GPUs recomendadas:** H100, H200, A100 80GB y B200 para inferencia en BF16; en RTX 4090 (24GB) o consumer GPUs no cabe en BF16 ni 8 bits, y 4 bits exigiria offloading.
- **Opciones de despliegue:** vLLM y TGI como mas habituales para modelos MoE grandes con tensor parallelism; llama.cpp/Ollama solo viables tras cuantizacion comunitaria y con limitaciones por `custom_code`. `transformers` con `trust_remote_code=True`.
- **Latencia y throughput:** no disponibles; en un 120B MoE con ~12B activos el throughput puede acercarse a modelos densos de 12B en GPUs suficientes, pero no existe medicion oficial en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| Nemotron-3-Super-TAIDE-120B-A12B-Chat | 120,7B totales, ~12B activos | no disponible | Licencia TAIDE Nemotron (restringida) | Gated |
| NVIDIA Nemotron-3-Super-120B-A12B-Base | 120,7B totales, ~12B activos | no disponible | Licencia NVIDIA Nemotron | Segun repositorio de NVIDIA |
| Modelos MoE comparables (ej. Mixtral 8x22B, Qwen3-235B-A22B) | 141B / 235B totales, 39B / 22B activos | 64K / 128K tipicos | Apache 2.0 / propia | Abiertos |

Los datos de definicion concreta para los modelos similares no estan incluidos en la informacion proporcionada; la tabla ofrece referencias tipicas de categoria y debe contrastarse antes de tomar decisiones.

## Limitaciones y advertencias

- **Acceso restringido:** el repositorio es gated; es necesario aceptar la licencia `nemotron-version-taide-models-license-agreement` en Hugging Face antes de descargar.
- **Licencia no estandar:** no es Apache 2.0 ni MIT; los terminos de uso comercial, redistribucion y modificaciones deben revisarse en el acuerdo de licencia, especialmente en contexto empresarial.
- **Datos incompletos:** no se han publicado contexto de ventana, idiomas oficiales, datos de entrenamiento ni benchmarks; esto complica la evaluacion precisa del modelo.
- **Codigo personalizado:** la arquitectura `nemotron_h` requiere `trust_remote_code=True`, lo que implica ejecutar codigo no auditado y complica la portabilidad entre motores de inferencia.
- **Riesgo de alucinacion y sesgos:** no hay evaluacion publicada en la informacion proporcionada; se asume el riesgo habitual de los LLM de gran escala. El ajuste al contexto taiwanes puede introducir sesgos hacia referencias locales.
- **Coste de despliegue elevado:** requiere infraestructura de multiples GPUs para BF16; la ausencia de pesos cuantizados oficiales dificulta despliegues con recursos limitados.
- **Idioma:** no se confirma a partir de los metadatos que el modelo mantenga todas las capacidades multilingues del modelo base de NVIDIA tras el ajuste por TAIDE.
- **Recencia:** el modelo se publico el 31 de diciembre de 2026; no hay historial de uso ni reportes de la comunidad (0 descargas, 0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/taide/Nemotron-3-Super-TAIDE-120B-A12B-Chat-2612-BF16
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-Base-BF16
- Paper asociado 1: https://arxiv.org/abs/2503.01996
- Paper asociado 2: https://arxiv.org/abs/2305.13860
- Web TAIDE: no disponible en la informacion proporcionada
