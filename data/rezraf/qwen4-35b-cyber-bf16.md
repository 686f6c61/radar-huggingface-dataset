# rezraf/qwen4-35b-cyber-bf16

## Resumen

Qwen4-35B-A3B-Cyber (v2) es un ajuste fino especializado en ciberseguridad defensiva desarrollado por el usuario rezraf sobre el modelo base AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, que a su vez deriva del Qwen4-35B-A3B de Alibaba. Está disenado para ingeniería de seguridad, desarrollo de software seguro, remediación de CVE/CWE, detección Blue Team (YARA/Sigma), ingeniería inversa y uso nativo de herramientas, manteniendo capacidades multimodales de imagen-texto.

El modelo emplea una arquitectura MoE híbrida con capas recurrentes Gated DeltaNet (linear_attn) y atención completa QSA, con 56.823 millones de parámetros totales según los pesos safetensors (aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35B totales y 3B activos, existe una discrepancia con el recuento real del repositorio). El contexto, los tipos de cuantización oficiales y los idiomas no están completamente documentados en la información disponible.

Su relevancia actual radica en que combina un rendimiento medido en pruebas de seguridad estrictamente retenidas (80,5% en SecBench EN) con un empaquetado NVFP4 calibrado que permite ejecución en GPU de consumo como la RTX 5060 Ti de 16 GB, además de incluir un borrador especulativo DFlash 2 integrado y eliminar los bucles de repetición degenerados de la versión anterior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas recurrentes Gated DeltaNet (linear_attn) y atención completa QSA |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin confirmación oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (safetensors), NVFP4 GPTQ (Basalt v2), GPTQ, referencias a GGUF en el modelo base |
| Idiomas soportados | en, ru |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), Basalt NVFP4 (.basalt) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE con 30 capas recurrentes Gated DeltaNet (linear_attn) que en la versión v2 se congelan al 100%. El ajuste LoRA se restringe estrictamente a las 160 proyecciones no recurrentes: 10 proyecciones de atención completa QSA (self_attn q/k/v/o) y 40 proyecciones de expertos compartidos en el MLP (gate/up/down). Esta decisión preserva el estado recurrente de contexto largo de Qwen4 y elimina los bucles de repetición observados en v1 bajo salidas ruidosas de herramientas.

El entrenamiento combina varios datasets: nvidia/OpenCodeReasoning, open-r1/OpenR1-Math-220k, Archangel-system/glaive-function-calling-v2-openai-native, HuggingFaceTB/smoltalk y secbench-hf/SecBench. Se emplean técnicas de RLHF/RLVR con GRPO y LoRA soup. La cuantización NVFP4 se calibra con 1.200 conversaciones en precisión exacta IEEE-FP32 (sin TF32) sobre 10.234 de 10.240 expertos enrutados (99,94%), con proyecciones densas y de cabeza en int8, hiperconexiones en FP8, tabla PLE de 20B en IQ4_NL, torre de visión, MTP y un borrador de bloques DFlash 2 embebido.

## Capacidades

- Generación de texto, razonamiento y matemáticas (entrenado con OpenR1-Math-220k).
- Generación y auditoría de código, con énfasis en Python para AppSec e ingeniería inversa.
- Conocimiento de ciberseguridad: CVE/CWE, gestión de seguridad, seguridad en la nube, control de identidad y acceso.
- Generación de reglas de detección Blue Team: YARA (verificado con yara-python) y Sigma.
- Capacidades multimodales imagen-texto (pipeline image-text-to-text, torre de visión incluida).
- Tool calling / function calling nativo del protocolo Qwen4.
- Razonamiento multi-paso y uso en agentes, con soporte de reasoning_effort.
- Capacidades multilingües limitadas a inglés y ruso.
- Modo de razonamiento desactivable (reasoning_effort="off") para respuestas directas.
- Decodificación especulativa integrada mediante DFlash 2 (aceptación del 62%-71%).

## Casos de uso

- Detección Blue Team automatizada: el modelo genera reglas YARA y Sigma verificables que compilan y superan pruebas de verdaderos/falsos positivos, integrándose en pipelines de detección continua.
- Remediación de vulnerabilidades: dado un CVE o CWE, el modelo propone parches de código y explica la causa raíz, aprovechando su entrenamiento en AppSec y su capacidad de razonamiento multi-paso.
- Auditoría de código seguro en CI/CD: genera y valida código Python con arneses de aserción ejecutables, útil para revisar pull requests automáticamente.
- Asistente de ingeniería inversa: analiza binarios y artefactos descritos en texto o imagen, apoyándose en su conocimiento de seguridad y su ventana de contexto recurrente.
- Respuesta a incidentes en ruso e inglés: redacta informes de IR y triaje de alertas en ambos idiomas, con salidas sin bucles de repetición incluso con entradas ruidosas.
- Agente de investigación de amenazas con tool calling: encadena búsquedas web y consultas a APIs de threat intelligence, sintetizando CVEs y tácticas MITRE ATT&CK en varios pasos.
- Despliegue en estaciones de trabajo con GPU de consumo: gracias al paquete NVFP4 Basalt, puede ejecutarse en una RTX 5060 Ti de 16 GB para tareas de seguridad locales sin enviar datos sensibles a la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Métrica | Resultado | Referencia |
|---|---|---|---|
| SecBench EN (200 MCQ retenidas) | Accuracy (log-prob exacto) | 80,5% | +9,5% sobre base BF16 nativo |
| Python AppSec ejecutable (12 arneses) | pass@1 (greedy) | 83,3% (10/12) | +8,3% sobre base (9/12) |
| YARA Blue Team (4 arneses yara-python) | pass@1 (compilación + TP/FP) | 100% (4/4) | — |
| Anti-loop agentic (12 pruebas) | Bucles de repetición | 0/12 | max_8gram ≤ 2, max_line_rep ≤ 2 |

Desglose SecBench EN: Application Security 100% (7/7), Security Management 88,9% (16/18), Cloud Security 84,6% (33/39), Identity & Access Control 82,5% (33/40).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 113 GB para los 56,8B parámetros; requiere múltiples GPU o offload.
- VRAM en NVFP4 Basalt v2: 32,023 GiB para el paquete completo, diseñado para caber en 16 GB con compresión adicional de componentes (expertos, densas int8, PLE IQ4_NL).
- GPU recomendadas: RTX 5060 Ti 16 GB (sm_120) verificada en el quickstart; RTX PRO 6000 para máximo throughput; A100/H100 para BF16.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB mediante el paquete Basalt NVFP4.
- Opciones de despliegue: transformers, vLLM, SGLang, Basalt v0.7.2.
- Rendimiento: hasta 597 tok/s en RTX PRO 6000 con DFlash 2 (aceptación 62%-71%, dl=2,1-3,1).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber | 56,8B totales | no disponible | Ciberseguridad, Blue Team, AppSec | MIT | Hugging Face |
| Qwen4-35B-A3B (base) | ~35B (A3B) | no disponible | Propósito general, multimodal | Apache 2.0 | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored | ~35B (A3B) | no disponible | Sin censura, propósito general | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en ciberseguridad en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Existe una discrepancia entre el recuento real de parámetros (56,8B) y la nomenclatura del modelo (35B-A3B); conviene validar el consumo real de memoria antes de desplegar.
- El modelo base es una variante "uncensored", lo que puede implicar menor alineación de seguridad en dominios ajenos a la ciberseguridad defensiva.
- Idiomas limitados a inglés y ruso; el rendimiento en castellano no está documentado.
- Riesgo de alucinación en la generación de reglas de detección o parches de código no validados; se recomienda verificación automática en producción.
- La licencia MIT se aplica al ajuste, pero el modelo base declara Apache 2.0; conviene revisar la cadena de licencias para uso comercial.
- El despliegue NVFP4 requiere hardware Blackwell (sm_120) y la herramienta Basalt; no es portable a GPU anteriores sin recompilar.
- Aunque se reportan cero bucles de repetición en las pruebas del autor, entradas adversariales fuera de distribución podrían reintroducirlos.

## Enlaces

- Hugging Face: https://huggingface.co/rezraf/qwen4-35b-cyber-bf16
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Basalt: https://huggingface.co/jesdga95/basalt
- Dataset SecBench: https://huggingface.co/datasets/secbench-hf/SecBench
- Dataset OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset glaive-function-calling-v2: https://huggingface.co/datasets/Archangel-system/glaive-function-calling-v2-openai-native
- Benchmarks del autor: https://huggingface.co/rezraf/qwen4-35b-cyber-bf16/blob/main/eval/BENCHMARKS.md
