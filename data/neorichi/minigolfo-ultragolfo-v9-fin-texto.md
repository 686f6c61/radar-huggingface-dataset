# neorichi/minigolfo-ultragolfo-v9-fin-texto

## Resumen

`neorichi/minigolfo-ultragolfo-v9-fin-texto` es un fine-tune derivado de `Iker/UltraGolfo-v9` (proyecto Parametro-Golfo, asociado a ikergarcia1996 y cervanteslabs) publicado por el usuario neorichi. Se enmarca dentro de la familia de modelos en castellano y lenguas cooficiales del Estado (español, catalán, gallego y euskera) impulsada por la comunidad Parametro-Golfo, que publica checkpoints de investigación y sus resultados de evaluación de forma abierta.

El modelo introduce dos modificaciones concretas sobre `ck_100` de UltraGolfo-v9: una mezcla en probabilidad con el checkpoint anterior `ck_075` (0,95·p100 + 0,05·p075) y una penalización de ln 256 nats aplicada a los tokens especiales `<bos>` (id 0) y `<eos>` (id 1) seguida de renormalización. El resultado es una variante orientada a generación de texto cuyo objetivo declarado es reducir el BPB (bits per byte) en el examen común del proyecto con lm-eval 0.4.13 en FP32.

Es relevante ahora por su enfoque metodológico: cada revisión del repositorio corresponde a una configuración distinta, con trazabilidad completa (SHA-256 del prefijo de entrenamiento, comparación directa de BPB frente a la propuesta original #348 y frente a su variante sin mezcla) y con pesos que preservan byte a byte los archivos de la base. El tamaño del repositorio (58,4 GB) y la presencia de múltiples checkpoints (`ck_010` a `ck_100`, más `prev__model.safetensors`) indican un modelo con pesos en precisión alta y varias rutas de evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (detalles de capas y atención no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación usa `max_length=1000`) |
| Tipos de cuantizacion | no disponible (el examen se realiza en FP32) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` y `prev__model.safetensors`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura y el entrenamiento de `UltraGolfo-v9` (checkpoint `ck_100`), del proyecto Parametro-Golfo. Sobre esa base, el autor aplica dos operaciones a nivel de inferencia y configuración: primero mezcla la distribución de probabilidad de salida de `ck_100` con la de `ck_075` mediante una combinación lineal de 0,95·p100 + 0,05·p075 en cada posición; después resta ln 256 nats a los tokens `<bos>` y `<eos>` y renormaliza las probabilidades. Ambas operaciones se implementan mediante código de envoltorio (`modeling_fin_texto_mezcla.GolfoUltraFinTextoMezcla`) registrado en `auto_map.AutoModelForCausalLM`.

Además de los pesos del `ck_100`, la configuración carga `prev__model.safetensors`, que reproduce byte a byte `ck_075/model.safetensors`, necesario para materializar la mezcla. La model card indica que la primera ejecución valida el prefijo de las 500.000 primeras filas (500.500.000 tokens) del shard público `data/train-00000-of-00004.parquet` de `rubenfb23/parametro-golfo-train@afaac338` contra el `prefix_sha256` del config. No se detalla en la información disponible el cómputo total de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO o similares.

## Capacidades

- Generación de texto autorregresiva en español, catalán, gallego y euskera.
- Continuación y documentación multilingüe en las cuatro lenguas cooficiales del Estado.
- Modelado probabilístico de tokens con penalización configurable sobre tokens especiales `<bos>` y `<eos>`.
- Mezcla determinista de distribuciones de probabilidad frente al checkpoint previo (`ck_075`) mediante el parámetro `e7_mezcla_prev`.
- Soporte de carga con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)` sobre el directorio del checkpoint.
- Compatibilidad directa con `lm-eval` 0.4.13 en la evaluación de referencia (BPB y `prefix_token_id=1`).
- No se documentan capacidades de tool calling, agentes, visión o audio en la información disponible.

## Casos de uso

- Evaluación de reformulaciones de checkpoint: el repositorio sirve como referencia para investigar el efecto de mezclas de distribuciones (ck_100 + ck_075) sobre el BPB en el examen común del proyecto Parametro-Golfo, con comparaciones trazables frente a las PR #348, #329 y #325.
- Experimentos de calibración de tokens especiales: la penalización de ln 256 nats sobre `<bos>` y `<eos>` permite estudiar cómo afecta la reasignación de probabilidad de los tokens especiales a la generación abierta en modelos con tokenizador similar al de UltraGolfo.
- Investigación lingüística en lenguas minorizadas: al cubrir español, catalán, gallego y euskera, el modelo puede emplearse para continuar y puntuar texto en corpus de las cuatro lenguas, útil en tareas de modelado de lenguaje y evaluación comparativa entre idiomas.
- Reproducibilidad de resultados: cada revisión fija una configuración (parámetros `e7_mezcla_prev`, `e7_pen_especiales`, `e7_prev_config` y `e7_receta`), por lo que el repo se puede usar para replicar medidas de BPB sin ambigüedad de revisión.
- Generación y continuación de textos largos en español peninsular: la plataforma contempla evaluaciones con `max_length=1000`, y el modelo puede emplearse en tareas de completado y continuación en contextos de hasta el orden de mil tokens.
- Validación de integridad de datos de entrenamiento: el mecanismo de verificación del prefijo de 500.500.000 tokens contra `prefix_sha256` resulta útil para auditar cargas desde el shard público `parametro-golfo-train` en investigación.
- Explotación como fork de referencia: el código del autor (incluido `verificar.py` y los envoltorios `modeling_fin_texto*`) sirve de base para otros experimentos del proyecto Parametro-Golfo que quieran replicar el patrón de mezcla con checkpoint previo.

## Benchmarks y rendimiento

Evaluación de BPB con `lm-eval` 0.4.13 en FP32, `prefix_token_id=1` y `max_length=1000` sobre el examen común del proyecto:

| Configuracion | BPB |
|---|---:|
| Esta configuracion (ck_100 + mezcla 0,05 + penalizacion ln 256 en `<bos>`/`<eos>`) | 0,926648 |
| La #348 (referencia) | 0,927032 |
| x0v (la #348 evaluada por el autor) | 0,927033 |
| Sin la mezcla (ultragolfo-v9-fin-texto, revisión `17a43bf5`) | 0,926810 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 58,4 GB por la inclusión de múltiples checkpoints (`ck_010` a `ck_100`) y de `prev__model.safetensors`; el tamaño del checkpoint activo no se detalla en la model card.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: carga en local mediante `AutoModelForCausalLM.from_pretrained(RUTA, trust_remote_code=True)` sobre la carpeta `ck_100`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada (`GolfoUltraFinTextoMezcla`) puede requerir adaptadores específicos.
- Latencia y throughput: no disponibles. La evaluación proporcionada se realiza en FP32, lo que sugiere un consumo de memoria considerable en GPU de gama alta, pero no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Base | Idiomas | Modificaciones | BPB en examen comun | Licencia |
|---|---|---|---:|---:|---|
| minigolfo-ultragolfo-v9-fin-texto (este) | UltraGolfo-v9 (`ck_100`) | es, ca, gl, eu | Mezcla 0,05 con ck_075 + penalización ln 256 sobre bos/eos | 0,926648 | Apache-2.0 |
| Propuesta #348 | UltraGolfo-v9 (`ck_100`) | no disponible | Configuración original de la PR #348 | 0,927032 | no disponible |
| x0v (#348 evaluada por el autor) | UltraGolfo-v9 (`ck_100`) | no disponible | Replicación del examinador | 0,927033 | no disponible |
| ultragolfo-v9-fin-texto, revisión `17a43bf5` | UltraGolfo-v9 (`ck_100`) | no disponible | Sin la mezcla con ck_075, resto igual | 0,926810 | Apache-2.0 |

La diferencia observada entre esta configuración y la #348 es de 0,000384 BPB a favor de este repositorio en el examen reportado; respecto a la variante sin mezcla en la misma serie (`17a43bf5`), la mezcla con `ck_075` empeora ligeramente el BPB (0,926810 frente a 0,926648). No se ofrecen en la información disponible comparaciones con otros modelos fuera del proyecto Parametro-Golfo.

## Limitaciones y advertencias

- El uso de `trust_remote_code=True` es obligatorio para cargar el checkpoint, por lo que se ejecuta código propio y del autor base; conviene revisarlo antes de producción.
- La mezcla requiere `prev__model.safetensors` en la misma carpeta que `config.json`; sin ese fichero la inferencia fallará o dará resultados no equivalentes.
- La primera ejecución descarga un shard público de `rubenfb23/parametro-golfo-train` y extrae el prefijo de 500.000 filas (500.500.000 tokens) para verificar el SHA-256 contra `prefix_sha256`; este paso requiere acceso a red y espacio temporal.
- Las dos modificaciones son de naturaleza probabilística y no alteran los pesos; no existe un entrenamiento específico que alinee el modelo con una tarea objetivo distinta a la de generación de texto.
- No se documentan sesgos conocidos del checkpoint base ni estudios de alucinación; el modelo base es de investigación y no se recomienda usarlo en producción sin evaluación propia.
- La licencia Apache-2.0 permite uso comercial, pero los ficheros heredados de `Iker/UltraGolfo-v9@f003b871` conservan su propia licencia y condiciones; conviene revisar la base antes de un uso comercial.
- La cobertura de idiomas (es, ca, gl, eu) puede no ser homogénea y no se ofrecen métricas por idioma en la información disponible.
- Las evaluaciones son de BPB con `lm-eval` 0.4.13 en FP32 sobre un único examen; no se reportan benchmarks generativos ni de instrucciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neorichi/minigolfo-ultragolfo-v9-fin-texto
- Modelo base: https://huggingface.co/Iker/UltraGolfo-v9 (revisión `f003b871` citada en la model card)
- Código y comprobaciones: https://github.com/Neorichi/parametro-golfo/tree/experimento/ultragolfo-v9-fin-texto/experimentos/ultragolfo-v9-fin-texto
- Prerregistro (carpeta de la PR #351): https://github.com/Neorichi/parametro-golfo/tree/5215de6f96fdff0cfc7df74f1197b722cd23b29f/experimentos/golfo-ultra-fin-texto
- PRs de código y envío en cervanteslabs: https://github.com/cervanteslabs/parametro-golfo/pulls?q=ultragolfo-v9-fin-texto
- PR #348 (referencia base): https://github.com/cervanteslabs/parametro-golfo/pull/348
- PR #347 (referencia base): https://github.com/cervanteslabs/parametro-golfo/pull/347
- PR #329 (ck_075 de llull-v6): https://github.com/cervanteslabs/parametro-golfo/pull/329
- PR #325 (penalización de tokens especiales): https://github.com/cervanteslabs/parametro-golfo/pull/325
- PR #288 y #289 (idea de mezcla con corte anterior): https://github.com/cervanteslabs/parametro-golfo/pull/288 y https://github.com/cervanteslabs/parametro-golfo/pull/289
- Shard de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train (revisión `afaac338`)
