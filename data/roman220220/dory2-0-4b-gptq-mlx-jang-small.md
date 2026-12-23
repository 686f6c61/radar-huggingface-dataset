# roman220220/Dory2.0-4B-gptq-mlx-jang-small

## Resumen

Dory2.0-4B-gptq-mlx-jang-small es una conversion cuantizada a formato MLX del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario roman220220 (IPSupport LLC). Se trata de la variante "small" de dos builds MLX del modelo base, pensada para entornos con memoria muy ajustada en Apple Silicon, con un tamano de repositorio de 3,4 GB.

El modelo base es un modelo "looped": un bloque compartido de 24 capas se ejecuta entre una y cuatro veces por token, de modo que mas loops producen mejores respuestas y razonamiento mas corto usando los mismos pesos. Esta build aplica GPTQ con precision mixta (8 bits en atencion, 6 en capas delta y 4 en el MLP) y requiere un fork especifico de mlx-lm para cargarse.

Su relevancia es practica: permite ejecutar un modelo de 4B parametros de NVIDIA en Macs con poca memoria, con una perdida medida de perplejidad de en torno al 1 % respecto al BF16 original, y con soporte de tool calling y razonamiento extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped (bloque compartido de 24 capas, 1 a 4 loops por token) |
| Parametros totales | 4B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE; el bloque compartido se reutiliza) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ mixto: 8 bits atencion, 6 bits capas delta, 4 bits MLP, grupo 64; embeddings y head 8 bits; loop conditioning, state update y gates en BF16 |
| Idiomas soportados | en |
| Licencia | OpenMDW 1.1 (other) |
| Formato de pesos | MLX safetensors (repo de 3,4 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura looped: un unico bloque de 24 capas se aplica de forma recurrente entre 1 y 4 veces por token, con mecanismos de loop conditioning, state update y delta rule. El numero de loops es configurable en inferencia (`--recurrent-loops`, por defecto 4; NVIDIA recomienda empezar con 2 y usar 4 para tareas agenticas). Existe tambien una opcion `--recurrent-kv-cache last_loop` que mantiene una sola cache de atencion para todos los loops.

Esta build concreta es una conversion cuantizada realizada por IPSupport LLC, no un entrenamiento. El proceso de cuantizacion uso GPTQ con estadisticas agregadas de todos los loops (runs con 4 y con 2 loops), redondeo de escalas y sesgos a BF16 antes de elegir los codigos, y calibracion con 128 x 512 tokens (mitad wikitext-2 train, mitad codigo Python). El port MLX se valido contra la rama llama.cpp de NVIDIA sobre los pesos BF16, con KL de 0,00003 a 0,00005 en fp32. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento extendido: el modelo razona antes de responder, a menudo entre 1.000 y 3.000 tokens incluso en preguntas simples.
- Tool calling / function calling: la model card reporta una llamada a herramienta correcta en una prueba de humo.
- Aritmetica basica: resolvio un prompt aritmetico pequeno en la prueba de humo.
- Razonamiento multi-paso ajustable mediante el numero de loops (2 por defecto sugerido, 4 para trabajo agentico).
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- Sin capacidades de vision ni audio declaradas.

## Casos de uso

- Asistente local en macOS con memoria limitada: la build ocupa 3,4 GB y se sirve con `mlx_lm.server`, adecuada para Macs con 8-16 GB de RAM unificada que no pueden cargar el BF16.
- Agentes con tool calling en local: con 4 loops y el modo de razonamiento extendido, puede encadenar llamadas a herramientas en flujos agenticos pequenos, como consultas a APIs locales o ejecucion de comandos.
- Automatizacion de tareas de codigo en Python: el modelo fue calibrado en parte con codigo Python y la model card reporta PPL de 4,6 en codigo con 4 loops, lo que lo hace util para autocompletado y generacion de scripts.
- Prototipado de pipelines de IA en Apple Silicon: permite validar prompts, temperaturas y limites de tokens antes de migrar a despliegues mayores en GPU.
- Servidor OpenAI-compatible local: LLMTray expone una API compatible con OpenAI para integrar el modelo en herramientas existentes de chat o codigo.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de GPTQ mixto frente al BF16 en tareas de perplejidad y KL.

## Benchmarks y rendimiento

Datos medidos por el autor contra el modelo BF16 en el mismo codigo MLX (20 x 512 tokens de wikitext-2 test y de biblioteca estandar de Python):

| Loops | Dominio | PPL BF16 | PPL esta build | KL | Mismo token top |
|---|---|---|---|---|---|
| 4 | wikitext | 8,528 | 8,622 (+1,1 %) | 0,0232 | 92,5 % |
| 4 | codigo | 4,615 | 4,648 (+0,7 %) | 0,0253 | 94,6 % |
| 2 | wikitext | 8,818 | 8,905 (+1,0 %) | 0,0245 | 92,1 % |
| 2 | codigo | 4,727 | 4,756 (+0,6 %) | 0,0265 | 94,2 % |

Validacion del port MLX frente a la rama llama.cpp de NVIDIA sobre BF16: KL de 0,00003 a 0,00005 en fp32. La velocidad en Mac no esta medida. Las puntuaciones de benchmarks de NVIDIA corresponden al BF16, no a esta cuantizacion.

## Requisitos de hardware

- VRAM/RAM: 3,4 GB de pesos; con cache KV y overhead de runtime, se recomienda al menos 6-8 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el backend MLX; no esta pensado para GPUs NVIDIA.
- Cabe en consumer hardware: si, en Macs con 8 GB o mas de RAM unificada.
- Despliegue: `mlx_lm.server` desde el fork `ipsupport-llc/mlx-lm` (PR #79), o LLMTray con una actualizacion posterior de su runtime. El mlx-lm publicado y LLMTray actual no cargan Dory 2.0.
- Latencia y throughput: no medidos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Dory2.0-4B-gptq-mlx-jang-small (este) | 4B | no disponible | MLX safetensors (3,4 GB) | OpenMDW 1.1 | GPTQ mixto, perdida ~1 % PPL |
| Dory2.0-4B-gptq-mlx-jang | 4B | no disponible | MLX safetensors (~4,1 GB) | OpenMDW 1.1 | Misma familia, sin perdida medible |
| Dory2.0-4B-GGUF-jang-imatrix | 4B | no disponible | GGUF | OpenMDW 1.1 | Para llama.cpp y Ollama |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | no disponible | BF16 | OpenMDW 1.1 | Modelo base de referencia |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo genera razonamiento largo (1.000-3.000 tokens) que consume presupuesto de contexto y puede aumentar latencia.
- Requiere un fork no oficial de mlx-lm (PR #79) o una version futura de LLMTray; el ecosistema estandar no lo carga todavia.
- La cuantizacion introduce una perdida de perplejidad de en torno al 1 % y KL de ~0,02-0,03 frente al BF16.
- Licencia OpenMDW 1.1 con clausula "as is" y sin garantias; el autor de la conversion no es responsable del comportamiento del modelo. Revisar los terminos del modelo base para uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse de los pesos.
- La velocidad real en Mac no esta medida; las pruebas de tool calling y aritmetica son solo pruebas de humo.
- El contexto maximo no esta documentado; el razonamiento extenso puede agotar el limite de tokens si no se configura adecuadamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/Dory2.0-4B-gptq-mlx-jang-small
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build MLX grande: https://huggingface.co/roman220220/Dory2.0-4B-gptq-mlx-jang
- Build GGUF: https://huggingface.co/roman220220/Dory2.0-4B-GGUF-jang-imatrix
- Fork mlx-lm (PR #79): https://github.com/ipsupport-llc/mlx-lm/pull/79
- LLMTray: https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
