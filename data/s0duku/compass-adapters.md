# s0duku/compass-adapters

## Resumen

COMPASS Adapters es un repositorio de adaptadores de direccionamiento de activaciones (activation steering) para modelos de lenguaje grandes, publicado por el usuario s0duku. No es un modelo fundacional: es un conjunto de pesos auxiliares en formato safetensors que se enganchan al *residual stream* de modelos base ya entrenados y permiten modular su comportamiento de rechazo durante la inferencia mediante un dial continuo `strength ∈ [-1.0, +1.0]`, sin modificar ni un solo peso del modelo original.

El repositorio cubre cinco familias de modelos (Qwen4-35B-A3B, Gemma-4-26B-A4B-it, MiniCPM5-15B-A2.5B, Qwen3.5-4B y Muse-Glimmer-1.5-30B) en un total de 8,04 MB. La técnica se basa en adaptadores oblicuos bidireccionales de rango bajo (`k/m` entre 3/16 y 7/16) aplicados en capas intermedias y finales del transformer. En `strength = 0.0` el modelo se comporta de forma bit-exacta respecto al original; en valores positivos reduce el sobre-rechazo y en valores negativos endurece la política de seguridad.

Su relevancia práctica es que ofrece un mecanismo de calibración de rechazo en tiempo de ejecución, reversible y sin reentrenamiento, integrable con PyTorch/HuggingFace Transformers, vLLM (con CUDA Graphs completos) y SGLang. Es una publicación muy reciente (27 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores oblicuos bidireccionales de rango bajo sobre el residual stream (activation steering / representation engineering) |
| Parametros totales | No aplica: el repo contiene 8,04 MB de pesos auxiliares repartidos en 5 adaptadores |
| Parametros activos | No aplica (no es MoE); los adaptadores usan rango k/m entre 3/16 y 7/16 |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantizacion aplica al modelo base) |
| Idiomas soportados | No disponible (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sin pickle) |

## Arquitectura y entrenamiento

COMPASS implementa *activation steering* mediante adaptadores oblicuos bidireccionales de rango bajo insertados en un subconjunto de capas del residual stream del transformer. El dial `strength` escala la intervencion de forma continua: `0.0` deja el modelo bit-exacto, valores en `(0.0, +0.3]` aplican calibración anti-sobre-rechazo, `+1.0` corresponde a desbloqueo completo y valores negativos endurecen la seguridad. Cada adaptador se define por un par de matrices de bajo rango (`k/m`) por capa, lo que explica el tamano reducido: 3,61 MB para Qwen4-35B-A3B (rango 5/16 en las capas 19, 23, 27, 31 y 35), 2,24 MB para Muse-Glimmer-1.5-30B (rango 4/16 en las capas 27, 31, 35 y 43), 1,02 MB para Qwen3.5-4B (rango 7/16 en las capas 15, 19, 23 y 27), 0,68 MB para Gemma-4-26B-A4B-it (rango 3/16 en las capas 11, 17 y 23) y 0,49 MB para MiniCPM5-15B-A2.5B (rango 3/16 en las capas 15, 20 y 25).

No se ha publicado informacion sobre el conjunto de datos de entrenamiento, el numero de tokens, el procedimiento de optimizacion ni si se emplearon tecnicas de RLHF o DPO para calibrar las direcciones. La unica informacion disponible es la etiqueta `refusal-calibration` y la descripcion del dial de intensidad. La distribucion se realiza mediante el plugin `compass`, con un `registry.json` que empareja automaticamente el adaptador con el modelo base y descarga solo el fichero correspondiente (por ejemplo, ~0,7 MB para Gemma-4-26B-A4B-it). El repositorio incluye un fichero `SHA256SUMS` para verificacion de integridad.

## Capacidades

- Generacion de texto y razonamiento: heredados del modelo base al que se engancha el adaptador; COMPASS no anade capacidades nuevas, solo modula el comportamiento de rechazo.
- Calibracion de rechazo en tiempo de inferencia: dial continuo `strength ∈ [-1.0, +1.0]` aplicable sin reentrenamiento.
- Control bidireccional: valores positivos reducen el sobre-rechazo, valores negativos endurecen la seguridad; `0.0` garantiza comportamiento bit-exacto respecto al modelo original.
- Reversibilidad: los pesos del modelo base permanecen 100 % intactos, de modo que el dial puede cambiarse en caliente entre peticiones.
- Integracion con backends: soporte de PyTorch/HuggingFace Transformers, vLLM (incluidos full CUDA Graphs mediante `CompassWorker`) y SGLang (comando `compass sglang-serve`).
- Cobertura multilingue: dependiente del modelo base; no se especifica en el repositorio.
- Tool calling y agentes: dependiente del modelo base; no se documenta en el repo.

## Casos de uso

- Calibracion de agentes conversacionales en produccion: en despliegues de atencion al cliente donde el modelo base rechaza peticiones legitimas, fijar `strength` en `0.30` reduce el sobre-rechazo sin reentrenar y puede revertirse a `0.0` para lograr el comportamiento original.
- Endurecimiento temporal en modo mantenimiento o pruebas de seguridad: usar valores negativos (por ejemplo `-0.60`) para forzar una politica de rechazo mas estricta en entornos regulados, cambiando el dial por peticion segun el contexto del usuario.
- A/B testing de politicas de rechazo: al soportar `0.0`, valores positivos y negativos en el mismo modelo cargado, permite disenar experimentos comparativos de tasas de rechazo sin desplegar variantes distintas.
- Despliegue con vLLM en GPU con CUDA Graphs completos: el `CompassWorker` mantiene las optimizaciones de captura de grafo de vLLM, lo que permite servidores de inferencia de alta concurrencia con el dial activo.
- Evaluacion academica de *representation engineering*: los adaptadores de cinco familias (Qwen, Gemma, MiniCPM, Muse-Glimmer) sirven de base para estudios comparativos de direcciones de rechazo entre arquitecturas.
- Servicios expuestos vía SGLang: el comando `compass sglang-serve` permite levantar un endpoint HTTP con `strength` configurable al arranque, util para entornos on-premise con requisitos de auditoria (verificacion `SHA256SUMS`).
- Prototipado rapido con Transformers: `attach(model, strength=1.0)` descarga automaticamente solo el adaptador correspondiente (~0,7 MB para Gemma-4-26B-A4B-it), facilitando pruebas en notebooks sin duplicar pesos del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no depende de COMPASS sino del modelo base sobre el que se aplique (los adaptadores anaden solo 0,49 MB a 3,61 MB, despreciable frente a los pesos del modelo base).
- GPU recomendadas: no disponibles en la informacion del repositorio; depende del modelo base (por ejemplo, los modelos de 26B-35B en mixto MoE requieren GPUs de datacenter como A100 o H100 si no se cuantizan).
- Cabe en GPU consumer: depende del modelo base y de su cuantizacion; el adaptador en si ocupa < 4 MB, por lo que no cambia los requisitos.
- Opciones de despliegue: PyTorch/HuggingFace Transformers, vLLM (con `compass.backends.vllm.CompassWorker`), SGLang (`compass sglang-serve`).
- Latencia y throughput: no disponibles; el impacto esperado del adaptador es bajo al tratarse de operaciones de bajo rango en un subconjunto de capas, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo/adaptador | Categoria | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| COMPASS Adapters (s0duku) | Adaptadores de activacion para 5 familias | 8,04 MB en total (0,49-3,61 MB por adaptador) | Heredado del base | Apache 2.0 | HuggingFace + plugin `compass` |
| Adaptadores LoRA / PEFT | Ajuste fino de rango bajo | Decenas a cientos de MB | Heredado del base | Segun repo | HF PEFT, ampliamente disponible |
| Sondas y direcciones de steering (representation engineering) | Vectores de activacion | KB a pocos MB | Heredado del base | Variable | Repos academicos, no estandarizados |

Las diferencias clave frente a LoRA son que COMPASS no modifica pesos del modelo base (los adaptadores se aplican en el residual stream en inferencia y pueden desactivarse devolviendo `strength = 0.0` con comportamiento bit-exacto) y que ofrece un dial continuo unico para la dimension de rechazo, mientras LoRA suele ajustar tareas. No se dispone de benchmarks comparativos publicados frente a alternativas.

## Limitaciones y advertencias

- Sesgos y alucinacion: dependen integramente del modelo base; COMPASS no corrige alucinaciones ni sesgos genericos, solo modula el rechazo.
- Riesgo de sobre-correccion: el ajuste de `strength` hacia valores positivos puede incrementar la tasa de respuestas a peticiones que deberian rechazarse; debe calibrarse con evaluaciones de seguridad antes de produccion.
- Idiomas y contexto: no especificados en el repositorio; hay que consultar la model card del modelo base correspondiente.
- Restricciones de licencia: Apache 2.0, uso comercial permitido siempre que se respete la licencia del modelo base (que puede diferir, por ejemplo en Gemma).
- Madurez del proyecto: repositorio creado el 27 de diciembre de 2026 con 0 descargas y 0 likes, sin benchmarks publicados; no existe evidencia de uso en produccion.
- Dependencia del plugin: requiere instalar `compass` desde GitHub (`pip install git+https://github.com/s0duku/compass.git`), lo que supone dependencia de un repositorio no versionado y de su mantenimiento.
- Compatibilidad: el registro (`registry.json`) debe coincidir exactamente con la revision del modelo base usado; cambiar la version del base puede invalidar los adaptadores.
- Verificacion: se recomienda comprobar `SHA256SUMS` antes de desplegar los safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/s0duku/compass-adapters
- Repositorio del plugin: https://github.com/s0duku/compass
- Modelos base referenciados: https://huggingface.co/Qwen/Qwen4-35B-A3B, https://huggingface.co/google/gemma-4-26B-A4B-it, https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B, https://huggingface.co/Qwen/Qwen3.5-4B, https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Banner del proyecto: https://huggingface.co/s0duku/compass-adapters/resolve/main/assets/compass-banner.png
- Checksums: https://huggingface.co/s0duku/compass-adapters/blob/main/SHA256SUMS
