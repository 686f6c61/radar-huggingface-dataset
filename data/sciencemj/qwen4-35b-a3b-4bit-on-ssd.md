# sciencemj/Qwen4-35B-A3B-4bit-on-ssd

## Resumen

Qwen4-35B-A3B-4bit-on-ssd es una redistribucion no oficial del modelo Qwen4-35B-A3B de Qwen, cuantizado a 4 bits y reorganizado para que sus expertos MoE residan en disco (SSD) en lugar de en memoria. Lo publica el usuario sciencemj (repositorio `sciencemj/Qwen4-35B-A3B-4bit-on-ssd`) como pieza del proyecto Argos, una aplicacion de escritorio local-first para macOS que integra agendas, tareas, notas y agentes de IA. El objetivo declarado es ejecutar un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos en un Mac con Apple Silicon y 16 GB de memoria, junto al resto de aplicaciones del sistema.

La ficha tecnica clave es que el repositorio no contiene un modelo convencional cargable por librerias estandar: los pesos de los expertos se han extraido de los safetensors y volcado a un fichero plano `experts.bin` de 18,1 GB, con cada experto en un bloque contiguo de 1,77 MB (108 paginas de 16 KB) para permitir lectura paginada desde SSD. El motor que lo consume, `qwen4-on-ssd`, necesita unos 6,5 GB de memoria y reporta entre 20 y 25 tokens por segundo medidos en un M5 con 16 GB. Es relevante ahora porque demuestra una via practica de servir modelos MoE grandes en hardware consumer con memoria limitada, a costa de un motor ad hoc y de no ser compatible con mlx-lm, Ollama, LM Studio ni transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); 40 capas con 256 expertos por capa segun la model card |
| Parametros totales | 35B (denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (denominacion "A3B" del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con grupos de 64 (pesos del modelo de texto); vision en bf16; MTP con matrices en 4 bits y normas/gate en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `experts.bin` (18,1 GB, plano sin cabecera), `model-*.safetensors` (13,1 GB), `vision.safetensors` (0,9 GB), `mtp.safetensors` (0,5 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo mezcla de expertos con 40 capas y 256 expertos por capa, del que se activan 3.000 millones de parametros por token sobre un total de 35.000 millones. Esta redistribucion no entrena ni recuantiza el modelo de lenguaje: toma byte a byte los numeros de `mlx-community/Qwen4-35B-A3B-4bit-text` (revision `a273992`, 4 bits en grupos de 64) y solo cambia su ubicacion fisica. El codificador de vision se conserva en bf16 desde los pesos originales de `Qwen/Qwen4-35B-A3B` (revision `c93e56b`), y la capa de prediccion multi-token (MTP) proviene de la misma revision, con la actualizacion de Qwen del 7 de diciembre.

La innovacion tecnica es de despliegue, no de arquitectura: los expertos se almacenan fuera de los safetensors en `experts.bin`, ordenados capa tras capa y experto tras experto, con cada experto conteniendo pesos, escalas y sesgos de `gate_proj`, `up_proj` y `down_proj` en un bloque contiguo de 1,77 MB (108 paginas de 16 KB) sin cabecera. El motor lee solo los expertos activados por token desde SSD, lo que reduce la huella en memoria a unos 6,5 GB. Ademas, 11,5 GB de los 13,1 GB de `model-*.safetensors` corresponden a tablas de n-gramas que tambien permanecen en disco. Ni la vision ni el MTP estan integrados en el motor todavia. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni procesos de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de tareas mediante mezcla de expertos, heredados del modelo base Qwen4-35B-A3B.
- Codigo y matematicas: capacidades del modelo base, no verificadas en esta redistribucion.
- Vision: el repositorio incluye `vision.safetensors` (0,9 GB), pero el motor no lo usa todavia.
- Decodificacion especulativa: incluye `mtp.safetensors` (0,5 GB) con la capa MTP, aunque el motor aun no la aprovecha.
- Ejecucion local en Apple Silicon con 16 GB de memoria, con expertos en SSD.
- Capacidades multilingues, tool calling y soporte de agentes: no disponibles en la informacion proporcionada (se remite a las del modelo original).

## Casos de uso

- Asistente de escritorio integrado en Argos: el modelo se disena para convivir con agendas, tareas y notas en un Mac de 16 GB; su huella de 6,5 GB deja margen para el resto de aplicaciones, lo que lo hace adecuado como asistente siempre disponible en segundo plano.
- Agentes locales de automatizacion personal: al ser un MoE de 3B activos con 35B totales, ofrece la calidad de un modelo grande con coste de computo de uno pequeno, util para tareas encadenadas de planificacion y resumen dentro de una app de productividad.
- Prototipado de inferencia MoE sobre SSD: el repositorio sirve como banco de pruebas para investigar tecnicas de offload de expertos y lectura paginada desde disco en hardware consumer.
- Evaluacion de arquitecturas de cuantizacion 4-bit en Apple Silicon: permite comparar el rendimiento de un MoE cuantizado a 4 bits con grupos de 64 frente a alternativas en memoria, con un throughput medido de 20 a 25 tokens por segundo en un M5.
- Chat de terminal para uso personal: el comando `uvx --from git+https://github.com/sciencemj/qwen4-on-ssd qwen4-on-ssd` descarga el modelo y abre una conversacion en terminal, adecuado para pruebas rapidas sin infraestructura.
- Base para desarrollos con vision y decodificacion especulativa: al incluir `vision.safetensors` y `mtp.safetensors`, el repositorio permite a desarrolladores extender el motor para incorporar entrada de imagenes y aceleracion por MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es el throughput del motor: entre 20 y 25 tokens por segundo con unos 6,5 GB de memoria, medido en un Apple M5 con 16 GB.

## Requisitos de hardware

- Memoria: aproximadamente 6,5 GB de RAM para inferencia con el motor `qwen4-on-ssd`.
- Disco: 32 GB libres (el repositorio ocupa 32,7 GB; `experts.bin` solo son 18,1 GB).
- Hardware: Mac con Apple Silicon y 16 GB de memoria; el rendimiento reportado se midio en un M5 con 16 GB.
- GPU recomendadas: no disponibles; el modelo esta orientado exclusivamente a Apple Silicon via MLX y su motor propietario.
- Compatibilidad con GPU consumer (NVIDIA/AMD): no disponible; no se puede ejecutar con mlx-lm, mlx-vlm, LM Studio, Ollama ni transformers.
- Opciones de despliegue: unicamente `qwen4-on-ssd` (https://github.com/sciencemj/qwen4-on-ssd), lanzado con `uvx --from git+https://github.com/sciencemj/qwen4-on-ssd qwen4-on-ssd`. Para otros runners debe usarse `mlx-community/Qwen4-35B-A3B-4bit`.
- Latencia y throughput: 20 a 25 tokens por segundo en un M5 con 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sciencemj/Qwen4-35B-A3B-4bit-on-ssd | 35B totales / 3B activos | no disponible | 20-25 tok/s en M5 16 GB | Apache 2.0 | Solo con motor `qwen4-on-ssd` |
| mlx-community/Qwen4-35B-A3B-4bit | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | mlx-lm y runners MLX estandar |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Pesos bf16 completos, requiere mas memoria |
| mlx-community/Qwen4-35B-A3B-4bit-text | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Solo texto, formato MLX estandar |

## Limitaciones y advertencias

- Solo funciona con el motor `qwen4-on-ssd`: mlx-lm, mlx-vlm, LM Studio, Ollama y transformers no pueden abrirlo porque los expertos no estan en los safetensors.
- Requiere macOS con Apple Silicon, 16 GB de memoria, 32 GB de disco libre y `uv`; no hay soporte para Linux, Windows ni GPU NVIDIA.
- La vision y la capa MTP estan presentes en el repositorio pero no integradas en el motor; no aportan capacidades hoy.
- El proyecto Argos, para el que se preparo el modelo, todavia no puede abrirlo segun la model card.
- No es una release oficial de Qwen; el comportamiento, limites y ajustes recomendados son los del modelo original.
- El rendimiento de 20 a 25 tokens por segundo depende de la velocidad del SSD y del modelo de chip; en equipos inferiores puede degradarse.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada; se heredan del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el LICENSE enlazado del modelo original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni pruebas independientes publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/sciencemj/Qwen4-35B-A3B-4bit-on-ssd
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Motor qwen4-on-ssd: https://github.com/sciencemj/qwen4-on-ssd
- Aplicacion Argos: https://github.com/sciencemj/argos
- Alternativa compatible con MLX estandar: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Pesos de texto 4-bit usados como origen: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
