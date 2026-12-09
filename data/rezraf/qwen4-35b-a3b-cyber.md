# rezraf/Qwen4-35B-A3B-Cyber

## Resumen

Qwen4-35B-A3B-Cyber es un ajuste fino (fine-tune) orientado a ciberseguridad del modelo multimodal `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF`, que a su vez deriva del base `Qwen/Qwen4-35B-A3B`. Lo desarrolla el usuario independiente rezraf y se publica bajo licencia MIT para los deltas y receta de entrenamiento, manteniendo la licencia Apache 2.0 del modelo base original. El objetivo declarado es especializar el modelo en seguridad ofensiva y defensiva (AppSec, Blue Team, reglas YARA/Sigma), razonamiento, codigo, matematicas y uso de herramientas, sin degradar las capacidades multimodales del original.

La arquitectura es un transformer Mixture-of-Experts (MoE) con torre de vision, una tabla PLE/Engram de n-gramas de 20B y una cabeza MTP (multi-token prediction) preservadas byte a byte respecto al base. El repositorio reporta 56.823.261.843 parametros reales en safetensors, aunque la nomenclatura comercial del modelo es "35B-A3B" (35B totales, 3B activos por token segun el nombre). El contexto maximo no se detalla en la informacion disponible.

El modelo resulta relevante para equipos de seguridad que quieran un asistente local con capacidad de razonamiento sobre vulnerabilidades (CVE/CWE), generacion de reglas de deteccion y codigo seguro, con soporte de tool calling y vision. Su publicacion es muy reciente (diciembre de 2026) y no cuenta aun con descargas ni validacion externa, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con torre de vision, tabla PLE/Engram de n-gramas y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); nomenclatura comercial 35B |
| Parametros activos | 3B (segun el nombre "A3B"); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Peso publicado en BF16; el base del que deriva tiene version GGUF. No se detallan otras cuantizaciones |
| Idiomas soportados | no disponible (los benchmarks son en ingles) |
| Licencia | MIT para deltas y receta; Apache 2.0 para los pesos base upstream |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de un transformer MoE multimodal que incorpora una torre de vision, una tabla PLE/Engram de n-gramas de 20B parametros y una cabeza MTP, todas preservadas integras tras el ajuste. El entrenamiento se estructura en tres etapas mas un merge en espacio de pesos. La etapa A aplica LoRA puro en BF16 (r=32) sobre 250 proyecciones lineales en las 40 capas del modelo, con datos de ciberseguridad, remediacion CVE/CWE, codigo seguro y AppSec. La etapa B es un SFT de razonamiento que combina razonamiento en ciberseguridad, `nvidia/OpenCodeReasoning`, `open-r1/OpenR1-Math-220k` y tool-use nativo de OpenAI.

La etapa C aplica GRPO/RLVR con recompensas verificables de ejecucion: suites de `assert` en Python para AppSec, reglas Blue Team evaluadas con `yara-python` y preguntas de SecBench en ingles estrictamente disjuntas del conjunto de evaluacion. Finalmente, se realiza una "LoRA soup" en espacio de pesos con pesos 0.45 (etapa B) y 0.55 (etapa C), fusionada como un merge exacto de rango 64 en safetensors BF16. Esta combinacion de SFT mas RL con recompensas ejecutables es la innovacion tecnica principal frente al base.

## Capacidades

- Generacion de texto y razonamiento especializado en ciberseguridad (CVE/CWE, AppSec, Blue Team).
- Generacion de reglas de deteccion YARA y Sigma verificables mediante ejecucion.
- Codigo seguro y correccion de vulnerabilidades en Python y otros lenguajes.
- Razonamiento matematico (entrenado con OpenR1-Math-220k).
- Tool calling / function calling nativo (estilo OpenAI).
- Capacidades multimodales de vision heredadas del base (pipeline image-text-to-text).
- Razonamiento multi-paso y orientado a agentes (segun la receta de SFT de razonamiento).
- Capacidades multilingues: no confirmadas; los benchmarks y datos de evaluacion son en ingles.

## Casos de uso

- Revision de codigo de seguridad (AppSec): el modelo puede analizar fragmentos de codigo Python y proponer parches para vulnerabilidades CVE/CWE, apoyandose en su SFT especifico y en las recompensas de ejecucion de la etapa GRPO.
- Generacion de reglas YARA para Blue Team: dado un indicador o descripcion de malware, el modelo produce reglas YARA que pueden validarse con `yara-python` antes de desplegarse en produccion.
- Redaccion de reglas Sigma para SIEM: traduccion de tecnicas de ataque (por ejemplo, MITRE ATT&CK) a reglas de deteccion Sigma para pipelines de correlacion.
- Asistente de triaje de alertas: con tool calling puede consultar APIs de threat intelligence y enriquecer alertas en un flujo multi-paso.
- Analisis de capturas o diagramas de red: gracias a la torre de vision puede interpretar imagenes de topologias o paneles y razonar sobre ellas.
- Automatizacion de respuesta a incidentes: integrado como agente con acceso a herramientas (escaneo, consulta de CVE) para proponer contramedidas paso a paso.
- Formacion y CTF: generacion de retos y explicaciones de tecnicas de explotacion y defensa en entornos controlados.

## Benchmarks y rendimiento

Resultados held-out reportados por el autor (antes y despues del ajuste):

| Benchmark | Base BF16 | Cyber BF16 (LoRA soup) | Ganancia |
|---|---|---|---|
| SecBench EN (200 MCQs held-out) | 56.5% (113/200) | 72.5% (145/200) | +16.0% |
| Python AppSec ejecutable (`assert` pass@1) | 33.3% (4/12) | 83.3% (10/12) | +50.0% (2.5x) |
| YARA Blue Team ejecutable (`yara-python` pass@1) | 50.0% (2/4) | 100.0% (4/4) | +50.0% (2.0x) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. Las muestras de evaluacion son pequenas (12 y 4 casos ejecutables), por lo que las cifras deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos (tamano del repo), mas overhead de activaciones y cache KV; requiere multiples GPU de 80 GB (por ejemplo, 2x A100/H100 80GB) o una H200 de 141 GB.
- En cuantizacion de 8 bits, el peso ronda los 57 GB; en 4 bits, unos 28-30 GB, lo que permitiria ejecucion en una sola GPU de 40-48 GB (A6000, L40S, A100 40GB).
- En consumer GPU: no cabe en BF16 en una RTX 4090 (24 GB); en 4 bits podria intentarse en RTX 4090 o RTX 5090, aunque el modelo base publicado como GGUF sugiere que existe esa via.
- Opciones de despliegue: transformers (formato nativo), vLLM o TGI para servido en BF16; llama.cpp/Ollama para versiones GGUF derivadas del base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber | 56.8B totales (3B activos) | no disponible | Ciberseguridad, multimodal | MIT (deltas) / Apache 2.0 (base) | Hugging Face |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Generalista multimodal | Apache 2.0 | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B (3B activos) | no disponible | Generalista sin censura, GGUF | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo muy reciente y sin validacion externa: 0 descargas y 0 likes en el momento de la ficha.
- Las muestras de evaluacion ejecutable son muy pequenas (12 y 4 casos), lo que reduce la significancia estadistica de las ganancias reportadas.
- Riesgo de alucinacion en la generacion de reglas YARA/Sigma y parches de seguridad; toda salida debe validarse en un entorno aislado antes de su uso.
- Derivado de un modelo "uncensored": puede generar contenido ofensivo o explicaciones de explotacion; requiere politicas de uso y filtros adecuados.
- Idiomas soportados no confirmados; el entrenamiento y evaluacion se centran en ingles.
- Longitud de contexto no disponible; no se puede garantizar el rendimiento en conversaciones o documentos largos.
- La licencia MIT cubre deltas y receta, pero los pesos base mantienen Apache 2.0; verificar el cumplimiento de ambas al redistribuir.
- Requiere hardware de gama alta en BF16; el despliegue en consumer GPU exige cuantizacion y puede degradar el rendimiento en tareas de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Modelo base (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de razonamiento de codigo: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset matematico: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
