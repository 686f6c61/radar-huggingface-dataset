# Openwist/Chelone-1.0-GGUF

## Resumen

Chelone 1.0 (GGUF) es la distribucion cuantizada en formato GGUF del modelo Chelone 1.0, un modelo de lenguaje de 1.170.340.608 parametros (aproximadamente 1,2B) desarrollado por Openwist y especializado en ingenieria y matematicas avanzadas. El modelo esta disenado para resolver problemas paso a paso con supuestos y unidades explicitas, y para invocar herramientas externas de calculo y ejecucion de codigo en lugar de calcular resultados largos por si mismo.

Este repositorio concreto contiene la build Q8_0 del modelo base Openwist/Chelone-1.0, junto con un Modelfile de Ollama que incluye el system prompt y las definiciones de herramientas. Esta pensado para ejecutarse localmente con llama.cpp u Ollama, lo que lo hace accesible en hardware de consumo.

La relevancia actual del modelo radica en su enfoque: un modelo pequeno (1,2B) que delega el calculo pesado en herramientas (`calculator`, `convert_units`, `python_exec`) en lugar de intentar resolverlo con pesos, lo que reduce errores aritmeticos en dominios de ingenieria como el dimensionado de baterias y trenes de potencia de vehiculos electricos o la actuacion de robots humanoides. Es un derivado de LiquidAI/LFM2.5-1.2B-Instruct, distribuido bajo la LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.170.340.608 (aproximadamente 1,2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica build publicada en este repo) |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0), uso comercial permitido a organizaciones con ingresos anuales inferiores a 10 millones de USD |
| Formato de pesos | GGUF (archivo `Chelone-1.0-Q8_0.gguf`); el modelo base usa safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. El modelo es un derivado de LiquidAI/LFM2.5-1.2B-Instruct de Liquid AI, por lo que hereda la arquitectura del modelo base, aunque esta no se detalla en la informacion disponible. El repositorio es una cuantizacion Q8_0 del modelo base Openwist/Chelone-1.0, no un entrenamiento nuevo.

Respecto al entrenamiento, la model card indica que Chelone 1.0 conserva el instruction following y el formato de tool-call del modelo base, y que ha sido ajustado para razonamiento paso a paso en ingenieria y matematicas con supuestos y unidades explicitas. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La evaluacion publicada se realiza sobre Openwist Models Benchmark v1, con una precision media de 74,1 frente a 72,8 del modelo base con pesos Transformers.

## Capacidades

- Razonamiento paso a paso en problemas de ingenieria y matematicas, con supuestos y unidades explicitas.
- Tool calling integrado con tres herramientas: `calculator`, `convert_units` y `python_exec`.
- Ejecucion de codigo Python para calculos que no conviene resolver manualmente.
- Conversion de unidades en contextos tecnicos.
- Cobertura de dominios concretos: tren de potencia y dimensionado de baterias de vehiculos electricos, actuacion y energia de robots humanoides, y codigo de ingenieria general.
- Conserva el instruction following y el formato de tool-call del modelo base.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Multilingue: limitado a ingles segun los metadatos del repositorio.

## Casos de uso

- Dimensionado de baterias de vehiculos electricos: el modelo descompone el problema en pasos, explicita supuestos (autonomia objetivo, consumo por km, quimica de celda) y delega los calculos de capacidad y numero de celdas en `python_exec` o `calculator`, lo que reduce errores aritmeticos.
- Calculo de trenes de potencia: para estimar par, potencia y relaciones de transmision, el modelo plantea las ecuaciones y usa `convert_units` para pasar entre unidades (Nm, kW, rpm), manteniendo coherencia dimensional.
- Analisis de actuacion de robots humanoides: calculo de pares articulares, consumo energetico y seleccion de actuadores, con conversion de unidades y ejecucion de scripts de verificacion.
- Asistente de laboratorio o taller de ingenieria: conversacion multi-turno en ingles donde el modelo explica el razonamiento y llama a herramientas cuando el usuario pide resultados numericos concretos.
- Generacion y ejecucion de codigo de ingenieria: el modelo puede escribir scripts de calculo y ejecutarlos via `python_exec`, util para prototipado rapido de formulas o simulaciones sencillas.
- Despliegue local en estaciones de trabajo sin GPU dedicada: al ser un GGUF Q8_0 de aproximadamente 1,2B, puede ejecutarse con llama.cpp u Ollama en portatiles, lo que permite usarlo en entornos con requisitos de privacidad o sin conexion.
- Educacion tecnica: explicacion paso a paso de problemas de ingenieria con supuestos explicitos, adecuado para material docente o tutoria en ingles.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la precision media sobre las nueve tareas de Openwist Models Benchmark v1.

| Benchmark | Chelone 1.0 (GGUF Q8_0) | Chelone 1.0 (base, Transformers) |
|---|---|---|
| Openwist Models Benchmark v1 (precision media, 9 tareas) | 74,1 | 72,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los resultados por tarea, graficas y limitaciones se remiten a la model card del modelo base.

## Requisitos de hardware

- VRAM estimada: para un modelo de 1,2B en Q8_0, el archivo pesa aproximadamente 1,3 GB (el repo completo ocupa 2,5 GB incluyendo Modelfile y licencias), por lo que la inferencia cabe holgadamente en GPUs de consumo con 4-6 GB de VRAM o incluso en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU mediante llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, y en CPU.
- Opciones de despliegue: Ollama (`ollama run Openwist/chelone`), llama.cpp (`llama-cli -m Chelone-1.0-Q8_0.gguf --jinja -cnv`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Chelone 1.0 (GGUF) | 1,2B | no disponible | LFM Open License v1.0 | Hugging Face, Ollama | Especializado en ingenieria y matematicas con tool calling |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible | LFM Open License v1.0 | Hugging Face | Modelo base del que deriva Chelone; proposito general |
| Openwist/Chelone-1.0 | 1,2B | no disponible | LFM Open License v1.0 | Hugging Face | Pesos Transformers del mismo modelo, precision media 72,8 en el benchmark de Openwist |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria (por ejemplo, Qwen2.5-1.5B o Llama-3.2-1B) en la informacion proporcionada. La comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Modelo pequeno (1,2B): capacidad limitada en comparacion con modelos de mayor tamano; el rendimiento en tareas fuera de ingenieria y matematicas puede ser inferior.
- Idioma: solo se declara soporte de ingles; el uso en castellano no esta garantizado.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar supuestos o resultados incorrectos, especialmente si no se invocan las herramientas de calculo.
- Dependencia de herramientas: el valor del modelo depende de que el runtime ejecute correctamente `calculator`, `convert_units` y `python_exec`; sin ellas, los calculos largos son mas propensos a error.
- Licencia: LFM Open License v1.0 permite uso comercial solo a organizaciones con ingresos anuales inferiores a 10 millones de USD; por encima de ese umbral se requiere licencia adicional de Liquid AI.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar usos con documentos largos.
- Evaluacion limitada: solo se publica un benchmark propio (Openwist Models Benchmark v1) con nueve tareas; no hay resultados en benchmarks estandar independientes.
- Cuantizacion Q8_0: es la unica build publicada en este repositorio; no se ofrecen variantes Q4_K_M u otras que reduzcan aun mas el uso de memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Openwist/Chelone-1.0-GGUF
- Modelo base: https://huggingface.co/Openwist/Chelone-1.0
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Benchmark: https://huggingface.co/datasets/Openwist/openwist-models-benchmark
- Ollama: https://ollama.com/Openwist/chelone
- Web: https://openwist.com
- Plataforma: https://platform.openwist.com
- Perfil de Hugging Face: https://huggingface.co/Openwist
