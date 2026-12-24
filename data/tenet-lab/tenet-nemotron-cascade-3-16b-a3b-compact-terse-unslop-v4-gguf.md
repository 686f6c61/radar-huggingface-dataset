# tenet-lab/Tenet-Nemotron-Cascade-3-16B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Nemotron-Cascade-3-16B-A3B-Compact-Terse-Unslop-v4-GGUF es una compilacion GGUF de un modelo de lenguaje derivado de nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicado por tenet-lab. Se trata de un modelo de mezcla de expertos (MoE) podado mediante REAP (Router-Weighted Expert Activation Pruning) en el que se han reducido los 128 expertos enrutados por capa a 60, pasando de 31,58B a 15,97B parametros totales con aproximadamente 3,5B activos por token. El modelo conserva intactas las 23 capas Mamba-2 SSM, las 6 capas de atencion GQA y los 23 expertos compartidos del modelo base.

El autor lo distribuye en formato GGUF con tres niveles de cuantizacion (IQ3_M, Q4_K_M y Q8_0) orientados a equipos de consumo con 12-16 GB de VRAM o Macs de 16 GB de memoria unificada, incluyendo una ventana de contexto de 65.536 tokens. Ademas, se corrige la plantilla de chat para que los argumentos booleanos y nulos de las llamadas a herramientas se serialicen como JSON valido. No hay resultados de benchmarks publicados ni descargas registradas en el momento de redactar esta ficha.

La relevancia practica radica en que ofrece un perfil hibrido SSM-atencion con coste de KV cache muy bajo (unos 384 MiB para 64K tokens) y capacidades de tool calling y codigo agentico en hardware de consumo, lo que interesa a quienes despliegan modelos de agentes en estaciones de trabajo o entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 SSM + atencion GQA + MoE (23 capas Mamba-2, 6 capas GQA, 23 capas MoE con 23 expertos compartidos) |
| Parametros totales | 15.968.367.908 (15,97B) |
| Parametros activos | ~3,5B por token |
| Longitud de contexto | 65.536 tokens (segun la model card del autor) |
| Tipos de cuantizacion | IQ3_M (8,59 GiB), Q4_K_M (11,52 GiB), Q8_0 (15,82 GiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (openmdw.ai/license/1-1/) |
| Formato de pesos | GGUF (custom code) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/Nemotron-Labs-Cascade-3-30B-A3B, una arquitectura hibrida Nemotron-H que combina capas de espacio de estados Mamba-2 con capas de atencion de grupo de consultas (GQA) y capas de mezcla de expertos. Sobre esa base, tenet-lab aplica un proceso de poda de expertos (MoE pruning) guiado por el router: mediante perfilado empírico de las activaciones ponderadas por router y la norma L2 de las matrices de descenso (W_down) en H200, selecciona 60 de los 128 expertos enrutados por capa. Las 23 capas Mamba-2, las 6 capas GQA (2 cabezas KV, head_dim=128) y los 23 expertos compartidos se mantienen sin cambios.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del corpus, ni si hubo fases de RLHF o DPO. El autor tampoco detalla el proceso de reentrenamiento o calibracion posterior a la poda mas alla de la cuantizacion con imatrix. La innovacion tecnica mas destacable es la poda REAP con calibracion por activacion, que reduce el peso de forma sustancial mientras preserva las capas SSM completas, junto con la correccion de la plantilla de chat para tool calling (booleanos y nulos como JSON valido).

## Capacidades

- Generacion de texto en ingles para tareas generales y conversacionales.
- Razonamiento y resolucion de problemas mediante trazas de pensamiento (etiquetas think) segun la arquitectura del modelo base.
- Codigo y tareas de programacion agentica (agentic coding), incluyendo uso de herramientas.
- Tool calling y function calling con soporte de argumentos booleanos y nulos en la plantilla de chat.
- Razonamiento multi-paso y flujos de agente de contexto largo gracias a la ventana de 65.536 tokens.
- Despliegue compatible con endpoints OpenAI (llama-server con flag --jinja) y con LM Studio.
- Orientacion a seguridad y DevSecOps segun el autor, con reduccion de falsos rechazos (low-overrefusal).

## Casos de uso

- Agentes de programacion en local: el modelo puede mantener sesiones de codificacion agentica de 32K-64K tokens en una GPU de 12-16 GB gracias a que 46 de las 52 capas no crecen en KV cache.
- Atencion al cliente automatizada en ingles: conversaciones multiturno con contexto extenso (hasta 65.536 tokens) sobre un endpoint compatible con la API de OpenAI.
- Generacion de codigo en pipelines de integracion continua: su soporte de tool calling permite invocar funciones de test, revision o formateo desde un servidor llama.cpp.
- Analisis y asistencia de seguridad (DevSecOps): el ajuste orientado a reducir rechazos falsos lo hace util para tareas de auditoria y analisis de codigo con prompts tecnicos.
- Asistentes embebidos en portatiles y equipos con 8-12 GB de VRAM usando la variante IQ3_M (8,59 GiB).
- Prototipado de agentes multi-paso en entornos con red aislada (air-gapped), con despliegue mediante llama-server o LM Studio.
- Investigacion sobre compresion de MoE: la publicacion incluye el perfil de activacion y el informe de poda (reap_activation_profile.json y compact_report.json) para reproducir el proceso en otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor referencia la existencia de un conjunto de evaluacion propio (SecGym-Eval) y de informes tecnicos en Zenodo, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: 8,59 GiB para IQ3_M, 11,52 GiB para Q4_K_M (opcion recomendada por el autor) y 15,82 GiB para Q8_0.
- Memoria KV cache: aproximadamente 384 MiB para una ventana completa de 65.536 tokens, segun las estimaciones del autor.
- GPU recomendadas: el autor menciona 12-16 GB de VRAM y Macs con 16 GB de memoria unificada para Q4_K_M; 8-12 GB o portatiles para IQ3_M; 24 GB o mas y Macs de 32 GB para Q8_0.
- GPU de consumo compatibles: si cabe en GPU de gama alta de consumo en el rango de 12-16 GB y en Apple Silicon de 16 GB con cuantizacion IQ3_M o Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server con --jinja), LM Studio, y herramientas tenet-lab (tenet inspect, tenet fit, tenet compact).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor indica que el perfilado se realizo en GPU H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Nemotron-Cascade-3-16B-A3B-Compact (este) | 15,97B totales, ~3,5B activos | 65.536 | OpenMDW-1.1 | GGUF en Hugging Face |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 31,58B totales | no disponible | OpenMDW-1.1 | Hugging Face |
| Tenet-Qwen4-16B-A3B-Compact (mismo autor) | 16B clase A3B | no disponible | no disponible | GGUF 10,1 GiB |
| Tenet-Gemma-4-14B-A4B-Compact (mismo autor) | 14B clase A4B | no disponible | no disponible | GGUF 9,7 GiB |

El modelo base y las otras compilaciones del mismo autor se citan en la model card; no se han facilitado cifras de rendimiento comparativas. Los modelos de tenet-lab son principalmente alternativas del mismo catalogo orientadas a distintos bosquejos (Qwen, Gemma, Nemotron) con objetivos de VRAM entre 2,6 y 10,1 GiB.

## Limitaciones y advertencias

- Idiomas: solo soporta ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- La poda de expertos reduce la capacidad total del modelo; no se han publicado evaluaciones cuantitativas del impacto en calidad frente al base de 31,58B.
- Riesgo de alucinacion inherente a modelos de lenguaje; la model card no documenta evaluaciones de fidelidad factual.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia OpenMDW-1.1: se trata de una licencia "other" con nombre openmdw-1.1; las condiciones de uso comercial deben verificarse en openmdw.ai antes de desplegar en produccion.
- Requiere llama.cpp reciente con soporte de arquitectura hibrida Nemotron-H y custom code; la portabilidad en otros motores de inferencia puede ser limitada.
- Sin descargas ni likes registrados en el Hub en el momento de publicacion de esta ficha, con lo que el nivel de validacion externo es bajo.
- El repositorio ocupa 38,6 GB, aunque solo una cuantizacion es necesaria en inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Nemotron-Cascade-3-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Articulo v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Web oficial: https://tenet-lab.org
- Empaquetado HF v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
