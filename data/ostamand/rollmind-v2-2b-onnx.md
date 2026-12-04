# ostamand/RollMind-v2-2b-ONNX

## Resumen

RollMind v2 · 2B Compact (ONNX) es un ajuste fino del modelo google/gemma-4-E2B-it orientado a asistir partidas de Dungeons & Dragons 2024. Lo desarrolla el usuario ostamand y se distribuye en formato ONNX optimizado para transformers.js y WebGPU, lo que permite ejecutarlo íntegramente en el navegador del usuario sin enviar datos a ningún servidor. El modelo aplica automáticamente las estadísticas del personaje (clase, nivel, bonificadores de característica, DC de conjuros y bonificador de ataque) a cada acción y devuelve fórmulas de dados listas para tirar, además de verificar la legalidad de conjuros y acciones según el Manual del Jugador de 2024.

El problema que resuelve es muy concreto: consultar reglas y resolver cálculos de dados en mesa de forma rápida, sin búsquedas en el manual ni errores aritméticos. El modelo base Gemma 4 E2B es un transformer con arquitectura de embeddings por capa (Per-Layer Embeddings, PLE), y el ajuste se centra en el dominio de reglas D&D 2024 con un formato de salida de una frase por línea y etiquetas de tirada del tipo `[ROLL]XdY+Z[/ROLL]`.

La relevancia actual radica en su empaquetado: 3,20 GB en ONNX con cuantización q4f16 y proyecciones PLE en FP16 sin pérdida, con el `lm_head` troceado en cuatro nodos MatMulNBits para que ningún búfer de decodificador supere los 64 MiB. Eso permite inferencia privada en GPUs integradas con límite de 128 MB y en navegadores móviles (Chrome, Edge, Pixel, Safari).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4) con Per-Layer Embeddings (PLE); paquete ONNX para transformers.js/WebGPU |
| Parametros totales | 2B (según nombre del modelo; no se detalla desglose exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (decodificador y embeddings), FP16 (71 proyecciones PLE), MatMulNBits en `lm_head`; también disponible BF16 safetensors y GGUF Q8_0 en otros repos |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (transformers.js); safetensors BF16 y GGUF Q8_0 en repos hermanos |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer de la familia Gemma 4 con un mecanismo de Per-Layer Embeddings que introduce proyecciones de embedding sensibles por capa. El ajuste fino (fine-tuning) se ha realizado sobre el dominio de reglas de D&D 2024, con el objetivo de que el modelo funcione sin mensaje de sistema: el prompt de personaje se inyecta como cabecera de dos líneas en el mensaje de usuario. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La innovación técnica destacable está en el empaquetado para el navegador: las 71 proyecciones PLE se mantienen en FP16 sin pérdida (1,17 GB de tabla de búsqueda), el `lm_head` se divide en cuatro nodos MatMulNBits de 50,3 MB cada uno más un Concat, y el búfer mayor del decodificador queda en 64,00 MiB (`cos_cache_global`). El autor documenta además una división de dispositivos para GPUs con límite de 128 MB: `embed_tokens` en `wasm` (CPU) y `decoder_model_merged` en `webgpu`.

## Capacidades

- Generación de texto conversacional en inglés centrada en reglas de D&D 2024.
- Resolución de conjuros con upcasting: verifica espacios de conjuro y aplica el nivel correcto (por ejemplo, Fireball a 4.º nivel produce `[ROLL]9d6[/ROLL]`).
- Cálculo de tiradas de dados y bonificadores a partir del perfil de personaje (clase, nivel, características, DC, bonificador de ataque).
- Aplicación automática de modificadores de característica (por ejemplo, Cure Wounds a 3.er nivel con WIS +4 produce `[ROLL]6d8+4[/ROLL]`).
- Verificación de legalidad y rechazo razonado de acciones imposibles (conjuro de nivel superior al disponible, clase incorrecta, conjuros inexistentes).
- Respuestas de reglas en formato de una frase por línea, sin muros de texto.
- Formato de salida estructurado con etiquetas `[ROLL]XdY+Z[/ROLL]` listas para procesar.
- Ejecución local en navegador mediante transformers.js y WebGPU, sin envío de datos a servidores.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso general; el pipeline declarado es text-generation.

## Casos de uso

- Asistencia en mesa durante partidas de D&D 2024: el jugador introduce su perfil de personaje y consulta acciones en tiempo real; el modelo devuelve la tirada exacta y la regla aplicable sin interrumpir el ritmo de juego.
- Validación de legalidad de conjuros: un director de juego o jugador puede comprobar si un lanzamiento es posible según clase, nivel y espacios disponibles, con explicación del motivo del rechazo en lugar de una alucinación.
- Aplicación web de dados privada: integrada en un Space de Hugging Face o en una web propia con transformers.js, ejecuta el modelo en el dispositivo del usuario y genera fórmulas `[ROLL]` que la interfaz convierte en tiradas reales.
- Uso en dispositivos móviles y portátiles modestos: gracias al paquete ONNX de 3,20 GB y la división wasm/WebGPU, funciona en navegadores Android y GPUs integradas con límite de 128 MB, sin necesidad de GPU dedicada.
- Herramienta de consulta rápida de reglas 2024: preguntas directas sobre conjuros concretos (por ejemplo, Counterspell) sin cabecera de personaje, con respuestas concisas de una frase por línea.
- Docencia y onboarding de nuevos jugadores: el modo de rechazo razonado explica por qué una acción no es válida y en qué nivel se desbloquea, lo que sirve como material de aprendizaje de las reglas.
- Integración en VTT (virtual tabletop) autoalojado: al ser Apache 2.0 y ejecutarse en local, puede incorporarse a herramientas de mesa virtual sin dependencia de APIs externas ni costes por token.

## Benchmarks y rendimiento

Datos publicados por el autor, evaluados con `temperature=0.0`, closed-book y sin mensaje de sistema:

| Prueba | Base Gemma 4 E4B | RollMind v2 · 2B Compact | RollMind v2 · 4B |
|---|---|---|---|
| Matemática de dados de conjuros y armas (237 tests) | 10,5% | 98,3% (233/237) | 100,0% (237/237) |
| Legalidad, rechazo y guardarraíles (240 tests) | 74,4% | 99,2% (238/240) | 99,6% (239/240) |
| Suite de cola larga no vista (96 conjuros y armas) | — | 85,4% (82/96) | 94,8% (91/96) |
| Precisión de actualización de conjuros 2024 (`spell_delta_2024`) | — | 62,0% | 72,0% |
| Auditoría exhaustiva de 382 entradas del PHB 2024 (checklist atómico estricto) | 22,4% (2,6% pass) | 37,7% (13,9% pass; 5,3× base) | 46,7% (24,1% pass) |
| Voz de mesa, una frase por línea (955 salidas) | 88,0% | 99,9% (954/955) | 100,0% (955/955) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete ONNX ocupa 3,20 GB en disco; en inferencia WebGPU el búfer mayor del decodificador es de 64,00 MiB, y la tabla PLE de 1,17 GB puede residir en CPU (`wasm`).
- GPUs recomendadas: cualquier GPU con soporte WebGPU; en el extremo alto, L4 o A100 para el formato BF16 safetensors (10,2 GB) con vLLM o PyTorch.
- Cabe en GPU de consumo: sí; el autor lo valida en GPUs integradas con límite de 128 MB (Pixel, Intel iGPU) mediante la división `embed_tokens: "wasm"` y `decoder_model_merged: "webgpu"`.
- Opciones de despliegue: transformers.js con WebGPU en navegador (Chrome, Edge, Pixel, Safari); llama.cpp, Ollama y LM Studio con el GGUF Q8_0 (~5,0 GB); vLLM o PyTorch con el BF16 nativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RollMind v2 · 2B Compact (ONNX) | 2B | no disponible | D&D 2024, navegador | Apache 2.0 | HF (ONNX, GGUF, BF16) |
| RollMind v2 · 4B | 4B | no disponible | D&D 2024, mayor precisión | Apache 2.0 (según repo hermano) | HF (BF16, GGUF) |
| google/gemma-4-E2B-it (base) | 2B | no disponible | Propósito general, instrucciones | Términos de Gemma | HF |
| Base Gemma 4 E4B (sin ajuste) | 4B | no disponible | Propósito general | Términos de Gemma | HF |

La comparativa relevante es interna a la familia RollMind: el 2B Compact sacrifica precisión frente al 4B (98,3% vs 100,0% en matemática de dados; 85,4% vs 94,8% en cola larga) a cambio de un paquete un 37% menor y ejecución en navegadores móviles. Frente al modelo base sin ajustar, la mejora en el dominio es drástica (10,5% → 98,3% en dados; 22,4% → 37,7% en la auditoría del PHB).

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El ámbito es exclusivamente D&D 2024; fuera de ese dominio el rendimiento no está caracterizado y probablemente sea deficiente.
- La precisión de actualización de conjuros 2024 es del 62,0%, la métrica más baja publicada: puede fallar en cambios concretos de reglas respecto a ediciones anteriores.
- La auditoría exhaustiva del PHB 2024 da un 37,7% de acierto en checklist atómico estricto (13,9% pass), lo que indica que aún comete errores en detalles de reglas.
- Riesgo de alucinación en conjuros o reglas no cubiertos por el entrenamiento; el guardarraíl de legalidad mitiga pero no elimina este riesgo.
- Requiere el formato de cabecera de perfil de personaje de dos líneas para acciones de juego; sin ella, la aplicación de estadísticas puede ser incorrecta.
- No se documentan capacidades de tool calling, visión ni agentes; no debe asumirse que las tenga.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma tiene sus propios términos que conviene revisar para producción.
- El paquete ONNX está pensado para navegador; para servidores de producción conviene usar el BF16 o el GGUF según el caso.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ostamand/RollMind-v2-2b-ONNX
- Demo en vivo (Space): https://huggingface.co/spaces/ostamand/RollMind
- Repositorio BF16 nativo: https://huggingface.co/ostamand/RollMind-v2-2b
- Repositorio GGUF Q8_0: https://huggingface.co/ostamand/RollMind-v2-2b-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
