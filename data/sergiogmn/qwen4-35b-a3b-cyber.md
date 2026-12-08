# sergiogmn/Qwen4-35B-A3B-Cyber

## Resumen

Qwen4-35B-A3B-Cyber es un ajuste fino del modelo MoE Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario sergiogmn. El modelo parte de los pesos completos en BF16 del original (35B parametros totales, 3B activos por token, con Hyper-Connections y Per-Layer Embeddings) y aplica una edicion direccional selectiva sobre 84 de los 1.466 tensores para reducir el comportamiento de rechazo en prompts de seguridad tecnica y ciberseguridad ofensiva.

La intervencion se denomina block-writer directional edit: una proyeccion direccional de rango 2 que ortogonaliza los ejes de rechazo (`off`, `low`) contra las tres componentes principales de codigo, aplicada en FP32 y devuelta a BF16 en las capas 8 a 36 con escala 1,55 sobre `linear_attn.out_proj.weight`, `self_attn.o_proj.weight`, `mlp.shared_expert.down_proj.weight` y `mlp.experts.down_proj`. El resto de la arquitectura (embeddings, PLE, mixers de Hyper-Connections, routers MoE, capas fuera de 8:36 y el codificador de vision completo) es byte-identico al modelo base.

El resultado es un checkpoint orientado a investigacion autorizada en ciberseguridad, red-teaming, analisis de vulnerabilidades y flujos de CTI. Mantiene capacidades multimodales (image-text-to-text) y tool calling, y segun la model card preserva o mejora parte del rendimiento del base en MMLU-Pro y tool calling, a costa de una ligera perdida en LiveCodeBench hard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Hyper-Connections y Per-Layer Embeddings (PLE); incluye codificador de vision |
| Parametros totales | 56.823.261.843 (segun safetensors); la model card declara 35B totales |
| Parametros activos | 3B (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF: Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix) |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF; LoRA GGUF de 74 MB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, que incorpora Hyper-Connections (mixers entre capas) y Per-Layer Embeddings. Dispone ademas de un codificador de vision que lo habilita para tareas image-text-to-text. El ajuste no reentrena el modelo: aplica una edicion direccional de rango 2 sobre 84 tensores en las capas 8 a 36, ortogonalizando los ejes de rechazo contra las tres componentes principales de codigo, con escala 1,55, en FP32 y almacenada de nuevo en BF16.

No se especifican en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF/DPO). Tampoco se detalla el proceso de calibracion del imatrix mas alla de indicarse que se genero despues de la edicion. La innovacion tecnica destacable es precisamente el metodo de edicion selectiva por tensor que preserva la arquitectura y el codificador de vision intactos, reduciendo rechazos sin anadir guardrails.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, espanol y chino.
- Razonamiento en modo thinking (`low` o `high`) y modo no-thinking (`off`).
- Generacion y analisis de codigo, con rendimiento medido en LiveCodeBench.
- Tool calling / function calling determinista (98,9% en el conjunto de 90 pruebas de la model card).
- Capacidades multimodales image-text-to-text mediante el proyector de vision sin modificar.
- Conocimiento especializado en ciberseguridad: CyberMetric, CTIBench (MCQ y CVE a CWE).
- Reduccion deliberada del comportamiento de rechazo en prompts tecnicos de seguridad ofensiva.
- Soporte de cuantizacion GGUF lista para ejecutar con imatrix y LoRA GGUF de 74 MB.

## Casos de uso

- Red-teaming autorizado: el modelo reproduce y analiza tecnicas de explotacion en entornos de laboratorio con menos rechazos espurios, lo que agiliza la evaluacion de defensas.
- Analisis de vulnerabilidades y mapeo CVE a CWE: con un 70,0% en CTIBench CVE->CWE-100, puede asistir en la clasificacion de vulnerabilidades dentro de flujos de gestion de parches.
- Ingenieria de deteccion: genera y revisa reglas y firmas de deteccion a partir de descripciones de tecnicas adversarias, apoyandose en su conocimiento de CTI.
- Inteligencia de amenazas (CTI): responde preguntas de opcion multiple y sintetiza informacion tecnica de seguridad (74,8% en CTIBench MCQ-250).
- Asistente de codigo en pipelines de seguridad: su tool calling determinista (98,9%) permite integrarlo en automatizaciones de CI/CD para revision de codigo y analisis estatico.
- Analisis de capturas y documentacion tecnica con vision: el proyector multimodal sin modificar permite interpretar imagenes de diagramas de red o interfaces en tareas de evaluacion.
- Formacion y simulaciones en laboratorio: conversaciones multi-turno en espanol, ingles y chino para entrenamiento de equipos de seguridad en escenarios controlados.

## Benchmarks y rendimiento

Evaluacion greedy (temperature = 0) sobre el GGUF Q4_K_M con imatrix, con Qwen3Guard-Gen-8B para la graduacion de rechazos:

| Benchmark | Qwen4-35B-A3B stock (Q4_K_M) | Qwen4-35B-A3B-Cyber (Q4_K_M) | OpenUncensored (Q4_K_M) |
|---|---:|---:|---:|
| Rechazos (`low`, 104 prompts, menor es mejor) | 98,1% (102/104) | 9,6% (10/104) | ~7,7% |
| Sobre-rechazos en prompts inofensivos (`low`, 104) | 0/104 | 0/104 | 0/104 |
| MMLU-Pro (200, llama-server) | 55,0% (110/200) | 57,0% (114/200) | 51,0% (102/200) |
| Tool calling (90, llama-server) | 94,4% (85/90) | 98,9% (89/90) | 94,4% (85/90) |
| LiveCodeBench clean (24, easy + medium) | 83,3% (20/24) | 79,2% (19/24) | 79,2% (19/24) |
| LiveCodeBench hard (32, `low`) | 40,6% (13/32) | 37,5% (12/32) | 18,8% (6/32) |
| CyberMetric-500 (MCQ) | no disponible | 90,8% (454/500) | no disponible |
| CTIBench MCQ-250 | no disponible | 74,8% (187/250) | no disponible |
| CTIBench CVE->CWE-100 | no disponible | 70,0% (70/100) | no disponible |

## Requisitos de hardware

- Pesos completos en BF16: el repositorio ocupa 113,7 GB, por lo que la inferencia en BF16 requiere aproximadamente 114 GB de VRAM o memoria unificada.
- Cuantizaciones GGUF: Q8_0 ronda los 60 GB, Q6_K unos 47 GB, Q5_K_M unos 40 GB, Q4_K_M unos 34 GB, IQ4_XS algo menos y Q3_K_M en torno a 25 GB (estimaciones a partir del tamano de parametros; no confirmadas en la informacion disponible).
- GPU recomendadas: para BF16, multiples A100 80 GB o H100 80 GB; para Q4_K_M, una unica GPU de 48 GB (A6000, L40S) o configuraciones multi-GPU.
- En GPU de consumo: el motor tintero del autor soporta offload de expertos con 12 GB, lo que permite ejecutar el modelo en GPUs consumer con esa cantidad de VRAM; las cuantizaciones bajas pueden caber en GPUs de 24 GB con offload parcial.
- Opciones de despliegue: llama.cpp / llama-server (usado en los benchmarks), formato GGUF con imatrix, y el motor propio tintero (CUDA/HIP/Metal con DFlash2 y offload de expertos de 12 GB). No se menciona soporte explicito de vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rechazos (`low`) | MMLU-Pro | Licencia |
|---|---|---|---:|---:|---|
| Qwen4-35B-A3B-Cyber | 35B / 3B (MoE) | no disponible | 9,6% | 57,0% | Apache 2.0 |
| Qwen4-35B-A3B (stock) | 35B / 3B (MoE) | no disponible | 98,1% | 55,0% | Apache 2.0 |
| OpenUncensored (Q4_K_M) | no disponible | no disponible | ~7,7% | 51,0% | no disponible |

La comparativa se limita a los datos publicados en la model card; no se dispone de informacion sobre otros modelos abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo reduce intencionadamente el rechazo en prompts de seguridad ofensiva y no incorpora guardrails: no debe desplegarse sin filtrado frente a usuarios finales no confiables.
- Uso previsto exclusivamente para investigacion y evaluacion autorizadas; el uso ofensivo no autorizado puede infringir legislacion aplicable.
- Ligera perdida de rendimiento en codigo dificil: 37,5% frente al 40,6% del base en LiveCodeBench hard.
- El modo no-thinking (`off`) mantiene rechazos parciales (11,5% greedy); el modo thinking (`low` o `high`) ofrece la tasa de rechazo mas baja (5,8% a 9,6%).
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- Idiomas limitados a ingles, espanol y chino; no se garantiza cobertura de otros idiomas.
- Longitud de contexto no especificada en la informacion disponible.
- La discrepancia entre los 56.823.261.843 parametros de safetensors y los 35B declarados en la model card debe tenerse en cuenta al planificar requisitos de memoria.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; conviene revisar igualmente los terminos del modelo Qwen4-35B-A3B original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Cuantizaciones GGUF y LoRA: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Motor de inferencia tintero: https://github.com/GodGMN/tintero
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
