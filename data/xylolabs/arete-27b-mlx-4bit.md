# Xylolabs/Arete-27B-MLX-4bit

## Resumen

Arete-27B-MLX-4bit es una cuantización en 4 bits para Apple Silicon, distribuida en formato MLX, del modelo NousResearch/Arete-27B. La publica Xylolabs, que aporta su propio pipeline de cuantización con precisión mixta (4/6/8 bits), y está pensada para ejecutarse en macOS mediante la librería mlx-lm sobre memoria unificada de chips Apple M.

El modelo resuelve el problema de ejecutar localmente un modelo de 27 000 millones de parámetros (etiquetado como familia qwen3_5) en portátiles y sobremesas Mac con 24-64 GB de memoria unificada. Con el repo en 15,5 GB, entra en un MacBook Pro o Mac mini de 24 GB para contextos de hasta 8K y en configuraciones de 36 GB o más para ventanas de 32K.

Es relevante porque incluye métricas de fidelidad frente a la referencia BF16 (divergencia KL media y acuerdo top-1 en WikiText-2 y texto held-out) y viene acompañado de una versión de 8 bits (28,58 GB) para escenarios que exigen mayor precisión. Su licencia Apache 2.0 facilita el uso comercial y la modificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, según los tags del repo) |
| Parámetros totales | 27B (según el nombre del modelo base; recuento de parámetros no verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 32K según memoria unificada (8K con 24 GB, 32K con 36 GB o más) |
| Tipos de cuantización | 4-bit MLX con precisión mixta 4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base. Los metadatos lo asocian a la familia `qwen3_5` y a NousResearch/Arete-27B (commit `108f0afb`), con relación `quantized` respecto al modelo base. No se especifican número de tokens de entrenamiento, composición del dataset ni técnicas de alineamiento (RLHF, DPO), por lo que esos datos deben consultarse en la ficha original de NousResearch/Arete-27B.

La innovación técnica de esta publicación reside en la cuantización: Xylolabs aplica un esquema de precisión mixta de 4, 6 y 8 bits con grupos de cuantización affine de tamaño 64, manteniendo normas, escalas y sesgos en BF16. El ajuste se realiza con un método que la model card etiqueta como OBS (optimal brain surgery). Frente a la referencia BF16, la versión de 4 bits obtiene una KL media de 0,01964 y un acuerdo top-1 del 93,39 % en WikiText-2, y 0,03444 / 93,48 % en texto held-out.

## Capacidades

- Generación de texto y conversación multi-turno (`text-generation`, `conversational`).
- Ejecución local en Apple Silicon mediante `mlx-lm`, con integración limpia con agentes de código vía prompt de inicio rápido.
- Modelo base de 27B con ventana de hasta 32K tokens según memoria disponible, adecuado para razonamiento y contexto largo.
- Capacidad de tool calling y razonamiento multi-paso: no documentada explícitamente en la model card; debe verificarse en la ficha de NousResearch/Arete-27B.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Asistente de programación local en MacBook Pro: con 36-64 GB de memoria unificada y 32K de contexto, el modelo puede mantener conversaciones de agente con contexto de repositorio e historial largo sin salir del portátil.
- Procesamiento de documentos extensos en local: análisis y resumen de contratos, informes técnicos o papers de hasta ~30K tokens en un Mac Studio o Mac mini de 48-64 GB.
- Notebooks de investigación con privacidad estricta: el modelo no requiere conexión a red ni envío de datos a terceros, lo que encaja con entornos con datos sensibles (clínica, jurídica o financiera) en un Mac Studio.
- Generación de texto y borradores en automatización editorial: pipelines que generan variantes, correcciones o reformulaciones en lote usando `mlx_lm.generate` por CLI.
- Prototipos de agentes conversacionales en entornos de desarrollo macOS: dado que la model card incluye un "Slowstart for humans" y un prompt específico para agentes, encaja como backend de agentes locales (scripts de shell, integración con editores).
- Evaluación comparativa de cuantizaciones: al incluir 4-bit y 8-bit con métricas KL y top-1 frente a BF16, sirve para estudios internos sobre el compromiso precisión/memoria en MLX.
- Despliegue educativo en aula o laboratorio: su tamaño (15,5 GB) y la licencia Apache 2.0 permiten distribuir el modelo entre estudiantes con Macs de 32 GB o más.

## Benchmarks y rendimiento

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit (esta ficha) | 15,49 GB | 0,01964 | 93,39 % | 0,03444 | 93,48 % |
| MLX 8-bit (Xylolabs) | 28,58 GB | 0,00110 | 98,30 % | 0,00138 | 98,72 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores comparan la cuantización frente a la referencia BF16 del modelo base, no frente a otros modelos.

## Requisitos de hardware

- VRAM/unified memory: el repo ocupa 15,5 GB. La model card recomienda 24 GB para 8K de contexto y 36 GB o más para 32K.
- GPU recomendadas para este formato: no aplica, la cuantización MLX está diseñada para Apple Silicon (M-series). No se ha probado sobre GPU NVIDIA en esta distribución.
- ¿Cabe en GPU consumer? Sí en Mac con chips Apple: MacBook Pro / Mac mini de 24 GB (contexto 8K), 36 GB, 48 GB, 64 GB, Mac Studio de 128 GB y Mac Studio Ultra de 256 GB (hasta 32K). En NVIDIA no está soportado por la librería `mlx`.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y uso programático), integración con agentes vía prompt de inicio rápido. No disponible para vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad vs. BF16 | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Arete-27B-MLX-4bit | 27B | 8K-32K según RAM | KL 0,0196 / 93,4 % top-1 (WikiText-2) | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Arete-27B-MLX-8bit | 27B | 32K | KL 0,0011 / 98,3 % top-1 (WikiText-2) | Apache 2.0 | Apple Silicon (MLX) |
| NousResearch/Arete-27B (BF16) | 27B | No disponible | Referencia | Apache 2.0 | GPU / CPU genéricos |

No se dispone de datos sobre otras cuantizaciones 4-bit de la misma familia (GGUF q4, AWQ, GPTQ) en la información proporcionada, por lo que la comparativa se limita a las tres variantes documentadas.

## Limitaciones y advertencias

- Es una cuantización 4-bit: introduce degradación medible (KL 0,0196 en WikiText-2 frente a 0,0011 en la versión 8-bit). Se recomienda la 8-bit si la precisión es crítica.
- La cuantización es específica para Apple Silicon y la librería `mlx`. No es directamente portable a vLLM, llama.cpp ni otras plataformas.
- Idiomas soportados no documentados; no asumir cobertura multilingüe.
- Riesgo de alucinación inherente a un modelo de 27B generativo; no se aportan tasas específicas.
- Sesgos: no documentados. El modelo base (NousResearch/Arete-27B) condiciona el comportamiento; su model card debe revisarse.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y reconocimiento de cambios. Sin embargo, la model card no explicita cláusulas adicionales; conviene verificar el modelo base.
- El tamaño de repo (15,5 GB) y los ficheros safetensors requieren descarga íntegra y suficiente espacio libre en disco.
- Las métricas publicadas son de fidelidad frente al modelo base, no de calidad de tarea (no hay resultados de MMLU, código, matemáticas), por lo que no sirven para comparar frente a otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-MLX-4bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Versión 8-bit: https://huggingface.co/Xylolabs/Arete-27B-MLX-8bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/arete-27b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Listado completo de benchmarks: https://huggingface.co/Xylolabs/Arete-27B-MLX-4bit/blob/main/BENCHMARKS.md
