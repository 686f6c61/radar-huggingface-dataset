# Nyarlathoteppppp/Ripple-65B-MLX-repair-patches

## Resumen

Ripple-65B-MLX-repair-patches no es un modelo en si, sino un conjunto de parches de reparacion de precision para el checkpoint cuantizado a 4 bits en MLX de Ripple-65B-Preview, un modelo de lenguaje de 65.000 millones de parametros desarrollado por Ricursive Intelligence. El repositorio lo publica el investigador Bowen Xu (usuario Nyarlathoteppppp) junto a Benhuang Liu como artefacto reproducible del articulo *Global Compensation, Local Damage: Revealing and Repairing Early-Layer Quantisation Failures in Large Language Models*. El problema que aborda es concreto: la cuantizacion agresiva a 4 bits degrada de forma desproporcionada las proyecciones de salida de atencion de las primeras capas, y estos parches restauran parte de la precision perdida sin necesidad de recuantizar el modelo completo.

La propuesta practica son dos variantes. `strict-op5` eleva a 5 bits dos proyecciones de atencion (una en cada uno de los dos primeros bloques) usando las matrices BF16 originales, con un coste adicional de solo 12,5 MiB de pesos, y mejora la precision agregada de 73,53% a 76,84% sobre 6.400 preguntas de HellaSwag y MMLU. `fold095` mantiene el tamano original reescalando por 1/0,95 los pesos post-normalizacion de los 80 bloques, alcanzando 76,45%. Es relevante para quienes ejecutan modelos grandes en Apple Silicon con MLX y quieren recuperar precision sin duplicar el espacio en disco ni la memoria unificada.

El repositorio pesa solo 0,1 GB porque contiene tensores de reemplazo, manifiestos con digests SHA-256 y herramientas de reconstruccion, no los pesos completos. La herramienta `hf_repair_release.py` aplica los parches sobre el checkpoint base y genera un directorio de modelo completo listo para cargarse con `mlx-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura personalizada `ricursive.py`, cargada via `trust_remote_code=True`); detalles internos no disponibles |
| Parametros totales | 65.000 millones (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine de 4 bits (base) y 5 bits con group size 64 (parche `strict-op5` en dos proyecciones); `fold095` no altera la cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo y parches); script de reconstruccion bajo MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 0,1 GB (parches y herramientas, no pesos completos) |
| Modelo base | frogggias/Ripple-65B-Preview-MLX-4bit (revision 4a33b33f043f41a51ae7236edd440d64cfa7cc94) |
| Donante BF16 | ricursiveAI/Ripple-65B-Preview (revision e27e171792f303d74c048184e8259ba663cfa0d5) |
| Descargas / likes | 0 / 2 |
| Fecha de publicacion | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo subyacente, Ripple-65B-Preview, es un transformer de 65.000 millones de parametros creado por Ricursive Intelligence. La model card del repositorio de parches no documenta la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO; esa informacion corresponderia a la model card oficial del modelo BF16, no incluida aqui. Lo unico que se detalla es la arquitectura de carga: un modulo Python llamado `ricursive.py` que MLX debe importar con `trust_remote_code=True`, lo que implica que la arquitectura no es una de las estandar de `transformers`.

La innovacion tecnica del repositorio no esta en el entrenamiento sino en el analisis de cuantizacion. El articulo identifica que las proyecciones de salida de atencion (`o_proj`) de las primeras capas son especialmente sensibles a la cuantizacion a 4 bits: los errores se acumulan en las capas tempranas y se propagan por el resto de la red. El parche `strict-op5` sustituye las matrices de `model.layers.0.self_attn.o_proj` y `model.layers.1.self_attn.o_proj` por las originales BF16 cuantizadas a 5 bits en formato affine con group size 64. El parche `fold095` aplica un unico escalar (1/0,95) a 160 arrays de pesos post-normalizacion, dos por cada uno de los 80 bloques, sin anadir almacenamiento. Ambos se aplican mediante una herramienta que verifica cada tensor contra un manifiesto con digests SHA-256 individuales y deja un recibo `repair-application.json`.

## Capacidades

- Generacion de texto autoregresiva en el modelo base Ripple-65B-Preview (capacidades especificas no documentadas en este repositorio).
- Razonamiento y respuesta a preguntas evaluados sobre 3.200 items de MMLU y 3.200 de HellaSwag.
- Carga nativa en MLX con `mlx-lm`, incluyendo plantilla de chat via `apply_chat_template`.
- Aplicacion de parches de precision con verificacion de integridad SHA-256 por tensor.
- Reproduccion del benchmark en CPU mediante `scripts/reproduce.py` del repositorio companion.
- No se documentan tool calling, capacidades de agente, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- **Recuperar precision en inferencia local en Apple Silicon**: un desarrollador que ya ejecuta el checkpoint de 4 bits en un Mac con memoria unificada puede aplicar `strict-op5` pagando solo 12,5 MiB extra y ganar 3,31 puntos porcentuales de precision agregada en HellaSwag y MMLU.
- **Despliegue con restriccion estricta de almacenamiento**: en entornos donde no se puede crecer el tamano del checkpoint, `fold095` ofrece una mejora de 2,92 puntos sin anadir un solo byte de pesos, solo reescalando tensores existentes.
- **Auditoria de pipelines de cuantizacion**: el repositorio sirve como caso de estudio reproducible para equipos que evaluan el impacto de la cuantizacion a 4 bits en sus propios modelos, con metodologia de evaluacion y script de reproduccion incluidos.
- **Investigacion sobre fallos de cuantizacion en capas tempranas**: los parches materializan la tesis del articulo (el dano se concentra en las primeras capas) y permiten experimentar con la hipotesis en otros checkpoints.
- **Validacion de integridad de artefactos**: el manifiesto con digests SHA-256 y el recibo de aplicacion permiten verificar que un checkpoint reconstruido coincide exactamente con lo publicado, util en entornos regulados.
- **Evaluacion comparativa de estrategias de reparacion**: permite contrastar empiricamente dos enfoques (anadir precision localizada frente a reescalar globalmente) sobre el mismo modelo base y el mismo conjunto de evaluacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 3.200 items de validacion de HellaSwag y 3.200 de test de MMLU (cada tarea aporta la mitad de la precision reportada):

| Variante | Cambio aplicado | Peso anadido | Precision | Delta |
|---|---|---:|---:|---:|
| MLX 4-bit original | Base de comparacion | 0 MiB | 73,53% | - |
| `strict-op5` | Dos proyecciones `o_proj` a 5 bits (capas 0 y 1) | 12,5 MiB | 76,84% | +3,31 pp |
| `fold095` | Escalar 1/0,95 sobre 160 arrays post-normalizacion | 0 MiB | 76,45% | +2,92 pp |

En terminos absolutos, el checkpoint original acerto 4.706 preguntas y `strict-op5` acerto 4.918, una ganancia neta de 212 respuestas correctas. No se han publicado resultados de MMLU y HellaSwag por separado, ni de otros benchmarks como HumanEval o GSM8K, en la informacion disponible.

## Requisitos de hardware

- **Espacio en disco**: aproximadamente 37 GB para el checkpoint base fijado y otros 37 GB para un checkpoint reparado; se necesitan ambos simultaneamente durante la reconstruccion.
- **Memoria**: no se documenta la VRAM ni la memoria unificada necesaria para inferencia de un modelo de 65.000 millones de parametros en 4 bits; por el tamano, se requiere hardware de gama alta (Apple Silicon con memoria unificada amplia o GPU con decenas de GB).
- **GPU**: el repositorio esta orientado a Apple Silicon con MLX; no se documentan GPU NVIDIA ni CUDA.
- **Consumer GPU**: no disponible; el formato MLX y el tamano del modelo apuntan a equipos Apple de gama alta, pero no se confirma en la informacion.
- **Despliegue**: `mlx` 0.32.4, `mlx-lm` 0.32.2 y `transformers` 5.22.1, con Python 3.12. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ripple-65B-Preview MLX 4-bit + `strict-op5` | 65B | no disponible | 76,84% (HellaSwag+MMLU) | Apache 2.0 | Hugging Face |
| Ripple-65B-Preview MLX 4-bit + `fold095` | 65B | no disponible | 76,45% (HellaSwag+MMLU) | Apache 2.0 | Hugging Face |
| Ripple-65B-Preview MLX 4-bit (sin parche) | 65B | no disponible | 73,53% (HellaSwag+MMLU) | Apache 2.0 | Hugging Face |
| Ripple-65B-Preview BF16 | 65B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Los parches solo son validos para la revision exacta del checkpoint base `4a33b33f043f41a51ae7236edd440d64cfa7cc94`; aplicarlos sobre otra revision puede producir pesos inconsistentes aunque la herramienta verifique digests.
- La evaluacion se limita a 6.400 preguntas de HellaSwag y MMLU; no hay evidencia publicada sobre codigo, matematicas, generacion larga ni tareas multilingues.
- La ganancia de precision es modesta en terminos absolutos (3,31 pp en el mejor caso) y no recupera el rendimiento del modelo BF16, cuyo resultado no se reporta.
- El modelo base se carga con `trust_remote_code=True` y un modulo `ricursive.py` no auditado en este repositorio; implica ejecutar codigo de terceros.
- No se documentan sesgos, tasas de alucinacion ni comportamiento por idioma del modelo base.
- La licencia Apache 2.0 permite uso comercial de los parches, pero el script de reconstruccion esta bajo MIT y el modelo base tiene su propia licencia que debe verificarse en su repositorio.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta; no hay validacion independiente de los resultados mas alla del script de reproduccion del autor.
- Se requieren unos 74 GB de disco libres en total para reconstruir un checkpoint reparado.

## Enlaces

- Repositorio de parches en Hugging Face: https://huggingface.co/Nyarlathoteppppp/Ripple-65B-MLX-repair-patches
- Modelo base MLX 4-bit: https://huggingface.co/frogggias/Ripple-65B-Preview-MLX-4bit/tree/4a33b33f043f41a51ae7236edd440d64cfa7cc94
- Modelo BF16 oficial: https://huggingface.co/ricursiveAI/Ripple-65B-Preview/tree/e27e171792f303d74c048184e8259ba663cfa0d5
- Repositorio companion (script de reproduccion): https://github.com/Nyarlathoteppppp/llm-quantization-audit
- Resultados por pregunta y script de reproduccion (commit fijado): https://github.com/Nyarlathoteppppp/llm-quantization-audit/tree/e80391404f9b5ad55095dad56311fe9595cbb56c
- Perfil del autor Bowen Xu: https://huggingface.co/Nyarlathoteppppp
- Perfil del coautor Benhuang Liu: https://huggingface.co/steinsgo
