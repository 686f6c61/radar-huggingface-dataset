# ryugyosoft/Inkling-2-Mini-nf4-onw

## Resumen
Inkling-2-Mini-nf4-onw es una conversion del modelo Inkling 2 Mini de Thinking Machines (26.000 millones de parametros totales, arquitectura MoE con 128 expertos y 8 activos por token) preparada por el usuario ryugyosoft para su ejecutarse en unidades de procesamiento neuronal (NPU) de Intel mediante la aplicacion onw. El modelo conserva la arquitectura original de 48 capas efectivas por token, resultado de repetir tres veces las 12 capas centrales en una estructura en bucle.

La peculiaridad de esta version es la cuantizacion NF4 de los expertos tras una rotacion de Hadamard de 128 dimensiones, pensada para que el NPU de Intel lea los pesos con escalas por fila al maximo rendimiento. Requiere hardware Intel Lunar Lake (NPU 4000) o posterior y la aplicacion onw 3.7.0 o superior.

Es relevante porque demuestra que un modelo MoE de 26.000 millones de parametros puede ejecutarse en un portatil con 16 GB de memoria a unos 10-26 tokens por segundo, combinando computo en NPU, mecanismos de atencion en CPU y streaming de expertos desde SSD. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (12 capas centrales repetidas 3 veces, 48 capas efectivas) |
| Parametros totales | 26B (segun model card) |
| Parametros activos | 8 de 128 expertos por token (numero exacto de parametros activos: no disponible) |
| Longitud de contexto | Hasta 65.536 tokens |
| Tipos de cuantizacion | NF4 (expertos, tras rotacion Hadamard de 128 dim), Q8 (proyecciones de atencion en CPU), NF4 para modelo borrador DFlash |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONW propietario (experts.bin, cpu.bin, dflash.bin, engine.json); derivado de GGUF UD-Q4_K_M |

## Arquitectura y entrenamiento
El modelo base Inkling 2 Mini es un MoE de 26.000 millones de parametros con 128 expertos, de los que se activan 8 por token. Su particularidad estructural es un bucle: las 12 capas centrales se ejecutan tres veces, de modo que cada token atraviesa 48 capas efectivas. Segun la model card de la conversion, los expertos originales estan en formato NVFP4 con escalas fp8 cada 16 valores; se rotaron con una matriz de Hadamard de 128 dimensiones y se convirtieron a NF4 con escalas por fila para encajar con la ruta optima de lectura del NPU de Intel.

En la ejecucion, el NPU calcula los 8 expertos seleccionados por token en una sola pasada (48 veces por token a causa del bucle), mientras que las proyecciones de atencion y el enrutador se ejecutan en CPU. El prompt se procesa con calculo matricial agrupado por experto en el NPU (leyendo cada experto una sola vez) y la atencion tambien se hace en NF4 en el NPU, salvo el ultimo token, que se recalcula con precision en CPU. La model card reporta una divergencia KL frente al GGUF original de 0,027 para un prompt de 600 tokens (con proyecciones de prompt tambien en NPU) y de aproximadamente 0,004 en generacion; el error de pesos baja del 13,4 % de la version INT4 al 10,8 %.

El archivo incluye un modelo borrador DFlash 2 (incoai/Inkling-2-Mini-DFlash2, Apache-2.0) cuantizado a 4 bits que permite decodificacion especulativa: predice 7 tokens y el modelo principal verifica bloques de 4 u 8. No se detallan en la informacion disponible los datos de entrenamiento originales del modelo base ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en japones e ingles.
- Razonamiento con modo de pensamiento de profundidad configurable (niveles none a high).
- Soporte de llamada a herramientas (tool calling).
- Adecuado para tareas de codigo y matematicas segun los datos de velocidad aportados (donde el borrador DFlash aporta mayor aceleracion).
- Contexto de hasta 65.536 tokens.
- Ejecucion en NPU de Intel con streaming de expertos desde SSD.
- API compatible con OpenAI a traves de la aplicacion onw.
- No soporta vision (segun la model card, la lectura de imagenes no esta disponible).

## Casos de uso
- Asistente conversacional local en japones e ingles: el contexto de 65.536 tokens y el modo de pensamiento configurable permiten conversaciones multi-turno largas en un portatil con 16 GB de RAM y NPU Intel.
- Generacion de codigo en portatiles con NPU: con DFlash 2 y verificacion especulativa se alcanzan 22-26 tok/s en codigo y matematicas en Panther Lake, suficiente para autocompletado interactivo.
- Agentes locales con tool calling: la combinacion de tool calling, modo de pensamiento y API compatible con OpenAI permite integrarlo en flujos agenticos sin conexion a la nube.
- Chatbots de atencion al cliente embebidos en dispositivos: su ejecucion en NPU sin GPU dedicada reduce costes en despliegues de escritorio o industrial con Lunar Lake o posterior.
- Prototipado de aplicaciones de IA offline: el streaming desde SSD permite cargar expertos segun demanda en equipos con 16 GB, facilitando demos de modelos MoE grandes en hardware cliente.
- Inferencia en entornos con restricciones de nube: al ser Apache-2.0 y ejecutarse localmente, encaja en casos con requisitos de privacidad o de conectividad limitada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card proporciona datos de velocidad y fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Generacion (Lunar Lake, NPU 4000, 16 GB) | ~10 tok/s (~8,5-9,5 tok/s en chat) |
| Generacion (Panther Lake, onw 3.20.0, codigo y matematicas) | ~22-26 tok/s con DFlash 2 |
| Generacion (Panther Lake, conversacion y redaccion) | ~16 tok/s con DFlash 2 |
| Carga de prompt | ~14 s para 600 tokens |
| Divergencia KL prompt 600 tokens vs. GGUF original | 0,027 (proyecciones de prompt en NPU) |
| Divergencia KL en generacion | ~0,004 |
| Error de pesos vs. original | 10,8 % (frente a 13,4 % de la version INT4) |
| Tamano del repositorio | 14,5 GB |

## Requisitos de hardware
- Hardware NPU requerido: Intel Lunar Lake (NPU 4000) o posterior; Panther Lake ofrece mayor rendimiento.
- Memoria: ~15 GB si todos los pesos residen en memoria; en equipos de 16 GB se cargan automaticamente unos 8,5 GB de expertos y el resto se lee de SSD.
- VRAM/GPU: no aplica, el despliegue es en NPU y CPU, no en GPU.
- Despliegue: aplicacion onw 3.7.0 o superior (motor propio; no vLLM, llama.cpp ni Ollama para este artefacto ONW).
- Streaming: los expertos pueden residir en SSD con lectura directa; el bucle de 3 repeticiones favorece la reutilizacion de expertos y mitiga el coste.
- Decodificacion especulativa: modelo borrador DFlash 2 en NPU con ~0,3 GB adicionales de memoria; aporta 1,4-1,9x en codigo y matematicas.
- Prompt: ~14 s para 600 tokens en Lunar Lake.

## Comparativa con modelos similares
No se dispone de datos de benchmarks de calidad del modelo base ni de comparaciones publicadas con alternativas en la informacion proporcionada. Comparacion con las variantes relacionadas descritas en la model card:

| Modelo | Tamano/params | Cuantizacion | Hardware | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini-nf4-onw | 26B MoE (8/128 activos) | NF4 | NPU Intel Lunar Lake+ | Apache-2.0 |
| Inkling-2-Mini-onw (version INT4) | 26B MoE (8/128 activos) | INT4 | NPU Intel | Apache-2.0 |
| thinkingmachines/Inkling-2-Mini (original) | 26B MoE (8/128 activos) | No disponible | GPU/servidor | Apache-2.0 (segun este modelo) |
| unsloth/Inkling-2-Mini-GGUF | 26B MoE | GGUF UD-Q4_K_M | CPU/GPU | Apache-2.0 (segun este modelo) |

## Limitaciones y advertencias
- Solo funciona con NPU Intel Lunar Lake (NPU 4000) o posterior; no es portable a GPU ni a otros aceleradores.
- Depende de la aplicacion onw 3.7.0 o superior (DFlash 2 requiere 3.20.0).
- Idiomas limitados a japones e ingles.
- No soporta entrada de imagenes.
- En equipos de 16 GB parte de los expertos se lee desde SSD, lo que reduce la velocidad y depende del almacenamiento.
- El contexto de 65.536 tokens es el maximo teorico; la model card recomienda 8K-16K en equipos de 16 GB para mantener expertos en memoria.
- Se desconoce la calidad en benchmarks frente al modelo base; la model card no reporta MMLU, HumanEval ni similares.
- Riesgo de alucinacion estandar en modelos generativos; no hay evaluacion publicada en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero la conversion proviene de un GGUF de Unsloth y del modelo de Thinking Machines; revisar NOTICE y las condiciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria de la conversion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ryugyosoft/Inkling-2-Mini-nf4-onw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Aplicacion onw: https://huggingface.co/ryugyosoft/onw
- Version INT4: https://huggingface.co/ryugyosoft/Inkling-2-Mini-onw
- Modelo borrador DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
