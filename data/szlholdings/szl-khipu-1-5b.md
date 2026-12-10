# SZLHOLDINGS/SZL-Khipu-1.5B

## Resumen

SZL-Khipu-1.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct desarrollado por SZLHOLDINGS. El modelo está orientado a la generación de planes de recuperación (retrieval plans) de carácter propositivo sobre identificadores proporcionados externamente, dentro de un marco que el autor denomina "governed-agent". Es decir, no se plantea como un asistente general, sino como un componente que propone secuencias de recuperación de información que después deben validarse y autorizarse de forma externa.

El modelo hereda la arquitectura transformer densa de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parámetros totales según los pesos en safetensors, y se distribuye bajo licencia Apache 2.0. El entrenamiento se realizó mediante QLoRA sobre el checkpoint base, según las etiquetas del repositorio. El idioma declarado es únicamente inglés.

La relevancia del modelo es limitada y debe enmarcarse con cautela: la propia model card marca el artefacto como "Research · release blocked" y declara de forma explícita que la publicación no está habilitada (`publication_eligible: false`). El autor documenta un resultado de abstención de 2/6 que actúa como bloqueante de publicación, y advierte de que los recuentos sintéticos de contratos generados por el propio autor no establecen capacidad general ni garantía de rechazo. Se trata, por tanto, de un artefacto de investigación con evidencia interna acotada, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, decoder-only) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct, no confirmada por el autor) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; el ajuste se realizo con QLoRA) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen/Qwen2.5-1.5B-Instruct, que emplea una arquitectura transformer decoder-only densa de la familia Qwen2. La adaptacion se realizo mediante QLoRA, segun las etiquetas del repositorio (`qlora`). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales.

La model card describe el objetivo como la generacion de "proposal-only retrieval plans over supplied handles", es decir, planes de recuperacion que solo proponen y que requieren validacion y autorizacion externas. El autor insiste en que la tarjeta no establece ningun endpoint desplegado ni ejecucion autonoma. El repositorio incluye artefactos de evidencia (recibos de entrenamiento y evaluacion firmados, manifiestos de reproduccion y un fichero de publicacion) con hashes SHA-256, pero el propio autor aclara que esa documentacion acredita integridad de registros, no verificacion de bytes de pesos, evaluacion independiente ni cualificacion en tiempo de ejecucion.

## Capacidades

- Generacion de texto en ingles sobre la base de Qwen2.5-1.5B-Instruct.
- Generacion de planes de recuperacion propositivos sobre identificadores (handles) suministrados por el usuario, segun la descripcion del autor.
- Comportamiento orientado a la abstencion en ciertos escenarios (el autor reporta un resultado de abtencion de 2/6, que trata como bloqueante).
- Integracion con transformers y text-generation-inference (tags del repositorio).
- Soporte de tool calling / function calling: no disponible de forma confirmada para este fine-tune.
- Soporte de agentes multi-paso: el autor lo enmarca como "governed-agent", pero no documenta ejecucion autonoma ni capacidades de agente verificadas.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado de pipelines de recuperacion gobernada: el modelo puede generar propuestas de secuencias de recuperacion sobre un conjunto de handles definido por el desarrollador, que luego se validan en una capa externa antes de ejecutarse. Es adecuado por su tamano reducido y su orientacion explicita a "proposal-only".
- Investigacion sobre abstenccion y rechazo: dado que el autor documenta un resultado de abstencion de 2/6, el modelo puede usarse como banco de pruebas para estudiar comportamiento de rechazo en agentes de recuperacion, siempre con validacion humana.
- Evaluacion de marcos de evidencia y trazabilidad: el repositorio incluye recibos firmados y manifiestos de reproduccion, lo que permite estudiar practicas de auditoria de artefactos de modelos en entornos de investigacion.
- Experimentos academicos sobre fine-tuning con QLoRA: al ser un fine-tune de un modelo pequeno (1.5B) sobre Qwen2.5, sirve como caso de estudio reproducible de adaptacion de bajo coste.
- Generacion de texto en ingles de proposito general en entornos de laboratorio: hereda las capacidades conversacionales del base, util para pruebas internas sin requisitos de produccion.
- Docencia y formacion sobre agentes gobernados: el modelo y su documentacion de evidencia pueden usarse como material didactico sobre separacion entre propuesta, validacion y autorizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta un resultado interno de abstencion de 2/6 y advierte de que los recuentos sinteticos no establecen capacidad general. No se ofrecen cifras de MMLU, HumanEval, GSM8K ni de evaluaciones comparables.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1,6-2 GB para pesos; en 4 bits, alrededor de 1 GB para pesos mas overhead.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM para fp16 (por ejemplo, RTX 3060, RTX 4060, RTX 4070); para cuantizacion 4/8 bits basta con GPUs de 4-6 GB.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 6 GB o mas en fp16, y en GPUs de gama baja con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag del repositorio), llama.cpp/Ollama mediante conversion a GGUF (no publicada por el autor, requeriria conversion propia).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B | 1.543.714.304 | no disponible | apache-2.0 | Hugging Face (research, release blocked) | Fine-tune QLoRA de Qwen2.5-1.5B-Instruct orientado a retrieval gobernado |
| Qwen2.5-1.5B-Instruct | 1.5B aprox. | no disponible en esta ficha | apache-2.0 | Hugging Face | Modelo base, asistente general, ampliamente adoptado |
| Qwen2.5-0.5B-Instruct | 0.5B aprox. | no disponible en esta ficha | apache-2.0 | Hugging Face | Alternativa mas ligera de la misma familia |
| Llama 3.2 1B Instruct | 1B aprox. | no disponible en esta ficha | licencia Llama | Hugging Face | Alternativa de tamano similar de otro ecosistema |

La comparacion se limita a parametros, licencia y disponibilidad; no hay datos de rendimiento publicados para SZL-Khipu-1.5B que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El autor declara el artefacto como "Research · release blocked" y `publication_eligible: false`; no esta pensado para produccion.
- El resultado de abstencion de 2/6 se documenta como bloqueante de publicacion.
- Los recuentos sinteticos de contratos generados por el propio autor no establecen capacidad general ni garantia de rechazo.
- Los planes generados requieren validacion y autorizacion externas; la tarjeta no establece endpoint desplegado ni ejecucion autonoma.
- Idioma limitado al ingles; no se declaran capacidades multilingues.
- Riesgo de alucinacion inherente a un modelo de 1.5B y a la generacion de planes de recuperacion; el diseno "proposal-only" mitiga parcialmente el riesgo pero no lo elimina.
- No hay verificacion independiente de pesos, firmantes ni cualificacion en tiempo de ejecucion segun el propio autor.
- La documentacion de evidencia acredita integridad de registros, no rendimiento ni seguridad.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el estado "release blocked" y las advertencias del autor desaconsejan su uso en produccion sin evaluacion propia.
- No se publican variantes cuantizadas ni datos de contexto confirmados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- Snapshot inmutable del repositorio: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/tree/7328262402e05b10bffa16cf6446da504b05f666
- Command Lab (Space): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Fuente canonica (GitHub): https://github.com/szl-holdings/szl-forge/tree/main/khipu
- README revisado (GitHub): https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/khipu/card/README.md
- Baseline de autoria revisada: https://github.com/szl-holdings/szl-forge/blob/2f1f7636acf4e77d87de34319c34507f9441dc71/khipu/card/README.md
- Solicitud de soporte de proveedor: https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/12781
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/training_receipt.signed.json
- Recibo de evaluacion: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/eval_receipt.signed.json
- Reproduccion de evaluacion: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/repro/agent-run-2026-07-16/eval-navigate-0.json
- Fichero de publicacion: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/publication.json
- Manifiesto de reproduccion: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/repro/MANIFEST.json
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
