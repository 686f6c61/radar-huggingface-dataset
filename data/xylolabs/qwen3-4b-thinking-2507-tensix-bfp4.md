# Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4

## Resumen

Qwen3-4B-Thinking-2507-Tensix-BFP4 es una cuantizacion del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, adaptada especificamente para su ejecucion sobre aceleradores Tenstorrent Tensix (NPUs). El trabajo lo firma Xylolabs y emplea block floating point (BFP) en lugar de los formatos de cuantizacion habituales orientados a GPU, con el objetivo de aprovechar el soporte nativo de `ttnn` para `bfloat4_b` y `bfloat8_b`.

El modelo base es un transformer denso de 4.411 millones de parametros (4,4 mil millones) con modo de razonamiento explicito ("thinking"), derivado de la familia Qwen3. Esta version cuantizada reduce el peso de los pesos de atencion y MLP a 4 o 8 bits en formato BFP, manteniendo el resto en bf16, lo que permite desplegar el modelo en hardware Tensix con un coste de memoria notablemente inferior.

La relevancia actual reside en que abre la puerta a ejecutar modelos de razonamiento de ~4B en NPUs de Tenstorrent, una alternativa de hardware abierta frente a GPU propietarias. El repositorio incluye tanto el formato BFP4 (2,822 GB empaquetados) como BFP8 (4,639 GB), ademas de scripts de empaquetado y verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con modo de razonamiento |
| Parametros totales | 4.411.424.256 (4,4 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b), BFP8 (bfloat8_b); resto en bf16; Q4_K_M como referencia llama.cpp |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para Tensix), con carpetas `bfp4/` y `bfp8/` |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer denso de la familia Qwen3, entrenado por el equipo Qwen de Alibaba (informe tecnico arXiv:2505.09388). Esta variante "Thinking" incorpora un modo de razonamiento que genera cadenas de pensamiento antes de la respuesta final, usando etiquetas think en la plantilla de chat. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF/DPO del modelo base.

La contribucion de Xylolabs es la cuantizacion en block floating point para Tensix. Las matrices de atencion y MLP se almacenan en `bfloat4_b` o `bfloat8_b`, mientras que el resto de pesos permanece en bf16. El repositorio incluye `quant4.json` (mapa de formatos por capa), `pack_tensix.py` (empaquetado) y `verify_grid.py` (verificacion de ida y vuelta), ademas de un round-trip opcional con `--device`. La fidelidad se mide como divergencia KL media frente a BF16 sobre 16.256 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia coreana), tanto en texto plano como con la plantilla de chat.

## Capacidades

- Generacion de texto con razonamiento explicito (modo thinking) heredado de Qwen3-4B-Thinking-2507.
- Razonamiento multi-paso y resolucion de problemas complejos mediante cadenas de pensamiento.
- Generacion de codigo y matematicas (capacidades tipicas del modelo base Qwen3; no se detallan en la informacion disponible).
- Soporte de plantilla de chat con `apply_chat_template` para conversaciones multi-turno.
- Capacidades multilingues: la evaluacion KL cubre ingles y coreano; el conjunto completo de idiomas no esta disponible.
- Ejecucion en hardware Tenstorrent Tensix mediante `ttnn`, con tipos `bfloat4_b` y `bfloat8_b`.
- Tool calling y function calling: no confirmado en la informacion proporcionada.

## Casos de uso

- Despliegue en NPUs Tenstorrent: el modelo esta empaquetado para ejecutarse en aceleradores Tensix con `ttnn`, lo que permite inferencia de un modelo de razonamiento de ~4B en hardware abierto sin depender de GPU propietarias.
- Razonamiento asistido en entornos con memoria limitada: el formato BFP4 (2,822 GB) reduce el peso a menos de la mitad que BF16 (8,04 GB), adecuado para dispositivos con DRAM restringida.
- Prototipado e investigacion en hardware alternativo: util para equipos que evaluan Tenstorrent frente a GPU, con scripts de empaquetado y verificacion incluidos que facilitan la validacion de la cuantizacion.
- Generacion de codigo y asistencia tecnica: al heredar el modo thinking de Qwen3, puede resolver tareas de programacion con razonamiento previo, integrable en pipelines de desarrollo.
- Educacion y tutoria automatizada: el modo de razonamiento explicito permite mostrar el proceso de resolucion de problemas matematicos o logicos paso a paso.
- Evaluacion de calidad de cuantizacion: la metrica KL publicada (0,04599 en BFP4 frente a 0,00087 en BFP8) sirve como referencia para decidir que formato usar segun el equilibrio precision/memoria.
- Experimentacion con block floating point: caso de estudio para investigadores que comparan BFP frente a cuantizaciones enteras (Q4_K_M, KL 0,04862).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El unico dato de rendimiento disponible es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 2,822 | 0,04599 |
| BFP8 (`bfp8/`) | 4,639 | 0,00087 |
| BF16 (base) | 8,04 | 0 |
| Q4_K_M (llama.cpp) | 2,497 | 0,04862 |

La KL se calcula sobre 16.256 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia coreana), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: BFP4 ocupa 2,822 GB empaquetados; BFP8, 4,639 GB; BF16 de referencia, 8,04 GB. La memoria efectiva en dispositivo depende del empaquetado Tensix y de los buffers de activacion.
- Hardware objetivo: NPUs Tenstorrent Tensix, con soporte de `ttnn` para `bfloat4_b` y `bfloat8_b`.
- GPU consumer: no es el objetivo del modelo; la carga en `transformers` con `dtype="bfloat16"` y `device_map="auto"` es posible, pero el formato BFP esta pensado para Tensix.
- Despliegue: `ttnn` (Tenstorrent), `transformers` para carga en bf16, scripts `pack_tensix.py` y `verify_grid.py` del repositorio; llama.cpp solo como referencia comparativa (Q4_K_M).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Tensix-BFP4 (este) | 4,4B | no disponible | BFP4 / BFP8 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4,4B | no disponible | bf16 | Apache 2.0 | GPU/CPU generico |
| Q4_K_M (llama.cpp, referencia) | 4,4B | no disponible | Q4_K_M (2,497 GB) | Apache 2.0 | CPU/GPU consumer |

La comparativa se limita al modelo base y a la referencia Q4_K_M incluida en la propia model card; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,04599 frente a BF16, superior a la de BFP8 (0,00087); puede degradar la calidad en tareas sensibles a la precision.
- El modelo esta disenado y empaquetado para Tensix; su uso fuera de ese hardware requiere cargarlo en bf16 y pierde la ventaja de memoria.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad especificas de esta cuantizacion.
- La cobertura de evaluacion KL se limita a ingles y coreano; el rendimiento en otros idiomas no esta verificado.
- El modelo base es de razonamiento y puede generar cadenas de pensamiento largas, lo que incrementa el coste de inferencia.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` por los cambios respecto al modelo base.
- La fecha de creacion del repositorio (2026-11-13) y las actualizaciones indican que el proyecto es reciente; la API de `ttnn` puede cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Qwen3: https://arxiv.org/abs/2505.09388
