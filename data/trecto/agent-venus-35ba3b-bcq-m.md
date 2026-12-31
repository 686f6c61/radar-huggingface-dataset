# Trecto/Agent-Venus-35BA3B-BCQ-M

## Resumen

Agent-Venus-35BA3B-BCQ-M es una cuantización no oficial en formato BCQ-M (nivel medio) del modelo inclusionAI/Agent-Venus-35BA3B, un fine-tune orientado a agentes de Qwen/Qwen4-35B-A3B, desarrollado por Trecto. El modelo base, obra del Venus Team de Ant Group, está especializado en uso de herramientas, manejo de ficheros, navegadores y aplicaciones de escritorio (computer use). Esta variante cambia únicamente el formato de los pesos y sustituye la cabeza de borrador MTP (multi-token prediction, predicción multi-token) por una propia.

La relevancia de esta versión radica en su huella de memoria: 12,43 GiB residentes en GPU (12,68 GiB con MTP), lo que permite ejecutar un MoE de 35B parámetros totales con 3B activos en hardware modesto como la AMD BC-250 (APU con memoria unificada). El formato BCQ no es GGUF y solo funciona en el runtime PreonStar (`p36`) sobre Vulkan, por lo que no es compatible con llama.cpp, vLLM u Ollama.

El repositorio ocupa 61,1 GB e incluye pesos cuantizados a aproximadamente 2,836 bits por peso en los expertos, con escalas u8, además de ficheros opcionales de visión y PLE. La licencia es Apache 2.0 y los idiomas soportados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con cabeza MTP de decodificación especulativa; fine-tune de Qwen4-35B-A3B orientado a agentes |
| Parametros totales | 20.480.458.752 según metadatos del Hub; 35B nominales según el nombre del modelo base (dato discordante no aclarado por el autor) |
| Parametros activos | 3B (A3B en el nombre del modelo base) |
| Longitud de contexto | No especificada en la model card; el ejemplo de arranque usa `-c 65536` (64K tokens) |
| Tipos de cuantizacion | BCQ-M (formato propio BCQ v4, con rama v3 disponible): expertos a 2,836 bpw de media con escalas u8; proyector de visión opcional en q6r; PLE opcional en Q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ v4 (safetensors y ficheros propios `bcq.json`, `bcq.q8_0.json`); NO es GGUF |

| Otros datos | Valor |
|---|---|
| VRAM residente | 12,43 GiB (13.351.920.920 B); 12,68 GiB con MTP |
| Tamano del repositorio | 61,1 GB |
| Runtime requerido | PreonStar (p36) v2026.12.30 o superior para v4; v2026.12.24 o superior para v3 |
| Modelo base | inclusionAI/Agent-Venus-35BA3B (commit b462b7c0) |
| Fecha de creacion / actualizacion | 2026-12-28 / 2026-12-31 |
| Descargas / likes | 123 / 2 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con aproximadamente 35B parámetros totales y 3B activos por token. Sobre esa base, el equipo Venus de Ant Group realizó un fine-tune orientado a agentes (uso de herramientas, ficheros, navegador y escritorio). Según la model card de esta cuantización, el modelo incluye una cabeza MTP (multi-token prediction) que el autor del repositorio sustituye por una propia para habilitar decodificación especulativa (`--mtp-draft 5 --mtp-margin 1.0` en el arranque de ejemplo).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tune. El autor indica que la torre de visión de Agent-Venus es bit-idéntica a la de Qwen4-35B-A3B (333/333 tensores), lo que permite reutilizar el proyector BCQ compartido de Qwen4.

La innovación técnica principal de este repositorio es el formato BCQ v4, que mantiene el mismo tamaño que v3 pero mejora la fidelidad respecto a BF16: KL de 0,0592 frente a 0,0702 en v3 sobre tokens del asistente en la evaluación eval6. La plantilla de chat de Agent-Venus fija el esfuerzo de razonamiento por defecto en `xhigh` (frente a `high` en la plantilla estándar de Qwen4).

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo de pensamiento configurable mediante el parámetro `reasoning_effort` (`low` para respuestas más cortas; `xhigh` por defecto).
- Llamada a herramientas (tool calling / function calling) y uso de herramientas de agente: ficheros, navegador y aplicaciones de escritorio.
- Computer use: control de escritorio mediante definiciones de herramientas propias del modelo (skill CUA del repositorio Agent-Venus).
- Generación y edición de código en contextos agénticos (dominio `agentic_code` en la evaluación).
- Razonamiento matemático (dominio `math` evaluado).
- Capacidades de visión opcionales (pipeline image-text-to-text), mediante el proyector q6r de Qwen4-35B-A3B que debe descargarse aparte.
- Decodificación especulativa con cabeza MTP propia.
- Soporte de contexto largo (ejemplo con 64K tokens).
- Capacidad de agente multi-paso mediante el bucle de tool calling de la plantilla de chat.

## Casos de uso

- Automatización de escritorio (computer use): el modelo está entrenado para controlar aplicaciones de escritorio con sus propias definiciones de herramientas; puede ejecutarse en una APU BC-250 con 12,43 GiB de VRAM para agentes locales de automatización de tareas ofimáticas.
- Agentes de navegador: navegación y extracción de información web mediante tool calling, aprovechando la ventana de 64K tokens para mantener el estado de la página y el historial de acciones.
- Asistente de código en local: el dominio `agentic_code` forma parte de su evaluación (10.013 tokens); adecuado para edición de ficheros y ejecución de herramientas en entornos de desarrollo, con la ventaja de confidencialidad al ejecutarse en hardware propio.
- Atención al cliente bilingüe (inglés/chino): conversaciones multi-turno con contexto largo para escenarios que requieran ambos idiomas; la plantilla de chat y los parámetros de muestreo recomendados (temperature 1.0, top_p 0.95, top_k 20) están documentados.
- Automatización de tareas sobre ficheros: el fine-tune cubre manejo de ficheros; útil para pipelines que lean, modifiquen y validen documentos de forma autónoma.
- Análisis de documentos con visión (opcional): cargando el proyector mmproj q6r, puede procesar imágenes junto con texto para tareas de extracción de información de capturas o documentos escaneados, siempre que el hardware soporte el runtime PreonStar con Vulkan.
- Razonamiento matemático asistido: el dominio `math` (14.916 tokens evaluados) lo hace utilizable para resolución de problemas con trazas de razonamiento, ajustando `reasoning_effort` a `low` cuando no se requiera profundidad.

## Benchmarks y rendimiento

No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica exclusivamente métricas de fidelidad de la cuantización frente a su propio profesor BF16 (evaluador torch `bcq_eval6.py`, top-4096, sin cuantización de KV en runtime):

| Dominio | Tokens | PPL BF16 | PPL v4 | KL | Top-1 | Top-5 | KL v3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,558 | 1,549 | 0,0323 | 97,09 % | 99,89 % | 0,0341 |
| agentic_code | 10.013 | 2,775 | 2,832 | 0,0586 | 92,78 % | 99,63 % | 0,0626 |
| math | 14.916 | 2,059 | 2,079 | 0,0586 | 94,74 % | 99,85 % | 0,0690 |
| chat | 17.080 | 3,841 | 3,815 | 0,0686 | 91,19 % | 99,70 % | 0,0872 |
| Todos los tokens del asistente | 47.398 | 2,660 | 2,671 | 0,0592 | 93,32 % | 99,76 % | 0,0702 |

Otras métricas publicadas: con todos los dominios y prompts incluidos (122.880 tokens): PPL BF16 10,523, PPL v4 10,497, KL 0,3107, top-1 84,61 %, top-5 96,56 %. Prueba de pensamiento (63.597 tokens de pensamiento y respuesta del propio modelo): KL v4 0,0949 (v3 no ejecutó esta prueba). La mejora de v4 sobre v3 es de 0,0110 con intervalo de confianza al 95 % de 0,0090 a 0,0132.

Advertencia del autor: v4 no se ha ejecutado en una BC-250; no existen datos de velocidad, `pass@1` ni resultados de tareas agénticas. v3 solo se ejecutó en BC-250 para generar las respuestas de calibración de v4.

## Requisitos de hardware

- VRAM estimada: 12,43 GiB residentes en GPU (13.351.920.920 B); 12,68 GiB con MTP. El PLE Q8_0 opcional necesita 20,27 GiB de mmap en host.
- GPU recomendadas: AMD BC-250 (hardware objetivo para el que existe formato nativo); compatibilidad Vulkan genérica presumible mediante PreonStar, aunque no hay datos de pruebas en otras GPU. La rama v3 es necesaria para `--cuda`, ya que v4 no puede cargarse con CUDA.
- Cabe en hardware de APU con memoria unificada como la BC-250; en GPU consumer de gama de entrada con 16 GB podría encajar por VRAM (12,43 GiB), pero no hay resultados publicados que lo confirmen.
- Opciones de despliegue: exclusivamente PreonStar (`p36-server`) con backend Vulkan, versiones v2026.12.30 o superior para BCQ v4 (v2026.12.24 o superior para v3). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor declara explícitamente que no se realizaron pruebas de velocidad.
- Requisito adicional: para usar visión es necesario descargar el proyector `mmproj-Qwen4-35B-A3B-q6r.safetensors` y arrancar con `--vision`; variables de entorno como `P36_VISION_KEEP_CACHE=1` se documentan en el ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-BCQ-M (este) | ~35B totales / 3B activos (20.480.458.752 en metadatos) | 64K en el ejemplo de arranque; no especificado | BCQ v4 | Apache 2.0 | Hugging Face (repo Trecto), runtime PreonStar |
| inclusionAI/Agent-Venus-35BA3B | ~35B totales / 3B activos | no disponible | BF16 original | no disponible | Hugging Face (inclusionAI) |
| Qwen/Qwen4-35B-A3B | ~35B totales / 3B activos | no disponible | safetensors / GGUF habituales | no disponible | Hugging Face (Qwen) |
| Trecto/Qwen4-35B-A3B-BCQ-M | ~35B totales / 3B activos | no disponible | BCQ v4 | no disponible | Hugging Face (Trecto); comparte byte a byte `ple/*` y `vision/*` con este repo |

La comparativa con modelos de terceros de la misma categoría (agentes MoE de ~35B) no está disponible en la información proporcionada. La única comparación cuantitativa publicada es la fidelidad de cuantización v4 frente a v3 del propio formato BCQ.

## Limitaciones y advertencias

- El runtime PreonStar es obligatorio y exclusivo; cualquier intento de cargar el modelo en llama.cpp, vLLM u Ollama fallará, ya que BCQ no es GGUF.
- La rama v4 no puede cargarse con backend `--cuda`; para CUDA debe usarse la rama v3.
- No existen datos de velocidad, throughput ni resultados de tareas agénticas (`pass@1`) en BC-250; los datos de calidad proceden solo del evaluador torch en un PC.
- El ajuste de la cuantización está medido únicamente contra el propio BF16 del modelo, no contra estándares públicos de benchmarks.
- Se desconoce el proceso de entrenamiento del fine-tune (tokens, dataset, RLHF/DPO), lo que impide evaluar riesgos de alineamiento derivados del entrenamiento.
- Idiomas soportados únicamente inglés y chino; no hay capacitación declarada para castellano ni otros idiomas.
- En el pipeline de visión el proyector debe descargarse aparte y con variable de entorno específica; sin él el modelo se comporta solo como texto.
- Discordancia no aclarada entre los parámetros totales de los metadatos del Hub (20.480.458.752) y los 35B nominales del nombre y del modelo base; conviene verificarlo antes de dimensionar hardware.
- Riesgo de alucinación inherente a los modelos conversacionales y agénticos: no hay datos de tasas de error en tareas reales.
- Posibles sesgos derivados de los datos de entrenamiento de Qwen4 y del fine-tune de Ant Group, no documentados.
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones de notificación de cambios y conservación de la licencia aplican al redistribuir los pesos cuantizados.
- El modelo base es un fine-tune de terceros: la responsabilidad final de uso en producción recae en el integrador, y el autor de la cuantización declara que todo el crédito del modelo corresponde al Venus Team y a Qwen.
- La plantilla de chat fija `xhigh` como esfuerzo de razonamiento; en entornos con límite de tokens hay que bajarlo explícitamente a `low` o el modelo puede generar respuestas muy extensas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Trecto/Agent-Venus-35BA3B-BCQ-M
- Rama v4: https://huggingface.co/Trecto/Agent-Venus-35BA3B-BCQ-M/tree/v4
- Rama v3: https://huggingface.co/Trecto/Agent-Venus-35BA3B-BCQ-M/tree/v3
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Runtime PreonStar, release v2026.12.30: https://github.com/Trecto34/PreonStar/releases/tag/v2026.12.30
- Formato BCQ: https://github.com/Trecto34/bcq-quant
- Documentación hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
- Skill CUA de Agent-Venus: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Repositorio Agent-Venus: https://github.com/inclusionAI/Agent-Venus
- Cuantización BCQ-M de Qwen4-35B-A3B: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
