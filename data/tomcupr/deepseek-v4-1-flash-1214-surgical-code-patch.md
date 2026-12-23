# tomcupr/DeepSeek-V4.1-Flash-1214-Surgical-Code-Patch

## Resumen

DeepSeek-V4.1-Flash-1214-Surgical-Code-Patch es un parche de pesos (weight patch) de 485,9 MiB publicado por el usuario tomcupr sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un modelo MoE de 763B parámetros orientado a generación de texto y agentes de código. No es un modelo entrenado desde cero ni un fine-tuning convencional: es una edición quirúrgica de pesos que modifica el 0,028% de los tensores del modelo base (1.140 tensores en 43 shards) para mejorar el comportamiento en bucles agénticos de ingeniería de software.

El problema que aborda es concreto: el modelo base, pese a su precisión en tareas de código, consume muchas más llamadas a herramientas que otros agentes (mediana de 130 llamadas frente a 22 de GPT-6.1-Sol según la model card), agotando presupuestos de pasos en repositorios difíciles. El parche reduce un 12,5% los turnos de agente en SWE-bench Pro V2 y un 25% los errores en el subconjunto HARD-51, con un coste de runtime declarado de 0,0% y sin necesidad de re-descargar los 480 GB del modelo base.

Es relevante porque demuestra una técnica de bajo coste (edición de pesos aplicada localmente sobre los shards oficiales en unos 7,4 minutos en una GPU) compatible con vLLM, SGLang y TensorRT-LLM estándar, sin kernels personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, segun tags del modelo base; detalles internos no disponibles |
| Parametros totales | 763B (modelo base); el parche modifica 0,028% de los pesos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (formato de los shards); otras cuantizaciones no disponibles |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (parche de 485,9 MiB aplicable sobre los shards del modelo base) |

## Arquitectura y entrenamiento

El parche actúa sobre deepseek-ai/DeepSeek-V4.1-Flash-1214, un modelo MoE de 763B parámetros según la model card. La arquitectura interna del base (número de expertos, capas, mecanismo de atención) no está detallada en la información disponible; los tags mencionan "moe", "engram" y "zero-overhead", y el modelo base se describe como compatible con vLLM, SGLang y TensorRT-LLM.

No hay entrenamiento desde cero ni RLHF/DPO documentado para este parche. La técnica es edición de pesos ("weight editing", "surgical-patch"): se actualizan 1.140 tensores en 43 shards directamente sobre los shards oficiales mediante un script (apply_surgical_patch.py) que tarda 447 segundos en una GPU, enlaza simbólicamente los shards no tocados (o usa hardlinks) y verifica checksums SHA256. Los datasets citados en la model card (nebius/Longtail-SWE-trajectories, nebius/SWE-rebench-leaderboard-trajectories, nebius/SWE-rebench-V2) se usan como referencia para la evaluación y el desarrollo del parche, no consta que se entrenara con ellos de forma convencional. La model card menciona "Lossless Control-Plane Healing" como mecanismo que incrementa la aceptación de decodificación especulativa DSpark (+3,9% a +7,6%), lo que explica la mejora de throughput en vLLM estándar.

## Capacidades

- Generación de texto en inglés orientada a código y tareas de ingeniería de software.
- Razonamiento agéntico multi-paso con etiquetas think nativas, cuya profundidad se preserva (-0,8% según el autor).
- Resolución de tareas SWE-bench (parches de código sobre repositorios reales) con bucles de llamadas a herramientas.
- Soporte de tool calling / function calling implícito en el flujo de agente de código.
- Compatibilidad con servidores de inferencia estándar: vLLM, SGLang y TensorRT-LLM sin kernels personalizados.
- Decodificación especulativa DSpark con mayor tasa de aceptación tras el parche.
- Capacidades multilingües: solo inglés declarado.
- No consta soporte de visión, audio ni otras modalidades.

## Casos de uso

- Agentes de resolución de issues en repositorios: el parche reduce un 12,5% los turnos medios de agente (43,48 a 38,03) y un 5,5% los tokens de finalización, por lo que encaja en pipelines que resuelven tickets de GitHub con presupuesto de pasos limitado.
- Reparación de bugs en repositorios difíciles: en el subconjunto HARD-51 de SWE-bench Pro V2 reduce los errores un 25% (89,54% a 92,16% de tasa de resolución), útil en entornos donde los fallos tienen coste alto.
- Integración en CI/CD como agente de parcheo: al funcionar sobre vLLM/SGLang estándar y sin overhead de runtime (0,0%), puede desplegarse con la misma infraestructura que el modelo base.
- Servicio de coding agent con control de coste por tokens: la reducción del 5,5% en tokens de finalización y del 12,5% en turnos baja directamente el coste por tarea en APIs internas.
- Evaluación comparativa de agentes: los benchmarks declarados (SWE-bench Pro V2, SWE-rebench-V2) permiten usarlo como referencia reproducible en estudios de agentes de código.
- Despliegue con decodificación especulativa: la mayor aceptación de DSpark (+3,9% a +7,6%) mejora el throughput en configuraciones de serving con speculation activada.
- Investigación en edición de pesos: el script de parcheo y su metodología sirven como caso práctico de actualización selectiva de modelos de 763B sin re-descarga completa.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark / metrica | official-1214 | + parche 486 MiB | Ganancia |
|---|---:|---:|---|
| SWE-bench Pro V2 HARD-51 (3 seeds, 153 trials), Resolved Rate | 89,54% (137/153) | 92,16% (141/153) | +2,61 pp (-25,0% errores) |
| SWE-bench Pro V2 HARD-51, Mean Agent Steps | no disponible | 42,08 | no disponible |
| SWE-bench Pro V2 pooled-91 (193 paired trials), Resolved Rate | 91,71% (177/193) | 93,78% (181/193) | +2,07 pp |
| SWE-bench Pro V2 pooled-91, Mean Agent Steps | 43,48 | 38,03 | -12,5% (p = 8,16e-10) |
| Completion tokens / tarea (193 trials) | 50.977 | 48.156 | -5,5% (p = 1,49e-4) |
| Velocidad vLLM estándar (warmed) | 533,1 tok/s | 545,9 tok/s | +2,4% |
| SWE-rebench-V2 hard31 (4 lenguajes, cap 65 pasos) | 3,33/31 | 4,50/31 | +35% a +50% relativo |
| NLL en 5 dominios no vistos | baseline | 5/5 mejorados | GSM8K -0,231, SWE -0,136, Kimi -0,058, Wiki -0,032, Repo -0,019 |

La model card también declara 40/40 tareas adicionales de Pro V2 sin regresiones y 100% en TypeScript en HARD-51.

## Requisitos de hardware

- El parche en sí ocupa 485,9 MiB y se aplica en 447 segundos en una GPU (requiere torch y safetensors).
- El modelo base tiene 763B parámetros; la VRAM de inferencia no está detallada en la información disponible, pero por tamaño requiere despliegue multi-GPU de clase数据中心 (A100/H100/H200) en fp8.
- No cabe en GPU de consumo (RTX 4090) en su configuración completa; no hay datos de cuantizaciones GGUF para reducir tamaño.
- Despliegue soportado: vLLM, SGLang y TensorRT-LLM estándar, sin kernels personalizados.
- Throughput declarado en vLLM estándar: 545,9 tok/s tras el parche (533,1 tok/s el base), en configuración warmed sin contención.
- Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SWE-bench Pro V2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 763B | no disponible | 89,54% HARD-51 / 91,71% pooled-91 | no disponible en esta ficha | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Surgical-Code-Patch | 763B (parche 486 MiB) | no disponible | 92,16% HARD-51 / 93,78% pooled-91 | MIT | Hugging Face |
| GPT-6.1-Sol | no disponible | no disponible | no disponible (mediana 22 llamadas vs 130 del base) | propietaria | API |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de rendimiento multilingüe.
- Los benchmarks son declarados por el autor y figuran como no verificados (verified: false) en el model-index.
- La edición de pesos puede introducir sesgos o degradaciones no medidas; el autor solo reporta métricas de NLL y SWE-bench, no evaluaciones de seguridad ni de alucinación.
- Riesgo de alucinación no evaluado; no hay datos de tasas de error fuera de tareas de código.
- El parche requiere el modelo base completo (763B, ~480 GB) y un procedimiento de aplicación sobre shards; no es un modelo autónomo descargable.
- El modelo base no detalla su licencia en esta ficha; la del parche es MIT, pero el uso comercial depende también de la licencia del base.
- La longitud de contexto y los parámetros activos no están disponibles, lo que limita la planificación de despliegues.
- Los datos de SWE-rebench-V2 hard31 muestran tasas absolutas bajas (14,52% según el model-index), por lo que el rendimiento en repositorios muy difíciles sigue siendo limitado.

## Enlaces

- Hugging Face: https://huggingface.co/tomcupr/DeepSeek-V4.1-Flash-1214-Surgical-Code-Patch
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Script de aplicación: https://huggingface.co/tomcupr/DeepSeek-V4.1-Flash-1214-Surgical-Code-Patch/resolve/main/apply_surgical_patch.py
- Dataset nebius/Longtail-SWE-trajectories: https://huggingface.co/datasets/nebius/Longtail-SWE-trajectories
- Dataset nebius/SWE-rebench-leaderboard-trajectories: https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard-trajectories
- Dataset nebius/SWE-rebench-V2: https://huggingface.co/datasets/nebius/SWE-rebench-V2
- SWE-bench Pro (ScaleAI): https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro
