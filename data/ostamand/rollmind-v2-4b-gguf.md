# ostamand/RollMind-v2-4b-GGUF

## Resumen

RollMind v2 · 4B es un modelo de lenguaje especializado en las reglas del Manual del Jugador de Dungeons & Dragons 2024 (D&D 2024), desarrollado por el usuario ostamand. Se trata de un ajuste fino (fine-tuning) del modelo base google/gemma-4-E4B-it, orientado a actuar como asistente de mesa para jugadores de rol de tablero. El modelo conoce la hoja de personaje del usuario (clase, nivel, puntuaciones de característica, CD de salvación de conjuros, bonificador de ataque) y resuelve acciones de combate y lanzamiento de conjuros aplicando esas estadísticas exactas, emitiendo fórmulas de dados listas para tirar en el formato `[ROLL]XdY+Z[/ROLL]`.

La propuesta de valor del modelo es la sustitución de la búsqueda manual en el reglamento por una respuesta directa, cerrada (closed-book, sin recuperación externa) y verificable: las reglas del PHB 2024 están embebidas en los pesos, de modo que no requiere un system prompt ni un sistema RAG. Además, incorpora guardarraíles para rechazar acciones ilegales (conjuros de nivel superior al disponible, conjuros inexistentes, clases incorrectas) y explicar el motivo del rechazo en lugar de alucinar una tirada.

El repositorio publicado es la variante cuantizada en 8 bits (Q8_0) en formato GGUF, de 7,95 GB, pensada para su ejecución local con Ollama, LM Studio o llama.cpp. Existen también los formatos BF16 nativo (15,88 GB, safetensors) y ONNX WebGPU para navegador (5,06 GB). La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 E4B), con proyecciones Per-Layer Embedding (PLE) |
| Parametros totales | 4B (aproximado, segun nomenclatura del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); BF16 (safetensors); q4f16 + FP16 PLE (ONNX WebGPU) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors (BF16); ONNX (WebGPU) |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-4-E4B-it, un transformer decoder-only de la familia Gemma 4 con aproximadamente 4.000 millones de parametros. Una particularidad arquitectonica relevante es el uso de 85 proyecciones estrechas de Per-Layer Embedding (PLE), que en la variante ONNX se mantienen en FP16 sin perdida mientras el resto de pesos se cuantiza a q4f16; segun la model card, esto evita el colapso del calculo de conjuros que se produce con una cuantizacion de 4 bits uniforme.

El ajuste fino se ha realizado sobre el corpus de reglas del Manual del Jugador de D&D 2024, con el objetivo de que el modelo memorice hechos atomicos (tiempos de lanzamiento, rangos, tablas de clase, dotes y diferencias entre 2024 y 2014) y los aplique de forma determinista. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona una evaluacion especifica de "2024 Spell Update Accuracy" sobre reglas curadas (`spell_delta_2024`), lo que sugiere un enfasis en las diferencias entre la edicion 2014 y 2024.

## Capacidades

- Generacion de texto especializada en reglas de D&D 2024, con respuestas concisas de una frase por linea.
- Aplicacion automatica de la hoja de personaje: clase, nivel, puntuaciones de caracteristica, CD de salvacion de conjuros y bonificador de ataque.
- Resolucion de conjuros con upcasting: verifica espacios de conjuro disponibles y calcula la formula de dados correcta (por ejemplo, `[ROLL]9d6[/ROLL]` para un Fireball lanzado con espacio de 4.º nivel).
- Calculo de tiradas de dano de armas, habilidades y salvaciones a partir de las estadisticas del personaje.
- Guardarrailes de legalidad: rechaza conjuros imposibles (clase incorrecta, espacio de nivel insuficiente, conjuros inexistentes) y explica el motivo.
- Respuestas de reglas del PHB 2024 en modo closed-book, sin recuperacion externa ni system prompt.
- Emision de formulas de dados en el formato `[ROLL]XdY+Z[/ROLL]`.
- Capacidades multilingues: limitadas al ingles (unico idioma declarado).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en mesa de D&D 2024: el modelo resuelve acciones de combate y lanzamiento de conjuros en tiempo real aplicando la hoja de personaje, lo que reduce las consultas al manual durante la partida. Es adecuado porque las reglas estan embebidas en los pesos y no requiere conexion ni busqueda externa.
- Validacion de legalidad de acciones: un jugador declara una accion y el modelo comprueba si es legal segun clase, nivel y espacios de conjuro, explicando el rechazo cuando procede. Util para grupos noveles o para arbitrar disputas de reglas.
- Calculo determinista de tiradas de dano y curacion: dado un conjuro y un espacio de nivel, el modelo emite la formula exacta de dados (por ejemplo, `6d8+4` para Cure Wounds a 3.er nivel con modificador +4). Apropiado para integraciones con bots de dados o VTT.
- Consulta de reglas del PHB 2024: preguntas standalone sobre tiempos de lanzamiento, rangos, componentes o diferencias entre 2014 y 2024, respondidas en formato conciso de una frase por linea.
- Integracion en un asistente de mesa autoalojado: al ejecutarse en local con Ollama o llama.cpp, permite desplegar un asistente privado sin enviar datos de la partida a servicios externos.
- Demo web en navegador: la variante ONNX WebGPU (5,06 GB) permite ejecutar el modelo directamente en Chrome, Edge, Pixel o Safari sin instalacion, util para demostraciones o partidas en dispositivos sin GPU dedicada.
- Generacion de contenido de apoyo para dungeon masters: el modelo puede redactar descripciones de conjuros y efectos con el formato y la terminologia del PHB 2024, aunque su entrenamiento esta orientado a la resolucion mecanica mas que a la narracion.

## Benchmarks y rendimiento

Los datos de la model card corresponden a evaluaciones internas del autor, no a benchmarks academicos estandar. Se presentan a continuacion tal como se publican.

| Capacidad (temperature=0.0, closed-book) | Gemma 4 E4B base | RollMind v1 (12B) | RollMind v2 · 4B (BF16) |
|---|---|---|---|
| Calculo de dados de conjuros y armas (237 tests) | 10,5% | 42,1% | 100,0% (237/237) |
| Legalidad, rechazo y guardarrailes (240 tests) | 74,4% | 44,2% | 99,6% (239/240) |
| Suite de cola larga no vista (96 conjuros y armas) | no disponible | no disponible | 94,8% (91/96) |
| Precision de actualizacion de conjuros 2024 (`spell_delta_2024`) | no disponible | no disponible | 72,0% |
| Auditoria de 382 entradas del PHB 2024 (checklist verbatim estricto) | 1,0x baseline | 1,5x (slice v1) | 2,1x recall · 9,2x full-pass rate (+24,3 pp, t = +15,1) |
| Voz de mesa lista (1 frase por linea, 955 salidas) | 88,0% | 21,1% | 100,0% (955/955) |

Rendimiento por cuantizacion segun la model card:

| Metrica | BF16 (15,88 GB) | Q8_0 GGUF (7,95 GB) | ONNX WebGPU (5,06 GB) |
|---|---|---|---|
| Calculo de dados | 100,0% | 99,2% | no disponible (pasa 6/6 checks end-to-end) |
| Rechazos y guardarrailes | 99,6% | 98,8% | no disponible |
| Suite de cola larga no vista | 94,8% | 92,7% | no disponible |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB para la variante Q8_0 GGUF (7,95 GB de pesos mas overhead de contexto); aproximadamente 16-18 GB para BF16 (15,88 GB de pesos).
- GPU recomendadas: L4 o A100 para la variante BF16 con vLLM o PyTorch, segun la model card; GPU consumer con al menos 10-12 GB de VRAM para Q8_0.
- Cabe en GPU consumer: si, la variante Q8_0 en tarjetas con 12 GB o mas (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090). La variante ONNX WebGPU funciona en navegador con Chrome, Edge, Pixel y Safari, aunque el requisito de memoria del navegador no se especifica.
- Opciones de despliegue: Ollama, LM Studio y llama.cpp para GGUF; vLLM y PyTorch para BF16; @huggingface/transformers con WebGPU para ONNX.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RollMind v2 · 4B | 4B | no disponible | Reglas D&D 2024, closed-book, guardarrailes | Apache 2.0 | GGUF, safetensors, ONNX |
| Gemma 4 E4B base | 4B | no disponible | Modelo generalista | licencia Gemma (segun modelo base) | safetensors, GGUF de terceros |
| RollMind v1 (12B) | 12B | no disponible | Reglas D&D, version anterior | no disponible | no disponible |

La model card compara directamente RollMind v2 · 4B con Gemma 4 E4B base y con RollMind v1 (12B), mostrando mejoras sustanciales en calculo de dados (100,0% frente a 10,5% del base y 42,1% de v1) y en guardarrailes (99,6% frente a 74,4% y 44,2%). No se dispone de comparaciones con otros modelos especializados en reglas de rol en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; las respuestas en castellano no estan garantizadas y probablemente degraden la precision.
- Dominio muy restringido: esta especializado en reglas de D&D 2024; su rendimiento en tareas generales de lenguaje, codigo o matematicas fuera del dominio no esta documentado y probablemente sea inferior al del modelo base.
- Riesgo de alucinacion en reglas: aunque la model card reporta un 72,0% de precision en la actualizacion de conjuros 2024 y un 94,8% en la suite de cola larga, existe un margen de error en hechos no cubiertos por el entrenamiento; conviene verificar reglas criticas contra el manual oficial.
- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Gemma 4, puede heredar sesgos del modelo base.
- Resultados de benchmarks autoinformados: las cifras proceden de evaluaciones internas del autor, no de terceros independientes, y las suites de test no son publicas en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Gemma 4 puede estar sujeto a los terminos de licencia de Google, que deben revisarse antes de un despliegue comercial.
- Dependencia del formato de perfil de personaje: para acciones de juego el modelo espera un encabezado de dos lineas con las estadisticas; sin el, la aplicacion de bonificadores puede ser incorrecta.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Contexto: la longitud de contexto no se especifica; no se recomienda asumir ventanas largas para conversaciones multi-turno extensas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ostamand/RollMind-v2-4b-GGUF
- Repositorio BF16 (safetensors): https://huggingface.co/ostamand/RollMind-v2-4b
- Repositorio ONNX WebGPU: https://huggingface.co/ostamand/RollMind-v2-4b-ONNX
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/ostamand/RollMind
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
