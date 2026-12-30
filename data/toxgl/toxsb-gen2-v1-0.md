# ToxGl/ToxSB-Gen2-v1.0

## Resumen

ToxSB Gen 2 v1.0 es un modelo de lenguage especializado en programacion de sistemas y backend, desarrollado por ToxGl y derivado por fine-tuning de Qwen/Qwen3.5-4B. Forma parte de la familia open-weights ToxSB v1.0 (que abarca modelos de 5,34B a 9,08B de parametros) y esta orientado a generacion de codigo en ISO C, Python, TypeScript y SQL, manteniendo un rendimiento general cercano al modelo base.

El modelo suma 6.478.631.072 parametros (etiquetado como 6.48B en la model card) y se distribuye en formato safetensors con codigo personalizado (`trust_remote_code=True`). Su relevancia actual reside en que mejora de forma medible al base en tareas de backend (de 49,8% a 52,8% en un conjunto combinado de 621 tareas, con p=0,0344) manteniendo licencia Apache 2.0, lo que permite uso comercial.

La model card publica una matriz de cuantizacion automatica segun VRAM de GPU (de 6 GB a 24+ GB) y un motor de inferencia propio (`toxsb`) con servidor compatible con la API de OpenAI, orientado a integrarse en agentes de programacion como Hermes, OpenCode, Cline o Aider.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (detalle de capas no disponible) |
| Parametros totales | 6.478.631.072 (6,48B) |
| Parametros activos | No aplicable (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (INT4 g64 + INT8 lm_head), int4_g32, int4_mixed (INT8/INT4 g64), int8 (W8A16), bf16, nf4 (GPU legacy) |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 13,0 GB |
| Libreria | transformers (con `custom_code`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen3.5-4B, por lo que hereda la arquitectura transformer del base. No se detalla en la informacion disponible el numero de capas, dimensiones de atencion ni si se emplearon tecnicas como atencion lineal o decodificacion especulativa. La model card no especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion destacable es de tipo ingenieria de despliegue: un motor de inferencia propio (`toxsb`) con cuantizacion automatica por VRAM, kernels nativos INT8 en Triton (W8A16) y un servidor local con API compatible con OpenAI. Las evaluaciones publicadas indican que el fine-tuning preserva el rendimiento de generacion general del base mientras mejora tareas especificas de backend y SQL.

## Capacidades

- Generacion de codigo en ISO C, Python, TypeScript y SQL (backend y sistemas).
- Razonamiento de programacion con modo de pensamiento activable (`enable_thinking=True` en la plantilla de chat).
- Generacion de repositorios SQLite con pooling de conexiones y modo WAL (ejemplo de la model card).
- Uso conversacional con plantilla de chat y soporte de system prompt.
- Integracion con agentes de programacion mediante servidor local compatible con OpenAI (Hermes, OpenCode, Cline, Roo, Continue, Aider).
- Capacidades multilingues limitadas a ingles y ruso.
- No dispone de vision, audio ni tool calling documentado explicitamente en la informacion disponible.

## Casos de uso

- Generacion de codigo de backend en produccion: el modelo puede emitir modulos Python, TypeScript o C para servicios y APIs, y su rendimiento en HumanEval+ (84,8%) y MultiPL-E TS (82,4%) lo hace adecuado para autocompletado y generacion de funciones.
- Migracion y refactorizacion SQL: con una puntuacion de 17,3% en BIRD-SQLite, resulta util en tareas de traduccion entre dialectos SQL y generacion de consultas sobre esquemas existentes en entornos asistidos.
- Asistentes de programacion integrados en IDE: usando el servidor local `toxsb serve` con configuracion para Cline, Continue o Aider, el modelo se incorpora como backend de autocompletado con latencias de 70-97 tok/s en GPUs de 10 GB.
- Automatizacion de tareas de sistemas en C: tareas como implementar utilidades de linea de comandos, parsers o estructuras de datos en C se benefician del rendimiento especifico del modelo en McEval-C (62,0%).
- Generacion de tests y documentacion tecnica: el modelo puede producir pruebas unitarias y comentarios dentro de un flujo conversacional, siempre que se le proporcione el codigo de referencia.
- Entrenamiento y evaluacion comparativa de tecnicas de cuantizacion: la matriz publicada por VRAM facilita experimentos reproducibles con int4, int8 y bf16 sobre el mismo checkpoint.

## Benchmarks y rendimiento

Todos los resultados se midieron en BF16 puro bajo arneses y presupuestos de tokens identicos.

| Benchmark | Qwen3.5-4B (base) | ToxSB Gen 2 v1.0 | Delta |
|---|---:|---:|---:|
| Combined Backend (621 tareas) | 309/621 (49,8%) | 328/621 (52,8%) | +19 (p=0,0344) |
| HumanEval+ (164) | 136/164 (82,9%) | 139/164 (84,8%) | +3 |
| MultiPL-E TS (159) | 130/159 (81,8%) | 131/159 (82,4%) | +1 |
| BigCodeBench-Hard (148) | 27/148 (18,2%) | 32/148 (21,6%) | +5 (+3,4 pp) |
| BIRD-SQLite (150) | 18/150 (12,0%) | 26/150 (17,3%) | +8 (+5,3 pp) |
| McEval-C (50) | 22/50 (44,0%) | 31/50 (62,0%) | +9 |

Notas adicionales: en HumanEval+ a 4096 tokens la model card reporta 86,6% en BF16 y 87,8% en `int4_mixed` (correspondiente a Gen 4). En MultiPL-E TS a 4096 tokens se reporta 83,6% en Gen 4.

## Requisitos de hardware

- VRAM segun cuantizacion: int4 ~4,6 GB, int4_g32 ~4,9 GB, int4_mixed ~5,7 GB, int8 ~7,5 GB, bf16 ~13,0 GB.
- GPU recomendadas: RTX 3060/4050 Laptop (6 GB), RTX 3070/4060 8 GB, RTX 3080 10 GB / 3060 12 GB / 4070 12 GB, RTX 4060 Ti 16 GB / 4080 / 5080, y RTX 3090 / 4090 / 5090 / A100 para BF16.
- Cabe en GPU de consumo: si, desde 6 GB con int4. En GPU legacy (RTX 20xx, sm < 8.0) se puede usar nf4 (~4,6 GB) instalando `toxsb[legacy-gpu]`.
- Opciones de despliegue: `toxsb serve gen2` (servidor local con API OpenAI), `transformers` con `trust_remote_code=True`. No soporta GGUF, llama.cpp ni Ollama en la informacion disponible.
- Rendimiento medido en RTX 3080 10 GB: 86,5-97,8+ tok/s con int4; ~80-90+ tok/s con int4_g32; 70,3-75,2+ tok/s con int4_mixed; ~55-75+ tok/s con int8.
- Plataformas verificadas: NVIDIA CUDA en Windows nativo (sin WSL) y Linux. AMD ROCm y Apple Silicon MPS marcados como experimentales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ToxSB Gen 2 v1.0 | 6,48B | no disponible | Base en el clon de Qwen3.5-4B; mejora de +19 tareas en backend | Apache 2.0 | Hugging Face, motor toxsb |
| Qwen/Qwen3.5-4B | ~4B (no disponible exacto) | no disponible | Referencia base de los benchmarks | Apache 2.0 | Hugging Face |
| ToxSB Gen 4 (mismo repositorio) | no disponible | no disponible | Mejor ligeramente en HumanEval+ (86,6% BF16) y MultiPL-E TS (83,6%) | Apache 2.0 | Hugging Face, motor toxsb |
| ToxSB Gen 1 (mismo repositorio) | no disponible | no disponible | Referencia historica en McEval-C (44,0%) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Techo de conocimiento general: el conocimiento no relacionado con programacion se mantiene cercano al de Qwen3.5-4B, por lo que no es un modelo adecuado para tareas generalistas.
- Sin soporte para GGUF, llama.cpp ni Ollama: requiere el motor `toxsb` o `transformers` con `trust_remote_code=True`, lo que limita su adopcion en pilas existentes.
- Plataformas: AMD ROCm y Apple Silicon MPS estan marcados como experimentales; no se recomienda su uso en produccion sobre esas plataformas.
- Idiomas: solo ingles y ruso. No hay soporte documentado para castellano, lo que limita aplicaciones en mercados hispanohablantes.
- Riesgo de alucinacion comun a modelos de 4-6B; en tareas de generacion SQL y backend conviene validacion automatizada (tests, ejecucion en sandbox).
- Restricciones de marca: el nombre `ToxSB` esta reservado exclusivamente a lanzamientos oficiales de ToxGL; los derivados deben usar otro nombre y puede indicarse "based on".
- Sin informacion publica sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- El codigo personalizado (`custom_code`) supone una superficie de ejecucion adicional; auditar antes de despliegues sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/ToxGl/ToxSB-Gen2-v1.0
- Repositorio del motor y logs de evaluacion: https://github.com/ToxGL/toxsb
- Directorio de benchmarks: https://github.com/ToxGL/toxsb/tree/main/benchmarks
- Familia de modelos ToxSB: https://huggingface.co/ToxGl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
