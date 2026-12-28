# Trecto/Agent-Venus-35BA3B-BCQ-M

## Resumen

Agent-Venus-35BA3B-BCQ-M es una cuantización no oficial en formato BCQ-M, realizada por Trecto, del modelo Agent-Venus-35BA3B de inclusionAI (equipo Venus, Ant Group). Se trata de un ajuste fino de tipo agente sobre Qwen4-35B-A3B, un MoE de cerca de 35.000 millones de parámetros totales y alrededor de 3.000 millones activos por token, orientado a uso de herramientas, manejo de ficheros, navegadores y aplicaciones de escritorio. El repositorio modifica únicamente el formato de los pesos y sustituye la cabecera MTP de borrador.

La relevancia de esta ficha no está en el modelo base, sino en el formato: BCQ no es GGUF y solo se ejecuta en el runtime PreonStar (p36), versión v2026.12.24 o superior, sobre una placa AMD BC-250. El objetivo declarado es dejar el modelo residente en unos 12,43 GiB de memoria de GPU con expertos a 2,836 bpw de media y escalas u8, de modo que un MoE de ese tamaño quepa en hardware de 16 GiB que no admite otro tipo de cuantización.

El estado publicado es provisional: la calidad se ha medido solo con el evaluador de PyTorch, no hay resultados de velocidad ni de tareas de agente, y el propio autor advierte de que este empaquetado tiene una KL superior a la de otros lanzamientos BCQ-M de Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4-35B-A3B (atención híbrida con capas linear_attn), ajustada para uso de herramientas |
| Parametros totales | 35B según el nombre del modelo y el del base (20.480.458.752 parámetros de pesos completos reportados por los metadatos del Hub) |
| Parametros activos | 3B (A3B), según la nomenclatura del modelo base |
| Longitud de contexto | Hasta 65.536 tokens en la configuración de ejemplo del runtime; el modelo base soporta ventanas de 128.000 tokens |
| Tipos de cuantizacion | BCQ-M (2,836 bpw de media en expertos, escalas u8); PLE n-gram opcional en Q8_0; proyector de visión Q6_R |
| Idiomas soportados | Inglés y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ v3 (formato propietario para PreonStar), con ficheros safetensors auxiliares para vision y PLE |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Qwen4-35B-A3B, con capas de atención lineal (`linear_attn`) combinadas con atención estándar, expertos compartidos y conexiones "hyper-connections". El ajuste fino de Agent-Venus lo especializa en agentes: el repositorio de origen incluye plantilla de chat propia, herramientas de escritorio y una skill de computer use. La auditoría de origen que publica el autor indica que, frente a Qwen4-35B-A3B de serie, cambian los 80 tensores de expertos, 40 routers, 160 expertos compartidos, 323 tensores de hyper-connections, `lm_head`, `embed_tokens`, 90 tensores de `self_attn` y los 31 del MTP; permanecen idénticos la tabla PLE de n-gramas, el tower de visión (333 de 333 tensores) y 26 de los 270 tensores de atención lineal.

No se han publicado en la información disponible los datos de entrenamiento del ajuste fino (número de tokens, composición del dataset, si hubo RLHF o DPO). Sí consta que la plantilla de chat de Agent-Venus fija por defecto `reasoning_effort` en `xhigh`, frente a `high` en la plantilla de Qwen4. Respecto a las innovaciones técnicas, el empaquetado sustituye la cabecera MTP de borrador del checkpoint de Agent-Venus por la de Qwen del 2026-12-07, que solo afecta a la velocidad de decodificación especulativa, no a la distribución de salida, y no hay comparativa de velocidad entre ambas cabeceras.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat específica de Agent-Venus.
- Uso de herramientas (tool calling / function calling) y ejecución en varios pasos, con un dominio específico de evaluación "tools" en el informe de calidad.
- Computer use: el modelo espera definiciones de herramientas de escritorio propias, documentadas en la skill CUA de Agent-Venus, para operar aplicaciones de escritorio.
- Manejo de ficheros, navegadores y tareas agénticas (dominio "agentic_code" de la evaluación).
- Razonamiento matemático y ajuste del esfuerzo de razonamiento mediante `reasoning_effort` (`low` para respuestas más cortas; por defecto `xhigh`).
- Capacidad multimodal de entrada de imagen (pipeline image-text-to-text), con proyector de visión opcional compatible con el de Qwen4-35B-A3B.
- Decodificación especulativa con cabecera MTP de borrador (parámetros `--mtp-draft` y `--mtp-margin`).
- Multilingüe limitado a inglés y chino.

## Casos de uso

- Automatización de escritorio: el modelo está ajustado para llamar a herramientas de escritorio documentadas en la skill CUA de Agent-Venus, de modo que puede encadenar capturas, clics y escritura en aplicaciones nativas bajo supervisión de un agente orquestador.
- Agentes de manipulación de ficheros y repositorios: el ajuste fino cubre herramientas de fichero; con una ventana configurada de 65.536 tokens puede mantener en contexto varios árboles de proyectos y los resultados de búsquedas sucesivas.
- Asistentes de navegación web: con tool calling y varios pasos de razonamiento, resulta apto para flujos de extracción de datos y relleno de formularios donde el orquestador expone las herramientas del navegador.
- Copiloto de código agéntico en local: el dominio "agentic_code" de la evaluación sugiere capacidad para editar código mediante herramientas; su encaje natural es un puesto de trabajo con GPU AMD BC-250 donde se priorice la privacidad de los repositorios.
- Atención al cliente multi-turno bilingüe (en/zh): la plantilla de chat propietaria y el control de esfuerzo de razonamiento permiten respuestas breves en producción y razonamiento extendido en casos complejos.
- Despliegue en hardware exiguo: con 12,43 GiB residentes y 12,68 GiB con MTP, es un candidato para equipos con 16 GiB de memoria de GPU dedicada a cargas agénticas continuas donde no cabe una cuantización convencional disponible.
- Evaluación comparativa de cuantizaciones BCQ: útil como referencia de sensibilidad al bajo bit de un ajuste agéntico frente a Qwen4 de serie, dado que el autor publica datos de KL y de sensibilidad de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Lo que publica el autor es una evaluación de fidelidad de la cuantización frente a su propio profesor BF16, sobre el conjunto `eval6` con top-4096, mediante el evaluador `bcq_eval6.py`:

| Dominio | Tokens | PPL BF16 | PPL BCQ-M | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,558 | 1,542 | 0,0341 | 97,40 % | 99,94 % |
| agentic_code | 10.013 | 2,775 | 2,777 | 0,0626 | 92,49 % | 99,67 % |
| math | 14.916 | 2,059 | 2,080 | 0,0690 | 94,25 % | 99,87 % |
| chat | 17.080 | 3,841 | 3,791 | 0,0872 | 90,36 % | 99,70 % |
| Todos los tokens de asistente | 47.398 | 2,660 | 2,653 | 0,0702 | 92,83 % | 99,77 % |
| Todos los dominios con prompts (122.880 tokens) | — | 10,523 | 10,276 | 0,3422 | 83,79 % | 96,18 % |

Comparación de KL de tokens de asistente con el mismo evaluador y receta entre lanzamientos BCQ-M:

| Lanzamiento | KL de asistente |
|---|---:|
| Heavy Deckard 2.0 BCQ-M | 0,0178 |
| Fable 5 Coding Distilled BCQ-M | 0,0381 |
| Unbound 2.0 BCQ-M | 0,0405 |
| Qwen4-35B-A3B BCQ-M | 0,0531 |
| Agent-Venus-35BA3B BCQ-M | 0,0702 |

El autor señala que los expertos enrutados de Agent-Venus son entre un 22 % y un 28 % más sensibles a la cuantización a 2 bits que los de Qwen4 de serie, y que una reasignación basada en datos de sensibilidad propios del modelo no mejora el resultado (0,0692, dentro del ruido). No hay medidas de velocidad ni de tasa de éxito en tareas agénticas.

## Requisitos de hardware

- VRAM residente: 12,43 GiB (13.351.920.920 bytes) sin MTP; 12,68 GiB con MTP. El PLE n-gram en Q8_0 opcional añade 20,27 GiB de mmap en host, no en VRAM.
- GPU objetivo: AMD BC-250, con backend Vulkan mediado por el runtime PreonStar. No hay soporte documentado para CUDA ni para otras GPU en esta información.
- Inferencia en GPU de consumo: no hay validación publicada; en términos de memoria, 12,43 GiB encajan en GPU con 16 GiB de VRAM. Una GPU con 12 GiB exactos quedaría en el límite, ya que no hay margen para contexto ni búferes.
- Opciones de despliegue: exclusivamente `p36-server` de PreonStar con `--vulkan`. No debe usarse llama.cpp, Ollama, vLLM ni TGI: BCQ no es GGUF. El proyecto también compila un binario `p36` desde código fuente con `make`.
- Latencia y throughput: no disponibles. El repositorio no ha sido ejecutado todavía en una BC-250.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Fidelidad frente a BF16 (KL de asistente) |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-BCQ-M | ~35B totales, 3B activos | 128K en base; 65.536 configurados | BCQ v3, solo PreonStar (Vulkan) | Apache 2.0 | 0,0702 |
| Qwen4-35B-A3B BCQ-M | ~35B totales, 3B activos | 128K | BCQ v3, solo PreonStar (Vulkan) | Apache 2.0 | 0,0531 |
| inclusionAI/Agent-Venus-35BA3B (BF16) | ~35B totales, 3B activos | 128K | safetensors, runtime estándar | Apache 2.0 | referencia |
| Heavy Deckard 2.0 BCQ-M | no disponible | no disponible | BCQ v3, solo PreonStar (Vulkan) | no disponible | 0,0178 |

La comparativa de rendimiento entre modelos distintos no está disponible: la métrica KL mide fidelidad a los pesos BF16 del propio modelo y no es comparable entre arquitecturas o ajustes. Tampoco consta en la información disponible el número de parámetros de Heavy Deckard 2.0 ni de Fable 5 Coding Distilled.

## Limitaciones y advertencias

- El repositorio no ha sido ejecutado en BC-250: no hay datos de velocidad, `pass@1` ni de resolución de tareas de agente.
- La KL de este lanzamiento (0,0702) es la peor de los cinco BCQ-M de Qwen4 comparados; los expertos de Agent-Venus toleran peor la cuantización a 2 bits.
- Dependencia total del runtime PreonStar v2026.12.24 o superior sobre Vulkan; sin ese runtime los pesos son inservibles, porque BCQ no es GGUF.
- La cabecera MTP de borrador procede de Qwen del 2026-12-07, no del checkpoint de Agent-Venus, y ambas no se han comparado en velocidad con este modelo.
- El uso de computer use exige definiciones de herramientas de escritorio específicas y puede afectar la calidad si se le presentan al modelo otras herramientas.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado.
- Consulta de contexto: los 128K son una capacidad del modelo base; el ejemplo del runtime usa 65.536 tokens y no consta calidad medida por encima de esa cifra en este empaquetado.
- Riesgo de alucinación en llamadas a herramientas y acciones de escritorio no evaluado; las tareas de agente requieren confirmación humana y sandbox de ejecución.
- Licencia Apache 2.0, sin restricciones adicionales declaradas para uso comercial; los derechos sobre el modelo base son de Qwen y sobre el ajuste fino del equipo Venus de Ant Group.
- No hay comparación publicada de calidad del empaquetado frente a otros cuantizaciones con el propio evaluador de tareas agénticas, ni resultados de `pass@1`.

## Enlaces

- Repositorio de cuantización: https://huggingface.co/Trecto/Agent-Venus-35BA3B-BCQ-M
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Formato BCQ: https://github.com/Trecto34/bcq-quant
- Documentación de hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
- Skill de computer use de Agent-Venus: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Lanzamiento BCQ-M de referencia para PLE y visión: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
