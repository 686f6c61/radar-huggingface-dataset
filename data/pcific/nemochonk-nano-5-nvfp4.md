# PCIFIC/NemoChonk-Nano-5-NVFP4

## Resumen

NemoChonk-Nano-5-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario PCIFIC. Se trata de una mezcla de expertos (MoE) de 95.000 millones de parámetros totales con 7.000 millones activos, orientada a inferencia en una única GPU NVIDIA RTX PRO 6000 Blackwell (96 GiB ECC GDDR7) mediante el runtime `NemoChunk-Nano-PB6000`.

El empaquetado es específico para la arquitectura Blackwell (`sm_120a`): pesos en NVFP4 (4 bits en coma flotante con escalas FP8 por bloques de 16), cabeza del modelo de lenguaje en FP8 E4M3 exacta y codificador de visión Pixtral de 30 capas en BF16. El repositorio ocupa 61,2 GB e incluye un formato plano de pesos (`.ncbin`) pensado para carga directa en VRAM en aproximadamente 1,5 segundos en frío.

Su relevancia radica en demostrar un flujo de cuantización agresiva (4 bits) sobre un MoE multimodal grande manteniendo una cabeza LM en precisión verificable y pesos de borrador MTP nativos para decodificación especulativa, todo ello bajo la licencia Mistral 5 Ecosystem Open-Weight.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, multimodal con codificador de vision Pixtral |
| Parametros totales | 95B (segun nombre y modelo base) |
| Parametros activos | 7B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits con escalas FP8 por bloque de 16), FP8 E4M3 (cabeza LM), BF16 (codificador de vision) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | `.ncbin` plano (dividido en 3 partes de ~18 GiB), `safetensors` para el codificador de vision, `lm_head_delta_l2.bin`, `tekken.json`, `params.json` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Mistral con 95B de parámetros totales y 7B activos, emparejado con un codificador de visión Pixtral de 30 capas. Este checkpoint concreto no es un entrenamiento nuevo, sino una cuantización y reempaquetado del modelo base: los pesos del LM se convierten a NVFP4 con escalas FP8 por bloques de 16, la cabeza LM se mantiene en FP8 E4M3 exacta (con un fichero de deltas L2 por fila para verificación en dos pasadas) y el codificador de visión se conserva en BF16.

El tokenizador es el oficial Mistral v15 Tekken con un vocabulario de 262.144 tokens. El paquete incluye además pesos de borrador MTP (multi-token prediction) nativos, lo que habilita decodificación especulativa dentro del runtime `NemoChunk-Nano-PB6000`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo multimodal, con codificador de visión Pixtral de 30 capas.
- Modos de esfuerzo de razonamiento configurables mediante `reasoning_effort` con valores `low`, `high` y `max` (por defecto `high`).
- Decodificación especulativa nativa gracias a los pesos de borrador MTP incluidos.
- Muestreo recomendado por Mistral: `temperature = 1.0`, `top_p = 1.0`, `min_p = 0.005`.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia multimodal en una sola GPU: el checkpoint está diseñado para cargarse completo en una RTX PRO 6000 Blackwell de 96 GiB y ejecutar tareas de visión y lenguaje sin sharding, gracias al empaquetado plano `.ncbin` con arranque en frío de ~1,5 s.
- Servicio de razonamiento con presupuesto ajustable: el parámetro `reasoning_effort` permite alternar entre modos `low`, `high` y `max` para equilibrar latencia y profundidad de razonamiento en función de la carga.
- Despliegue de bajo coste por token en MoE: al activar solo 7B de los 95B parámetros, el modelo reduce el coste computacional por token frente a un denso de tamaño equivalente, adecuado para cargas de producción con alta concurrencia.
- Generación acelerada con decodificación especulativa: los pesos MTP incluidos permiten integrar borradores en el runtime `NemoChunk-Nano-PB6000` para reducir la latencia por token en generación autoregresiva.
- Análisis de documentos e imágenes: el codificador Pixtral en BF16 permite extraer información de capturas, diagramas o documentos escaneados combinándolo con el LM en NVFP4.
- Evaluación de cuantización NVFP4 en Blackwell: útil para investigadores que quieran medir la pérdida de calidad de NVFP4 frente al modelo base en BF16 y validar la verificación en dos pasadas de la cabeza LM mediante `lm_head_delta_l2.bin`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU objetivo: NVIDIA RTX PRO 6000 Blackwell (96 GiB ECC GDDR7) en una sola tarjeta.
- VRAM estimada: el peso plano NVFP4 + FP8 LM head ocupa ~53,85 GiB; el codificador de visión BF16 añade ~3,2 GiB; el total del repositorio es de 61,2 GB.
- Arquitectura de GPU requerida: `sm_120a` (Blackwell). No es compatible con Ampere, Ada ni Hopper sin reempaquetado.
- No cabe en GPUs de consumo (RTX 4090, 5090, etc.) por tamaño y por soporte de instrucciones NVFP4.
- Despliegue: runtime `NemoChunk-Nano-PB6000` (el único mencionado en la model card). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: arranque en frío de ~1,5 s directo a VRAM. Throughput y latencia por token: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-5-NVFP4 | 95B totales / 7B activos | no disponible | NVFP4 + FP8 + BF16 | Mistral 5 Ecosystem Open-Weight | Hugging Face (PCIFIC) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | BF16 (presumible) | Mistral 5 Ecosystem Open-Weight | Hugging Face (Mistral) |
| Otros MoE de ~100B (p. ej. familia Mixtral) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con el modelo base sin cuantizar: mismo tamaño y licencia, pero el checkpoint NVFP4 reduce el espacio de pesos a ~53,85 GiB para caber en una sola GPU Blackwell, a cambio de requerir hardware `sm_120a` y un runtime específico.

## Limitaciones y advertencias

- Hardware muy restrictivo: solo funciona en GPUs Blackwell `sm_120a` con soporte NVFP4; no es portable a otras arquitecturas sin reconversión.
- Runtime propietario: depende de `NemoChunk-Nano-PB6000`, no de stacks estándar como vLLM o llama.cpp.
- Cuantización a 4 bits: aunque la cabeza LM se mantiene en FP8 exacta, los pesos NVFP4 pueden introducir degradación de calidad frente al modelo base en BF16; no hay benchmarks publicados que la cuantifiquen.
- Licencia: Mistral 5 Ecosystem Open-Weight License, con posibles restricciones de uso comercial que deben revisarse antes de producción.
- Idiomas soportados no documentados en la ficha.
- Longitud de contexto no documentada; no asumir ventanas largas sin verificar `params.json`.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; aplican los del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/PCIFIC/NemoChonk-Nano-5-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
