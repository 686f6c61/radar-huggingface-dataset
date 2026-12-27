# rdtand/Qwen4-35B-A3B-PrismaQuant-URTQ

## Resumen

Qwen4-35B-A3B-PrismaQuant-URTQ es una coleccion de cinco cuantizaciones de precision mixta de tipo URTQ1 (`pqx-1.0`, codec trellis `urtq1_cubic`) del modelo Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos. La publica el usuario rdtand en Hugging Face y esta pensada para servirse directamente en vLLM (>= 0.36) mediante el plugin MIT `vllm-pqx`, sin parches al nucleo de vLLM y con soporte tanto de CUDA como de ROCm.

El interes practico esta en la asignacion de bits por matriz y por experto que realiza la herramienta PrismaQuant PACT v2.2b, refinada con SVH-QAD, lo que permite ofrecer cinco ramas con presupuestos de VRAM desde 12 GB hasta 64-128 GB con fidelidad declarada frente al profesor BF16. Todas las ramas son estrictamente de texto: la torre de vision y la cabeza de prediccion multi-token (MTP) se eliminan (0 B) para ahorrar VRAM y disco. La arquitectura de origen combina 256 expertos enrutados con `top_k=8`, 40 capas (30 GatedDeltaNet y 10 de atencion completa QSA), `lm_head` sin atar y embeddings por capa (PLE) cuantizados en anillo con `K=4` o `K=8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 GatedDeltaNet + 10 QSA full-attention), 256 expertos enrutados con `top_k=8` |
| Parametros totales | 35B (modelo base); 6.645.780.096 parametros en los pesos del repositorio |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | URTQ1 (`pqx-1.0`, codec trellis `urtq1_cubic`) en precision mixta; ramas de 2,22 / 2,69 / 3,45 / 4,10 / 5,67 bits por peso (bpp) |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato de cable `pqx-1.0` URTQ1), libreria `vllm` |
| Modelo base | Qwen/Qwen4-35B-A3B (relacion: quantized) |
| Tamano del repositorio | 179.1 GB (incluye las 5 ramas) |
| Descargas / likes | 125 / 2 |

## Arquitectura y entrenamiento

El modelo original es un transformer de mezcla de expertos con 40 capas, de las cuales 30 son GatedDeltaNet (mecanismos de estado lineal) y 10 son QSA de atencion completa. Dispone de 256 expertos enrutados con `top_k=8`, `lm_head` sin atar y embeddings por capa (PLE) cuantizados en anillo con `K=4` o `K=8` en el fichero `ngram_embedding.safetensors`. Esta variante no se entrena desde cero: es una cuantizacion del checkpoint oficial de Qwen, con asignacion de precision por matriz y por experto mediante PrismaQuant PACT v2.2b y refinamiento posterior con SVH-QAD en los niveles `q4-12gb-v22b` a `q4-24gb-v22b`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. En cuanto a innovaciones tecnicas del empaquetado, destacan el codec trellis URTQ1, el formato de 30.971 hojas cuantizadas por rama, el sellado con `SHA256SUMS` y `migration_receipt.json`, y la integracion limpia en vLLM mediante los plugins `vllm-pqx` y `pqx-ext` (>= 0.4.0) con kernels CUDA y ROCm, sin adaptadores externos.

## Capacidades

- Generacion de texto en modo solo texto; la vision y la prediccion multi-token estan eliminadas de todas las ramas.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Soporte multilingue segun los metadatos (`en`, `multilingual`).
- Servido en vLLM con `--language-model-only --trust-remote-code`; el plugin falla de forma cerrada si se solicita vision o MTP.
- Compatibilidad con CUDA y AMD ROCm en vLLM sin parches (`vllm-rocm >= 0.36`).
- Cinco niveles de fidelidad seleccionables por rama de Hugging Face (`--revision`).
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo de 12 GB: la rama `2.22bit-12GB-vram` ocupa 9,56 GiB de VRAM excluyendo `embed_tokens` (que queda en RAM del host) y 20,39 GiB en disco, lo que permite ejecutar un MoE de 35B en tarjetas como la RTX 3060 de 12 GB.
- Servicio en GPU de 16 GB: la rama `main` (`2.69bit-16GB-vram`) ofrece 22,27 GiB en disco y 87,91% de fidelidad FC70, adecuada para estaciones de trabajo con RTX 4060 Ti o 4080 de 16 GB.
- Inferencia de alta fidelidad en 24 GB: la rama `4.10bit-24GB-vram` (37,43 GiB en disco, 95,65% FC70) permite servir con streaming de los PLE `K=8` en tarjetas de 24 GB como la RTX 4090.
- Entornos con memoria unificada de 64-128 GB: la rama `5.67bit-lossless` (43,64 GiB en disco, 97,47% FC70) encaja en equipos Apple Silicon o servidores UMA para cargas que requieren casi la fidelidad del BF16.
- Despliegue en servidores AMD: al funcionar sobre `vllm-rocm >= 0.36` sin parches, cualquiera de las ramas es apta para clústeres con aceleradores AMD MI.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas QuantMark (FC70, FS210, AGENT, KL frente al profesor BF16), util como referencia reproducible para investigacion en cuantizacion de MoE.

## Benchmarks y rendimiento

Metricas declaradas por el autor en la model card, con fidelidad definida como `100 * exp(-KL)` frente al profesor BF16:

| Rama | bpp | Disco | FC70 | KL FC70 | Top-1 FC70 | FS210 | AGENT |
|---|---|---|---|---|---|---|---|
| `2.22bit-12GB-vram` | 2,22 | 20,39 GiB | 81,50% | 0,20459 | 82,56% | 81,33% | 56,15% |
| `main` / `2.69bit-16GB-vram` | 2,69 | 22,27 GiB | 87,91% | 0,12880 | 86,10% | 87,59% | 67,05% |
| `3.45bit-20GB-vram` | 3,45 | 25,31 GiB | 93,34% | no disponible | no disponible | no disponible | no disponible |
| `4.10bit-24GB-vram` | 4,10 | 37,43 GiB | 95,65% | 0,04450 | 91,87% | 95,41% | 85,51% |
| `5.67bit-lossless` | 5,67 | 43,64 GiB | 97,47% | 0,02564 | 94,02% | 97,36% | 90,89% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Rama `2.22bit-12GB-vram`: 9,56 GiB de VRAM con `embed_tokens` en RAM del host; disenada para GPU discreta de 12 GB.
- Rama `main` (`2.69bit-16GB-vram`): carga total de 22,21 GiB; orientada a GPU de 16 GB con soporte de memoria extendida.
- Rama `3.45bit-20GB-vram`: 25,31 GiB en disco; pensada para GPU de 20-24 GB o sistemas con 32 GB completamente residentes.
- Rama `4.10bit-24GB-vram`: 37,38 GiB de carga; requiere streaming de PLE `K=8` en 24 GB o 48 GB+ para residir completamente.
- Rama `5.67bit-lossless`: 43,58 GiB de carga; recomendada para 64-128 GB UMA o 80-96 GB de VRAM residente.
- Referencia del profesor BF16: 65,22 GiB de VRAM mas 38,19 GiB de RAM para PLE, 103,41 GiB totales.
- Despliegue: vLLM >= 0.36 con `vllm-pqx` y `pqx-ext >= 0.4.0`; opciones CUDA y ROCm. No se documentan otros motores como llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Huella total | Fidelidad FC70 | Top-1 | Notas |
|---|---|---|---|---|
| PrismaQuant URTQ1 `main` (2,69 bpp) | 22,21 GiB carga / 22,27 GiB disco | 87,91% | 86,10% | Lider en el rango <=24 GiB con 1,57 GiB menos que el siguiente |
| Qwen4 omko-ai (IQ2_S) | 23,78 GiB total | 87,66% | 85,63% | Referencia `dequant_ref_only` |
| PrismaQuant URTQ1 `4.10bit` | 37,38 GiB total | 95,65% | 91,87% | +0,18 GiB frente a FITQ |
| Qwen4 aktor-lab FITQ (4,00 bpw) | 37,20 GiB total | 95,49% | 91,88% | Referencia `dequant_ref_only` |
| PrismaQuant URTQ1 `5.67bit-lossless` | 43,58 GiB total | 97,47% | 94,02% | 5,94 bpp de decodificador frente a 6,94 de Q6_K_XL |
| netprojects (Q6_K_XL) | 41,46 GiB (VRAM + RAM) | 97,46% | 94,06% | 4,10 GiB menos de VRAM de decodificador en Q6_K_XL |

## Limitaciones y advertencias

- Todas las ramas son estrictamente de texto: sin torre de vision ni cabeza MTP; debe lanzarse con `--language-model-only --trust-remote-code` y `vllm-pqx` falla si se pide vision o MTP.
- Dependencia obligatoria de vLLM >= 0.36, `vllm-pqx` y `pqx-ext >= 0.4.0`; no se declara compatibilidad con otros motores de inferencia.
- Riesgo de alucinacion inherente al modelo base; no se documentan sesgos especificos en la informacion disponible.
- La rama de 2,22 bpp presenta una perdida notable de fidelidad (81,50% FC70, KL 0,20459) y el subconjunto AGENT cae a 56,15%, por lo que no es aconsejable para tareas de agentes.
- El rendimiento se mide frente al profesor BF16 mediante metricas QuantMark; no hay resultados de benchmarks de tareas publicados.
- La licencia apache-2.0 se hereda del modelo base; el repositorio incluye el fichero LICENSE de 11.544 bytes, pero no se detallan restricciones adicionales.
- El repositorio completo ocupa 179,1 GB porque agrupa las cinco ramas; conviene descargar solo la revision necesaria.

## Enlaces

- [Hugging Face: rdtand/Qwen4-35B-A3B-PrismaQuant-URTQ](https://huggingface.co/rdtand/Qwen4-35B-A3B-PrismaQuant-URTQ)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Plugin vllm-pqx](https://github.com/RobTand/vllm-pqx)
- [Kernels pqx-ext](https://github.com/RobTand/pqx-ext)
