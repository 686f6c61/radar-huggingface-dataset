# paopao-ai/Ling-3.3-flash

## Resumen
Ling-3.3-flash es un modelo multimodal nativo de mezcla de expertos (MoE) desarrollado por paopao-ai (publicado originalmente en el ecosistema InclusionAI de Ant Group). Combina texto, imagen y vídeo en una ventana de contexto de hasta 1 millón de tokens, con 560.000 millones de parámetros totales de los que se activan 25.000 millones por token. Está diseñado para razonamiento científico, compresión de documentos profesionales y automatización de flujos de trabajo complejos con agentes.

Frente a Ling-3.2-flash (mismo escalón de parámetros), la versión 3.3-flash eleva su puntuación en el Artificial Analysis Intelligence Index v5.1.1 de 30 a 41, reduce la tasa de alucinación en AA-Omniscience un 40 % (de 34,7 % a 20,8 %) y mejora su comportamiento en Terminal-Bench-Science, HLE Diamond y AutomationBench-AA. Su licencia MIT y su formato nativo fp8 lo hacen especialmente atractivo para despliegues autogestionados dentro de infraestructura propia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (63 capas KDA + 9 capas CSA, ratio 7:1; 4 capas densas; 72 capas Transformer) |
| Parametros totales | 560B (metadatos Hub: 564.465.283.888) |
| Parametros activos | 25B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | fp8 nativo; datatype del repo en fp8 (otras cuantizaciones no disponibles) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, requiere trust-remote-code) |

Otros parámetros estructurales: 512 expertos enrutados + 1 compartido, 8 expertos activos, 32 cabezas de indexador (compresión 4, top-k 2048), 64 cabezas de atención, hidden size 4096,intermedio de experto 1280, intermedio denso 10240, vocabulario 157 184.

## Arquitectura y entrenamiento
Ling-3.3-flash emplea una arquitectura híbrida lineal MoE (`bailing_moe_v3_vl`): 72 capas Transformer de las que 63 son KDA (atención lineal) y 9 son CSA (atención comprimida por espárso), en ratio 7:1, más 4 capas densas. El bloque MoE combina 512 expertos enrutados con 1 experto compartido y 8 expertos activados por token, lo que permite mantener 25B parámetros activos sobre un total de 560B. El componente de indexación (32 cabezas, ratio de compresión 4, top-k 2048) gestiona la atención sobre contextos muy largos (hasta 1M tokens) con coste subcuadrático.

El modelo es multimodal nativo: procesa texto, imágenes y vídeo en un único codificador, con `pipeline_tag = image-text-to-text`. No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon etapas de RLHF, DPO u otros métodos de alineamiento. Tampoco se documenta si es un modelo base o fine-tuneado, ni los detalles del preentrenamiento.

## Capacidades
- Generación de texto y razonamiento científico y matemático de alta intensidad (Terminal-Bench-Science 0.1: 39,0 %; HLE Diamond: 37,1).
- Comprensión y automatización de documentos profesionales (GDP.pdf: 38,0 % de tareas completas; OfficeQAPro v2 con PDFs renderizados como imagen).
- Razonamiento visual y comprensión de imagen y vídeo (pipeline `image-text-to-text`).
- Uso de herramientas y función llamada (`--tool-call-parser auto` en SGLang) y ejecución de agentes multi-paso (AutomationBench-AA: 78,7).
- Automatización de ingeniería de software y pruebas con agentes (SWE-Marathon v1.2, FrontierSWE v2, ProgramBench evaluados con Claude Code).
- Capacidades multilingües limitadas a inglés y chino (no hay datos para otros idiomas).
- Modo de razonamiento con etiquetas think y soporte de decodificación especulativa DSpark.
- Navegación web mediante agente (BrowseComp, búsqueda Perplexity Search API, compresión de contexto a 200k tokens).

## Casos de uso
- Atención al cliente técnica multilingüe en inglés y chino: la ventana de 1M tokens permite mantener sesiones largas con historial completo y documentos de producto adjuntos sin pérdida de contexto.
- Automatización de flujos con agentes: el techo alto de AutomationBench-AA (78,7) y el soporte de tool calling hacen viable encadenar APIs, bases de datos y acciones en varios pasos.
- Procesamiento de documentos profesionales y regulatorios: lectura de PDFs renderizados como imagen (como en OfficeQAPro v2) y extracción de datos estructurados, adecuado por la puntuación en GDP.pdf.
- Asistente de ingeniería de software: resolución de incidencias y generación de pruebas y código dentro de un flujo tipo Claude Code, con ProgramBench y SWE-Marathon como referencia de desempeño.
- Análisis de vídeo e imagen para vigilancia industrial o revisión de contenido: el soporte nativo de vídeo evita pipelines externos de captioning.
- Investigación científica asistida: Terminal-Bench-Science (39 %) y HLE Diamond (37,1) lo posicionan para resúmenes de literatura y ejecución de experimentos simples en entornos terminal.
- Motores de búsqueda y respuesta con navegación web: integración con un agente de búsqueda (BrowseComp) para tareas de búsqueda profunda y verificación de hechos.

## Benchmarks y rendimiento

| Benchmark | Ling-3.3-flash | Ling-3.2-flash |
|---|---|---|
| Artificial Analysis Intelligence Index v5.1.1 | 41 | 30 |
| Terminal-Bench-Science 0.1 | 39,0 % | 19,1 % |
| HLE Diamond | 37,1 | 18,5 |
| AutomationBench-AA | 78,7 | 64,4 |
| GDP.pdf (tareas completas) | 38,0 % | 24,8 % |
| AA-Omniscience (precisión) | 34,0 % | 31,8 % |
| AA-Omniscience (alucinación) | 20,8 % | 34,7 % |

No se han publicado en la información proporcionada resultados para MMLU, HumanEval, GSM8K ni otros benchmarks clásicos. La evaluación se ha realizado en su mayoría con Claude Code para los benchmarks de agentes; el detalle de los prompts, semillas y protocolo no se incluye en la ficha.

## Requisitos de hardware
- VRAM estimada (fp8, pesos completos ~566 GB): no cabe en una sola GPU; requiere al menos 8× 141 GB (H200 / B200) o 4× GB300 con TP4 según la matriz de SGLang.
- GPU recomendadas: 8× H200 o 8× B200 (TP8), o 4× GB300 (TP4) con decodificación especulativa DSpark; HiCache L2/L3 y PD disaggregation como opciones avanzadas de despliegue.
- Consumer GPU: no cabe en RTX 4090 ni en ninguna GPU de consumo actual; se requiere un nodo multi-GPU de centro de datos o servidor con interconexión de alta banda.
- Opciones de despliegue: SGLang (imagen `lmsysorg/sglang:ling-3.3-flash`) con `--trust-remote-code`, `--reasoning-parser auto` y `--tool-call-parser auto`; no se documenta soporte de vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.3-flash | 560B totales / 25B activos | 1M | MIT | Hugging Face + ModelScope |
| Ling-3.2-flash | mismo escalón (~560B) | no especificado | MIT | Hugging Face + ModelScope |
| Alternativas de 500B+ MoE | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría (DeepSeek-V3, Qwen3-MoE, Kimi K2, etc.). La única comparación documentada es frente a Ling-3.2-flash, que comparte arquitectura y licencia y queda claramente por detrás en todos los índices publicados.

## Limitaciones y advertencias
- Solo inglés y chino están declarados; el rendimiento en castellano u otros idiomas no está validado.
- Riesgo de alucinación: 20,8 % en AA-Omniscience; aunque ha bajado un 40 %, sigue siendo un caveat importante para dominios de alta factualidad (legal, sanitario, financiero).
- Licencia MIT: permite uso comercial y modificación, pero el repo incluye `custom_code` y exige `trust-remote-code`; conviene auditar el código remoto antes de desplegarlo en producción.
- Evaluaciones dependientes de Claude Code y de entornos concretos (BrowseComp con lista de bloqueo ampliada y búsqueda Perplexity): los números pueden no trasladarse a otros agentes o setups.
- Repo de ~567 GB en fp8, lo que implica requisitos de almacenamiento, ancho de banda y coste de servicio muy altos para un solo despliegue.
- No se documentan sesgos específicos; al ser un modelo entrenado principalmente en inglés y chino, es esperable un sesgo de dominio y un peor comportamiento en culturas o idiomas fuera de ese eje, pero no hay datos cuantitativos.
- Para tareas de contexto corto, el coste de un 560B activando 25B puede resultar innecesariamente alto frente a modelos más pequeños y también MIT.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/paopao-ai/Ling-3.3-flash
- Modelo en ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Ling-3.2-flash (modelo de referencia): https://huggingface.co/inclusionAI/Ling-3.2-flash
- Cookbook de SGLang para Ling-3.3-flash: https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.3-flash
- Imagen Docker SGLang: `lmsysorg/sglang:ling-3.3-flash`
- Paper o blog técnico: no disponible en la información proporcionada.
