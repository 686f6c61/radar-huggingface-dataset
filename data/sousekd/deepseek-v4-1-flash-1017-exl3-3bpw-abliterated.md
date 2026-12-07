# sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated es una publicacion derivada (un merge con modificacion de pesos) creada por el usuario sousekd a partir de dos checkpoints con licencia MIT: el EXL3 de 3 bits de Diffbot (DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000) y el modelo WARMIND-1017 v1.1 de jcartu. No es un modelo entrenado desde cero, sino una recombinacion quirurgica de tensores: se sustituyen 132 tensores de pesos y escalas FP8 correspondientes a `attn.wo_b` y `ffn.shared_experts.w2` en las capas 4 a 36 por los equivalentes de WARMIND-1017, manteniendo el resto de bytes de Diffbot intactos.

El objetivo declarado es aplicar una "abliteracion" (eliminacion de la direccion de rechazo en el espacio de activaciones) sobre un checkpoint DeepSeek V4.1 Flash ya cuantizado en EXL3 a 3 bits por peso, pensado para servirse en vLLM sobre GPUs con arquitectura SM120 (Blackwell, familia RTX PRO 6000). El modelo pesa aproximadamente 218.700 millones de parametros y ocupa 520 GB en el repositorio, lo que refleja el empaquetado EXL3 de baja precision.

Es relevante para quienes necesitan desplegar un modelo de gran tamano con requisitos de VRAM muy reducidos frente a FP16, en entornos de dos GPUs de 96 GB, y para quienes estudian tecnicas de abliteracion aplicadas a checkpoints cuantizados. La ficha se limita a los datos publicados; muchos detalles de entrenamiento del modelo original no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo DeepSeek V4.1 Flash (arquitectura `deepseek_v41`), pesos cuantizados con EXL3 |
| Parametros totales | 218.691.507.682 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3 bits por peso (3 bpw); tensores FP8 en las capas modificadas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado EXL3) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo DeepSeek V4.1 Flash, identificada en los tags como `deepseek_v41`. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea mezcla de expertos; el dato de parametros activos no esta disponible. Lo que si se documenta es el proceso de construccion: el checkpoint parte del EXL3 de 3 bits de Diffbot y sustituye 132 tensores FP8 (pesos y escalas) de `attn.wo_b` y `ffn.shared_experts.w2` en las capas 4 a 36 por los de WARMIND-1017 v1.1 (variante `orth4c`). El resto de tensores conserva los bytes originales de Diffbot.

La innovacion tecnica principal es la abliteracion aplicada sobre un modelo ya cuantizado: en lugar de reentrenar o modificar el modelo en precision completa, se trasplantan pesos de una variante "abliterada" (WARMIND-1017) a las proyecciones de salida de atencion y a los expertos compartidos de la capa FFN, que son los puntos donde suele residir la direccion de rechazo. Existen dos revisiones: v1.0.0 con el trasplante original `s3.0` y v1.1.0 con el trasplante `orth4c` de WARMIND-1017 v1.1. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`; el modelo esta pensado para completar y generar texto.
- Razonamiento y codigo: no se documentan capacidades especificas en la informacion disponible mas alla de las del modelo base DeepSeek V4.1 Flash.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: los idiomas no estan declarados en la model card.
- Capacidad especial: abliteracion, es decir, reduccion deliberada de las respuestas de rechazo mediante la modificacion de pesos en las capas 4 a 36.
- Servicio optimizado para vLLM sobre SM120 (Blackwell), con empaquetado EXL3 de 3 bits.

## Casos de uso

- Despliegue en dos RTX PRO 6000: el checkpoint esta empaquetado para servirse en configuracion de dos GPUs de 96 GB con vLLM, lo que permite ejecutar un modelo de ~218.700 millones de parametros en hardware de workstation profesional en lugar de exigir un cluster de A100/H100.
- Investigacion sobre abliteracion: util para estudiar como el trasplante de pesos en `attn.wo_b` y `ffn.shared_experts.w2` afecta al comportamiento de rechazo, comparando las revisiones v1.0.0 (`s3.0`) y v1.1.0 (`orth4c`).
- Evaluacion de cuantizacion EXL3 a 3 bpw: sirve como banco de pruebas para medir la perdida de calidad de un checkpoint de 3 bits frente a FP8 o FP16 en tareas de generacion.
- Generacion de texto a gran escala con presupuesto de VRAM ajustado: al ocupar 520 GB en repositorio y requerir dos GPUs de 96 GB, encaja en entornos donde no se dispone de nodos de 8xH100.
- Experimentacion con modelos derivados: la licencia MIT de las fuentes permite reutilizar y recombinar los pesos en proyectos de investigacion y productos internos.
- Reproduccion de pipelines de merge: los scripts y notas de construccion (BUILD.md) permiten replicar el proceso de trasplante de tensores sobre otros checkpoints EXL3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a un archivo BENCHMARKS.md, pero sus cifras no se han proporcionado en esta ficha y no deben inferirse.

## Requisitos de hardware

- VRAM estimada: el checkpoint esta disenado para dos GPUs con 96 GB cada una (2x RTX PRO 6000), segun el nombre del modelo base de Diffbot.
- GPU recomendadas: RTX PRO 6000 (arquitectura SM120/Blackwell); el tag `sm120` indica kernels compilados para esa arquitectura.
- Cabe en consumer GPU: no, un modelo de ~218.700 millones de parametros y 520 GB de repositorio no cabe en GPUs de consumo como RTX 4090 (24 GB).
- Opciones de despliegue: vLLM (soporte declarado), con el directorio `recipe/` incluido en la descarga y la guia Quick start de Diffbot.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated | 218.691.507.682 | no disponible | EXL3 3 bpw | MIT | Merge abliterado de Diffbot + WARMIND-1017 |
| diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000 | no disponible en esta ficha | no disponible | EXL3 3 bpw | MIT | Checkpoint base sin abliterar |
| jcartu/WARMIND-1017 | no disponible en esta ficha | no disponible | no disponible | MIT | Fuente de los tensores trasplantados (v1.1 `orth4c`) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina o reduce la direccion de rechazo, lo que puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado; requiere filtros y moderacion adicionales en produccion.
- Al ser un merge de pesos sin reentrenamiento, puede degradar la coherencia o la calidad en tareas que dependian de los pesos originales de Diffbot en las capas modificadas (4 a 36).
- La cuantizacion EXL3 a 3 bits introduce perdida de precision adicional frente al modelo en FP16; no se han publicado evaluaciones de esa perdida.
- No se declaran idiomas soportados ni longitud de contexto, lo que dificulta planificar su uso en produccion multilingue o con contextos largos.
- El modelo esta atado a hardware SM120 y a vLLM; no hay garantia de funcionamiento en otras arquitecturas o backends.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- La licencia MIT permite uso comercial, pero el autor pide atribuir a Diffbot y jcartu; conviene revisar LICENSING.md para los terminos exactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated
- Revision v1.1.0: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated/tree/v1.1.0
- Revision v1.0.0: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated/tree/v1.0.0
- Modelo base Diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000
- Guia Quick start de Diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000/blob/df0e545faadd14f8becaee09334b40870a8de141/README.md#quick-start
- Modelo WARMIND-1017: https://huggingface.co/jcartu/WARMIND-1017/tree/a6382f222da49b7109586eecbe1e53a10a4e0637
- Paquete WARMIND DUO para HyperFlare: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-WARMIND-DUO-HyperFlare-GB202-TP2
