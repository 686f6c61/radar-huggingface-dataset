# wesjos/Qwen3.8-27B-GrumpyCoder-LoRA-GGUF

## Resumen

Qwen3.8-27B-GrumpyCoder-LoRA-GGUF es un adaptador LoRA en formato GGUF publicado por el usuario wesjos sobre el modelo base Qwen/Qwen3.8-27B. No se trata de un modelo completo, sino de un delta de bajo rango que debe montarse en tiempo de ejecución sobre los pesos del modelo base mediante `llama.cpp`; por sí solo no puede cargarse ni ejecutarse. Su propósito es imponer un registro de personalidad concreto: un "ingeniero senior gruñón", directo, impaciente y seco, orientado a roleplay y conversación.

El adaptador contiene 10.485.760 parámetros entrenables, lo que representa aproximadamente el 0,038 % de los 27.780 millones de parámetros del modelo base. El repositorio pesa prácticamente 0 GB porque solo aloja el fichero LoRA en f16 (alrededor de 21 MB) junto con la plantilla de chat. Está etiquetado con licencia Apache-2.0 y declara soporte para inglés y chino.

Su relevancia es acotada pero clara para quien trabaja con despliegues locales: demuestra un patrón de personalización modular en el que el estilo se inyecta como un adaptador de 21 MB sobre un GGUF cuantizado Q4_K_M, sin necesidad de re-fusionar ni redistribuir el modelo completo. Es útil como ejemplo técnico de LoRA en runtime y como base para experimentos de persona y roleplay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.8; arquitectura interna del GGUF etiquetada como `qwen35` |
| Parametros totales | 10.485.760 parametros entrenables (adaptador); modelo base: 27.780 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en f16; base recomendada UD-Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador `general.type = adapter`, `adapter.type = lora`) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango r=16 y alpha=32 embebido, lo que produce una escala de ejecución de 2.0. Los módulos objetivo son `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 16 capas de atención completa del modelo base (capas 3, 7, 11 hasta 63). Consta de 128 tensores en f16 y se distribuye como un único fichero GGUF de 20.980.928 bytes.

No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card describe el adaptador como un ajuste de estilo orientado a "brevity-first, expert-voice, sycophancy-punished", es decir, un registro seco y directo con supresión de fórmulas de cortesía y de adulación. Se incluye una plantilla de chat (`chat_template.jinja`) con la que fue entrenado, necesaria para reproducir el comportamiento previsto.

## Capacidades

- Generación de texto conversacional con un registro de personalidad marcado: tono seco, directo, sin preámbulos ni cortesías.
- Roleplay de personaje ("ingeniero senior gruñón") en inglés y chino.
- Respuestas técnicas sobre arquitectura de modelos, capas y entrenamiento, manteniendo el estilo de persona.
- Uso de herramientas (tool calling) en un arnés de agente, según las demos incluidas.
- Ejecución de código en el bucle del agente: escritura de scripts, ejecución y recuperación ante errores (demo de `pizza.py` y corrección de una ruta en Windows).
- Conversación multi-turno con contexto de sistema (por ejemplo, `you are rudy`).
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente de desarrollo con personalidad definida: montar el adaptador sobre el GGUF base en `llama-server` con `--lora` para obtener respuestas técnicas directas sin fórmulas de cortesía, útil en entornos donde se prioriza la concisión.
- Roleplay y experiencias conversacionales: el adaptador está entrenado específicamente para un personaje concreto, por lo que encaja en demos de chat, prototipos de compañeros virtuales o pruebas de consistencia de persona.
- Evaluación de técnicas LoRA en runtime: sirve como caso de estudio reproducible de cómo inyectar un delta de 21 MB sobre un modelo cuantizado sin re-fusionar pesos, comparando el resultado con la variante PEFT y la versión fusionada.
- Arnés de agentes con tool calling: las demos muestran ejecución de scripts y corrección de errores; el adaptador puede integrarse en pipelines de agentes locales que necesiten un tono experto y escueto.
- Atención al cliente técnica en inglés o chino: para escenarios donde se prefiera un estilo franco y sin rodeos, con la advertencia de que el tono gruñón puede no ser adecuado para todos los públicos.
- Experimentación multilingüe EN/ZH: comparar la persistencia del estilo de persona entre ambos idiomas declarados, un caso habitual en investigación de adaptadores de estilo.
- Base para ajustes de persona derivados: al ser Apache-2.0 y un adaptador pequeño, puede servir de punto de partida para entrenar variantes de registro sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa unos 21 MB en f16; el requisito real lo marca el modelo base de 27.780 millones de parámetros.
- Con cuantización Q4_K_M (la recomendada en la model card), el GGUF base ronda los 16-17 GB, por lo que se necesita al menos esa VRAM para cargarlo completo en GPU.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para Q4_K_M con contexto moderado; para contextos largos o cuantizaciones mayores se requiere más VRAM.
- Cabe en GPU de consumo de gama alta (RTX 4090, RTX 3090 con 24 GB) usando Q4_K_M y limitando la ventana de contexto; en GPUs de 12-16 GB requeriría cuantizaciones más agresivas u offloading a CPU.
- Despliegue: `llama.cpp` (`llama-server` con `--lora`) es la vía documentada; también es posible usar el checkpoint PEFT con `peft` sobre el base en bf16, o la versión fusionada en BF16 (55,6 GB).
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-GrumpyCoder-LoRA-GGUF (este) | 10,5 M entrenables (base 27,78 B) | No disponible | GGUF LoRA | Apache-2.0 | Adaptador de persona en runtime |
| Qwen3.8-27B-GrumpyGuy-LoRA (PEFT) | 10,5 M entrenables (base 27,78 B) | No disponible | PEFT | Apache-2.0 | Mismo adaptador, montado con `peft` |
| Qwen3.8-27B-GrumpyGuy (fusionado) | 27,78 B | No disponible | BF16 safetensors | Apache-2.0 | Mismos pesos fusionados en el base (55,6 GB) |
| Qwen/Qwen3.8-27B (base) | 27,78 B | No disponible | Safetensors/GGUF | Apache-2.0 | Sin personalidad añadida |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el GGUF del modelo base y `llama.cpp` con soporte de `--lora`; no puede cargarse por sí solo.
- El estilo "gruñón" es intencionadamente seco e impaciente; puede resultar inadecuado para atención al cliente, entornos educativos o públicos sensibles.
- Riesgo de alucinación heredado del modelo base, no mitigado por el adaptador; las respuestas técnicas deben verificarse.
- Idiomas declarados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- No se especifican datos de entrenamiento, por lo que no puede evaluarse el sesgo introducido por el dataset de persona.
- La longitud de contexto no está indicada en la información disponible; conviene consultar la del modelo base antes de desplegar.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar también los términos del modelo base Qwen3.8-27B.
- El adaptador solo modifica las proyecciones de atención de 16 capas; capacidades como tool calling dependen del modelo base, no del adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wesjos/Qwen3.8-27B-GrumpyCoder-LoRA-GGUF
- Adaptador PEFT original: https://huggingface.co/wesjos/Qwen3.8-27B-GrumpyGuy-LoRA
- Versión fusionada en BF16: https://huggingface.co/wesjos/Qwen3.8-27B-GrumpyGuy
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF del modelo base (recomendado en la model card): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
