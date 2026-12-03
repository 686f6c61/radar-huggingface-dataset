# rdsm/inkling_hermes_tune-inkling-2-mini-rl-merged

## Resumen

Inkling-2-Mini Hermes Agent Pure-RL Champion es un ajuste fino del modelo multimodal `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario `rdsm`. El modelo base es un transformer disperso (MoE) de tipo "looped" con 26.388.646.440 parametros totales y aproximadamente 3.400 millones de parametros activos, disenado originalmente para tareas de codigo y con capacidad de entrada imagen-texto. Este checkpoint fusiona de forma nativa una LoRA entrenada exclusivamente mediante aprendizaje por refuerzo (sin SFT ni jueces LLM) sobre las 120 proyecciones de atencion del modelo base, con el objetivo de mejorar el comportamiento del modelo como agente dentro del framework Hermes Agent de Nous Research.

El problema que aborda es concreto: el modelo base, al operar como agente, tiende a resolver las operaciones de ficheros mediante comandos de shell (cat, sed, grep, heredocs) en mas del 80% de los casos, inspecciona ficheros de forma secuencial y ocasionalmente genera argumentos de herramienta malformados. El ajuste RL ensena al modelo a usar las herramientas nativas estructuradas de Hermes (`read_file`, `search_files`, `patch`, `write_file`), a paralelizar llamadas independientes y a recuperarse de errores, reduciendo la latencia de ida y vuelta entre un 21% y un 50% y los tokens de salida entre un 25% y un 56% en las suites evaluadas.

La relevancia actual reside en su enfoque de entrenamiento completamente autonomo (diseno de entornos Docker, curriculum multi-etapa, modelado de recompensas y seleccion de checkpoint realizados por un enjambre de agentes) y en que el merge es verificable: las 1124/1124 tensores no pertenecientes a atencion son identicas bit a bit al modelo oficial, y el modulo Lightning MTP se preserva criptograficamente. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE "looped" (inkling2_loop) con encoder de vision y modulo Lightning MTP; 24 capas |
| Parametros totales | 26.388.646.440 |
| Parametros activos | ~3.400 millones (3.4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos nativos NVFP4/MXFP8 para expertos MoE, atencion en BF16; cuantizacion 8-bit (modelopt); soporta GGUF/llama.cpp, MLX, EXL2, AWQ, FP8 como cuantizacion posterior |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 20.2 GB; variantes GGUF/MLX/EXL2/AWQ/FP8 mencionadas como destino de cuantizacion |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE con 24 capas y un diseno "looped" (etiqueta `inkling2_loop`), con 26.4B parametros totales y 3.4B activos, que incluye un encoder de vision (pipeline image-text-to-text) y un modulo Lightning MTP (multi-token prediction) para decodificacion especulativa. Los expertos MoE se almacenan en formato nativo NVFP4/MXFP8 y la atencion en BF16. El ajuste se realizo mediante una LoRA PEFT (`r=32`, `alpha=64`, BF16) aplicada exclusivamente a las 120 proyecciones de atencion de las 24 capas (`q_proj.linear`, `k_proj.linear`, `v_proj.linear`, `o_proj.linear` y `o_proj.gate_proj`), lo que supone 17.498.112 parametros entrenables, el 0.066% del total y el 0.51% de los activos.

El entrenamiento uso un bucle de RL online multi-turno con Group Sequence Policy Optimization (GSPO), con recorte de importancia a nivel de secuencia (`eps_low=0.004`, `eps_high=0.006`), enmascaramiento estricto de la perdida en tokens de observacion de herramientas (gradientes solo en turnos del asistente), KL de referencia sin VRAM extra (`beta=0.001-0.0025` mediante `disable_adapter()`) y filtrado dinamico de desviacion cero. Las recompensas son cinco componentes verificables sin jueces LLM: ejecucion verificable de tests en Docker aislado con comprobaciones SHA-256 anti-manipulacion, disciplina de herramientas nativas de Hermes, validez de esquema y formato de argumentos, recuperacion de errores y pulido de eficiencia condicionado a pases limpios (etapa 4B). El merge se realizo en FP32 con redondeo IEEE-754 RNE a BF16 (`delta_frobenius_mean = 0.0813`, sin NaN/Inf) sobre las 120/120 tensores de atencion, dejando intactos los 1124/1124 tensores restantes (18.280.162.464 bytes) respecto al checkpoint oficial `fcd43a4241eb`.

## Capacidades

- Generacion de texto y razonamiento multi-turno en el contexto de agentes autonomos.
- Generacion y edicion de codigo, con enfasis en operaciones sobre repositorios (lectura, busqueda, parcheo y escritura de ficheros).
- Entrada imagen-texto: el modelo base incluye encoder de vision (pipeline `image-text-to-text`).
- Tool calling estructurado: uso preferente de las herramientas nativas de Hermes Agent (`read_file`, `search_files`, `patch`, `write_file`) y reserva del terminal para tests, builds, git y comandos que requieren shell.
- Llamadas a herramientas en paralelo: agrupa lecturas y busquedas independientes para reducir round-trips.
- Recuperacion de errores: reinicia tras fallos de tests o de herramientas sin bucles ni correcciones inventadas.
- Concesion de respuestas concisas en tareas resueltas (menos tokens de salida).
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Agente de codificacion autonomo en repositorios: integrado en un bucle tipo Hermes, el modelo lee, busca y parchea ficheros con herramientas estructuradas en lugar de encadenar comandos de shell, lo que facilita la auditoria y reduce el riesgo de efectos colaterales en el sistema de ficheros.
- Pipelines de CI/CD con correccion automatica: el modelo puede ejecutar tests en sandbox, interpretar fallos y proponer parches usando `patch` y `write_file`, con recuperacion limpia de errores documentada en el entrenamiento.
- Revision de codigo asistida: con llamadas paralelas a `search_files` y `read_file`, puede inspeccionar varios ficheros de forma simultanea y emitir hallazgos con menor latencia de ida y vuelta (reduccion del 21-50% segun el autor).
- Automatizacion de tareas sobre GitHub: el modelo fue evaluado en repositorios reales de GitHub, por lo que encaja en flujos de triage de issues, aplicacion de parches y ejecucion de builds.
- Servicio de inferencia de alto rendimiento: al ser un checkpoint fusionado sin overhead de PEFT/LoRA, puede servirse directamente en vLLM o SGLang, con soporte de hot-swapping de LoRA en menos de 1 segundo sobre una GPU de 96 GB.
- Despliegue en hardware de consumo y Apple Silicon: existe una variante MLX `oQ4e-mtp` de 15.71 GiB para Mac, y el modelo admite cuantizacion posterior a GGUF/llama.cpp, EXL2, AWQ y FP8 para entornos con menos VRAM.
- Entrada multimodal imagen-texto: al conservar el encoder de vision del modelo base, puede procesar capturas, diagramas o imagenes junto a texto en flujos de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta metricas relativas de eficiencia derivadas de su evaluacion interna (reduccion de latencia del 21-50% y de tokens de salida del 25-56%, y uso de herramientas nativas frente a shell en mas del 80% de operaciones de fichero en el modelo base), pero no se proporcionan puntuaciones absolutas en MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: el repo pesa 20.2 GB en su formato nativo (expertos NVFP4/MXFP8 y atencion BF16); la variante MLX cuantizada `oQ4e-mtp` ocupa 15.71 GiB. Para servir en BF16 completo se necesitaria aproximadamente 52-53 GB solo de pesos, mas overhead de KV cache.
- GPU recomendadas: el autor menciona entrenamiento y servicio sobre una unica GPU de 96 GB (clase H100/H200 o A100 80 GB con margen); para inferencia en el formato nativo, GPUs con 24-48 GB pueden ser suficientes segun la cuantizacion.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 3090/4090) usando cuantizaciones de 4-8 bits (GGUF, AWQ, EXL2, MLX oQ4e); en 16 GB requeriria cuantizaciones mas agresivas y posible offload.
- Opciones de despliegue: vLLM y SGLang (soporte nativo, con hot-swapping de LoRA en menos de 1 segundo), llama.cpp/GGUF, MLX en Apple Silicon, y cuantizacion con modelopt (8-bit), AWQ, EXL2 y FP8.
- Latencia y throughput: no disponibles de forma absoluta; el autor reporta mejoras relativas de latencia del 21-50% y de tokens de salida del 25-56% frente al modelo base en las suites evaluadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Inkling-2-Mini Hermes RL (este) | 26.4B / 3.4B | no disponible | Apache 2.0 | MoE multimodal ajustado con RL puro para agentes Hermes |
| thinkingmachines/Inkling-2-Mini (base) | 26.4B / 3.4B | no disponible | Apache 2.0 | MoE multimodal de codigo; tendencia a usar shell en agentes |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El ajuste solo modifica las capas de atencion (0.066% de los parametros); las capacidades de conocimiento y el encoder de vision son identicos al modelo base, con sus mismos sesgos y lagunas.
- El entrenamiento se centro en el framework Hermes Agent y en tareas de codigo sobre repositorios; el comportamiento fuera de ese entorno o en tareas generales no esta documentado.
- Riesgo de alucinacion: el autor menciona que el modelo base ocasionalmente inventaba correcciones ante fallos; aunque el RL penaliza ese comportamiento, no se garantiza su eliminacion total.
- Idiomas soportados no declarados: no hay evidencia de calidad multilingue mas alla de la del modelo base.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones o repositorios de gran tamano.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`; conviene verificar su model card original.
- El modelo tiene muy pocas descargas y likes (23 y 1 en el momento de la consulta) y procede de un autor individual; no ha pasado por una validacion independiente amplia.
- El formato nativo NVFP4/MXFP8 puede no ser compatible con todos los backends; para produccion conviene cuantizar o convertir segun el motor de inferencia.
- Las metricas de mejora (latencia, tokens) son autoinformadas por el autor y no se acompanan de benchmarks publicos reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rdsm/inkling_hermes_tune-inkling-2-mini-rl-merged
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador LoRA BF16: https://huggingface.co/rdsm/inkling_hermes_tune-inkling-2-mini-rl-lora
- Variante Apple Silicon MLX: https://huggingface.co/rdsm/inkling_hermes_tune-inkling-2-mini-rl-oQ4e-mlx
- Paper o blog del autor: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
