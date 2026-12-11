# QianqianTech/custos-1.1-mlx

## Resumen

Custos 1.1 (MLX) es un modelo de lenguaje especializado en ciberseguridad, desarrollado por QianqianTech y publicado bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen3.5-9B, orientado a tareas de operaciones de seguridad (SecOps): análisis de logs y alertas, evaluación de riesgos, autoevaluación de cumplimiento normativo y respuesta a incidentes. El modelo recibe el nombre en chino de "顾斯" (Gusi) y se presenta como un "guardián del dominio digital".

La relevancia de este lanzamiento reside en su especialización vertical: en lugar de competir en capacidades generales, Custos 1.1 se centra en el razonamiento sobre eventos de seguridad y en la generación de llamadas a herramientas (tool calling) con parámetros estructurados, lo que lo hace apto para integrarse en flujos de trabajo automatizados de un SOC (Security Operations Center). La versión publicada en este repositorio está en formato MLX de 16 bits, pensada específicamente para su ejecución en equipos con Apple Silicon (macOS).

El modelo cuenta con aproximadamente 8.950 millones de parámetros (8,95B), lo que lo sitúa en la gama media de modelos de 9B, y está disponible únicamente en chino e inglés. Para entornos de producción con Transformers o vLLM, el autor remite a la variante `QianqianTech/custos-1.1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 8.953.801.728 (≈8,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos MLX de 16 bits (16-bit); otras cuantizaciones no disponibles |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

Custos 1.1 es un ajuste fino supervisado del modelo Qwen3.5-9B, una arquitectura transformer densa de aproximadamente 8,95B de parámetros. El autor no detalla en la información disponible la composición del dataset de ajuste fino, el número de tokens utilizados, ni si se emplearon técnicas de RLHF o DPO. La model card menciona dos líneas de trabajo en la versión 1.1: un refuerzo del conocimiento de ciberseguridad y una mejora del soporte de tool calling, incluyendo la selección de herramientas orientadas a tareas de seguridad, la generación de parámetros estructurados y la capacidad de continuar la respuesta a partir de los resultados devueltos por las herramientas.

La innovación técnica principal es la especialización vertical en el dominio de seguridad (denominado "nsec" en las etiquetas del repositorio) combinada con un formato de pesos MLX de 16 bits para inferencia nativa en Apple Silicon. No se dispone de información sobre técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento especializado en ciberseguridad: análisis de logs, interpretación de alertas y evaluación de riesgos.
- Tool calling / function calling: selección de herramientas para tareas de SecOps y generación de parámetros estructurados; capacidad de continuar la conversación a partir de los resultados devueltos por la herramienta.
- Razonamiento multi-paso orientado a flujos de respuesta a incidentes y diagnóstico.
- Autoevaluación de cumplimiento normativo (compliance self-check).
- Asistencia en respuesta y gestión de incidentes de seguridad.
- Capacidades multilingües limitadas a chino e inglés.
- Conversación multi-turno (pipeline text-generation, etiqueta conversational).
- No se ha documentado soporte de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Triaje de alertas en un SOC: el modelo analiza alertas de SIEM y logs, clasifica su severidad y propone una primera hipótesis de causa raíz, aprovechando su ajuste específico en interpretación de eventos de seguridad.
- Análisis de logs para detección de anomalías: se le pueden pasar extractos de logs y pedirle que identifique patrones sospechosos, correlacione eventos y resuma hallazgos en lenguaje natural.
- Automatización de respuesta a incidentes con tool calling: el modelo selecciona herramientas (por ejemplo, consultas a APIs de threat intelligence o acciones de contención) y genera los parámetros estructurados necesarios, continuando el flujo según los resultados devueltos.
- Evaluación de riesgos y priorización: dado un conjunto de vulnerabilidades o hallazgos, el modelo estima impacto y probabilidad y propone un orden de remediación.
- Autoevaluación de cumplimiento: revisión de políticas y configuraciones frente a marcos normativos, generando listas de comprobación y recomendaciones.
- Asistente para analistas junior: chat multi-turno que explica conceptos de seguridad, guía en la investigación de incidentes y sugiere próximos pasos.
- Ejecución local en Apple Silicon: al distribuirse en formato MLX de 16 bits, permite desplegar el modelo en portátiles y equipos de sobremesa Mac para entornos con requisitos de confidencialidad donde no se pueden enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: con pesos de 16 bits y ~8,95B de parámetros, el modelo requiere aproximadamente 18 GB solo para los pesos, más overhead de contexto y KV cache; se recomienda un mínimo de 24-32 GB de memoria unificada.
- GPU recomendadas: en el ecosistema MLX, chips Apple M-series con 32 GB o más de memoria unificada (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). Para la variante Transformers/vLLM (`QianqianTech/custos-1.1`), GPU NVIDIA como RTX 4090 (24 GB, ajustada), A100 o H100.
- ¿Cabe en GPU de consumo? En el caso de Apple Silicon, sí en configuraciones de 32 GB o superiores. En GPU NVIDIA de consumo, una RTX 4090 de 24 GB puede alojar los pesos en 16 bits con contexto limitado; cuantizaciones de 8 o 4 bits facilitarían el despliegue, aunque no se documentan en este repositorio.
- Opciones de despliegue: MLX (librería nativa para este repositorio); para la variante no-MLX, Transformers y vLLM según indica el autor. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Custos 1.1 (MLX) | ≈8,95B | No disponible | Ciberseguridad / SecOps | Apache 2.0 | MLX 16-bit |
| Qwen3.5-9B (base) | ≈9B | No disponible | Uso general | No disponible en la informacion | safetensors |
| Modelos generales de 8-9B (p. ej. Llama 3.1 8B) | 8B | 128K (segun model card publica) | Uso general | Llama license | safetensors, GGUF |
| Modelos de seguridad especializados | Variable | Variable | Ciberseguridad | Variable | Variable |

La comparación directa con alternativas especializadas en ciberseguridad no está disponible en la información proporcionada. Frente al modelo base Qwen3.5-9B, Custos 1.1 añade ajuste en dominio de seguridad y tool calling orientado a SecOps, a costa de un alcance lingüístico más restringido (solo zh/en).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste fino sobre un modelo base chino-inglés, puede heredar sesgos de Qwen3.5-9B.
- Riesgo de alucinación: relevante en un dominio crítico como la ciberseguridad; las recomendaciones de respuesta a incidentes o evaluaciones de cumplimiento deben validarse por personal humano.
- Limitaciones de idioma: solo chino e inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar su uso con logs extensos.
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3.5-9B.
- Disponibilidad: repositorio con 0 descargas y 0 likes en el momento de la consulta; modelo muy reciente y sin validación comunitaria.
- Formato: este repositorio solo ofrece pesos MLX de 16 bits; para otros entornos hay que acudir a la variante `QianqianTech/custos-1.1`.
- Producción: sin benchmarks publicados ni información sobre latencia, no se recomienda su despliegue en producción sin una evaluación previa propia.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/QianqianTech/custos-1.1-mlx
- Variante Transformers/vLLM: https://huggingface.co/QianqianTech/custos-1.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
