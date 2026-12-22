# scclabs/Infra-LLM-Qwen4-35B-A3B

## Resumen

Infra-LLM v4 es un modelo de lenguaje especializado en infraestructura, HPC y SRE, desarrollado por scclabs mediante ajuste fino del modelo base Qwen/Qwen4-35B-A3B. Su propuesta principal es ser un especialista puramente paramétrico, sin necesidad de RAG en inferencia, cubriendo dominios como Linux y eBPF, Kubernetes, redes RDMA/RoCEv2, almacenamiento distribuido (Lustre, Ceph, 3FS), planificación de clústeres GPU, entrenamiento distribuido e inferencia LLM.

El modelo emplea la arquitectura Qwen4MoeForConditionalGeneration, un MoE con aproximadamente 3.800 millones de parámetros activos más una tabla Per-Layer N-gram/Engram de 20.500 millones de parámetros. Los pesos publicados en BF16 suman 56.823.261.843 parámetros totales y el repositorio ocupa 146,5 GB. Soporta modo de razonamiento profundo (etiquetas think) y modo rápido sin razonamiento, y está orientado a despliegue autónomo en entornos open source.

Su relevancia actual radica en que el ajuste se ha validado con tareas de producción verificables de forma determinista (código Go, YAML, bash, JSON), con una tasa de éxito ejecutable del 100 % en 82 tareas y una mejora de 14,98 puntos porcentuales sobre el modelo base en el conjunto de 100 tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE con tabla Per-Layer N-gram/Engram) |
| Parametros totales | 56.823.261.843 (pesos BF16 fusionados, 1.435 claves de peso y 128 claves ngram) |
| Parametros activos | ~3.800 millones más 20.500 millones en tabla PLE/Engram |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards canónicos, ~105,8 GiB en BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4, con decodificación condicional mediante parámetros activos reducidos (~3,8B) y una tabla Per-Layer N-gram/Engram de 20,5B parámetros que actúa como memoria paramétrica de n-gramas. El ajuste se realizó en dos etapas documentadas: una etapa A de preentrenamiento continuado de dominio (CPT) con LoRA de rango 256 y alpha 512 (~880M parámetros entrenables, 3 épocas, 486 pasos) sobre 5.187 fragmentos sanitizados (~5,76M tokens) extraídos de documentación oficial de proyectos de infraestructura y HPC, 489 pull requests e issues resueltas, y recetarios de producción de Kubernetes y almacenamiento. Esta etapa se ejecutó en 8× RTX 5090 empleando caché tmpfs de la tabla PLE en /dev/shm.

La etapa B consistió en ajuste supervisado (SFT) con LoRA r=96 y alpha=192 (3 épocas, 309 pasos) sobre 3.276 trayectorias verificadas de modo dual, incluyendo 1.000 trayectorias sintetizadas de HPC y "RAG-to-Weights", con 2.304 bloques de código verificados determinísticamente y sin contaminación contra las 100 tareas de evaluación retenidas. La pérdida de evaluación convergió a 0,8191 y la precisión de token de evaluación a 78,64 %. Se mencionan técnicas de RLVR y DPO en las etiquetas del repositorio, aunque la model card solo detalla las etapas CPT y SFT. El modelo soporta de forma conjunta razonamiento profundo con etiquetas think y respuestas rápidas sin razonamiento.

## Capacidades

- Generación de texto técnico especializado en infraestructura, HPC y SRE.
- Razonamiento de causa raíz en modo profundo (etiquetas think) y respuestas rápidas en modo sin razonamiento.
- Generación de código verificable en Go (operadores Kubernetes e IaC), YAML (manifiestos Kubernetes), bash y JSON.
- Especialización en Linux y eBPF, Kubernetes Core, Cilium, Spiderpool, RoCEv2 y RDMA.
- Almacenamiento distribuido: Lustre, GPFS ECE, BeeGFS, Ceph, 3FS y CSI.
- Planificación de plataformas de IA: Kueue TAS, Volcano y DRA.
- SRE de clústeres GPU y entrenamiento distribuido con NCCL, FSDP2, Megatron y verl.
- Inferencia LLM con vLLM, SGLang, llm-d y GAIE.
- Infraestructura de agentes: Agent Sandbox, DevBox, containerd NRI y MCP.
- HPC: Slurm HA, FairTree, GRES, cgroup v2, soperator, InfiniBand NDR/XDR, OpenSM, SHARP, OpenMPI 5, PMIx 5, UCX, Pyxis, Enroot, Apptainer, Spack, Lmod, HPL, HPCG, IOR y OSU.
- Capacidades multilingües limitadas a chino e inglés.
- No se indica soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Diagnóstico de incidencias en clústeres HPC: el modelo puede analizar errores de Slurm, InfiniBand o MPI y proponer correcciones concretas sin consultar documentación externa, gracias a su ajuste paramétrico sobre documentación oficial y PRs resueltas.
- Generación de operadores Kubernetes en Go: produce código Go verificable con gofmt, adecuado para pipelines de CI/CD que validen sintaxis y formato automáticamente, como demuestra la tasa de éxito ejecutable del 100 % en 82 tareas.
- Redacción y validación de manifiestos YAML: genera configuraciones de Kueue, Volcano, Cilium o CSI que pueden validarse con yaml.safe_load_all en un pipeline de despliegue.
- Automatización de tareas SRE con scripts bash: escribe scripts de diagnóstico y remediación validables con bash -n, útil para runbooks automatizados.
- Asistencia en configuración de almacenamiento distribuido: ayuda a configurar Lustre, Ceph, 3FS o GPFS ECE con respuestas rápidas en modo sin razonamiento para operaciones de producción.
- Soporte a ingenieros de redes RDMA/RoCEv2: explica y genera configuraciones de Cilium, Spiderpool, OpenSM y SHARP para depuración de fabric.
- Optimización de inferencia LLM: recomienda y genera configuraciones de vLLM, SGLang o llm-d para despliegues de modelos en clústeres GPU.
- Planificación de entrenamiento distribuido: asiste en la configuración de NCCL, FSDP2, Megatron o verl para jobs multi-nodo.

## Benchmarks y rendimiento

Evaluación sobre 100 tareas retenidas con pesos desnudos y sin RAG, en vLLM Qwen4 TP=4, max_tokens=6144, temperature=0.2, modo sin razonamiento y verificación ejecutable determinista:

| Modelo / Variante (sin RAG) | InfraBench v1 (40) | InfraBench v2 Extra-40 (40) | InfraBench-HPC 20 (20) | Media 100 tareas | Éxito ejecutable (82) | Latencia media |
|---|---|---|---|---|---|---|
| Gemini 4 Carbon (referencia ciega) | 97,20 % (32/32) | — | — | — | 32/32 (100,0 %) | — |
| Base Qwen/Qwen4-35B-A3B | 76,80 % (17/32) | 74,43 % (24/34) | 79,75 % (10/16) | 76,44 % | 51/82 (62,2 %) | 35,70 s |
| Infra-LLM v3 (bare) | 94,00 % (31/32) | 82,83 % (32/34) | 93,80 % (16/16) | 89,49 % | 79/82 (96,3 %) | 14,42 s |
| Infra-LLM v4 Stage B (bare) | 92,30 % (31/32) | 82,10 % (34/34) | 92,00 % (16/16) | 88,16 % | 81/82 (98,8 %) | 7,70 s |
| Infra-LLM v4 Soup-55/45 (bare) | 93,70 % (30/32) | 84,80 % (33/34) | 94,20 % (16/16) | 90,24 % | 79/82 (96,3 %) | 11,08 s |
| Infra-LLM v4 Champion (Stage C, bare) | 95,30 % (32/32) | 86,05 % (34/34) | 94,40 % (16/16) | 91,42 % (+14,98) | 82/82 (100,0 %) | 9,42 s (3,8×) |

Desglose destacado por dominio del campeón v4 sin RAG: infra-dev-go-iac 100,0 %, kubernetes-scheduling-ops 96,8 %, linux-storage-ebpf 95,2 %, ai-infra-rdma-gpu 89,2 %; linux-os 94,0 %, network (Cilium/RDMA) 94,0 %, gpu-sre 94,0 %, inference (vLLM/SGLang/llm-d) 94,0 %, k8s-core 88,0 %, storage (3FS/Ceph/CSI) 82,0 %, hpc 82,0 %, ai-infra 81,0 %; hpc-slurm 97,6 %, hpc-perf-conv 97,6 %, hpc-fabric-mpi 91,2 %, hpc-storage 91,2 %.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 146,5 GB y los pesos BF16 fusionados ~105,8 GiB, por lo que se requiere un despliegue multi-GPU (la evaluación se realizó con vLLM TP=4, es decir, tensor paralelismo en 4 GPUs).
- GPU recomendadas: la evaluación de referencia usa 4 GPUs en configuración TP=4; no se especifican modelos concretos de GPU para inferencia, aunque el entrenamiento se ejecutó en 8× RTX 5090.
- No cabe en una GPU de consumo individual en BF16 dado el tamaño de pesos; se requeriría cuantización, no documentada en la información disponible.
- Opciones de despliegue: vLLM (validado en la evaluación con vLLM Qwen4 TP=4); compatible con endpoints (etiqueta endpoints_compatible) y con la librería transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de 9,42 s en el campeón v4 frente a 35,70 s del base (3,8× más rápido) sobre las 100 tareas evaluadas en TP=4. No se proporciona throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (100 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Infra-LLM v4 (este modelo) | 56,8B totales, ~3,8B activos | No disponible | 91,42 % (82/82 ejecutable) | Apache 2.0 | Hugging Face y GitHub |
| Qwen/Qwen4-35B-A3B (base) | 35B (según nombre) | No disponible | 76,44 % (51/82 ejecutable) | No disponible en la ficha | Hugging Face |
| Infra-LLM v3 | No disponible | No disponible | 89,49 % (79/82 ejecutable) | No disponible en la ficha | Versión archivada (tag v2.0 en el mismo repo) |
| Gemini 4 Carbon (referencia ciega) | No disponible | No disponible | 97,20 % en InfraBench v1 (32/32) | Propietaria | No aplica |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo está ajustado para responder sin RAG, lo que aumenta el riesgo de respuestas incorrectas en dominios fuera de su especialización (infraestructura, HPC y SRE).
- Limitaciones de idioma: solo soporta chino e inglés; no hay soporte documentado de castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B, cuya licencia no se detalla en esta ficha.
- La evaluación se realizó en modo sin razonamiento y sin RAG; el rendimiento en modo con razonamiento (etiquetas think) no se reporta con métricas.
- El modelo está altamente especializado; su rendimiento en tareas generales fuera de infraestructura no está evaluado y probablemente sea inferior al del modelo base.
- El tamaño de despliegue (más de 100 GiB en BF16) exige infraestructura multi-GPU, lo que limita su uso en entornos de consumo.
- La model card referencia las etapas CPT y SFT, pero no detalla el uso de RLVR ni DPO pese a aparecer en las etiquetas; la reproducibilidad completa del pipeline no está confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/scclabs/Infra-LLM-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Código, recetas de entrenamiento, verificadores y trazas de evaluación: https://github.com/scclabs/infra-llm
