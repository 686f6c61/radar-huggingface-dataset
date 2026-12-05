# vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V2-BF16

## Resumen

Qwen3.8-Flash-Next Orenda SWE-Gen Agent RL 013 V2 (BF16) es un checkpoint de ajuste fino por aprendizaje por refuerzo (RL) sobre el modelo base Qwen/Qwen3.8-Flash-Next, desarrollado por el usuario vosldtgbj dentro del experimento Orenda (`exp_013_qwen38_swe_gen`). El objetivo del entrenamiento es especializar al modelo en tareas de ingenieria de software agéntica: resolver problemas de programacion en repositorios reales mediante agentes que ejecutan comandos, editan ficheros y verifican resultados en entornos aislados.

Se trata de la politica V2 de una ejecucion RL sincrona y colocada, exportada en safetensors con pesos BF16 completos (180.000 millones de parametros, 360 GB de repositorio). El modelo conserva la arquitectura `qwen4_exp` del checkpoint upstream y anade capacidades reforzadas de razonamiento multi-paso orientado a parcheo de codigo y validacion automatica.

Es relevante ahora porque documenta un flujo de RL agéntico de codigo abierto sobre un modelo grande, con detalles poco habituales de procedencia (recompensas por verificador binario, replays de rollout, congelacion selectiva de componentes). No obstante, es un checkpoint de investigacion temprano: solo 2 actualizaciones AdamW y sin evaluacion independiente de benchmarks publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_exp` (transformer con MoE; inferido del checkpoint upstream y del entrenamiento del router MoE) |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (usado en rollouts; contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible en el export (solo BF16 publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen4_exp` del checkpoint upstream Qwen/Qwen3.8-Flash-Next, fijado al commit `812d96e10a0dd82b69d749e68693698cf6c36daa`. La model card menciona componentes propios de esta familia: un tronco de texto, un router MoE, una tabla de lookup n-gram PLE, indexadores QSA, pesos de vision y un componente de prediccion multi-token. Durante el RL se entrenaron el tronco de texto y el router MoE, mientras que la tabla PLE, los indexadores QSA, los pesos de vision y la prediccion multi-token permanecieron congelados.

El entrenamiento fue un RL sincrono y colocado ejecutado con Miles y SGLang para generar rollouts, y Miles y Megatron para actualizar el modelo BF16 en 48 GPU NVIDIA H200. Se uso un objetivo estilo "MiMo-V2.6 Equation 1" con recompensas centradas por tarea, ratios de importancia por token y Rollout Routing Replay. Hiperparametros: AdamW con learning rate 1e-6 sin warmup, betas (0.9, 0.98), epsilon 1e-8, weight decay 0.1 y clipping de gradiente 1.0. Los rollouts usaron presupuesto de pensamiento `xhigh`, contexto de 262.144 tokens, temperatura 1.0, top-p 0.95 y top-k 20. El checkpoint V2 refleja solo 2 actualizaciones AdamW: la ultima con 32 trayectorias de 2 grupos de tareas, y las 2 primeras con 80 trayectorias en total. Las tareas proceden de cinco datasets de Harbor Hub (`swe-gen-js`, `swe-gen-rust`, `swe-gen-go`, `swe-gen-java`, `swe-gen-cpp`), con 4.991 tareas elegibles congeladas; en esta actualizacion solo contribuyeron grupos de C++ (2 grupos) y, acumulado hasta V2, de Go (3 grupos).

## Capacidades

- Generacion de codigo y parcheo de repositorios en tareas de ingenieria de software (SWE), con verificacion automatica de resultados.
- Razonamiento multi-paso y uso de agentes: los rollouts se ejecutaron con Mini-SWE-Agent v2, OpenCode, Claude Code y Codex en entornos aislados, lo que implica soporte de tool calling y ejecucion de comandos.
- Modo de pensamiento extendido (`xhigh` thinking budget) para cadenas de razonamiento largas.
- Capacidad multimodal image-text-to-text heredada del modelo base (pesos de vision presentes, aunque congelados durante el RL).
- Capacidades multilingues limitadas al ingles segun la model card.
- No hay evidencia publicada de rendimiento en matematicas, vision o tareas generales fuera del dominio SWE tras el RL.

## Casos de uso

- Reparacion automatica de bugs en repositorios: el modelo puede recibir un issue, explorar el codigo, aplicar un parche y validarlo contra tests, aprovechando el entrenamiento RL sobre verificadores binarios de SWE.
- Generacion de parches en C++ y Go: los grupos de tareas que contribuyeron al checkpoint pertenecen a estos lenguajes, por lo que son los escenarios con mayor alineacion con el entrenamiento.
- Agentes de CI/CD: integrado como policy de un agente que ejecuta comandos y tests en un sandbox, puede automatizar la resolucion de fallos de build o de tests rotos.
- Migracion y refactorizacion asistida: con contexto de 262.144 tokens puede manejar ficheros y repositorios de gran tamano en una sola ventana.
- Evaluacion de agentes de codigo: util como baseline de investigacion para comparar estrategias de RL agéntico frente al modelo base Qwen3.8-Flash-Next.
- Asistente de desarrollo con tool calling: puede encadenar llamadas a herramientas (lectura de ficheros, ejecucion de shell, parsers) dentro de pipelines de agentes tipo OpenCode o Claude Code.
- No recomendado para atencion al cliente ni tareas generales en produccion: el ajuste esta orientado a SWE y no hay evaluacion independiente publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion independiente de benchmarks aun no se habia realizado en este checkpoint, y que los recuentos de verificador (20 trayectorias aprobadas y 12 fallidas en la ultima actualizacion) describen datos de entrenamiento, no rendimiento de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 360 GB solo para pesos, mas KV cache; requiere multiples GPU de 80 GB (por ejemplo, 5 o mas H200/A100 80 GB) o configuraciones equivalentes.
- GPU recomendadas: NVIDIA H200 o H100 para BF16; el entrenamiento se realizo en 48 H200.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en BF16; requeriria cuantizacion, no publicada en este repositorio.
- Opciones de despliegue: SGLang (usado en el entrenamiento con 12 motores de inferencia) y runtimes que soporten la arquitectura `qwen4_exp`; transformers como libreria declarada. vLLM, llama.cpp u Ollama no estan confirmados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next Orenda SWE-Gen Agent RL 013 V2 | 180.000 M | 262.144 | RL agéntico SWE | qwen-community-1.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | Modelo generalista | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V1-BF16 | 180.000 M | 262.144 | RL agéntico SWE (version previa) | qwen-community-1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion muy temprano: solo 2 actualizaciones AdamW y 80 trayectorias totales, lo que limita la magnitud del ajuste.
- Sin evaluacion independiente de benchmarks: no hay evidencia publicada de mejora frente al modelo base.
- Entrenamiento concentrado en C++ y Go; el resto de lenguajes (JS, Rust, Java) no contribuyeron a este checkpoint.
- Solo ingles declarado; el uso en castellano no esta validado.
- Riesgo de alucinacion y de parches incorrectos: los verificadores binarios no garantizan correccion general.
- Licencia Qwen Community License 1.0: revisar condiciones para uso comercial y obligaciones de atribucion antes de desplegar.
- Requiere runtime compatible con `qwen4_exp`; no hay pesos cuantizados publicados, lo que encarece el despliegue.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad.
- Componentes congelados (vision, PLE, QSA, multi-token prediction) no fueron adaptados al dominio SWE.

## Enlaces

- Hugging Face: https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V2-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next (commit `812d96e10a0dd82b69d749e68693698cf6c36daa`)
- Checkpoint padre V1: https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V1-BF16
- Licencia: LICENSE incluida en el repositorio (Qwen Community License 1.0)
- Procedencia de entrenamiento: `training_provenance.json` en el repositorio
- Checksums: `SHA256SUMS` en el repositorio
