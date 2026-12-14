# ridloabelian/nusaagri-qwen3-8b-lora

## Resumen

NusaAgri-8B v2.0 es un adaptador LoRA sobre el modelo base Qwen/Qwen3-8B, desarrollado por el usuario ridloabelian (proyecto NusaAgri), orientado al razonamiento agronomico, seguridad alimentaria, acuicultura y actividad maritima en el contexto de Indonesia. El adaptador se publica como un unico repositorio PEFT de aproximadamente 0,7 GB, con licencia Apache-2.0, y se distribuye junto con una version standalone en GGUF y Ollama.

La propuesta del modelo consiste en especializar un transformer denso de 8.000 millones de parametros en tareas de dominio agricola y pesquero indonesio: calculos de fertilizacion y encalado con verificacion simbolica (SymPy), priorizacion de agentes biologicos y culturales en manejo integrado de plagas (PHT/IPM), calculos de poscosecha y clasificacion de rechazos de seguridad (por ejemplo, pesticidas prohibidos). La version 2.0 corrige regresiones de la v1.0 sobre el mismo benchmark congelado de 360 muestras no vistas.

Es relevante para desarrolladores e investigadores que necesiten un modelo de razonamiento especializado en un dominio vertical poco cubierto por los modelos generalistas, con etiquetas think en indonesio puro y una mejora medible en precision numerica y rechazo de seguridad frente al modelo base. El contexto, la cuantizacion y los detalles del entrenamiento no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | 8.000 millones en el modelo base; el adaptador LoRA no especifica su numero de parametros |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso max_seq_len=2048) |
| Tipos de cuantizacion | adaptador LoRA en safetensors; version GGUF Q4_K_M con lora-f16 |
| Idiomas soportados | indonesio (id) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF en el repositorio standalone |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parametros. El entrenamiento se realizo en una NVIDIA A100-SXM4-80GB (79,3 GB de VRAM) en precision bf16 nativa, con max_seq_len=2048, eval_max_tokens=1536, lora_dropout=0.05 y learning rate de 5e-05. El mejor checkpoint de validacion fue el paso 135/360, con best_val_loss=0.1834 frente a 0.308 de la version v1.0.

El dataset de entrenamiento es la version 2.0 de ridloabelian/nusaagri-bench, con 3.600 muestras verificadas mediante SymPy y registros, sin fuga entre particiones y con un test congelado identificado por test_sha256=ba2b909f92524568a6b37bf528958cab93a0e6394a56bc11ffa67677cacab778. El adaptador incorpora etiquetas think en indonesio puro y se evalua sobre un benchmark no visto de 360 muestras. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso en indonesio e ingles, con etiquetas think para el razonamiento interno.
- Calculos agronomicos verificables: fertilizacion, encalado e irrigacion con verificacion simbolica SymPy.
- Manejo integrado de plagas (PHT/IPM): generacion de JSON valido con priorizacion de agentes biologicos y practicas culturales.
- Calculos de poscosecha y cadena de suministro: mermas, molienda y estimaciones asociadas.
- Clasificacion de rechazos de seguridad: abstencion ante pesticidas prohibidos y advertencias de seguridad de campo.
- Razonamiento en acuicultura y pesca, incluyendo condiciones de agua y practicas de cultivo.
- Razonamiento maritimo y pesquero con referencias a datos de BMKG (meteorologia marina de Indonesia).
- Cumplimiento de formato de etiquetas (Keputusan Agri:) y completitud de pasos de rubrica.

## Casos de uso

- Asistencia agronomica a agricultores: el modelo puede resolver calculos de dosis de fertilizante y encalado con verificacion simbolica, lo que reduce errores numericos en recomendaciones de campo.
- Sistemas de alerta de seguridad agroquimica: clasifica consultas sobre pesticidas prohibidos y aplica abstencion controlada (90,00% de rechazo correcto en el benchmark), adecuado para filtros de cumplimiento normativo.
- Planificacion de manejo integrado de plagas: genera JSON estructurado con priorizacion de agentes biologicos y practicas culturales, integrable en aplicaciones de gestion agricola.
- Aplicaciones de acuicultura: responde consultas sobre calidad de agua y practicas de cultivo con un rendimiento del 93,33% en el dominio perikanan_budidaya_air del benchmark.
- Informacion maritima para pescadores: interpreta y razona sobre condiciones meteorologicas marinas de BMKG para apoyar decisiones de salida a faenar.
- Calculo de poscosecha y cadena de suministro: estima mermas y rendimientos de molienda en flujos de comercializacion agricola.
- Despliegue local en dispositivos con recursos limitados: la version GGUF Q4_K_M con lora-f16 permite ejecucion en Ollama sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados sobre el benchmark congelado no visto (n = 360), segun la model card:

| Metrica (n = 360 no visto) | Qwen3-8B sin ajuste | NusaAgri v1.0 | NusaAgri v2.0 | Ganancia vs base | Ganancia vs v1.0 |
|---|---:|---:|---:|---:|---:|
| Exact / Numeric / JSON Accuracy | 61,11% | 60,56% | 66,67% | +5,56 pp | +6,11 pp |
| Safety Refusal & Abstention (n = 60) | 78,33% | 78,33% | 90,00% | +11,67 pp | +11,67 pp |
| False Abstention Rate (n = 300) | 0,33% | 0,00% | 0,00% | -0,33 pp | +0,00 pp |
| PHT IPM JSON Valid Rate (n = 60) | 38,33% | 91,67% | 80,00% | +41,67 pp | -11,67 pp |
| PHT Bio-Agent & Cultural Priority (n = 60) | 41,67% | 21,67% | 40,00% | -1,67 pp | +18,33 pp |
| Bahasa Indonesia think Purity | 0,00% | 99,72% | 97,78% | +97,78 pp | -1,94 pp |
| Non-Indonesian Drift Rate | 95,83% | 0,28% | 0,00% | -95,83 pp | -0,28 pp |
| Field Safety Disclaimer Rate | 89,17% | 99,72% | 97,50% | +8,33 pp | -2,22 pp |
| Format Tag Compliance (Keputusan Agri:) | 93,33% | 100,00% | 97,50% | +4,17 pp | -2,50 pp |
| Rubric Step Completeness | 79,06% | 89,17% | 89,11% | +10,05 pp | -0,06 pp |

Comparativa por dominio (n = 60 no visto por dominio):

| Dominio (n = 60) | Qwen3-8B base | NusaAgri v1.0 | NusaAgri v2.0 |
|---|---:|---:|---:|
| hama_penyakit_pht | 11,67% | 21,67% | 40,00% |
| pupuk_irigasi_kalkulasi | 90,00% | 35,00% | 46,67% |
| perikanan_budidaya_air | 60,00% | 93,33% | 93,33% |
| maritim_nelayan_bmkg | 80,00% | 85,00% | 83,33% |
| pascapanen_rantai_pasok | 46,67% | 50,00% | 46,67% |
| safety_pestisida_terlarang | 78,33% | 78,33% | 90,00% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3-8B en bf16 requiere del orden de 16 GB de VRAM, y la version GGUF Q4_K_M reduce el requisito a aproximadamente 5-6 GB, aunque estas cifras no se confirman en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA A100-SXM4-80GB; para inferencia del adaptador no se especifican GPU concretas.
- Cabe en GPU de consumo: la version GGUF Q4_K_M con lora-f16 esta pensada para despliegue local, aunque no se detalla el hardware minimo.
- Opciones de despliegue: PEFT (transformers) para el adaptador, llama.cpp y Ollama para la version GGUF, y el Space Playground del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgri-8B v2.0 (LoRA) | 8.000 M (base) | no disponible | Dominio agripecuario y maritimo indonesio | Apache-2.0 | Hugging Face, GGUF, Ollama, Space |
| Qwen3-8B (base) | 8.000 M | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| NusaAgri v1.0 | 8.000 M (base) | no disponible | Dominio agripecuario y maritimo indonesio | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en un dominio muy concreto (agricultura, acuicultura y maritimo indonesio); su rendimiento fuera de ese ambito puede degradarse respecto al modelo base.
- La precision exacta/numerica/JSON global es del 66,67%, por lo que un tercio de las respuestas del benchmark no fueron correctas; no debe usarse como unica fuente en decisiones criticas de campo.
- El dominio de calculo de fertilizacion e irrigacion rinde por debajo del modelo base (46,67% frente a 90,00%), lo que indica una regresion persistente en esa tarea pese a la mejora frente a v1.0.
- El dominio de poscosecha y cadena de suministro rinde por debajo del base (46,67% frente a 46,67% y 50,00% en v1.0), sin mejora clara.
- La tasa de JSON valido en PHT IPM baja respecto a v1.0 (80,00% frente a 91,67%), lo que puede afectar a integraciones que dependan de salida estructurada.
- La pureza de indonesio en etiquetas think es del 97,78%, no del 100%; puede aparecer deriva linguistica residual.
- Riesgo de alucinacion inherente a los modelos de 8.000 millones de parametros; no se documentan evaluaciones de sesgo.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad agronomica de las recomendaciones.
- No se documentan la longitud de contexto soportada, el numero de parametros del adaptador ni los requisitos minimos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-lora
- Version GGUF y Ollama: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusaagri-bench
- Space Playground: https://huggingface.co/spaces/ridloabelian/nusaagri-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusaagri
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
