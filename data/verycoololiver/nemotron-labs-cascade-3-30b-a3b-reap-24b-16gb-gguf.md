# verycoololiver/Nemotron-Labs-Cascade-3-30B-A3B-REAP-24B-16GB-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B REAP-24B es una cuantización GGUF podada del modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, publicada por el usuario `verycoololiver`. El modelo original es un híbrido Mamba-2 SSM + atención GQA con arquitectura MoE de 31,58B parámetros totales y 3,6B activos por token, desarrollado por NVIDIA. Esta versión aplica pruning de expertos enrutados mediante REAP (Router-weighted Expert Activation Pruning), reduciendo de 128 a 96 expertos por capa y de 31,58B a 24,23B parámetros totales, conservando el 97,25% de la masa de activación de los expertos.

El objetivo es conseguir un GGUF que quepa íntegramente en una GPU de 16 GB con contexto de hasta 128K en KV `f16`, algo imposible con las cuantizaciones estándar porque las dimensiones del modelo (`hidden_size = 2688`, `moe_intermediate_size = 1856`) no son múltiplos de `QK_K = 256`, lo que provoca fallbacks en las K-quants de `llama.cpp`. La cuantización imatrix `IQ4_NL` con bloques de 32 elimina esos fallbacks y deja el fichero en 12,89 GiB. Está orientado a coding agéntico, razonamiento y tool use, con licencia OpenMDW 1.1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 SSM + GQA con capas MoE (23 capas MoE, 23 capas Mamba-2, 6 capas de atención GQA) |
| Parámetros totales | 24.232.259.168 (24,23B) tras pruning; 31,58B en el modelo base |
| Parámetros activos | 3,6B por token (`top_k=6`) |
| Longitud de contexto | Hasta 1M en el modelo base; el autor valida 64K–128K en GPU de 16 GB y 256K con KV `q8_0` |
| Tipos de cuantización | `IQ4_NL` (163/163 tensores con bloques de 32 e imatrix, sin fallbacks), `output.weight` en `Q8_0`, normas/gates/SSM en `F32` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | GGUF |

Datos adicionales del fichero: `12,89 GiB` (13,84 GB), repo de 13,9 GB, SHA-256 prefijo `014fa99fcdac0e4d...`. Muestreo recomendado por NVIDIA: `temperature = 1.0`, `top_p = ...` (el dato queda truncado en la model card).

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina 23 capas Mamba-2 (SSM), 6 capas de atención GQA (`num_key_value_heads = 2`, `head_dim = 128`) y 23 capas MoE con 128 expertos enrutados más un experto compartido por capa (96 expertos enrutados tras el pruning). El tamaño oculto es 2688 y el intermedio MoE 1856. La proporción de capas de atención es baja, lo que reduce drásticamente el coste de caché KV: aproximadamente 0,38 GiB para 64K en `f16` y 0,75 GiB para 128K, más unos 0,05 GiB de estado SSM fijo de Mamba-2.

Sobre el entrenamiento del modelo original no se aportan detalles (tokens, composición del dataset, RLHF/DPO) en la información disponible. La intervención de esta versión es el pruning REAP: eliminación del 25% de expertos enrutados menos salientes según su activación ponderada por el router, medida en las 23 capas MoE, reteniendo el 97,25% de la masa de activación (98,1–99,8% en capas profundas L13–L51). El autor probó también un corte más agresivo a 72 expertos (10,00 GiB) y lo descartó porque las capas iniciales L01/L03 reparten el routing casi uniformemente (68% de masa retenida), degradando WikiText-2 a 18,27 de perplejidad y GSM8K a 3/12. La cuantización se calibró con una imatrix propia (`cascade3-reap-96e-imatrix.gguf`, 80 MiB).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y modo de pensamiento: la evaluación se realizó con `enable_thinking=False` (modo instruct directo), lo que implica soporte de etiquetas think.
- Programación y coding agéntico (etiquetas `coding`, `agentic-coding`).
- Tool use / function calling (etiqueta `tool-use`).
- Razonamiento de múltiples pasos orientado a agentes.
- Contexto largo: hasta 128K en GPU de 16 GB y 256K con KV cuantizado a `q8_0`.
- Integración con `llama.cpp`, Ollama y LM Studio; compatible con endpoints.
- Sin capacidades de visión ni audio declaradas.
- Soporte multilingüe no disponible: solo inglés.

## Casos de uso

- Asistente de programación agéntico en portátil con GPU de 16 GB: el modelo cabe completo en VRAM con contexto de 64K–128K, suficiente para cargar un repositorio mediano y ejecutar ciclos de edición con tool calling sin offload a CPU.
- Generación de código en pipelines: con `83,3%` en HumanEval (10/12) y latencia viable en `llama.cpp`, sirve como generador de parches o tests en integración continua con un endpoint local.
- Agente de refactorización multi-fichero: el contexto largo y el soporte de tool use permiten encadenar lecturas de ficheros, aplicación de cambios y verificación dentro de una sola sesión.
- Evaluación comparativa de cuantizaciones: el repositorio incluye el JSON de evaluación y la imatrix, lo que facilita reproducir pruebas de perplejidad y benchmarks sobre un modelo MoE híbrido.
- Servicio local de asistente de razonamiento con privacidad total: al ejecutarse íntegramente en una GPU de 16 GB, es apto para entornos donde no se permite enviar código a APIs externas.
- Despliegue en Mac de 24 GB: el autor indica compatibilidad con Macs de 24 GB, útil para desarrollo portátil con LM Studio u Ollama.
- Inferencia en GPU de 12 GB con offload parcial: el autor documenta ejecución con solo 5 tensores MoE fuera de la GPU, lo que abre el uso en tarjetas de 12 GB con menor rendimiento.

## Benchmarks y rendimiento

Evaluación del autor con `llama.cpp` (commit `333ab2e`), `enable_thinking=False`, WikiText-2 (`10 × 512`) y 12 tareas de GSM8K y HumanEval.

| Modelo | Expertos | Tamaño en disco | Cabe en 16 GB | WikiText-2 PPL ↓ | GSM8K (12) ↑ | HumanEval (12) ↑ | Parada limpia | Velocidad CPU |
|---|---:|---:|:---:|---:|---:|---:|---:|---:|
| REAP-24B (96E) IQ4_NL (esta versión) | 96/128 (97,25% masa) | 12,89 GiB | Sí (hasta 128K en `f16`) | 14,26 ± 0,82 | 9/12 (75,0%) | 10/12 (83,3%) | 24/24 | 6,8 tok/s |
| Base sin podar Q4_0 (`bartowski`) | 128/128 | 17,02 GiB | No (requiere offload) | 12,64 ± 0,72 | 7/12 (58,3%) | 7/12 (58,3%) | 24/24 | 6,0 tok/s |
| Sin podar IQ4_NL (`FiskQ`) | 128/128 | 17,25 GiB | No (requiere offload) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Sin podar IQ2_XXS (`bartowski`) | 128/128 | 16,84 GiB | No (requiere offload) | no disponible | no disponible | no disponible | no disponible | no disponible |

Observaciones: la cuantización imatrix `IQ4_NL` sobre los 96 expertos supera en GSM8K (+16,7 puntos porcentuales) y HumanEval (+25,0 puntos porcentuales) a la Q4_0 sin podar, según los números del autor, con un empeoramiento de perplejidad de 14,26 frente a 12,64. La velocidad indicada es en CPU (6,8 tok/s); no se aportan cifras de throughput en GPU.

## Requisitos de hardware

- VRAM estimada: 12,89 GiB solo de pesos; ~13,8 GiB con 64K de contexto en `f16` (~0,38 GiB de KV + ~0,05 GiB de estado SSM); ~14,3 GiB con 128K en `f16`; 256K viable con KV en `q8_0`.
- Cabe en GPU de 16 GB (por ejemplo RTX 4080, RTX 4060 Ti de 16 GB, RTX 5080) al 100% en GPU.
- GPU de 12 GB: requiere offload de 5 tensores MoE, según el autor.
- Mac de 24 GB: soportado según el autor, aunque no se detalla el rendimiento.
- Opciones de despliegue: `llama.cpp`, LM Studio, Ollama. También es compatible con endpoints, aunque no se indican servidores de inferencia como vLLM o TGI en la información disponible.
- Latencia y throughput: 6,8 tok/s en CPU para esta versión (6,0 tok/s para la Q4_0 sin podar). No se publican cifras de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B REAP-24B (esta versión) | 24,23B / 3,6B | Base 1M; validado 64K–128K en 16 GB | OpenMDW 1.1 | Hugging Face (autor particular) | `12,89 GiB`, IQ4_NL imatrix |
| Nemotron-Labs-Cascade-3-30B-A3B (base, NVIDIA) | 31,58B / 3,6B | 1M | OpenMDW 1.1 | Hugging Face (NVIDIA) | `17,02 GiB` en Q4_0, no cabe en 16 GB |
| Agent-Venus-35BA3B-REAP-27B-16GB-GGUF | no disponible | no disponible | no disponible | Hugging Face (mismo autor) | Familiar de la misma serie REAP |
| Qwen4-35B-A3B-REAP-20B-12GB-GGUF | no disponible | no disponible | no disponible | Hugging Face (mismo autor) | Familiar de la misma serie REAP, orientado a 12 GB |

No se han publicado en la información disponible resultados de benchmarks comparativos frente a otros modelos de la misma categoría (por ejemplo, otros MoE de 20–35B podados); la única comparativa tabulada es la del propio autor frente a cuantizaciones sin podar del mismo modelo base.

## Limitaciones y advertencias

- El pruning a 96 expertos degrada la perplejidad en WikiText-2 (14,26 frente a 12,64 de la Q4_0 sin podar), por lo que puede afectar la fidelidad en generación libre y no solo en tareas estructuradas.
- Los benchmarks publicados son muy reducidos (12 tareas de GSM8K y 12 de HumanEval, más 10×512 de WikiText-2) y proceden de un solo autor, sin replicación independiente.
- El modelo está entrenado y evaluado solo en inglés; el soporte multilingüe no está declarado.
- La cuantización `IQ4_NL` introduce pérdida frente a pesos originales; no hay fichero de mayor precisión en el repositorio.
- Riesgo de alucinación inherente a modelos de razonamiento de 3,6B activos; no hay evaluaciones de calibración ni de sesgos en la información disponible.
- Licencia OpenMDW 1.1: conviene revisar sus términos antes de uso comercial, además de las condiciones del modelo base de NVIDIA.
- En GPU de 12 GB la ejecución requiere offload y el rendimiento caerá; las cifras de throughput publicadas son de CPU.
- Modelo publicado hace menos de un día (creado el 2026-12-29), con 0 descargas y 0 likes: no hay validación de la comunidad ni historial de incidencias.
- El repositorio no incluye pesos de referencia sin cuantizar; la imatrix adjunta sirve para recuantizar a partir de los pesos de 96 expertos, no del modelo original.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/verycoololiver/Nemotron-Labs-Cascade-3-30B-A3B-REAP-24B-16GB-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Cuantizaciones sin podar citadas por el autor: https://huggingface.co/bartowski (no se facilita URL exacta del repositorio Q4_0 en la información disponible)
- Modelos relacionados del mismo autor: https://huggingface.co/verycoololiver/Agent-Venus-35BA3B-REAP-27B-16GB-GGUF, https://huggingface.co/verycoololiver/Qwen4-35B-A3B-REAP-20B-12GB-GGUF, https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF, https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-8GB-GGUF
- No se han encontrado papers, blogs ni repositorios adicionales en la información proporcionada.
