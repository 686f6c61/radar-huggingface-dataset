# rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-oQ4e-mlx

## Resumen

Qwen4-hermes-tune-qwen4-35b-a3b-rl-oQ4e-mlx es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba, publicado por el usuario rdsm en diciembre de 2026. Se trata de una variante entrenada mediante aprendizaje por refuerzo puro (GSPO con recompensas verificables) sobre entornos Docker aislados, sin demostraciones SFT escritas por humanos ni jueces LLM externos. El objetivo declarado es reducir la verbosidad del razonamiento del modelo base y eliminar los timeouts en tareas interactivas, manteniendo o mejorando la tasa de acierto.

El modelo conserva la arquitectura del base: un transformer híbrido MoE con 40 capas (30 de Gated DeltaNet y 10 de Qwen Sparse Attention), 35B parámetros totales, 3,8B activos por token, una tabla PLE de n-gramas de 20,5B parámetros y un módulo MTP de 0,86B para decodificación especulativa, con contexto de 1M tokens. El ajuste solo modifica 130 proyecciones de atención y Gated DeltaNet (0,050% de los parámetros almacenados) mediante un adaptador LoRA de r=32, que se parchea después sobre los pesos cuantizados del modelo de mlx-community.

La relevancia de esta ficha es doble: por un lado, es un ejemplo de ajuste RL puro sobre un MoE grande orientado a agentes; por otro, su formato MLX oQ4e-mtp lo hace ejecutable en Apple Silicon con un pico de memoria declarado de unos 20 GiB. El autor publica además pesos FP8 fusionados y el adaptador LoRA por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), con tabla PLE de n-gramas y módulo MTP |
| Parametros totales | 56.823.261.843 (según safetensors); el autor describe 35B MoE + 20,5B PLE + 0,86B MTP |
| Parametros activos | 3,8B (según model card) |
| Longitud de contexto | 1M tokens (según model card del base) |
| Tipos de cuantizacion | oQ4e (4 bits, cuantización grid-aware de mlx-community); también disponible FP8 fusionado y adaptador LoRA BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx; repo de 35,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE híbrido de 40 capas que combina 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de Qwen Sparse Attention, con 35B parámetros totales y 3,8B activos. Incorpora una tabla PLE (n-gram embedding) de 20,5B parámetros y un módulo MTP (multi-token prediction) de 0,86B que actúa como cabecera de decodificación especulativa. El contexto declarado es de 1M tokens.

El ajuste se realizó con RL online multi-turno basado en GSPO: clipping de importancia a nivel de secuencia (eps_low=0,004, eps_high=0,006), enmascarado de pérdida solo en tokens del asistente, KL de referencia sin VRAM extra (beta=0,002 mediante disable_adapter()), 64 rollouts por paso con hasta 10 turnos y currículo de esfuerzo mixto (high/low/off). Las recompensas son verificables en sandboxes Docker: tests anti-manipulación con SHA-256, disciplina de shell, validez de esquema sin fugas, recuperación de errores y compresión de CoT condicionada al aprobado (tok_target=1000, tok_max=2600). Solo se entrenaron 28.508.160 parámetros (LoRA r=32, alpha=64, BF16, 54,41 MiB) sobre 130 proyecciones. El checkpoint final es un soup SVD Eckart-Young r=32 en float64 al 50/50 de los checkpoints 10 y 15, parcheado sobre los pesos oQ4e con retención de delta del 99,20% y sin doble cuantización de los tensores MoE, PLE ni MTP.

## Capacidades

- Generación de texto y razonamiento multi-turno con modo de pensamiento configurable (high, low, off).
- Capacidades de imagen a texto: el pipeline declarado es image-text-to-text.
- Ejecución de tareas de agente con tool calling y uso de shell en entornos aislados, según el esquema de recompensas del entrenamiento.
- Razonamiento multi-paso con hasta 10 turnos por episodio en el entrenamiento.
- Compresión de cadena de pensamiento: reducción declarada del 62-68% en tokens de razonamiento respecto al base.
- Decodificación especulativa mediante MTP con aceptación declarada del 82,0%.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes autónomos de auditoría de seguridad: el modelo fue entrenado con recompensas de disciplina de shell y tests anti-manipulación, por lo que encaja en tareas de revisión de código y configuración en sandboxes, con una tasa declarada del 83,3% en el conjunto OOD sec_audit_12.
- Automatización de tareas de frontend y scripting en local: el conjunto frontier_20 mide resolución de tareas interactivas con un presupuesto de 10 minutos; el ajuste declara 90,0% de acierto y 95,7 s por tarea, adecuado para pipelines de CI que necesitan respuestas rápidas.
- Asistente de código en estación de trabajo Apple Silicon: el formato oQ4e-mtp con 32,80 GiB en disco y unos 20,08 GiB de RSS pico permite ejecutarlo en un Mac con memoria unificada suficiente, con 80 tok/s de decodificación sostenida.
- Procesamiento de documentos e imágenes: al ser image-text-to-text, puede emplearse en extracción de información de capturas, diagramas o documentación escaneada dentro de flujos con contexto largo de hasta 1M tokens.
- Razonamiento con presupuesto de latencia ajustado: el modo effort=off mantiene un 81,2% en hard_dev_16, útil para tareas de clasificación o extracción donde no se quiere pagar el coste de CoT.
- Investigación en RL para agentes: el adaptador LoRA y los pesos fusionados publicados por separado permiten reproducir el pipeline GSPO y estudiar el efecto de la compresión de CoT sobre un MoE grande.
- Despliegue en pipelines de evaluación continua: la decodificación especulativa MTP y los 667 tok/s de prefill declarados facilitan lotes de evaluación repetidos sobre el mismo modelo.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Conjunto | Metrica | Resultado | Respecto al base |
|---|---|---|---|
| frontier_20 | Tasa de acierto | 90,0% | +15,0 pp |
| frontier_20 | Latencia por tarea | 95,7 s | 3,16x más rápido (base: 302,0 s) |
| sec_audit_12 (OOD) | Tasa de acierto | 83,3% | +41,6 pp |
| sec_audit_12 (OOD) | Latencia por tarea | 109,2 s | 3,06x más rápido (base: 334,1 s) |
| hard_dev_16 (effort=off) | Tasa de acierto | 81,2% | +6,2 pp |
| blind_30 (held-out) | Tasa de acierto | 96,7% (29/30) | 22,8 s por tarea |
| Decodificación (omlx 0.8.5) | Throughput | 80,0 tok/s | +18,9% |
| Prefill (omlx 0.8.5) | Throughput | 667,0 tok/s | +7,4% |
| MTP | Aceptación especulativa | 82,0% | no disponible |
| Timeouts | Total en 5 suites | 0 | base: 25-33% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RSS estimada: 32,80 GiB en disco para el repo oQ4e-mtp; pico de RSS declarado de unos 20,08 GiB con PLE residente en Apple Silicon.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (el autor no detalla el mínimo de chip; con 20 GiB de pico, un Mac de 32 GB o más es el objetivo razonable). Para los pesos FP8 fusionados (~56 GiB) se requiere hardware con al menos 64 GB de memoria, como A100 80GB o H100.
- Cabe en GPU de consumo: no hay datos para GPUs NVIDIA de consumo en formato MLX; el formato MLX está pensado para Apple Silicon. El repo FP8 fusionado no cabe en una RTX 4090 de 24 GB.
- Opciones de despliegue: omlx >= 0.8.5 con transformers >= 5.25.1, xgrammar y tiktoken, y trust_remote_code habilitado con mtp_enabled. Para los pesos fusionados, vLLM u otros motores compatibles con FP8.
- Latencia y throughput: 80,0 tok/s de decodificación sostenida y 667,0 tok/s de prefill declarados en omlx 0.8.5; 22,8 s por tarea en blind_30.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-hermes-tune RL oQ4e-mtp) | 56,8B totales / 3,8B activos | 1M | Apache 2.0 | MLX safetensors oQ4e | RL puro, compresión de CoT, MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE / 3,8B activos | 1M | Apache 2.0 | safetensors, FP8 | Punto de partida; 25-33% de timeouts declarados en las suites del autor |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B MoE / 3,8B activos | 1M | Apache 2.0 | MLX safetensors oQ4e | Cuantización base sin ajuste RL |
| rdsm/inkling_hermes_tune-inkling-2-mini-rl-oQ4e-mlx | no disponible | no disponible | no disponible | MLX safetensors | Release hermana del mismo autor |

Los datos de rendimiento de los modelos comparables no están disponibles en la información proporcionada, salvo las cifras del base citadas por el autor.

## Limitaciones y advertencias

- El modelo fue diseñado, entrenado y evaluado de forma autónoma según el autor; no hay validación independiente de las cifras declaradas.
- La model card advierte explícitamente de que se evalúe en tareas propias antes de usarlo en producción y de que se revise la sección de tradeoffs del documento original.
- Requiere omlx >= 0.8.5, transformers >= 5.25.1, xgrammar y tiktoken, además de trust_remote_code habilitado; sin ese stack no funciona.
- El ajuste solo modifica 130 proyecciones; los sesgos y limitaciones del modelo base persisten en el resto de la red.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; el entrenamiento se centró en recompensas verificables de tareas, no en veracidad general.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos hay que usar los pesos FP8 fusionados o el adaptador LoRA.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El modelo está fechado en diciembre de 2026 y cuenta con 0 descargas y 0 likes en el momento de la consulta, por lo que la comunidad aún no lo ha validado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-oQ4e-mlx
- Pesos FP8 fusionados: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-merged
- Adaptador LoRA BF16: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-lora
- Modelo base Qwen4-35B-A3B FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Cuantización MLX base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Release hermana (Inkling 2 mini): https://huggingface.co/rdsm/inkling_hermes_tune-inkling-2-mini-rl-oQ4e-mlx
