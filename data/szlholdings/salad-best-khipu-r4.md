# SZLHOLDINGS/salad-best-khipu-r4

## Resumen

`salad-best-khipu-r4` es un adaptador LoRA (formato PEFT) publicado por SZLHOLDINGS, un repositorio del "estate" interno de esa organizacion. No es un modelo completo: es un conjunto de pesos de adaptador que se aplica sobre el modelo base `SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1`, que a su vez se inspira en la familia Nemotron Mini de NVIDIA. El repositorio pesa 0,4 GB e incluye cinco subcarpetas de checkpoints (`checkpoint-25`, `checkpoint-50`, `checkpoint-75`, `checkpoint-100` y `final`), lo que indica un entrenamiento dividido en hitos.

Su relevancia es limitada y muy especifica: la propia model card lo marca como "historical/superseded frontier artifact", es decir, un artefacto historico ya reemplazado por una linea posterior del mismo autor. A fecha de consulta acumula 0 descargas y 0 likes, y la auditoria interna reconoce que se trata de un activo interno sin distribucion publica real. Resulta util unicamente como referencia de linaje y trazabilidad dentro del ecosistema SZLHOLDINGS, no como modelo para evaluar en produccion.

La model card no documenta arquitectura interna, numero de parametros del adaptador, regimen de entrenamiento ni datos de evaluacion. Ademas, contiene una inconsistencia relevante: una seccion de carga menciona `Qwen/Qwen3.5-9B` como modelo base, mientras que el campo `base_model` y el quickstart verifican `SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer causal; arquitectura del adaptador no disponible |
| Parametros totales | No disponible (el repo pesa 0,4 GB; el tamano del adaptador no se declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la carga verificada usa `bfloat16`) |
| Idiomas soportados | No disponibles |
| Licencia | `other` / NVIDIA Open Model License (junio 2024), heredada del base |
| Formato de pesos | safetensors (PEFT), con subcarpetas `checkpoint-25/`, `checkpoint-50/`, `checkpoint-75/`, `checkpoint-100/` y `final/` |
| Modelo base | `SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1` |
| Libreria | `peft` (requiere `transformers` + `peft`) |
| Pipeline | `text-generation` |
| Repo | 67 ficheros, 21 ficheros de pesos, 0,4 GB |
| Fecha de creacion / actualizacion | 2026-11-24 / 2026-12-24 |

## Arquitectura y entrenamiento

Se trata de un adaptador PEFT, probablemente LoRA, aplicado sobre un modelo base de la familia Nemotron Mini (el identificador sugiere 4B parametros, aunque la model card no lo confirma explicitamente). No hay informacion sobre el rango del adaptador, los modulos objetivo, el learning rate, el numero de tokens de entrenamiento ni la composicion del dataset. La presencia de checkpoints a intervalos de 25 pasos o pasos equivalentes (`checkpoint-25` a `checkpoint-100`) sugiere un entrenamiento corto, pero el numero total de pasos no se documenta.

No se mencionan RLHF, DPO, SFT supervisado ni tecnicas de decodificacion especulativa. La unica verificacion tecnica registrada es una ejecucion de carga y generacion en CPU con `bfloat16`, con fecha 2026-12-08, cuyo unico resultado reportado es la palabra "operational". Esto no constituye una evaluacion de calidad.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base.
- Carga mediante `peft.PeftModel.from_pretrained` con `subfolder="final"` (el directorio raiz del repo no contiene los ficheros de adaptador).
- No hay evidencia documentada de tool calling, function calling ni soporte de agentes.
- No hay evidencia documentada de razonamiento multi-paso, modo thinking ni etiquetas think.
- No hay evidencia documentada de capacidades multilingues.
- No hay evidencia documentada de vision, audio ni modalidades adicionales.
- Capacidades especificas del adaptador: no disponibles (la unica salida reportada es "operational").

## Casos de uso

- Trazabilidad y linaje de artefactos: el repositorio sirve como registro auditable de un ajuste historico dentro del estate SZLHOLDINGS; se usaria para reconstruir la cadena de checkpoints (`checkpoint-25` a `final`) en auditorias internas.
- Reproduccion de experimentos antiguos: cargando el adaptador con `subfolder` especifico se puede reproducir una generacion concreta de un hito determinado, util para comparar checkpoints intermedios.
- Pruebas de integracion de pipeline PEFT: sirve como caso de prueba para validar que un entorno soporta la carga de adaptadores almacenados en subcarpetas, un patron que falla si se invoca el repo raiz.
- Canary de licencia y cumplimiento: el activo permite comprobar que las herramientas de escaneo de secretos y de licencias detectan correctamente la herencia NVIDIA Open Model License en adaptadores derivados.
- Evaluacion comparativa de checkpoints intermedios: los cuatro checkpoints permitidos permiten medir deriva de calidad entre pasos de entrenamiento en un mismo entorno fijo.
- Material de docencia interna sobre PEFT: ilustra el flujo `AutoModelForCausalLM` + `PeftModel.from_pretrained` con `dtype="bfloat16"` en CPU, tal como se verifico en la recepcion de 2026-12-08.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador (depende del modelo base). El quickstart verificado se ejecuto en CPU con `bfloat16`.
- GPU recomendadas: no disponibles. El modelo base tiene un identificador que sugiere ~4B parametros, lo que en `bfloat16` requeriria del orden de 8-9 GB de VRAM mas el overhead del adaptador; esta cifra es una estimacion a partir del identificador y no un dato publicado.
- GPU de consumo: no confirmado. Con la estimacion anterior cabria en tarjetas de 12-16 GB, pero no hay verificacion publicada.
- Opciones de despliegue: carga mediante `transformers` + `peft`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en formato GGUF.
- Latencia y throughput: no disponibles (la unica ejecucion registrada es en CPU y no reporta tiempos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `salad-best-khipu-r4` | Adaptador sobre base no especificado (~4B segun identificador) | No disponible | Sin benchmarks | NVIDIA Open Model License | Publico, 0 descargas, superseded |
| `SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1` | No disponible | No disponible | Sin benchmarks | No disponible | Modelo base del anterior |
| `Qwen/Qwen3.5-9B` | ~9B (segun identificador) | No disponible | No disponible | No disponible | Mencionado en la model card como base alternativo, con contradiccion respecto al campo `base_model` |

No hay datos suficientes para establecer una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Estado declarado por el autor: artefacto historico y reemplazado por la linea actual; no debe usarse como version vigente.
- Contradiccion en el modelo base: la seccion de carga de 2026-12-21 cita `Qwen/Qwen3.5-9B`, mientras que el campo `base_model` y el quickstart verifican `SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1`. Cargar con el base equivocado producira errores o resultados invalidos.
- Los ficheros de adaptador no estan en la raiz del repositorio; una llamada sobre el repo raiz falla. Es obligatorio usar `subfolder`.
- Cero descargas y cero likes: no hay evidencia comunitaria de uso o calidad.
- Riesgo de alucinacion: no evaluado en la informacion disponible; se hereda el riesgo del modelo base, que no se documenta.
- Sesgos: no documentados.
- Idiomas: no declarados.
- Licencia: NVIDIA Open Model License (junio 2024) con restricciones; es necesario revisar el texto completo antes de cualquier uso comercial. El campo de licencia figura como `other`.
- Documentacion de gobernanza que menciona "measured truth" y una linea de auditoria con descargas cero como comportamiento esperado: no implica garantia tecnica sobre la calidad del modelo.
- El resultado de la unica verificacion publicada es una sola palabra generada, lo que no permite validar comportamiento en tareas reales.

## Enlaces

- Repo Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-best-khipu-r4
- Modelo base: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v1
- Index del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio de codigo: https://github.com/szl-holdings
- Texto de licencia: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
