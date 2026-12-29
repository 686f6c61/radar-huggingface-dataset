# WithinUsAI/Liquid.Claude5.Thinking.1B

## Resumen
Liquid.Claude5.Thinking.1B es un fine-tune de WithinUsAI sobre el modelo base LiquidAI/LFM2.5-1.2B-Thinking de Liquid AI, publicado en Hugging Face con pipeline de generación de texto y biblioteca transformers. Se trata de un modelo de 1.170.340.608 parámetros (aproximadamente 1,17 B) en precisión bfloat16, entrenado en dos fases de destilación de trazas de razonamiento y de agente procedentes de múltiples datasets de terceros etiquetados como Claude y Fable.

Su problema principal es emular el comportamiento de razonamiento y de agente estilo Claude en un modelo pequeño de 1 B, con un modo de pensamiento siempre activo y con niveles de esfuerzo seleccionables mediante la variable `reasoning_effort` de la plantilla de chat (`med`, `high` como valor por defecto, `xhigh` y `xhyper`). No existe modo sin pensamiento. La versión final etiquetada como "fix2" (28 de diciembre de 2026) acumula 6.800 ejemplos y reporta una pérdida en held-out de 0,1602 desde los 2,0475 previos, dato que el autor presenta como métrica de pérdida y no como resultado de benchmark independiente.

Es relevante ahora porque demuestra que un modelo de 1 B puede recibir un ajuste fino de razonamiento y de trazas de agente de forma reproducible y verificable (hashes SHA-256 y manifiesto de entrenamiento publicados), y porque sirve como alternativa ligera para despliegues con recursos limitados. No obstante, la licencia LFM Open License v1.0 condiciona el uso comercial y los datasets de entrenamiento mezclan licencias permisivas con AGPL-3.0 y con datasets sin licencia declarada, lo que introduce riesgos que deben evaluarse antes de un uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia indicada en los tags del Hub como `lfm2`; el autor detalla atención con `q_proj`, `k_proj`, `v_proj`, `out_proj`, proyecciones convolucionales `in_proj` y MLP con `w1`, `w2`, `w3`, pero la arquitectura exacta no se describe en la informacion disponible) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | No disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | No disponible de forma explicita; el entrenamiento descarta ejemplos de mas de 8192 tokens, por lo que la ventana efectiva en entrenamiento es como maximo 8192 tokens |
| Tipos de cuantizacion | Solo bf16 en este repositorio; existe un repositorio GGUF separado (WithinUsAI/Liquid.Claude5.Thinking.1B-GGUF) cuantizado en Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | LFM Open License v1.0 (`lfm1.0`); uso comercial condicionado a un umbral de ingresos de 10 M de dolares |
| Formato de pesos | safetensors (bfloat16); existe GGUF Q8_0 en el repositorio GGUF asociado |

## Arquitectura y entrenamiento
El modelo parte de LiquidAI/LFM2.5-1.2B-Thinking y se ajusta por LoRA con rango 64, alpha 128 y dropout 0,05 en las proyecciones lineales de atención y convolución (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `in_proj`) y en el MLP (`w1`, `w2`, `w3`), con la base congelada en fp16, el adaptador en fp32 y fusión periódica en el modelo completo bf16. El entrenamiento se realizó en una GPU Kaggle T4 con `chunked_sdpa` y autocast fp16.

El ajuste se dividió en dos fases. La fase 1 se centró en destilación de trazas de razonamiento y de agente con datasets de TeichAI (Claude Sonnet 4.5, Opus 4.5, Opus 4.6, Sonnet 4.6 y lordx64-claude-opus-4.7-max-cleaned) y con `armand0e/claude-opus-4.8-pi-traces`, con 447 pasos y 5.985.160 tokens de pérdida. La fase 2 añadió trazas de agente y de depuración de código con datasets Fable (`greghavens/fable-5-coding-and-debugging-traces`, `lordx64/agentic-distill-fable-5-sft`, `armand0e/Fable-5-Chat`, `AlinCiocan/fable-5-claude-code-traces`, `drkylj/prophet-claude-traces`, `atmike/fable-5.1-premium`), con 670 pasos, 2.742.808 tokens de pérdida, 10.708 ejemplos procesados en una época (semilla 1147) y 1.243.101 tokens de razonamiento supervisados dentro del bloque de pensamiento.

Toda la supervisión está sincronizada con la etiqueta think: exactamente un bloque de razonamiento por objetivo, texto de razonamiento real cuando existía en la fuente y bloque vacío cuando no, sin inventar etiquetas de esfuerzo. Los ejemplos de más de 8192 tokens se descartan en lugar de truncarse, y no se han publicado resultados de benchmarks independientes; la evaluación en held-out se limita a pérdida (201 ejemplos, pérdida de 1,9959 tras la fase 2 frente a 2,6999 antes). La versión final "fix2" reporta una pérdida en held-out de 0,1602 desde 2,0475.

## Capacidades
- Generación de texto conversacional y de razonamiento multi-paso con pensamiento siempre activo.
- Modos de esfuerzo de razonamiento mediante la plantilla de chat: `med`, `high` (por defecto), `xhigh` y `xhigh`/`xhyper`; no hay modo desactivado.
- Trazado de razonamiento explícito dentro de etiquetas think, entrenado sobre tokens de pensamiento reales.
- Trazas de agente y de depuración de código (la fase 2 se apoya en datasets de trazas de agentes de programación y depuración).
- Seguimiento de conversaciones multi-turno mediante plantilla template single-BOS con concatenación de turnos.
- Emulación de identidad y formato de asistente con prompt de sistema estandarizado; el autor declara haber sustituido prompts de sistema de otras identidades.
- Idiomas soportados: no disponibles (no se documentan).
- Soporte de tool calling y function calling: no disponible de forma explicita en la información proporcionada, aunque hay datos de trazas de agente.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Asistente de razonamiento en local para desarrolladores: el modelo se puede ejecutar con llama.cpp o Ollama en una GPU de consumo en cuantización Q8_0 y ofrecer respuestas con un bloque de pensamiento explícito para depurar el propio razonamiento, útil en prototipos de agentes donde se quiere inspeccionar el porqué de una respuesta.
- Generación y revisión de código en pipelines de integración continua: la fase 2 se entrenó con trazas de depuración y de agentes de programación, por lo que puede usarse para sugerir correcciones sobre fragmentos de código y trazas de error, siempre con revisión humana antes de aplicar cambios.
- Sistemas de atención al cliente de bajo coste: con una ventana de 8192 tokens como máximo efectivo puede gestionar conversaciones multi-turno de longitud moderada en un servidor propio. La licencia obliga a revisar el umbral de ingresos de 10 M de dólares si se comercializa.
- Prototipado de agentes con niveles de esfuerzo configurables: la variable `reasoning_effort` permite enrutar tareas sencillas al modo `med` y tareas complejas a `xhigh` o `xhyper` sin cambiar de modelo, lo que simplifica las pruebas de coste de razonamiento frente a latencia.
- Extracción y destilación de razonamiento desde conjuntos de trazas de terceros: el formato de pensamiento sincronizado y los manifiestos publicados (fichero `ft_manifest.json`) permiten reutilizar el pipeline como referencia para reproducir ajustes similares con LoRA en una GPU T4.
- Evaluación de riesgos de licencias y de datos: el repositorio publica la procedencia de cada dataset, algo que puede usarse como caso de estudio para auditar la mezcla de licencias (AGPL-3.0, CC-BY-4.0, Apache-2.0 y datasets sin licencia declarada) en un ajuste fino.
- Uso educativo en laboratorios de PLN: modelo de 1,17 B que cabe en 16 GB de VRAM en bf16 y en menos de 2 GB en Q8_0, adecuado para enseñar destilación de trazas y análisis de pérdida en held-out.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor señala explicitamente que las puntuaciones de benchmarks de la model card del modelo base describen al modelo original y no a este ajuste fino, y que las métricas propias publicadas son de pérdida en held-out (pérdida de 2,6999 antes de la fase 2 y 1,9959 tras ella; en la versión fix2 final, 2,0475 a 0,1602).

## Requisitos de hardware
- VRAM estimada en bf16: alrededor de 2,3 GB de pesos (archivo `model.safetensors` de 2340,7 MB) más el overhead de activaciones; con atención de contexto largo, se recomienda al menos 6-8 GB de VRAM para decodificación de 8192 tokens.
- En cuantización Q8_0 (repositorio GGUF separado): alrededor de 1,3 GB de pesos, ejecutable en la mayoría de GPUs de consumo; el ajuste con llama.cpp reduce aún más el consumo.
- GPUs recomendadas: T4 (utilizada por el autor para el ajuste fino), L4, A10G y any consumer GPU con 8 GB o más. En escritorio, RTX 3060 12 GB, RTX 4070 o superiores son suficientes para bf16; en tarjetas de 4-6 GB, usar la variante GGUF.
- Opciones de despliegue: transformers (biblioteca declarada), llama.cpp u Ollama con el GGUF Q8_0 y servidores compatibles con la API de OpenAI. vLLM y TGI no están verificados en la información disponible; la arquitectura LFM2 puede requerir versiones recientes.
- Latencia y rendimiento: no disponibles de forma cuantificada. El entrenamiento se hizo en Kaggle T4 con `chunked_sdpa` y fp16, pero no se reportan tokens por segundo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Liquid.Claude5.Thinking.1B | 1,17 B | Max. efectivo 8192 tokens en entrenamiento | LFM Open License v1.0 (uso comercial condicionado a 10 M USD de ingresos) | Hugging Face, safetensors bf16 + GGUF Q8_0 | Ajuste fino LoRA de LFM2.5-1.2B-Thinking, pensamiento siempre activo con niveles de esfuerzo |
| LiquidAI/LFM2.5-1.2B-Thinking | Aproximadamente 1,2 B | No disponible en la informacion | Licencia de Liquid AI (ver repositorio) | Hugging Face | Modelo base original con capacidad de razonamiento, marco de referencia para medir la contribución del ajuste |
| Destilados pequenos tipo Qwen/Smol 1 B | No disponible en la informacion | No disponible | Variable segun modelo | Hugging Face | Alternativas de rango 1-2 B para razonamiento lite; no se han comparado métricamente con este modelo porque no hay benchmarks independientes publicados |

## Limitaciones y advertencias
- No existen resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) en la información proporcionada; las cifras publicadas son únicamente pérdidas en held-out, no comparables con benchmarks estándar.
- Sesgos conocidos: ninguno documentado de forma específica, pero el modelo se ajusta sobre trazas de terceros y puede reproducir sesgos y estilos de los datos fuente; deben realizarse evaluaciones propias antes de uso en producción.
- Riesgo de alucinación: modelo pequeño de 1,17 B; la fase 1 y 2 entrenan razonamiento y trazas de agente, no veracidad, por lo que se recomienda validación humana y restricciones de uso.
- Limitación de contexto: los ejemplos de más de 8192 tokens se descartan durante el entrenamiento; no se declara formalmente la ventana máxima de inferencia, por lo que usar por encima de 8192 tokens no está garantizado.
- Idiomas: no se documentan idiomas soportados; se desconoce su rendimiento en castellano y no puede asumirse cobertura más allá del inglés.
- Restricción de licencia: LFM Open License v1.0 exige revisar el umbral de 10 M de dólares de ingresos para uso comercial. Además, los datasets de entrenamiento incluyen `lordx64/agentic-distill-fable-5-sft` bajo AGPL-3.0 (licencia con obligaciones de copyleft) y otros datasets sin licencia declarada en su card (`TeichAI/claude-sonnet-4.5-high-reasoning-250x`, `TeichAI/claude-4.5-opus-high-reasoning-250x`, `armand0e/claude-opus-4.8-pi-traces`), lo que añade incertidumbre legal a la redistribución o al uso comercial del modelo resultante.
- El modelo simula identidades y estilos de terceros (etiquetas Claude y Fable en los datos). Esto puede confundir a usuarios que lo interpreten como un modelo oficial de esas marcas; el autor indica que sustituyó prompts de sistema de otras identidades, pero no es una garantía de que no aparezcan menciones residuales.
- El repositorio ocupa 124,1 GB por historial de commits aunque el modelo final en bf16 pesa 2,34 GB; al descargar conviene usar la revisión final (`0011c6c336d90a11b0ac1814f6fe46c764d8e946`) y no el repositorio completo.
- El autor indica que la cuantización GGUF Q8_0 se generó únicamente a partir de la versión final; no existen todavía cuantizaciones Q4_K_M, Q5_K_M u otras inferiores en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WithinUsAI/Liquid.Claude5.Thinking.1B
- Repositorio GGUF asociado (según la model card): https://huggingface.co/WithinUsAI/Liquid.Claude5.Thinking.1B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Paper de referencia indicado en los tags del Hub: https://arxiv.org/abs/2511.23404
- Licencia: fichero LICENSE del repositorio (https://huggingface.co/WithinUsAI/Liquid.Claude5.Thinking.1B/blob/main/LICENSE)
- Datasets de entrenamiento citados: TeichAI/claude-sonnet-4.5-high-reasoning-250x, TeichAI/claude-4.5-opus-high-reasoning-250x, TeichAI/Claude-Opus-4.6-Reasoning-887x, TeichAI/Claude-Sonnet-4.6-Reasoning-1100x, TeichAI/lordx64-claude-opus-4.7-max-cleaned, armand0e/claude-opus-4.8-pi-traces, greghavens/fable-5-coding-and-debugging-traces, lordx64/agentic-distill-fable-5-sft, armand0e/Fable-5-Chat, AlinCiocan/fable-5-claude-code-traces, drkylj/prophet-claude-traces, atmike/fable-5.1-premium
