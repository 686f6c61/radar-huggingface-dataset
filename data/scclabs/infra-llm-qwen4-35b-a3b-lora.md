# scclabs/Infra-LLM-Qwen4-35B-A3B-LoRA

## Resumen

Infra-LLM v2 es un adaptador LoRA compacto (630,7 MB en BF16) publicado por scclabs sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos. El adaptador está especializado en tareas de infraestructura de IA y sistemas: Kubernetes, Linux, eBPF, RDMA, SRE, DevOps y Go/IaC. Se distribuye como adaptador PEFT independiente con rango r=96 y alpha=192, aplicado sobre 594 módulos lineales del modelo base.

La relevancia del proyecto radica en su pipeline de entrenamiento en dos fases: una fase A de RFT verificado en modo dual (r=64, alpha=128) y una fase B de RLVR-DPO on-policy anclado (r=32, alpha=64), combinadas matemáticamente en un único adaptador exacto con una similitud coseno mínima de 0,99993 frente al checkpoint fusionado evaluado. El autor reporta mejoras notables en InfraBench v1 (40 tareas held-out, 32 ejecutables): del 67,3% al 88,6% en la métrica global y del 37,5% al 84,4% en tasa de ejecución válida (gofmt/yaml/bash -n). El modelo base Qwen4-35B-A3B no está documentado en el repositorio del adaptador más allá de su identificador y arquitectura MoE.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); adaptador LoRA PEFT sobre 594 módulos lineales |
| Parametros totales | 35B (modelo base); adaptador de 630,7 MB en BF16 |
| Parametros activos | ~3B (modelo base, según nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens (configuración de servicio recomendada en vLLM) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en BF16; el base admite cuantización estándar del ecosistema) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA); checkpoint fusionado BF16 disponible en scclabs/Infra-LLM-Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen4-35B-A3B, un modelo MoE de la familia Qwen4 con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. El adaptador LoRA resultante combina dos etapas: Stage A, un RFT (rejection fine-tuning) en modo dual con r=64 y alpha=128 (escala 2.0), y Stage B, un RLVR-DPO on-policy anclado con r=32 y alpha=64 (escala 2.0). La fusión se realiza de forma exacta mediante concatenación de matrices B y A: W_final = W_base + 2.0 * [B_A, B_B] @ [A_A; A_B], lo que produce un adaptador único de r=96 y alpha=192 sobre 594 módulos lineales. El autor verifica la equivalencia frente al checkpoint fusionado completo con similitud coseno mínima de 0,99993 y una diferencia máxima en BF16 de 1 ULP.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas adicionales como decodificación especulativa o atención lineal. El modelo base Qwen4-35B-A3B soporta un parser de razonamiento específico (--reasoning-parser qwen4 en vLLM) y una opción de offload de CPU para el componente "engram" (--engram-config='{"cpu_offload":true}'), lo que sugiere mecanismos de memoria o contexto extendido propios de la arquitectura Qwen4.

## Capacidades

- Generación de texto técnico especializado en infraestructura de IA, sistemas y operaciones.
- Razonamiento y resolución de tareas de SRE, DevOps, Kubernetes, Linux, eBPF, RDMA y Go/IaC.
- Generación de código ejecutable: el adaptador mejora la tasa de ejecución válida en InfraBench v1 del 37,5% al 84,4% (gofmt, yaml, bash -n).
- Razonamiento multi-paso con modo de razonamiento (parser qwen4 en vLLM).
- Capacidades multilingües limitadas a chino (zh) e inglés (en).
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes en la información proporcionada; el modelo base Qwen4-35B-A3B podría ofrecer algunas de estas capacidades, pero no están confirmadas en el repositorio del adaptador.

## Casos de uso

- Generación de manifiestos de Kubernetes y Helm charts: el adaptador está entrenado específicamente en K8s Ops (91,2% en InfraBench v1) y produce YAML validado con `yaml`, lo que permite integrarlo en pipelines de revisión de configuración antes del despliegue.
- Automatización de diagnóstico SRE: el modelo puede analizar trazas, logs y descripciones de incidentes en inglés o chino y proponer comandos o cambios de configuración, aprovechando su contexto de 32.768 tokens para incluir múltiples archivos de configuración.
- Programación de herramientas de red y eBPF: con un 88,4% en la categoría Linux/eBPF de InfraBench, es adecuado para generar programas eBPF, scripts de inspección de red y utilidades de observabilidad en Go.
- Generación de infraestructura como código (IaC): con un 92,8% en Infra Dev (Go/IaC), puede asistir en la escritura de módulos de Terraform, playbooks y código Go para operadores de Kubernetes.
- Asistencia en configuración de RDMA y redes de alto rendimiento: la categoría AI Infra/RDMA alcanza un 82,0% en InfraBench, útil para generar configuraciones de RoCE, ajustes de NIC y scripts de validación de clústeres GPU.
- Integración en pipelines de CI/CD: el adaptador puede servir como paso de validación sintáctica y semántica de cambios de infraestructura, verificando que los artefactos generados pasen `gofmt`, `yaml` y `bash -n` antes de fusionar.
- Chat de soporte técnico interno para equipos de plataforma: desplegado con vLLM y el parser de razonamiento qwen4, puede responder consultas multi-turno sobre Linux, Kubernetes y redes dentro de una ventana de 32K tokens.

## Benchmarks y rendimiento

Resultados publicados por el autor en InfraBench v1 (40 tareas held-out, 32 ejecutables):

| Modelo | Overall | Checklist | Exec Pass | AI Infra / RDMA | Linux / eBPF | K8s Ops | Infra Dev (Go/IaC) |
|---|---|---|---|---|---|---|---|
| Gemini 4 Carbon (techo) | 97,2% | 96,0% | 32/32 (100,0%) | 93,6% | 96,4% | 98,8% | 100,0% |
| Base Qwen/Qwen4-35B-A3B | 67,3% | 82,5% | 12/32 (37,5%) | 58,0% | 63,6% | 74,8% | 72,8% |
| Infra-LLM v2 (este adaptador) | 88,6% (+21,3) | 91,0% (+8,5) | 27/32 (84,4%) | 82,0% (+24,0) | 88,4% (+24,8) | 91,2% (+16,4) | 92,8% (+20,0) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 35B parámetros totales; en BF16 requiere aproximadamente 70 GB de pesos, más overhead de KV cache para 32K tokens. Con cuantización de 4 bits se reduciría a unos 20-25 GB, aunque no se documentan cuantizaciones específicas del adaptador.
- GPU recomendadas: el autor reporta ~215 tok/s en 4× RTX 5090 con tensor-parallel-size 4 y vLLM. Para despliegues mayores, se recomiendan A100 80GB, H100 80GB o H200 en configuraciones multi-GPU.
- Cabe en GPU consumer: sí, en configuraciones multi-GPU como 4× RTX 5090 (según el ejemplo del autor). En una sola GPU consumer de 24 GB sería necesario cuantizar el modelo base.
- Opciones de despliegue: vLLM (recomendado por el autor, con --tensor-parallel-size 4, --dtype bfloat16, --max-model-len 32768, --enable-prefix-caching, --language-model-only, --trust-remote-code, --reasoning-parser qwen4 y --engram-config='{"cpu_offload":true}'), PEFT + transformers, y fusión previa con ms-swift (`swift export --merge_lora true`). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~215 tok/s en 4× RTX 5090 con vLLM y tensor-parallel 4, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento InfraBench v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Infra-LLM v2 (adaptador LoRA) | 35B totales / ~3B activos | 32.768 tokens | 88,6% overall | Apache 2.0 | Hugging Face (scclabs) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | 67,3% overall | no disponible | Hugging Face (Qwen) |
| Gemini 4 Carbon (referencia techo) | no disponible | no disponible | 97,2% overall | propietaria | API de Google |

No se dispone de datos de benchmarks ni especificaciones de otros modelos especializados en infraestructura con los que comparar directamente.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: como todo LLM, puede generar configuraciones, comandos o código plausibles pero incorrectos; el propio autor reporta un 15,6% de fallos en ejecución (5 de 32 tareas) en InfraBench v1, por lo que la validación automática en CI/CD es recomendable.
- Limitaciones de contexto o idioma: solo se declaran chino e inglés; no se garantiza rendimiento en castellano u otros idiomas. El contexto de 32.768 tokens es la configuración recomendada, no necesariamente el máximo del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado; la información disponible no detalla la licencia del modelo base.
- Caveats para producción: el adaptador debe fusionarse o cargarse con PEFT sobre el modelo base; no es un modelo autónomo. El despliegue recomendado requiere vLLM con soporte Day-0 de Qwen4, parser de razonamiento qwen4 y offload de CPU del componente engram. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto reciente y poco validado por la comunidad.
- El adaptador está especializado en un dominio muy concreto (infraestructura); su uso fuera de ese dominio puede degradar el rendimiento respecto al modelo base.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/scclabs/Infra-LLM-Qwen4-35B-A3B-LoRA
- Hugging Face (checkpoint fusionado BF16): https://huggingface.co/scclabs/Infra-LLM-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Código, recetas, manifiestos y trazas de evaluación: https://github.com/scclabs/infra-llm
