# swbiggart/Qwen4-35B-A3B-UTQ-Sources

## Resumen

Qwen4-35B-A3B-UTQ-Sources es un repositorio de "banco de fuentes" (source bank) para la cuantizacion Unified Trellis Quantization (UTQ 0.1.0) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario swbiggart. No es un modelo entrenado de nuevo, sino un conjunto de checkpoints cuantizados de referencia mas un indice SHA-pinned y recetas que permiten ensamblar checkpoints personalizados de Qwen4-35B-A3B segun presupuesto de VRAM o ponderacion por dominio, directamente en CPU mediante lecturas HTTP Range coalescidas.

El modelo base Qwen4-35B-A3B es un modelo MoE (Mixture of Experts) de 35.000 millones de parametros totales con 3.000 millones activos, segun la nomenclatura del identificador, propiedad de Qwen. El repositorio aporta 7 checkpoints uniformes entre 2,0 y 5,0 bits por peso (bpw), con 40 shards de capas MoE cada uno, y un indice `utq_index.json` que incluye estadisticas de error Hessiano por experto y 12 perfiles de router de dominio.

Su relevancia practica reside en que permite reducir un modelo MoE de 35B a cargas de GPU de entre 17,48 GiB y 21,88 GiB segun la receta, haciendo viable su despliegue en GPUs de consumo como la RTX 4090 (24 GB) o la RTX 5090 (32 GB), con soporte de VLM completo en algunos casos. El repositorio ocupa 105,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) del modelo base Qwen4-35B-A3B; cuantizacion UTQ (Unified Trellis Quantization) 0.1.0 |
| Parametros totales | 35B (segun identificador del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun identificador A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UTQ uniforme a 2,0 / 2,5 / 3,0 / 3,5 / 4,0 / 4,5 / 5,0 bpw (codebooks cb0 y cb2); recetas mixtas a 3,59 / 4,00 / 4,72 bpw; finalize con NF4 PLE (nf4_gs64), INT8 auxiliar (int8_gs64) y NF4 MTP (nf4_gs64) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints por shards (40 shards de capas MoE por rama) y recetas JSON; no se especifica safetensors/GGUF en la informacion disponible |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: cuantiza el modelo base Qwen4-35B-A3B, una arquitectura MoE de 35B parametros totales y 3B activos. La tecnica UTQ (Unified Trellis Quantization) genera checkpoints uniformes con precisiones de 2,0 a 5,0 bpw, usando codebooks cb0 para las precisiones bajas (2,0 a 3,5 bpw) y cb2 para las altas (4,0 a 5,0 bpw). Cada rama se ancla a un commit SHA concreto del repositorio.

El indice `utq_index.json` (esquema `utq.index.v1`) contiene estadisticas de error Hessiano por experto y 12 perfiles de router de dominio, lo que permite construir mezclas con granularidad por experto, modo de empate `gud`, `max-k 2`, prior de expertos raros y ponderacion por dominio (por ejemplo 0,7:code, 0,3:tools). Ademas se incluyen 3 recetas con K=2 por experto verificadas con blind-OOD. El proceso de finalizacion aplica NF4 con group size 64 al modulo PLE, INT8 con group size 64 a los modulos auxiliares y NF4 con group size 64 al modulo MTP. No se detallan en la informacion disponible los datos de entrenamiento, tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la model card).
- Soporte de VLM (vision-language model) segun las recetas: las recetas 3.6bpw-18G y 4.7bpw-22G indican "Full VLM" en RTX 4090 24 GB y RTX 5090 32 GB respectivamente; la receta 4.0bpw-19G indica "Full VLM" en RTX 5090 32 GB y "LM-only" en 24 GB.
- Ensamblaje de checkpoints personalizados por presupuesto de VRAM o ponderacion por dominio mediante `utq mix`, con granularidad por experto.
- Evaluacion de mezclas personalizadas con `utq eval` (las mezclas personalizadas no estan validadas hasta ser puntuadas).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de 35B en GPU de consumo: con la receta 3.6bpw-18G (17,48 GiB de payload GPU, 27,62 GiB de pesos) el modelo cabe en una RTX 4090 de 24 GB con soporte VLM completo, permitiendo inferencia local de un modelo de 35B parametros totales sin recurrir a hardware de datacenter.
- Ensamblaje de checkpoints adaptados a dominio: mediante `utq mix` con ponderacion por dominio (por ejemplo 0,7:code, 0,3:tools) se puede construir un checkpoint especializado en codigo y herramientas ajustado a un presupuesto de VRAM concreto (por ejemplo 19 GiB), sin re-codificar en GPU.
- Ajuste fino de presupuesto de memoria por hardware: las recetas 4.0bpw-19G (19,04 GiB GPU, 29,17 GiB pesos) y 4.7bpw-22G (21,88 GiB GPU, 32,02 GiB pesos) permiten seleccionar la precision adecuada para RTX 5090 32 GB, Mac de 36-48 GB o Mac de 64-128 GB.
- Evaluacion comparativa de cuantizaciones: el banco de 7 checkpoints uniformes de 2,0 a 5,0 bpw permite medir la curva de degradacion de calidad frente a compresion usando `utq eval`, util para decidir el punto de operacion en produccion.
- Despliegue en Mac Apple Silicon: las recetas indican compatibilidad con Mac de 32-48 GB (3.6bpw-18G), 36-48 GB y 64-128 GB (4.0bpw-19G) y 48-64+ GB (4.7bpw-22G), habilitando inferencia local en equipos sin GPU dedicada.
- Reproducibilidad de checkpoints: el indice SHA-pinned y las recetas JSON permiten reconstruir exactamente un checkpoint concreto a partir de los shards publicados, util para auditoria y despliegues reproducibles en entornos de investigacion.
- Pipeline de cuantizacion en CPU: el ensamblaje via lecturas HTTP Range coalescidas evita descargar el repositorio completo de 105,1 GB, reduciendo el coste de ancho de banda al construir una mezcla personalizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a una pagina de benchmarks en el repositorio GitHub (`docs/benchmarks/qwen4-35b-a3b.md`), pero los valores no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia segun recetas publicadas:
  - 3.6bpw-18G: 17,48 GiB de payload GPU, 27,62 GiB de pesos; RTX 4090 24 GB con VLM completo; Mac de 32-48 GB.
  - 4.0bpw-19G: 19,04 GiB de payload GPU, 29,17 GiB de pesos; RTX 5090 32 GB con VLM completo o 24 GB en modo LM-only; Mac de 36-48 GB y 64-128 GB.
  - 4.7bpw-22G: 21,88 GiB de payload GPU, 32,02 GiB de pesos; RTX 5090 32 GB con VLM completo; Mac de 48-64+ GB.
- GPU recomendadas: RTX 4090 (24 GB) para la receta 3.6bpw-18G; RTX 5090 (32 GB) para las recetas 4.0bpw-19G y 4.7bpw-22G. No se mencionan A100 ni H100 en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB y RTX 5090 32 GB segun las recetas indicadas.
- Opciones de despliegue: el repositorio proporciona la herramienta `utq` (PyPI, version 0.1.0, extras `hub`) para mezcla y finalizacion; no se especifican vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UTQ-Sources | 35B totales / 3B activos (base) | no disponible | UTQ 2,0-5,0 bpw y recetas mixtas | Apache 2.0 | Hugging Face (repo de 105,1 GB) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 / FP8 (mencionados en el flujo de finalize) | no disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y sus variantes de cuantizacion.

## Limitaciones y advertencias

- Las mezclas personalizadas generadas con `utq mix` no estan validadas hasta ser puntuadas con `utq eval`; la model card lo advierte explicitamente.
- El repositorio no es un modelo listo para inferencia directa: requiere el flujo `utq mix` y `utq finalize` con el modelo base BF16 y el modelo FP8 como dependencias para completar el checkpoint.
- El proceso de finalizacion exige descargar el modelo base Qwen4-35B-A3B en BF16 y FP8, lo que anade requisitos de almacenamiento y ancho de banda no cuantificados en la informacion disponible.
- El tamano del repositorio (105,1 GB) implica costes significativos de descarga si se opta por clonar ramas completas en lugar de usar lecturas HTTP Range.
- No se detallan sesgos conocidos, riesgo de alucinacion, limitaciones de contexto o idioma en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y las condiciones del modelo base Qwen4-35B-A3B deben verificarse en su propia model card, no incluida en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria publica.
- La fecha de creacion (2026-12-21) y el modelo base Qwen4-35B-A3B no permiten confirmar en la informacion disponible la disponibilidad general ni el soporte a largo plazo del formato UTQ.

## Enlaces

- Hugging Face: https://huggingface.co/swbiggart/Qwen4-35B-A3B-UTQ-Sources
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GitHub del proyecto UTQ: https://github.com/swbiggart/utq
- PyPI: https://pypi.org/project/utq/
- Benchmarks: https://github.com/swbiggart/utq/blob/main/docs/benchmarks/qwen4-35b-a3b.md
