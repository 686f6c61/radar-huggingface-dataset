# Xall-AI/XaLLmi-LeM-9B-GGUF

## Resumen

XaLLmi LeM 9B es un ajuste fino de Qwen3.5-9B desarrollado por Xall AI, distribuido unicamente en formato GGUF y orientado a generacion de codigo en local. El modelo parte de los pesos de Qwen3.5-9B y se entrena mediante QLoRA seguido de ReST-EM y DPO en dos iteraciones (v1 y v2), con el objetivo declarado de maximizar la precision en tareas de codigo en modo sin razonamiento explicito (zero-think). Se publica bajo licencia Apache 2.0.

La propuesta diferencial es la combinacion de una ventana de contexto de 512K tokens obtenida mediante escalado YaRN 2x sobre los 256K nativos, con un unico archivo GGUF de 5,64 GB (5,03 bpw) que cabe en GPUs de consumo. El autor reporta 51-53 tokens por segundo en GPUs de 12 GB o mas y 15,7-16,8 t/s en configuracion auto-fit sobre 8 GB, con una verificacion de asignacion completa de cache KV sin OOM en una RTX 3070 Ti de 8 GB.

El modelo forma parte de una familia de cuatro variantes de Xall AI (LeM, HoM, IoN y CoM) que cubren desde 9B densos hasta MoE de 31,95 GB. Es relevante para desarrolladores que necesitan un modelo de codigo con contexto muy largo en hardware modesto, aunque su publicacion es muy reciente y no cuenta con validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B) |
| Parametros totales | 9B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512K tokens via YaRN 2x (256K nativos) |
| Tipos de cuantizacion | Q4_K_M (unica publicada): Q4_K 3,77 GB + Q6_K 1,84 GB + normas BF16/F32, 0% tensores de 1-2 bits |
| Idiomas soportados | Ingles y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`xallmi-lem-Q4_K_M.gguf`, 5,64 GB, 5,03 bpw) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3.5-9B. Sobre esa base, Xall AI aplica un ajuste QLoRA y posteriormente dos rondas de preferencia (ReST-EM y DPO v1+v2). Segun la model card, los pesos de la version publica incorporan una alineacion de seguridad especifica para ingles y ruso (DPO + NLL) fusionada en BF16 antes de la cuantizacion. No se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni los hiperparametros del ajuste.

La innovacion tecnica mas destacable es la extension de contexto: se usa escalado YaRN con factor 2 sobre los 256K nativos para alcanzar 512K, con parametros de inferencia documentados (`--rope-scaling yarn --rope-scale 2 --yarn-orig-ctx 262144`). La cuantizacion es una mezcla calibrada por imatrix de dominio: tensores Q4_K para la mayor parte del modelo, Q6_K para capas sensibles y normas en BF16/F32, sin tensores de 1-2 bits. El autor menciona tambien un modo "MegaThink" y un modo zero-think, es decir, generacion con y sin etiquetas think.

## Capacidades

- Generacion de codigo: el foco principal del modelo, con modos con y sin razonamiento explicito.
- Razonamiento en modo thinking ("MegaThink") y modo zero-think para respuestas rapidas.
- Contexto largo de hasta 512K tokens mediante YaRN, util para repositorios completos o documentacion extensa.
- Capacidades multilingues limitadas a ingles y ruso.
- Tareas de ingenieria y administracion de sistemas: la model card cita un "48Q Engineering Suite" con preguntas de ingenieria y sysadmin.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Asistencia de codigo en local: el modelo puede generar y completar funciones en un IDE o CLI sin conexion, con 92,07% en HumanEval+ en modo MegaThink y 79,88% en zero-think, lo que permite elegir entre precision y latencia.
- Revision de repositorios completos: con 512K tokens de contexto se puede cargar un arbol de codigo extenso o documentacion tecnica completa y pedir analisis cruzados sin trocear el material.
- Automatizacion de tareas de sysadmin: la suite de ingenieria de 48 preguntas sugiere uso en diagnosticos de configuracion, scripts de despliegue y resolucion de incidencias descritas en lenguaje natural.
- Despliegue en portatiles con GPU de 8 GB: la configuracion auto-fit permite ejecutar el modelo con contexto completo en hardware de consumo, adecuado para entornos de desarrollo sin servidor dedicado.
- Generacion de tests y documentacion: el modo zero-think a 72,2 t/s es apropiado para tareas repetitivas de generacion de tests unitarios o docstrings dentro de pipelines.
- Traduccion tecnica EN-RU: el ajuste incluye alineacion especifica en ingles y ruso, util para documentacion de codigo o soporte tecnico bilingue.
- Prototipado de asistentes de codigo con Ollama: el comando `ollama run hf.co/Xall-AI/XaLLmi-LeM-9B-GGUF:Q4_K_M` permite tener un asistente operativo en minutos.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado |
|---|---|
| HumanEval (base) | 92,07% (MegaThink) |
| HumanEval+ | 86,59% (MegaThink) |
| HumanEval zero-think | 79,88% (72,2 t/s) |
| 48Q Engineering Suite | 41/48 (85,4%): 20/24 en modo checked, 12/24 en modo fast 0-think |
| Seguridad (thinking) | 32/32 (100%) segun el autor |
| Seguridad (0-think) | 31/32 segun el autor |
| Utilidad en tareas benignas | 12/12 (100%) segun el autor |

No se han publicado resultados de benchmarks independientes en la informacion disponible; todas las cifras proceden de la model card del autor.

## Requisitos de hardware

- VRAM estimada: 5,64 GB para los pesos en Q4_K_M; con cache KV completa a 512K el autor reporta un consumo de 6.820 MiB en configuracion auto-fit sobre 8 GB.
- GPU de 12 GB o mas: inferencia 100% en GPU, 51-53 t/s.
- GPU de 8 GB (p. ej. RTX 3070 Ti): modo auto-fit verificado sin OOM, 15,7-16,8 t/s, con parte del modelo o del cache en RAM del sistema (host de 32 GB en la prueba).
- GPU recomendadas: RTX 4090, A100, H100 para maxima velocidad; RTX 3070 Ti o similar de 8 GB para uso local.
- Cabe en GPU de consumo: si, desde 8 GB con auto-fit y desde 12 GB con carga completa.
- Opciones de despliegue: Ollama (`ollama run hf.co/Xall-AI/XaLLmi-LeM-9B-GGUF:Q4_K_M`) y llama.cpp (`llama-server` con flags YaRN documentados). Otros motores como vLLM o TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: 72,2 t/s en modo zero-think segun el autor; 51-53 t/s con GPU completa de 12 GB o mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| XaLLmi LeM 9B | 9B denso | 512K (YaRN) | GGUF, 5,64 GB | Apache 2.0 | HumanEval+ 86,59% (MegaThink) |
| XaLLmi HoM 9B (Xall AI) | 9B denso | 256K | GGUF, 4,38 GB | Apache 2.0 | Variante compacta, 54-60 t/s en portatiles de 6-8 GB |
| XaLLbi IoN (Xall AI) | MoE | 1M nativo | GGUF, 31,95 GB | Apache 2.0 | Variante MoE de arquitectura profunda |
| Qwen3.5-9B (modelo base) | 9B denso | 256K nativos | safetensors/GGUF | Apache 2.0 | Base sin ajuste de codigo ni alineacion EN/RU |

No se dispone de comparaciones con modelos de otros autores (por ejemplo, variantes de codigo de la misma familia de tamano) en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo ingles y ruso; no hay soporte declarado de castellano ni de otros idiomas.
- Contexto: el autor advierte que la recuperacion de aguja en 512K-1M requiere benchmarks dedicados de recall de cientos de miles de tokens; la telemetria solo verifica asignacion de cache KV y generacion sin OOM, no calidad de retrieval en contexto extremo.
- Validacion externa: no hay resultados de benchmarks independientes; todas las metricas son del autor y el modelo tiene 0 descargas y 1 like en el momento de la ficha.
- Alineacion de seguridad: las cifras de seguridad (32/32, 31/32) son autoevaluadas y se refieren a un conjunto de prueba no detallado.
- Alucinacion: riesgo estandar en modelos de 9B, sin datos especificos de tasa de alucinacion.
- Cuantizacion unica: solo se publica Q4_K_M; no hay variantes Q8, Q5 o BF16 completas en el repositorio.
- Tool calling y agentes: no documentados, por lo que no deben asumirse en produccion sin verificacion.
- Licencia: Apache 2.0 permite uso comercial, pero debe revisarse `NOTICE.md` para la procedencia y las modificaciones respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xall-AI/XaLLmi-LeM-9B-GGUF
- Variante compacta HoM 9B: https://huggingface.co/Xall-AI/XaLLmi-HoM-9B-GGUF
- Variante MoE IoN: https://huggingface.co/Xall-AI/XaLLbi-IoN-GGUF
- Variante MoE compacta CoM: https://huggingface.co/Xall-AI/XaLLbi-CoM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
