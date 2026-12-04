# netprojects/SenseNova-Loop-9B-Preview-MLX-8bit

## Resumen

SenseNova-Loop-9B-Preview-MLX-8bit es una conversion a formato MLX de 8 bits del modelo SenseNova-Loop-9B-Preview, desarrollado originalmente por SenseNova (SenseTime). El modelo base es un transformer de 8.956.947.840 parametros construido sobre la arquitectura Qwen3.5, al que se le anaden dos innovaciones: ejecucion en bucle (looped execution) de las capas intermedias y un mecanismo de dos flujos residuales denominado mHC (multi-head communication). Esta version concreta la publica NetProjects (Internet Projects Ltd), un tercero no afiliado a SenseTime, y esta pensada para ejecutarse en Apple Silicon mediante la libreria mlx-lm.

La relevancia de esta ficha radica en que el modelo base introduce una profundidad efectiva mayor sin incrementar el numero de parametros: las capas 4 a 27 se ejecutan dos veces con pesos compartidos, lo que resulta en 56 pasadas de capa por token en lugar de las 32 de un transformer convencional de 9B. Esto lo convierte en un caso interesante para estudiar el equilibrio entre profundidad computacional y coste de inferencia en hardware de consumo.

Esta build concreta (8 bits, grupo de 64, afin) ocupa 9,6 GB de pesos y mantiene una alta fidelidad respecto a los pesos originales en bf16: un 97,6% de coincidencia en el token mas probable y una divergencia KL de 0,0011 en el ultimo token. Es una conversion de solo texto; la entrada de imagenes no forma parte de esta build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con ejecucion en bucle (looped transformer) y mHC de dos flujos |
| Parametros totales | 8.956.947.840 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (afin, group size 64); existen builds de 6 bits, 4 bits y bf16 del mismo modelo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso derivado de Qwen3.5 con dos modificaciones estructurales. La primera es la ejecucion en bucle: las capas 0 a 3 se ejecutan una vez, las capas 4 a 27 se ejecutan dos veces compartiendo pesos, y las capas 28 a 31 se ejecutan una vez, totalizando 56 pasadas de capa por token. Cada pasada dispone de su propia ranura de cache: KV cache para la atencion completa y estado convolucional y recurrente para Gated DeltaNet. La segunda es el mecanismo mHC de dos flujos en las capas 4 a 27: el estado oculto se divide en dos flujos residuales enrutados por pequenos routers en float32 (compuertas pre y post, y una matriz de mezcla 2x2 de Sinkhorn con 20 iteraciones). Los 96 tensores de router permanecen en float32 y no se cuantizan.

El codigo del modelo es `sensenova_loop.py`, incluido en el repositorio y cargado por mlx-lm mediante `trust_remote_code=True`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card menciona que existe un modo thinking activable mediante `enable_thinking=True`, lo que sugiere un entrenamiento orientado a razonamiento, pero no se detallan los detalles.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento con modo thinking activable (`enable_thinking=True`); las etiquetas think se gestionan a traves de la plantilla de chat.
- Razonamiento matematico basico, evidenciado por los resultados en GSM8K.
- Resolucion de preguntas de opcion multiple tipo ARC-Challenge.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision: no incluidas en esta build (la version final SenseNova-Loop-9B si incorpora entrada de imagen).
- Decodificacion especulativa MTP: no incluida en esta build Preview (la version final la incorpora con una mejora de velocidad de aproximadamente 1,7x).

## Casos de uso

- Razonamiento matematico asistido en entornos educativos: el modelo obtiene un 94,0% en las primeras 50 preguntas de GSM8K con thinking desactivado y decodificacion greedy, lo que lo hace adecuado para resolver problemas aritmeticos de varios pasos en un asistente de estudio local en Mac.
- Prototipado de agentes conversacionales en Apple Silicon: al ejecutarse con mlx-lm y `mlx_lm.server`, permite levantar un endpoint local de generacion de texto en un MacBook Pro M5 Max sin depender de GPU dedicada ni de servicios en la nube.
- Evaluacion de arquitecturas de investigacion: su naturaleza de looped transformer con mHC lo convierte en un sujeto de estudio para experimentos sobre profundidad efectiva, comparticion de pesos y estabilidad del entrenamiento en modelos de 9B.
- Generacion de texto offline y privada: al ser una build local de 9,6 GB, encaja en flujos donde los datos no pueden salir del dispositivo, como borradores internos o documentacion sensible.
- Respuesta a preguntas de opcion multiple y clasificacion por verosimilitud: el harness de evaluacion usado (log-likelihood sobre las cuatro opciones en ARC-Challenge) demuestra que el modelo puede emplearse para tareas de seleccion y scoring, no solo generacion libre.
- Base para fine-tuning o experimentacion con cuantizacion: al estar bajo Apache 2.0 y en formato MLX, sirve como punto de partida para estudiar el impacto de la cuantizacion (8, 6 y 4 bits) en la fidelidad de un modelo con estado recurrente y routers en float32.
- Despliegue en portatiles de gama alta: con 9,6 GB de pesos y aproximadamente 18 tokens/s en un M5 Max de 128 GB, es viable para asistentes interactivos de baja concurrencia en un unico equipo.

## Benchmarks y rendimiento

Fidelidad respecto a los pesos originales en bf16 (codigo PyTorch de SenseNova, Transformers 5.18), sobre 16 prompts y todas las posiciones:

| Metrica | 8-bit | 6-bit | 4-bit |
|---|---|---|---|
| Mismo token top que la referencia | 97,6% | 97,2% | 89,2% |
| Divergencia KL en el ultimo token | 0,0011 | 0,0037 | 0,064 |
| Tamano | 9,6 GB | 7,3 GB | 5,1 GB |

Benchmark publico corto (mismo harness para todas las builds; primeras 300 preguntas de test de ARC-Challenge con log-likelihood sobre las 4 opciones; primeras 50 preguntas de test de GSM8K, plantilla de chat, thinking desactivado, greedy):

| Metrica | bf16 | 8-bit | 6-bit | 4-bit |
|---|---|---|---|---|
| ARC-Challenge acc / acc_norm | 48,7 / 51,0 | 48,7 / 50,3 | 47,7 / 49,0 | 45,7 / 45,0 |
| GSM8K (50 preguntas) | – | 94,0 | 88,0 | 92,0 |

Nota: en GSM8K sobre 50 preguntas, cada pregunta mueve 2 puntos porcentuales, por lo que las diferencias entre builds deben interpretarse con cautela. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 9,6 GB para esta build de 8 bits; 7,3 GB para 6 bits; 5,1 GB para 4 bits; el bf16 no se especifica pero seria aproximadamente el doble del 8 bits.
- Hardware de referencia: MacBook Pro con chip M5 Max y 128 GB de memoria unificada, donde se midieron aproximadamente 18 tokens/s en decodificacion (ejecucion corta).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; se requieren al menos 16 GB de memoria unificada para la build de 8 bits con margen razonable, y menos para las builds de 6 y 4 bits.
- GPUs NVIDIA (A100, H100, RTX 4090): no soportadas por esta build, que es especifica de MLX y Apple Silicon. Para esas GPUs habria que usar los pesos originales en PyTorch/Transformers.
- Opciones de despliegue: mlx-lm 0.32 o superior con Python 3.11 o superior; servidor mediante `mlx_lm.server --model ... --trust-remote-code`. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: aproximadamente 18 tokens/s en M5 Max. El bucle duplica el trabajo de las 24 capas intermedias, por lo que es mas lento que un modelo denso de 9B convencional; ese es el coste de la profundidad adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/hardware | Notas |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-Preview-MLX-8bit (este) | 8,96B | no disponible | Apache 2.0 | MLX, Apple Silicon | 56 pasadas de capa por token, mHC, 9,6 GB |
| SenseNova-Loop-9B-MLX-8bit (version final) | no disponible | no disponible | Apache 2.0 | MLX, Apple Silicon | Incorpora entrada de imagen y decodificacion MTP, aproximadamente 1,7x mas rapido |
| SenseNova-Loop-9B-Preview-MLX-6bit / 4bit | 8,96B | no disponible | Apache 2.0 | MLX, Apple Silicon | Misma arquitectura, 7,3 GB y 5,1 GB respectivamente |
| Modelo denso de 9B convencional (referencia generica) | ~9B | no disponible | variable | variable | Sin bucle ni mHC; mas rapido por token pero menor profundidad efectiva |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una build Preview y ha sido reemplazada por SenseNova-Loop-9B-MLX-8bit, la version final; esta build se mantiene en linea solo para configuraciones existentes.
- Solo texto: no admite entrada de imagenes, a diferencia de la version final del modelo.
- No incluye decodificacion especulativa MTP, por lo que es aproximadamente 1,7x mas lenta que la version final.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio; conviene auditar `sensenova_loop.py` antes de usarlo en produccion.
- Requiere Python 3.11 o superior y mlx-lm 0.32 o superior; el Python 3.9 del sistema en macOS solo obtiene una version antigua de mlx-lm que no puede cargar el modelo.
- Exclusiva de Apple Silicon; no es portable a GPUs NVIDIA ni a otros runtimes sin reconversion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido facticamente incorrecto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en conversaciones de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero al ser una conversion de terceros conviene verificar la licencia del modelo base original.
- NetProjects no esta afiliado a SenseTime ni a SenseNova; los resultados de fidelidad y rendimiento son mediciones del conversor, no del autor original.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/netprojects/SenseNova-Loop-9B-Preview-MLX-8bit
- Modelo base original: https://huggingface.co/sensenova/SenseNova-Loop-9B-Preview
- Version final del modelo: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Build final MLX 8-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-8bit
- Build final MLX 6-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-6bit
- Build final MLX 4-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-4bit
- Build final MLX bf16: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-bf16
- Build Preview MLX 6-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-Preview-MLX-6bit
- Build Preview MLX 4-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-Preview-MLX-4bit
- Repositorio de codigo, conversor y scripts de paridad: https://github.com/internet-projects/sensenova-loop-mlx
- Modelo SenseNova 6.8 Code2Video MLX: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-6bit
- Coleccion de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Todos los modelos de NetProjects: https://huggingface.co/netprojects
- Sitio de NetProjects: https://netprojects.com
