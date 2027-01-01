# ostamand/RollMind-v2-4b-ONNX

## Resumen

RollMind v2 (4B) es un ajuste fino de google/gemma-4-E4B-it desarrollado por ostamand, especializado en asistencia de reglas para el Manual del Jugador de D&D 2024. Resuelve mecánicas de combate en vivo, conjuros, tiradas de dados y criaturas del Apéndice B, y devuelve resultados listos para tirar en formato de etiquetas de tirada. Su propuesta diferencial es ejecutarse de forma privada y offline directamente en el navegador mediante WebGPU.

Esta versión ONNX (`v2.1.0`, exportación `q4f16` con 85 proyecciones Per-Layer Embedding en FP16 sin pérdida) ocupa 5,06 GB y mantiene una paridad del 100 % (30/30) frente al checkpoint BF16 original en el paquete estratificado de paridad. El modelo base tiene 4B parámetros efectivos y la ficha no detalla la longitud de contexto ni la composición del dataset de entrenamiento.

La relevancia actual radica en dos factores: la adopción de las reglas de 2024 (Grapple y Shove como salvaciones, daño por caída con tope de 20d6, Death Saves, Concentration) y la distribución sin servidor mediante transformers.js en Chrome, Edge, Safari y dispositivos Pixel, con pesos troceados para compatibilidad con `ArrayBuffer`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, exportado a ONNX con PLE; detalles finos no disponibles) |
| Parametros totales | 4B (E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX `q4f16` con 85 proyecciones Per-Layer Embedding en FP16 sin pérdida y `lm_head` troceado en 4 vías |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (transformers.js, WebGPU), shards externos |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se exporta a ONNX para inferencia en WebGPU con transformers.js. La exportación aplica cuantización `q4f16` a los tensores de atención y MLP del decoder, pero conserva las 85 proyecciones Per-Layer Embedding en FP16 sin pérdida para evitar la deriva en aritmética de conjuros. El `lm_head` se divide en cuatro vías y ningún tensor supera 80,00 MiB, con shards externos por debajo de 1,80 GiB, un límite relevante para la gestión de `ArrayBuffer` en el navegador.

No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Sí se documentan los cambios de la versión `v2.1.0`: mecánicas de combate en vivo (+63,6 pp sobre `v2.0.0`), apéndices A, B y C completos del PHB 2024 (95,8 % en tiradas de criaturas del Apéndice B), acciones sin ficha de personaje y un modo «solo asistencia» con cero filtraciones de consejo táctico no solicitado («recommended»). El modelo es de turno único y no mantiene conversación multiturno según la descripción del autor.

## Capacidades

- Generación de texto especializada en reglas de D&D 2024, conjuros, combate en vivo y matemáticas de dados (formato de etiquetas de tirada).
- Resolución de mecánicas de 2024: DC de salvación de Grapple y Shove (100 %), daño por caída con tope de 20d6 y condición Prone (100 %), Death Saves y daño plano de Unarmed Strike (100 %), duplicación de dados en golpes críticos y salvaciones de Concentración.
- Conocimiento de criaturas del Apéndice B (95,8 % en tiradas de criatura) y del glosario de reglas 2024.
- Modo «solo asistencia»: realiza tiradas base y explica modificadores y DC cuando no hay ficha de personaje adjunta.
- Salidas «listas para tirar» en etiquetas `[ROLL]...[/ROLL]` con desglose de modificadores.
- Rechazos estrictos verificados en el paquete de paridad (`refusals_strict_v3`, 6/6).
- No se documentan tool calling, function calling, agentes, visión, audio ni razonamiento multietapa. El modelo es de turno único.
- Solo inglés.

## Casos de uso

- Asistente de mesa en navegador sin conexión: un grupo puede usarlo en Chrome, Edge, Safari o Pixel sin enviar la ficha ni la partida a ningún servidor, ya que el paquete ONNX se ejecuta íntegro en WebGPU con 5,06 GB de pesos.
- Resolución rápida de conjuros con aritmética verificada, como Cure Wounds con espacio de 3.º nivel (6d8+4 con WIS +4), donde la preservación en FP16 de las PLE evita la deriva típica en cuantización 4-bit.
- Automatización de combate en vivo para DM: cálculo de DC de Grapple/Shove, daño por caída con tope de 20d6, Death Saves y Concentración, con salidas verificadas al 100 % sobre el paquete de combate.
- Consulta de stat blocks del Apéndice B durante la sesión: tiradas de criatura con el 95,8 % de acierto reportado, útil para improvisar encuentros.
- Modo «solo asistencia» para jugadores noveles que no adjuntan ficha: el modelo explica DC y modificadores sin dar consejo táctico no solicitado (0 filtraciones «recommended»).
- Portabilidad a aplicaciones web de mesa virtual: la exportación ONNX es consumible desde `@huggingface/transformers` con etiquetas de tirada estructuradas, facilitando su integración en clientes existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). El autor publica métricas propias:

| Métrica | BF16 (15,91 GB) | ONNX WebGPU (5,06 GB) | Retención |
|---|---:|---:|---:|
| Paridad estratificada (30 ítems) | 30/30 (100,0 %) | 30/30 (100,0 %) | 100,0 % |
| `roll_math` (6) | 6/6 | 6/6 | 100,0 % |
| `refusals_strict_v3` (6) | 6/6 | 6/6 | 100,0 % |
| `realworld_v1` (6) | 6/6 | 6/6 | 100,0 % |
| `appendix_v1` tiradas de criatura (6) | 6/6 | 6/6 | 100,0 % |
| `combat_mechanics_v1` (6) | 6/6 | 6/6 | 100,0 % |
| Mecánicas 2024 flagship (6) | referencia | 6/6 (100,0 %) | 100,0 % |
| Cumplimiento Voice Card (30) | 100,0 % | 100,0 % (30/30) | 100,0 % |

Otras cifras reportadas en la model card: 97,9 % en mecánicas «long-tail» no vistas, 48,4 % en 478 ítems de Q&A juzgados a ciegas (+13,4 pp sobre `v2.0.0`) y 100,0 % en Voice Card (1.211/1.211). No se comparan con modelos externos.

## Requisitos de hardware

- VRAM estimada: 5,06 GB de pesos ONNX; con overhead de runtime WebGPU, presupuestar unos 6-7 GB de memoria de GPU para la ejecución completa.
- No requiere servidor; se ejecuta en GPU del dispositivo mediante WebGPU en Chrome, Edge, Safari y Pixel (según el autor).
- GPU de sobremesa no documentadas específicamente para esta exportación; las versiones BF16 y GGUF del mismo modelo se dirigen a L4, A100, vLLM, Ollama, LM Studio y `llama.cpp`.
- No se reportan latencia ni throughput. Los shards < 1,80 GiB y los tensores ≤ 80,00 MiB están dimensionados para navegador, no para álgebra lineal acelerada de servidor.
- Opciones de despliegue: `@huggingface/transformers` con backend WebGPU; el mismo modelo existe en safetensors (vLLM/PyTorch), GGUF Q8_0 (Ollama, `llama.cpp`) y LiteRT-LM (Android nativo).

## Comparativa con modelos similares

| Versión | Formato | Tamaño | Destino | Licencia |
|---|---|---:|---|---|
| RollMind v2 4B (esta) | ONNX `q4f16` + FP16 PLE | 5,06 GB | Navegador WebGPU (transformers.js) | apache-2.0 |
| RollMind v2 4B | BF16 `.safetensors` | 15,91 GB | vLLM, PyTorch, L4/A100 | apache-2.0 |
| RollMind v2 4B | GGUF `Q8_0` | 7,93 GB | Ollama, LM Studio, `llama.cpp` | apache-2.0 |
| RollMind v2 4B | LiteRT-LM `wi8_emb4_b32` | 6,19 GiB | App Android nativa (GPU/CPU) | apache-2.0 |

No se dispone de datos de modelos comparables de propósito general (p. ej. gemma-4-E4B-it base) en la información proporcionada: solo se indica que fue el modelo base. Longitud de contexto y benchmarks externos: no disponibles.

## Limitaciones y advertencias

- El modelo solo está entrenado y documentado en inglés; no hay soporte multilingüe declarado.
- Es de turno único; no mantiene memoria conversacional entre turnos, lo que limita su uso como asistente continuado sin orquestación externa.
- Riesgo de alucinación en mecánicas no cubiertas por el dataset: el 48,4 % en 478 ítems de Q&A juzgados a ciegas indica una tasa alta de respuestas incorrectas fuera de los dominios entrenados.
- Dominio estrecho: reglas de D&D 2024 y PHB; fuera de ese ámbito su fiabilidad no está medida.
- La cuantización `q4f16` mantiene paridad en el paquete de 30 ítems, pero no hay evaluación exhaustiva fuera de ese conjunto; pueden aparecer degradaciones en casos no muestreados.
- No se documentan sesgos, evaluación de seguridad, ni uso comercial restringido más allá de la licencia Apache 2.0 (permite uso comercial, con las condiciones habituales de atribución).
- Al ejecutarse en WebGPU depende de la implementación del navegador y de la GPU del cliente; el rendimiento y la disponibilidad de memoria varían por dispositivo y no están medidos.
- La model card incluye la etiqueta `image-text-to-text` en Hugging Face, pero el paquete descrito es solo de texto; no se documentan capacidades de visión.

## Enlaces

- Repositorio ONNX: https://huggingface.co/ostamand/RollMind-v2-4b-ONNX
- Demo en navegador (Space): https://huggingface.co/spaces/ostamand/RollMind
- Versión BF16: https://huggingface.co/ostamand/RollMind-v2-4b
- Versión GGUF Q8_0: https://huggingface.co/ostamand/RollMind-v2-4b-GGUF
- Versión LiteRT-LM (Android): https://huggingface.co/ostamand/RollMind-v2-4b-LiteRT
- Modelo base: google/gemma-4-E4B-it (en Hugging Face)
