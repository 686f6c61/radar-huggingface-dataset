# Snapkitty/summon

## Resumen

Summon no es un modelo de lenguaje, sino un framework de Python instalable vía `pip` para construir modelos de lenguaje ajustados (fine-tuned) de forma "soberana". Lo desarrolla Snapkitty y se publica en Hugging Face bajo la referencia `Snapkitty/summon`, con el código fuente en `github.com/SNAPKITTYWEST/summon`. Su propuesta es envolver Hugging Face PEFT, TRL y bitsandbytes en una cadena fluida e inmutable: `Summon.begin("Nombre")` → `.base()` → `.corpus()` → `.constitutional()` → `.license()` → `.train()` → `.push()`.

El framework está orientado a QLoRA (cuantización 4-bit NF4 con `r=16`, `lora_alpha=32` y módulos objetivo `q_proj/v_proj/k_proj/o_proj`) sobre `SFTTrainer`. Soporta modelos base como Nemotron Mini 4B, Llama 3 8B/70B, Mistral 7B, Phi-3 Mini, Qwen2 7B, Gemma2 9B y Falcon 7B, o cualquier ID de Hugging Face. Su rasgo diferencial es una cadena WORM (write-once-read-many) con hashes SHA-256 que registra cada paso del pipeline (base, corpus, constitución, licencia, entrenamiento, push) en un manifiesto verificable.

La relevancia actual reside en la trazabilidad y reproducibilidad del fine-tuning: el manifiesto permite auditar exactamente qué datos, qué modelo base y qué principios se usaron para generar unos pesos concretos. La licencia del repositorio es AGPL-3.0, lo que condiciona su uso en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: framework de fine-tuning QLoRA sobre modelos transformer de terceros |
| Parametros totales | No aplica (depende del modelo base elegido) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes) para entrenamiento QLoRA |
| Idiomas soportados | No disponible (heredados del modelo base) |
| Licencia | AGPL-3.0 |
| Formato de pesos | No disponible (los pesos resultantes se publican en Hugging Face Hub) |

## Arquitectura y entrenamiento

Summon es un orquestador, no una arquitectura de red. Internamente define tres componentes: `SovereignModel` (cadena fluida inmutable con métodos `.base`, `.corpus`, `.constitutional`, `.license`, `.train`, `.push` y `.manifest`), `Corpus` (constructor de capas JSONL o listas de cadenas con `.layer`, `.layer_raw`, `.seal`, `.export` y `.summary`) y `Trainer` (validación, ejecución y generación de model card). Cada método devuelve una nueva instancia de `SovereignModel` sin mutar la anterior.

El entrenamiento usa QLoRA con cuantización 4-bit NF4 mediante bitsandbytes, `LoraConfig` con `r=16` y `lora_alpha=32` sobre las proyecciones `q_proj`, `v_proj`, `k_proj` y `o_proj`, y `SFTTrainer` de TRL. La cadena WORM con SHA-256 encadena los sellos GENESIS → BASE → CORPUS → CONSTITUTION → LICENSE → TRAIN → PUSH, de modo que cada paso queda vinculado criptográficamente al anterior. Existe un modo `dry_run=True` que valida la configuración sin lanzar entrenamiento ni requerir GPU.

## Capacidades

- Construcción de corpus por capas desde ficheros JSONL o listas de cadenas en memoria, con sellado WORM.
- Fine-tuning QLoRA 4-bit de modelos base de Hugging Face mediante `SFTTrainer`.
- Declaración explícita de principios constitucionales (por ejemplo `["truth", "sovereignty", "evidence", "no_deception"]`) como metadatos del pipeline.
- Gestión de licencia declarada por el usuario en el manifiesto (por ejemplo `apache-2.0` o `sovereign-source-v1`).
- Publicación de pesos y model card en Hugging Face Hub mediante `.push()`.
- Generación de manifiesto verificable con `.manifest()`.
- API funcional e inmutable: cada operación devuelve una nueva instancia.
- Validación previa al entrenamiento mediante `dry_run=True`.
- Compatibilidad con cualquier ID de Hugging Face como modelo base, además de los atajos predefinidos (Nemotron Mini 4B, Llama 3 8B/70B, Mistral 7B, Phi-3 Mini, Qwen2 7B, Gemma2 9B, Falcon 7B).

## Casos de uso

- Auditoría de fine-tuning en entornos regulados: la cadena WORM con SHA-256 permite demostrar qué corpus exacto y qué modelo base produjeron unos pesos concretos, lo que encaja en procesos de cumplimiento y trazabilidad de modelos.
- Creación de modelos de dominio con datos propios: un equipo legal o sanitario puede apilar capas JSONL con documentación interna, sellarlas y entrenar un QLoRA sobre Llama 3 8B o Mistral 7B sin salir de su infraestructura.
- Prototipado rápido de asistentes especializados: la cadena `Summon.begin(...).base(...).corpus(...).train(...)` reduce a una decena de líneas la configuración de un SFT con PEFT y TRL.
- Reproducibilidad de experimentos: el manifiesto sellado permite reconstruir el pipeline exacto a partir de los hashes registrados en cada etapa.
- Publicación de modelos derivados en Hugging Face Hub: `.push()` escribe los pesos y la model card generada automáticamente por `_write_model_card`.
- Validación de configuraciones en CI: `dry_run=True` permite comprobar en pipelines de integración que el corpus, la constitución y la licencia están bien definidos antes de consumir GPU.
- Experimentación con principios de alineación: el método `.constitutional()` permite registrar de forma explícita los principios aplicados al ajuste, útil para comparar variantes de un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base; un QLoRA 4-bit de un modelo de 7-8B requiere del orden de 6-10 GB para entrenamiento, aunque el dato no está publicado en la información proporcionada).
- GPU recomendadas: no disponible en la documentación; el ejemplo usa `device="cuda"`.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el uso de cuantización 4-bit NF4 sugiere que modelos de 7-8B podrían caber en GPUs de consumo con VRAM suficiente, pero no hay datos publicados.
- Opciones de despliegue: el framework no despliega inferencia; produce pesos publicables en Hugging Face Hub que luego pueden servirse con las herramientas habituales (vLLM, llama.cpp, Ollama, TGI), aunque no se mencionan en la documentación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Herramienta | Enfoque | Interfaz | Trazabilidad | Licencia |
|---|---|---|---|---|
| Summon | QLoRA + SFTTrainer con cadena WORM | Cadena fluida inmutable | Manifiesto SHA-256 encadenado | AGPL-3.0 |
| Axolotl | Fine-tuning configurable por YAML | Ficheros de configuración | No disponible en la información | Apache-2.0 (según información pública habitual) |
| Unsloth | Fine-tuning optimizado en memoria | API Python | No disponible en la información | Apache-2.0 (según información pública habitual) |
| TRL + PEFT directo | Librerías base | API Python | No disponible en la información | Apache-2.0 (según información pública habitual) |

Nota: los datos de las alternativas no provienen de la información proporcionada en esta búsqueda y deben verificarse antes de usarse en producción.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene parámetros, contexto ni capacidades de inferencia propias; todo depende del modelo base elegido.
- La licencia AGPL-3.0 es copyleft fuerte: el uso del framework en servicios en red puede obligar a liberar el código derivado, lo que debe evaluarse antes de integrarlo en productos comerciales.
- El campo `license` declarado en el pipeline (por ejemplo `apache-2.0` o `sovereign-source-v1`) es metadato del manifiesto y no sustituye a la licencia real del modelo base ni a la del propio framework.
- No hay información publicada sobre sesgos, alucinación o calidad de los modelos resultantes; dependen íntegramente del modelo base y del corpus introducido.
- El proyecto registra 0 descargas y 0 likes en Hugging Face, sin pipeline declarado ni idiomas declarados, lo que indica ausencia de validación comunitaria.
- La cadena WORM con SHA-256 garantiza integridad de los registros, pero no demuestra por sí sola que el entrenamiento se haya ejecutado realmente con esos datos.
- No hay documentación sobre requisitos de hardware, latencia, throughput ni opciones de despliegue.
- La fecha de creación del repositorio (2026-09-03) y su actualización (2026-10-07) son posteriores a la mayoría de referencias del ecosistema; conviene verificar el estado real del proyecto antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/summon
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/summon
