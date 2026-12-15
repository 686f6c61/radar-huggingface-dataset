# ontovira/Gewu-W

## Resumen

Gewu-W (Gewu-Weierstrass) es un modelo especializado en matematicas desarrollado por OntoVira Team, orientado a la refutacion de conjeturas matematicas y la construccion de contraejemplos explicitos. El nombre rinde homenaje a Karl Weierstrass y a su funcion continua en todo punto pero no diferenciable en ningun punto, uno de los contraejemplos mas celebres de la historia de las matematicas. El modelo se obtiene mediante post-entrenamiento a partir de DeepSeek-V4.1-Flash-1017, un modelo base con ventana de contexto de 1M de tokens.

El entrenamiento se basa en trayectorias de investigacion matematica de frontera recogidas bajo el arnes Codex, capturando el ciclo completo de investigacion: revision de literatura, reduccion de proposiciones, construccion de contraejemplos candidatos y verificacion programatica mediante ejecucion de comandos en terminal. El modelo mantiene la ventana de contexto larga del modelo base y generaliza a matematicas de competicion de elite y a computacion cientifica sin solapamiento de problemas con los datos de entrenamiento.

La relevancia actual reside en su enfoque especifico hacia una tarea de razonamiento matematico de alta dificultad poco cubierta por modelos generalistas, con mejoras sustanciales en el benchmark Gewu Conjecture Bench y un formato de pesos fp8 que facilita el despliegue con SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (transformer, segun tag del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | fp8 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Gewu-W hereda la arquitectura deepseek_v41 del modelo base DeepSeek-V4.1-Flash-1017, con una ventana de contexto de 1M de tokens. El post-entrenamiento se realizo sobre trayectorias de investigacion matematica de frontera recogidas bajo el arnes Codex, que incluyen ciclos de horizonte largo con revision de literatura, reduccion de proposiciones, construccion de contraejemplos candidatos y verificacion programatica mediante herramientas de terminal (por ejemplo, verificacion de identidades algebraicas con SymPy). No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

Como innovacion tecnica destacable, el modelo exhibe computo adaptativo: en conjeturas dificiles muestra mayor esfuerzo exploratorio y de verificacion (segun la model card, +18,2% de comandos de terminal y +26,2% de llamadas de busqueda), mientras que en conjeturas de dificultad media converge un 55,7% mas rapido. El despliegue recomendado es con SGLang en una version que soporte `deepseek_v41` (por ejemplo, `lmsysorg/sglang:v0.5.21-cu130` o posterior), con `--tp-size 8`, parser de razonamiento y parser de tool calling automaticos.

## Capacidades

- Razonamiento matematico de investigacion: refutacion de conjeturas y construccion de contraejemplos explicitos que satisfacen todas las hipotesis.
- Generacion de demostraciones rigurosas de refutacion junto con scripts de verificacion.
- Razonamiento agente de multiples pasos en el arnes Codex, con ejecucion de comandos en terminal.
- Tool calling y function calling (soportado via parser automatico en SGLang).
- Comprension de contexto largo: 1M de tokens, con rendimiento en LongBench v2 de 69,53%.
- Matematicas de competicion de elite (MathArena APEX 2025) y computacion cientifica (SciCode-Verified).
- Modo de razonamiento configurable mediante `reasoning_effort` (recomendado `max`).
- Capacidades multilingues limitadas al ingles (unico idioma declarado).

## Casos de uso

- Refutacion automatica de conjeturas en investigacion matematica: el modelo puede recibir una conjetura formalizada, explorar reducciones y construir un contraejemplo explicito con script de verificacion, gracias a su entrenamiento en trayectorias de investigacion reales y su ventana de 1M tokens para manejar literatura extensa.
- Asistente de investigacion en entornos Codex: integrado en el arnes Codex con ejecucion de comandos, puede iterar sobre hipotesis, lanzar verificaciones simbolicas con SymPy y refinar candidatos a contraejemplo de forma autonoma.
- Generacion de problemas y contraejemplos para docencia universitaria: util para crear ejercicios de analisis matematico donde se pida refutar afirmaciones plausibles pero falsas, con verificacion programatica incluida.
- Verificacion de lemas en pipelines de formalizacion: el modelo puede actuar como primer filtro para detectar enunciados falsos antes de invertir esfuerzo en demostraciones formales, reduciendo coste en proyectos de formalizacion.
- Analisis de computacion cientifica: con un 89,06% Avg@1 en SciCode-Verified, es adecuado para tareas de codigo cientifico que requieren razonamiento matematico y verificacion numerica.
- Evaluacion de modelos y generacion de datos sinteticos: sus trayectorias de razonamiento matematico de alta calidad pueden emplearse para destilar o evaluar otros modelos en tareas de refutacion de conjeturas.
- Procesamiento de documentos matematicos largos: la ventana de 1M tokens permite analizar articulos completos o colecciones de conjeturas en una sola pasada manteniendo coherencia de contexto.

## Benchmarks y rendimiento

Evaluaciones con `reasoning_effort=max`. `Avg@1` es la precision media en 4 ejecuciones independientes por problema; `Best@4` es la fraccion de problemas resueltos al menos una vez en 4 ejecuciones. Gewu Conjecture Bench evalua 30 problemas de investigacion (18 Medium + 12 Hard) en el arnes Codex.

| Benchmark | Dimension | Gewu-W Avg@1 | Gewu-W Best@4 | Nota |
|---|---|---:|---:|---|
| Gewu Conjecture Bench (Hard, 12) | Refutacion de conjeturas y contraejemplos | 41,67% | 83,33% | Best@4 +25,00 pp |
| MathArena APEX 2025 | Matematicas de competicion | 77,08% | 100,00% | Avg@1 +10,42 pp |
| SciCode-Verified | Computacion cientifica | 89,06% | no disponible | Avg@1 +5,47 pp; tasa de subpasos 94,43% |
| LongBench v2 | Contexto largo | 69,53% | no disponible | Consistente con el modelo base |

Comparaciones citadas en la model card: en el split Hard de Gewu Conjecture Bench, Gewu-W alcanza 83,33% Best@4 (10/12), frente a Qwen 4 Max con 50,00% (6/12) y GPT-6.1 Sol con 100,00%. La model card no detalla resultados completos del split Medium ni de otros benchmarks.

## Requisitos de hardware

- El repositorio ocupa 77,9 GB en fp8, por lo que la inferencia requiere memoria suficiente para cargar todos los pesos en precision fp8.
- Despliegue recomendado en SGLang con `--tp-size 8`, lo que implica un nodo de 8 GPU para servir el modelo con contexto completo de 1M tokens.
- GPU recomendadas: nodos multi-GPU de clase数据中心 (A100/H100) para tensor parallelism de 8 vias; no se dispone de datos especificos de VRAM por configuracion.
- No cabe en GPU de consumo (RTX 4090 y similares) en fp8 con el tamano del repositorio; no se han publicado versiones GGUF cuantizadas para llama.cpp u Ollama.
- Opciones de despliegue: SGLang (soporte oficial de `deepseek_v41`, version v0.5.21-cu130 o posterior) con API compatible con OpenAI; no se mencionan vLLM, TGI ni llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Gewu Conjecture Bench Hard (Best@4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gewu-W | no disponible | 1M | 83,33% (10/12) | MIT | Hugging Face |
| Qwen 4 Max | no disponible | no disponible | 50,00% (6/12) | no disponible | no disponible |
| GPT-6.1 Sol | no disponible | no disponible | 100,00% | propietaria | API propietaria |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | 1M | no disponible | no disponible | Hugging Face |

Los datos de comparacion proceden de la model card y solo cubren el split Hard de Gewu Conjecture Bench; no se dispone de comparativas en el resto de benchmarks ni de especificaciones de parametros de los modelos alternativos.

## Limitaciones y advertencias

- Riesgo de alucinacion en demostraciones matematicas: aunque el modelo esta entrenado para verificar con herramientas, las refutaciones generadas deben revisarse, especialmente si no se ejecuta el script de verificacion.
- Idioma: solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia MIT: permite uso comercial, pero el modelo base DeepSeek-V4.1-Flash-1017 puede tener condiciones adicionales que conviene revisar antes de produccion.
- Especializacion estrecha: el rendimiento fuera de tareas matematicas y de razonamiento agente no esta evaluado; no es un modelo generalista.
- Requisitos de despliegue elevados: 77,9 GB en fp8 y tensor parallelism de 8 vias limitan su uso a infraestructura de servidor.
- Contexto largo: aunque LongBench v2 se mantiene en 69,53%, el rendimiento en tareas de contexto largo no matematicas puede degradarse respecto al modelo base.
- Dependencia de SGLang: el soporte de la arquitectura `deepseek_v41` requiere versiones recientes del servidor; otras pilas de inferencia no estan validadas.
- Datos de entrenamiento no publicados: no se conoce la composicion del dataset ni el numero de tokens, lo que dificulta evaluar sesgos o cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ontovira/Gewu-W
- Modelo base DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
