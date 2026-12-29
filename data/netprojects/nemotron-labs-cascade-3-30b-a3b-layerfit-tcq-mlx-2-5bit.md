# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit es una cuantización de 2,5 bits en formato MLX del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, publicada por NetProjects para Macs con Apple Silicon. El modelo original es un transformer de mezcla de expertos (MoE) de 30.000 millones de parámetros, con unos 3.000 millones activos por token, diseñado para programación agéntica, uso de herramientas y razonamiento, con una ventana de contexto de 1 millón de tokens.

La relevancia de esta build reside en reducir el peso descargable a 11,4 GB mediante cuantización TCQ (trellis-coded quantization), que codifica los pesos de cada experto de forma conjunta a lo largo de una retícula en lugar de elemento a elemento. Según el autor, esa compresión mantiene una mayor fidelidad respecto a los pesos BF16 originales que la build LayerFit convencional de 2,5 bits (13,4 GB), y viene acompañada de un decodificador incluir en el repositorio (`cascade_trellis.py`) que se carga con `--trust-remote-code`.

La build está pensada exclusivamente para el ecosistema MLX bajo Apple Silicon (mlx-lm y oMLX); no funciona en tarjetas NVIDIA o AMD ni en Ollama, llama.cpp o LM Studio, para los que el autor publica una versión GGUF separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) híbrido con capas Mamba (tipo `nemotron_h`) |
| Parametros totales | 30B (modelo base, según nomenclatura 30B-A3B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Expertos: ~2,4 bits por peso con TCQ (trellis) sobre formato STQ; capas de atención, Mamba, expertos compartidos, embeddings y capa de salida: 8 bits; routers y normalizaciones: BF16 |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | Safetensors MLX (requiere `--trust-remote-code` para cargar `cascade_trellis.py`) |

## Arquitectura y entrenamiento

El modelo base Cascade 3 es una mezcla de expertos con 128 expertos en cada una de sus 23 capas de expertos. El autor de esta build indica que está construida a partir de la revisión `69f8b672` de los pesos de NVIDIA. La cuantización LayerFit TCQ agrupa los pesos de cada experto a lo largo de una retícula (trellis) a ~2,4 bits por peso, usando como calibración el texto que realmente se enruta a ese experto. El decodificador desempaqueta los expertos necesarios dentro de la multiplicación en la GPU; en Macs M5 se apoyan en las unidades matriciales de la GPU y existe una segunda ruta para el resto de Macs.

Los detalles de la receta se recogen en `layerfit-recipe.json`. El formato STQ y la herramienta de redondeo provienen del proyecto Sushi (MIT). La build incluye un changelog que refleja la actualización del tokenizador (24 de diciembre de 2026) para seguir la corrección de NVIDIA (commit `39e6b2a`), según la cual los prompts ya no reciben un `<s>` automático al inicio. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" activado por defecto; la respuesta comienza con razonamiento que termina en una etiqueta think (`</think>`).
- Programación y escritura de código (el autor menciona validaciones con prompts de texto, código, matemáticas y tool calling).
- Uso de herramientas (*tool calling*) verificado: el servidor compatible con OpenAI de mlx-lm expone soporte de tool calls.
- Razonamiento agéntico y multi-paso, alineado con el propósito declarado por NVIDIA (agentic coding, tool use, reasoning).
- Matemáticas: rendimiento evaluado con GSM8K (187/200 en la build publicada).
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de respuesta directa: `enable_thinking=False` en `apply_chat_template`.
- Ventana de contexto de 1M tokens, adecuada para documentos extensos.

## Casos de uso

- Asistente de programación local en macOS: el modelo escribe código y puede integrarse en flujos de trabajo de edición con tool calling a través del servidor compatible con OpenAI que ofrece `mlx_lm.server`, sin dependencias de nube y con los datos en la máquina.
- Agente autónomo de varias etapas: con 1M tokens de contexto y capacidades de tool calling, puede encadenar llamadas a herramientas y mantener el estado de tareas largas en un portátil Apple Silicon.
- Análisis de documentación técnica extensa: la ventana de 1M tokens permite procesar manuales o bases de código completas; el autor reporta soporte evaluado sobre documentos técnicos con KL 0,114 frente a los pesos originales.
- Razonamiento matemático asistido: la build mantiene 187/200 aciertos en GSM8K, por lo que es utilizable para problemas aritméticos paso a paso con razonamiento extendido.
- Despliegue en investigación sobre MLX: sirve como base para experimentar con cuantización TCQ, decodificación especulativa y comparativas de fidelidad frente a BF16 en entornos de laboratorio con Apple Silicon.
- Prototipado de servicios de chat en local: el servidor OpenAI-compatible permite exponer el modelo en `localhost:8000` para pruebas de aplicaciones conversacionales sin GPU dedicada.
- Evaluación de infraestructura agéntica: útil para validar ideas de agentes antes de migrar a despliegues en centros de datos con versiones GGUF o BF16.

## Benchmarks y rendimiento

Datos del autor comparando esta build con otras cuantizaciones del mismo modelo, medidos en un MacBook Pro M5 Max de 128 GB entre el 19 y el 21 de diciembre de 2026 frente a los pesos BF16 de NVIDIA ejecutados en MLX:

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K (50 preguntas) |
|---|---|---|---|---|---|---|
| 3-bit LayerFit | 15,2 GB | 95,2% | 88,9% | 0,026 | 0,083 | 47/50 |
| 2,5-bit LayerFit | 13,4 GB | 93,7% | 85,8% | 0,046 | 0,142 | 47/50 |
| **2,5-bit LayerFit TCQ (esta build)** | 11,4 GB | 94,1% | 86,8% | 0,036 | 0,114 | 47/50 |
| 2-bit LayerFit | 11,5 GB | 91,2% | 81,9% | 0,090 | 0,221 | 47/50 |
| 1,75-bit LayerFit TCQ | 9,1 GB | 91,8% | 82,4% | 0,073 | 0,208 | 47/50 |

En 200 preguntas de GSM8K, esta build responde correctamente 187. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) del modelo base en la información proporcionada.

Rendimiento medido en MacBook Pro M5 Max (128 GB): aproximadamente 140 tokens por segundo escribiendo y aproximadamente 3.500 tokens por segundo leyendo un prompt de 4.096 tokens.

## Requisitos de hardware

- Plataforma: únicamente Macs con Apple Silicon (mlx-lm u oMLX). No ejecuta en NVIDIA, AMD, LM Studio, Ollama ni llama.cpp.
- Descargable: 11,4 GB (tamaño del repositorio: 11,5 GB), por lo que cabe en Macs con 16 GB de memoria unificada, aunque holgadamente en 24 GB o más.
- GPU recomendada: Apple M-series; el autor reporta las cifras anteriores en un MacBook Pro M5 Max de 128 GB. Las Macs M5 usan las unidades matriciales de la GPU para el decodificador TCQ; el resto usa una segunda ruta.
- Carga del decodificador: requiere `--trust-remote-code` en mlx-lm y activar "Trust Remote Code" en oMLX.
- Despliegue: `mlx_lm.chat`, `mlx_lm.server` (API compatible con OpenAI, puerto 8000) y oMLX (chat y API en `http://localhost:8000/v1`).
- Latencia y throughput: ~140 tok/s de generación y ~3.500 tok/s de lectura de prompt de 4.096 tokens en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit (esta build)** | 30B totales / ~3B activos | 1M tokens | 2,5 bits TCQ + capas en 8-bit/BF16 | OpenMDW 1.1 | MLX para Apple Silicon |
| Nemotron-Labs-Cascade-3-30B-A3B (NVIDIA, BF16) | 30B totales / ~3B activos | 1M tokens | BF16 | OpenMDW 1.1 | Pesos originales, ecosistema amplio |
| Nemotron-Labs-Cascade-3-30B-A3B GGUF (NetProjects) | 30B totales / ~3B activos | 1M tokens | GGUF | OpenMDW 1.1 | llama.cpp, Ollama y LM Studio |
| Nemotron-Labs-Cascade-3-30B-A3B LayerFit-MLX-3bit (NetProjects) | 30B totales / ~3B activos | 1M tokens | 3 bits LayerFit | OpenMDW 1.1 | MLX para Apple Silicon |

La principal alternativa dentro del mismo ecosistema es la build GGUF del mismo autor, orientada a entornos con GPU dedicada y a herramientas como llama.cpp u Ollama. La build 3-bit LayerFit obtiene KL más bajo (0,026 frente a 0,036 en respuestas propias) a cambio de 3,8 GB adicionales de descarga.

## Limitaciones y advertencias

- Exclusiva de Apple Silicon: no funciona en NVIDIA, AMD, LM Studio, Ollama ni llama.cpp; para esas plataformas debe usarse la build GGUF del mismo autor.
- Requiere `--trust-remote-code`, lo que ejecuta código incluido en el repositorio (`cascade_trellis.py`); es una consideración relevante en entornos de producción con auditoría de código.
- La cuantización a ~2,4 bits introduce degradación medible frente a BF16: los índices de KL y la coincidencia de siguiente token son inferiores al 100%.
- Riesgo de alucinación inherente a los modelos de lenguaje; no consta una evaluación específica de seguridad en esta build.
- Sesgos: no disponibles en la información proporcionada; la licencia incluye las notas de sesgo, explicabilidad, privacidad y seguridad de NVIDIA.
- Idiomas soportados: no disponible; conviene validar el comportamiento en castellano antes de usar en producción.
- El modo de razonamiento viene activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva con `enable_thinking=False`.
- No afiliada a NVIDIA ni a Sushi; LayerFit es una marca de NetProjects.
- No consta soporte para visión ni audio en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Versión GGUF: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Build 3-bit LayerFit MLX: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Build 2.5-bit LayerFit MLX: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Build 2-bit LayerFit MLX: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Build 1.75-bit LayerFit TCQ MLX: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- Repositorio y receta LayerFit: https://github.com/internet-projects/layerfit
- Proyecto Sushi (formato STQ): https://github.com/beamivalice/sushi
- oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Commit del tokenizador de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/commit/39e6b2a13da5389420ba7d3f1c2eb7200c2f1a1f
