# ostamand/RollMind-v2-2b-LiteRT

## Resumen

RollMind v2 · 2B Compact es un modelo de lenguaje especializado en las reglas del Manual del Jugador de Dungeons & Dragons 2024 (D&D 2024), desarrollado por el usuario ostamand y publicado en Hugging Face. Se trata de un ajuste fino (fine-tune) del modelo base google/gemma-4-E2B-it, empaquetado en formato LiteRT-LM para su ejecución nativa en dispositivos Android. Su propósito es actuar como compañero de mesa que conoce la hoja de personaje del jugador, resuelve conjuros y acciones de combate aplicando las estadísticas exactas del personaje y devuelve fórmulas de dados listas para tirar.

El modelo resuelve un problema concreto: la consulta rápida de reglas y la resolución mecánica de acciones durante una partida de rol de mesa, sin necesidad de buscar en el manual ni de conexión a internet. Emplea la arquitectura del modelo base Gemma 4 E2B (aproximadamente 2.000 millones de parámetros, según la nomenclatura del modelo) y se distribuye con cuantización de 8 bits en el decodificador y 4 bits en las proyecciones de embeddings por capa (PLE), con un tamaño de repositorio de 3,9 GB.

Es relevante ahora porque demuestra un caso de uso vertical y privado de un modelo pequeño ejecutado en el propio dispositivo, con una receta de "cero system prompt" basada en un encabezado de perfil de personaje de dos líneas. El autor reporta mejoras sustanciales frente al modelo base en tareas deterministas de dados y aplicación de reglas, lo que lo convierte en un ejemplo interesante de ajuste fino orientado a una tarea acotada y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de google/gemma-4-E2B-it); empaquetado LiteRT-LM |
| Parametros totales | Aproximadamente 2B (nomenclatura del autor: "2B Compact"); no se detalla el desglose exacto |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LiteRT nativo: decodificador 8 bits (`wi8`), embeddings por capa (PLE) 4 bits (`emb4`), bloque `b32`; otras variantes del proyecto: BF16, GGUF Q8_0, ONNX q4f16 + FP16 PLE |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); el proyecto ofrece tambien safetensors, GGUF y ONNX en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-4-E2B-it, un transformer decoder-only de la familia Gemma 4. El ajuste fino se orienta a una tarea muy específica: responder consultas sobre las reglas del Manual del Jugador de D&D 2024 y resolver mecánicas de juego (conjuros, armas, tiradas de salvación, habilidades) aplicando las estadísticas de un perfil de personaje proporcionado en el propio mensaje del usuario. La receta emplea "cero system prompt": en lugar de instrucciones de sistema, se antepone un encabezado de dos líneas con el perfil del personaje.

El autor no detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documenta una innovación de despliegue destacable: el empaquetado LiteRT-LM mantiene el decodificador en 8 bits y las proyecciones de embeddings por capa (PLE) en 4 bits, lo que reduce el tamaño a 3,59 GiB para ejecución nativa en Android con aceleración GPU OpenCL o CPU XNNPACK. En la variante ONNX del mismo proyecto, el autor conserva las 71 proyecciones PLE sensibles en FP16 sin pérdida y divide `lm_head` en cuatro nodos `MatMulNBits` para mantener los búferes de WebGPU por debajo de 64 MiB.

## Capacidades

- Generación de texto especializada en reglas de D&D 2024 (Manual del Jugador).
- Resolución de conjuros con upcasting: verifica espacios de conjuro y aplica el nivel correcto.
- Cálculo de dados determinista con formato `[ROLL]XdY+Z[/ROLL]` listo para tirar.
- Aplicación automática de estadísticas del personaje: clase, nivel, puntuaciones de característica, CD de salvación de conjuros y bonificador de ataque.
- Detección y rechazo de acciones ilegales (conjuro de clase incorrecta, espacio de nivel insuficiente, conjuros inexistentes), explicando el motivo.
- Respuestas de reglas concisas, de una frase por línea, sin muros de texto.
- Consultas independientes de reglas del Manual del Jugador 2024 sin encabezado de perfil.
- Ejecución en el dispositivo (Android nativo vía LiteRT-LM; también WebGPU en navegador en la variante ONNX).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistencia en mesa durante partidas de D&D 2024: el jugador introduce su perfil de personaje y consulta acciones en tiempo real; el modelo devuelve la resolución mecánica y la fórmula de dados sin necesidad de abrir el manual.
- Resolución de conjuros con upcasting: al indicar "lanzo Bola de Fuego con un espacio de nivel 4", el modelo verifica la legalidad, calcula el daño (9d6 en el ejemplo verificado) y aplica la CD de salvación del personaje.
- Validación de legalidad de acciones: un director de juego o jugador puede comprobar si un lanzamiento es posible según clase y nivel, con explicación del motivo del rechazo, lo que reduce errores en mesa.
- Consulta rápida de reglas: preguntas sueltas sobre conjuros, reacciones o mecánicas (por ejemplo, Contrasortilegio) respondidas en formato de una frase por línea, adecuado para lectura rápida.
- Aplicación de escritorio o móvil sin conexión: al ejecutarse en el dispositivo (Android nativo o navegador con WebGPU), permite partidas privadas y offline, útil en mesas sin wifi o para quien prioriza la privacidad.
- Integración en herramientas de mesa virtual: el formato determinista de salida `[ROLL]XdY+Z[/ROLL]` facilita el parseo automático por parte de aplicaciones de fichas o bots de dados.
- Educación y onboarding de nuevos jugadores: las respuestas concisas y la detección de jugadas ilegales sirven como tutor de reglas para principiantes.

## Benchmarks y rendimiento

El autor publica una comparativa frente al modelo base Gemma 4 E4B y frente a RollMind v2 · 4B, evaluada a temperatura 0,0, a libro cerrado y sin system prompt:

| Capacidad | Base Gemma 4 E4B | RollMind v2 · 2B Compact | RollMind v2 · 4B |
|---|---|---|---|
| Matemática de dados de conjuros y armas (237 tests deterministas) | 10,5 % | 98,3 % (233/237) | 100,0 % (237/237) |
| Legalidad, rechazo y guardarraíles (240 tests) | 74,4 % | 99,2 % (238/240) | 99,6 % (239/240) |
| Suite de cola larga no vista (96 conjuros y armas) | no disponible | 85,4 % (82/96) | 94,8 % (91/96) |
| Precisión de actualizaciones de conjuros 2024 (`spell_delta_2024`) | no disponible | 62,0 % | 72,0 % |
| Auditoría exhaustiva de 382 entradas del PHB 2024 (checklist atómico estricto) | 22,4 % (2,6 % pass) | 37,7 % (13,9 % pass) | 46,7 % (24,1 % pass) |
| Voz de mesa lista, una frase por línea (955 salidas) | 88,0 % | 99,9 % (954/955) | 100,0 % (955/955) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son evaluaciones internas del autor sobre tareas específicas del dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio LiteRT ocupa 3,59 GiB; en la variante ONNX del mismo proyecto, 3,20 GB. Para la variante BF16 (repositorio hermano) se indican 10,2 GB.
- GPU recomendadas: para la variante BF16, el autor menciona L4 y A100 (nube, vLLM, PyTorch). Para LiteRT nativo, GPU OpenCL en dispositivos Android o CPU XNNPACK.
- Cabe en GPU de consumo: sí, en el caso de las variantes cuantizadas (LiteRT 3,59 GiB, ONNX 3,20 GB, GGUF Q8_0 ~5,0 GB). El autor menciona GPUs integradas con límite de 128 MB (Pixel, Intel iGPU) para la variante ONNX, con reparto de capas entre WebGPU y WASM.
- Opciones de despliegue: LiteRT-LM en Android nativo; ONNX Runtime WebGPU en navegador (Chrome, Edge, Pixel y Safari); llama.cpp, Ollama y LM Studio para la variante GGUF; vLLM y PyTorch para la variante BF16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RollMind v2 · 2B Compact (LiteRT) | ~2B | no disponible | D&D 2024, on-device Android | Apache 2.0 | Hugging Face (LiteRT, GGUF, ONNX, BF16) |
| RollMind v2 · 4B | ~4B (según nomenclatura) | no disponible | D&D 2024, mayor precisión | Apache 2.0 | Hugging Face (repositorios del autor) |
| google/gemma-4-E2B-it | ~2B | no disponible | Modelo base generalista | Términos de Gemma (no confirmados en la información) | Hugging Face |
| google/gemma-4-E4B-it | ~4B | no disponible | Modelo base generalista | Términos de Gemma (no confirmados en la información) | Hugging Face |

La comparativa se limita a los modelos citados por el autor en la model card. No se dispone de datos de otros modelos especializados en reglas de rol para comparar en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Dominio muy restringido: está ajustado para D&D 2024; fuera de ese ámbito su utilidad y fiabilidad no están documentadas.
- Riesgo de alucinación en reglas y conjuros no vistos: el propio autor reporta un 85,4 % en la suite de cola larga y un 62,0 % en la precisión de actualizaciones de conjuros 2024, lo que implica errores en casos poco frecuentes.
- La auditoría exhaustiva del PHB 2024 alcanza solo un 37,7 % de acierto en hechos atómicos estrictos (13,9 % de aprobado), por lo que no debe usarse como fuente normativa autoritativa.
- Depende del formato de perfil de personaje de dos líneas para las acciones de juego; sin él, la aplicación de estadísticas puede degradarse.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Gemma puede estar sujeto a los términos de uso de Google, que conviene verificar antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.
- No se documentan sesgos específicos más allá de los heredados del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ostamand/RollMind-v2-2b-LiteRT
- Demo en navegador (Space): https://huggingface.co/spaces/ostamand/RollMind
- Variante BF16: https://huggingface.co/ostamand/RollMind-v2-2b
- Variante GGUF Q8_0: https://huggingface.co/ostamand/RollMind-v2-2b-GGUF
- Variante ONNX WebGPU: https://huggingface.co/ostamand/RollMind-v2-2b-ONNX
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
