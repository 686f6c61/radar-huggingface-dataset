# ostamand/RollMind-v2-4b-LiteRT

## Resumen

RollMind v2 · 4B es un ajuste fino del modelo google/gemma-4-E4B-it orientado a asistir partidas de Dungeons & Dragons 2024. Lo desarrolla el usuario ostamand y su proposito es actuar como companero de mesa: conoce la ficha del personaje, resuelve conjuros y acciones de combate aplicando las estadisticas exactas del jugador y devuelve formulas de dados listas para tirar. El conocimiento del Manual del Jugador de 2024 esta embebido directamente en los pesos, sin recuperacion externa ni prompt de sistema.

El modelo se distribuye en cuatro formatos: BF16 nativo (safetensors, 15,88 GB), GGUF Q8_0 (7,95 GB), ONNX WebGPU q4f16 (5,06 GB) y esta variante LiteRT-LM para Android nativo (6,19 GiB, cuantizacion wi8_emb4_b32). Esta ficha cubre la version LiteRT, pensada para ejecucion on-device en dispositivos Android con aceleracion por GPU OpenCL o CPU XNNPACK.

La relevancia actual radica en que demuestra que un ajuste fino pequeno y especializado puede superar a un modelo base mayor en una tarea cerrada y verificable: segun el autor, RollMind v2 · 4B supera a RollMind v1 (12B) en todos los ejes evaluados y multiplica por 9,2 la tasa de respuestas completas correctas frente al Gemma 4 E4B sin ajustar. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E4B, con proyecciones Per-Layer Embedding) |
| Parametros totales | 4B (aproximado, segun denominacion del autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LiteRT wi8_emb4_b32 (8 bits con embeddings a 4 bits); otras variantes: BF16, Q8_0 GGUF, q4f16 ONNX |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | LiteRT-LM (esta variante); safetensors, GGUF y ONNX en los repositorios hermanos |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer de la familia Gemma 4 con 4B parametros. La innovacion estructural relevante es el uso de proyecciones Per-Layer Embedding (PLE): 85 proyecciones estrechas que el autor mantiene en FP16 en la variante ONNX para evitar el colapso del calculo de conjuros que se produce al cuantizar a 4 bits. En la variante LiteRT se emplea una cuantizacion wi8_emb4_b32, con decodificador a 8 bits y embeddings a 4 bits.

El ajuste fino se ha realizado sobre el Manual del Jugador de D&D 2024, de modo que las reglas, tiempos de lanzamiento, rangos, tablas de clase y diferencias 2024 frente a 2014 quedan incorporadas en los pesos. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se realiza a temperatura 0,0 y en modo closed-book, lo que sugiere un enfasis en determinismo y fidelidad factual mas que en creatividad.

## Capacidades

- Generacion de texto especializada en reglas de D&D 2024, con respuestas de una frase por linea orientadas a mesa.
- Aplicacion automatica de la ficha del personaje: clase, nivel, puntuaciones de caracteristica, CD de salvacion de conjuros y bonificador de ataque.
- Resolucion de conjuros con upcasting: verifica espacios de conjuro disponibles y calcula dados exactos en formato `[ROLL]XdY+Z[/ROLL]`.
- Calculo de dano de armas y conjuros con modificadores derivados de las estadisticas del personaje.
- Aplicacion de guardarrailes de legalidad: rechaza lanzamientos imposibles (clase incorrecta, nivel de espacio insuficiente, conjuros inexistentes) y explica el motivo.
- Consulta de reglas del Manual del Jugador 2024 sin recuperacion externa.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: modo de salida determinista con formulas de dados parseables; sin vision ni audio declarados.

## Casos de uso

- Asistencia en mesa durante partidas de D&D 2024: el jugador introduce su perfil de personaje y consulta acciones; el modelo devuelve la tirada exacta y la regla aplicable, reduciendo las pausas para buscar en el manual.
- Aplicacion Android nativa de companero de juego: la variante LiteRT permite ejecucion on-device con GPU OpenCL o CPU XNNPACK, sin conexion y sin limite de 128 MB, adecuada para partidas presenciales sin red.
- Validacion de legalidad de acciones: el modelo rechaza conjuros fuera de clase o sin espacio disponible y explica por que, lo que sirve como arbitro automatico para jugadores noveles.
- Calculo de upcasting: dado un espacio de nivel superior, el modelo recalcula los dados de dano o curacion con el modificador correcto, evitando errores aritmeticos frecuentes en mesa.
- Consulta rapida de reglas 2024: respuestas atomicas sobre tiempos de lanzamiento, rangos y diferencias respecto a 2014, utiles para grupos que migran de edicion.
- Generacion de contenido de campana verificado: al conocer las reglas exactas, el modelo puede redactar encuentros y efectos sin inventar mecanicas incompatibles con el sistema.
- Integracion en herramientas de VTT o chatbots de Discord: la salida con formulas `[ROLL]` es parseable y puede conectarse a un motor de dados externo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion a temperatura 0,0, closed-book):

| Prueba | Gemma 4 E4B base | RollMind v1 (12B) | RollMind v2 · 4B (BF16) |
|---|---|---|---|
| Matematica de dados de conjuros y armas (237 tests) | 10,5% | 42,1% | 100,0% (237/237) |
| Legalidad, rechazo y guardarrailes (240 tests) | 74,4% | 44,2% | 99,6% (239/240) |
| Suite de casos no vistos (96 conjuros y armas) | no disponible | no disponible | 94,8% (91/96) |
| Precision en actualizacion de conjuros 2024 | no disponible | no disponible | 72,0% |
| Auditoria de 382 entradas del Manual 2024 | 1,0x base | 1,5x | 2,1x recall · 9,2x full-pass |
| Voz de una frase por linea (955 salidas) | 88,0% | 21,1% | 100,0% (955/955) |

Rendimiento por cuantizacion segun el autor: Q8_0 GGUF conserva aproximadamente el 99% de la precision mecanica de BF16 (99,2% en dados, 98,8% en rechazos, 92,7% en suite no vista). Para la variante LiteRT no se publican cifras especificas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante LiteRT ocupa 6,19 GiB en disco; el modelo base BF16 requiere 15,88 GB.
- GPU recomendadas: en servidor, L4 o A100 para BF16; en escritorio, RTX 4090 o superiores para el formato GGUF Q8_0; en movil, GPU Android con soporte OpenCL.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para GGUF Q8_0 y en moviles Android de gama alta para LiteRT.
- Opciones de despliegue: LiteRT-LM (Android nativo), llama.cpp, Ollama y LM Studio (GGUF), vLLM y PyTorch (BF16), Transformers.js con WebGPU (ONNX).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RollMind v2 · 4B | 4B | no disponible | D&D 2024, dados y reglas | Apache 2.0 | HF (4 formatos) |
| RollMind v1 | 12B | no disponible | D&D, version anterior | no disponible | HF |
| Gemma 4 E4B-it (base) | 4B | no disponible | Proposito general | no disponible | HF |

RollMind v2 · 4B supera a RollMind v1 (12B) en todos los ejes evaluados pese a tener un tercio de los parametros, y mejora ampliamente al Gemma 4 E4B base en las tareas especializadas. No se dispone de comparacion con otros modelos especializados en juegos de rol de mesa en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta ajustado para D&D 2024 y su rendimiento fuera de ese ambito no esta evaluado.
- Solo ingles: no se ha entrenado ni evaluado en castellano.
- Riesgo de alucinacion en reglas fuera de la auditoria de 382 entradas; la precision en actualizaciones de conjuros 2024 es del 72,0%, inferior al resto de metricas.
- La cuantizacion a 4 bits degrada el calculo de conjuros segun el propio autor; se recomienda 8 bits o mantener las proyecciones PLE en FP16.
- Requiere formato de perfil de personaje especifico (cabecera de dos lineas) para acciones de juego; sin ella, la aplicacion de estadisticas puede fallar.
- Sin soporte declarado de tool calling ni de razonamiento multi-paso.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Gemma 4 E4B-it, no detallada en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face (LiteRT): https://huggingface.co/ostamand/RollMind-v2-4b-LiteRT
- Version BF16: https://huggingface.co/ostamand/RollMind-v2-4b
- Version GGUF Q8_0: https://huggingface.co/ostamand/RollMind-v2-4b-GGUF
- Version ONNX WebGPU: https://huggingface.co/ostamand/RollMind-v2-4b-ONNX
- Demo en el navegador: https://huggingface.co/spaces/ostamand/RollMind
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
