# positron-ai/granite-4.2-8b

## Resumen

`positron-ai/granite-4.2-8b` es un espejo (mirror) literal del modelo `ibm-granite/granite-4.2-8b` de IBM, republicado por Positron AI con el unico proposito de servir como fuente de descarga anonima y fijada a una revision concreta para sus pipelines de integracion continua (CI). No se ha modificado ningun archivo de pesos ni de configuracion: la unica diferencia respecto al repositorio original es el `README.md`, y la model card original se conserva como `README.upstream.md`.

El modelo subyacente es un transformer denso de 8.791.592.960 parametros (aproximadamente 8,8 mil millones) publicado bajo licencia Apache 2.0, con pesos en formato safetensors repartidos en cuatro shards que suman unos 17,6 GB en el repositorio. El espejo fija la revision `a7042144125ce5ae64f89610e8289647fc000b9a` de `ibm-granite/granite-4.2-8b` y verifica los hashes (LFS sha256 y git blob sha1) de cada archivo antes y despues de la subida.

Su relevancia es operativa mas que tecnica: permite a equipos de CI descargar los pesos de forma reproducible sin depender de cambios, restricciones de acceso o limites de tasa del repositorio upstream. Para cualquier evaluacion de capacidades, benchmarks o uso en produccion, la referencia canonica sigue siendo `ibm-granite/granite-4.2-8b`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base: `ibm-granite/granite-4.2-8b`; detalles de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 8.791.592.960 (8,8 B, segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos del repo estan en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards: `model-00001-of-00004.safetensors` a `model-00004-of-00004.safetensors`, con `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La informacion proporcionada no incluye la arquitectura detallada del modelo subyacente `ibm-granite/granite-4.2-8b`: no se especifican numero de capas, dimensiones ocultas, mecanismo de atencion, ni datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). El unico dato estructural disponible es el recuento de parametros (8,79 B) y que se trata de un modelo denso, dado que no se declaran parametros activos.

El repositorio incluye artefactos que sugieren soporte de modo razonamiento: `granite_thinking_parser.py` (4.649 bytes), un parser dedicado para etiquetas think, asi como `chat_template.jinja` y `generation_config.json`. Tambien contiene un archivo de firma `model.sig`, lo que indica que los pesos upstream van firmados. No hay informacion sobre innovaciones tecnicas (decodificacion especulativa, atencion lineal, etc.) en el material disponible.

## Capacidades

- Generacion de texto autoregresiva (capacidad base de un LLM denso de 8,8 B).
- Modo razonamiento con etiquetas think, inferido de la presencia de `granite_thinking_parser.py` y de la nomenclatura del modelo, aunque la model card accesible no lo detalla.
- Soporte de plantilla de chat (`chat_template.jinja`), lo que indica conversacion multi-turno.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Descarga reproducible en CI/CD: fijar la revision `a7042144125ce5ae64f89610e8289647fc000b9a` en scripts de integracion continua para evitar que cambios upstream rompan builds o tests de evaluacion; el espejo elimina la dependencia de gating y rate limits.
- Evaluacion comparativa interna: usar el espejo como fuente estable de pesos para ejecutar suites de evaluacion propias (perplejidad, tareas especificas) sin que los resultados cambien por actualizaciones del modelo base.
- Generacion de texto en aplicaciones de servidor: un modelo denso de 8,8 B en safetensors se puede servir con frameworks estandar (vLLM, TGI) en GPUs de 24 GB o superiores, adecuado para resumen, redaccion y clasificacion.
- Asistentes conversacionales: la plantilla de chat incluida permite desplegar dialogos multi-turno; la longitud de contexto real debe consultarse en el repositorio upstream antes de dimensionar.
- Modo razonamiento en pipelines de analisis: el parser de etiquetas think permite separar el razonamiento interno de la respuesta final en aplicaciones que requieran trazabilidad.
- Base para ajuste fino: al ser Apache 2.0 y estar en safetensors, sirve como punto de partida para fine-tuning con PEFT/LoRA en tareas de dominio especifico.
- Verificacion de integridad de artefactos: los hashes documentados (LFS sha256 y git sha1 por archivo) permiten auditar que los pesos descargados coinciden byte a byte con el upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo indica explicitamente que no se reportan resultados de evaluacion y que ninguno debe atribuirse a este repositorio. Para benchmarks del modelo subyacente, consultar `ibm-granite/granite-4.2-8b`.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 17,6 GB solo para pesos, mas KV cache y activaciones; en la practica se necesitan unos 20-24 GB para contexto moderado.
- Cuantizacion a 8 bits: aproximadamente 9-10 GB de pesos; a 4 bits: aproximadamente 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para produccion; una RTX 4090 (24 GB) es suficiente para bf16 con contexto moderado o para cuantizaciones de 8/4 bits con contexto amplio.
- Consumer GPU: cabe en RTX 3090/4090 (24 GB) en bf16 con margen ajustado, y con holgura en cuantizacion 8 o 4 bits; en GPUs de 16 GB solo en cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI y transformers para los safetensors del repo; llama.cpp, Ollama y LM Studio requieren conversiones a GGUF (no incluidas en este repositorio).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, idiomas) del modelo subyacente en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa fiable. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| positron-ai/granite-4.2-8b (espejo) | 8,79 B | no disponible | Apache 2.0 | Hugging Face (espejo CI) |
| ibm-granite/granite-4.2-8b (upstream) | 8,79 B | no disponible | Apache 2.0 | Hugging Face (canonico) |
| Alternativas de ~8 B (p. ej. Llama 3.1 8B, Qwen2.5 7B) | ~7-8 B | no disponible en esta ficha | licencias propias | no comparado aqui |

La unica diferencia relevante entre el espejo y el upstream es el `README.md`; en parametros, licencia y pesos son identicos.

## Limitaciones y advertencias

- Este repositorio es exclusivamente una fuente de descarga para CI: no es un canal de adquisicion para procesamiento de pesos ni debe usarse como `bf16_source`; el sujeto canonico es `ibm-granite/granite-4.2-8b`.
- No se reportan resultados de evaluacion en este repositorio y ninguno debe atribuirse a el.
- Sesgos conocidos: no disponible en la informacion proporcionada (dependen del modelo upstream).
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los LLM de este tamano.
- Limitaciones de contexto e idioma: no disponibles; deben consultarse en la model card upstream.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos completos del upstream.
- El espejo esta fijado a una revision concreta; no recibira actualizaciones del upstream salvo que Positron AI lo republique.
- Los archivos `granite_thinking_parser.py` y `model.sig` son artefactos auxiliares; su comportamiento no esta documentado en la informacion disponible.

## Enlaces

- Repositorio del espejo: https://huggingface.co/positron-ai/granite-4.2-8b
- Repositorio upstream (canonico): https://huggingface.co/ibm-granite/granite-4.2-8b
- Revision fijada upstream: `a7042144125ce5ae64f89610e8289647fc000b9a`
