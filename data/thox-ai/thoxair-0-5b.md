# Thox-ai/ThoxAir-0.5B

## Resumen

ThoxAir-0.5B es un ajuste fino (SFT) de Qwen/Qwen2.5-0.5B-Instruct desarrollado por Thox-ai, orientado a funcionar en dispositivos de borde con recursos muy limitados (placas Allwinner A733, ESP32-S3 Sense o incluso un host PC modesto). El modelo está especializado en responder sobre hechos de producto y de empresa de THOX, con respuestas cortas y consistentes, y se distribuye tanto en safetensors (bf16 fusionado) como en GGUF cuantizado Q4_K_M (398 MB) y Q8_0 (531 MB), además de estar publicado en Ollama.

Con 494 millones de parámetros totales, es un modelo de texto en inglés pensado para inferencia local ("local-first") con ventanas de contexto de hasta 32 768 tokens según el dispositivo. Su relevancia actual radica en que permite ejecutar un asistente conversacional especializado en hardware con menos de 1 GB de RAM pico medida, sin depender de la nube.

La model card advierte explícitamente de que el ajuste degrada el rendimiento en matemáticas y en la coincidencia exacta de llamadas a herramientas respecto al modelo base, por lo que debe usarse para su dominio (asistencia sobre productos THOX) y no como sustituto generalista de Qwen2.5-0.5B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, decoder-only) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8 192 tokens en ThoxAir (4 GB); 32 768 tokens en ThoxMini, ThoxClip y ThoxKey |
| Tipos de cuantizacion | Q4_K_M (398 MB), Q8_0 (531 MB), safetensors en bf16 (988 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (Q4_K_M y Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct (arquitectura Qwen2, transformer decoder-only, 494 millones de parámetros) y aplica un ajuste supervisado (SFT) sobre el dataset propio Thox-ai/thox-factory-sft-v5. El adaptador fp-LoRA de la iteración Wave C.2 se fusionó con el modelo base mediante `merge_and_unload` en bf16, generando los pesos finales que se publican en este repositorio. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO.

El objetivo del entrenamiento no es mejorar las capacidades generales del base, sino inyectar hechos canónicos sobre productos y comportamiento de marca THOX, privilegiando respuestas breves y consistentes. De hecho, la evaluación publicada muestra una reducción notable de la longitud mediana de respuesta (de 260 a 86 tokens en GSM8K) y una caída de precisión en tareas matemáticas y de razonamiento, lo que confirma que el ajuste está especializado y no busca preservar el rendimiento generalista del base. No se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, con respuestas breves y consistentes.
- Especialización en hechos de producto y empresa THOX (conjunto de desarrollo GATE49: 47 de 49).
- Soporte de tool calling nativo: 95,2 % de llamadas realizadas en 146 prompts reservados; 11,6 % de coincidencia exacta.
- Detección de ausencia de herramienta aplicable: 88 % de no-llamar en 100 prompts sin herramienta relevante.
- Ejecución en dispositivos con recursos muy limitados (menos de 1 GB de RAM pico declarada en Ollama).
- No incluye visión, audio, ni modo de razonamiento extendido; la evaluación se realizó sin modo thinking.
- Razonamiento matemático y de arc-Challenge presentes pero degradados respecto al modelo base.

## Casos de uso

- Asistente conversacional embebido en dispositivos THOX (ThoxAir, ThoxMini, ThoxClip, ThoxKey): el modelo fue ajustado para responder sobre productos y quedarse por debajo de 1 GB de RAM pico, por lo que se puede servir localmente con Ollama en placas Allwinner A733 sin conexión a internet.
- Atención al cliente on-device: con 32 768 tokens de contexto en ThoxMini/Clip/Key, puede mantener conversaciones multi-turno sobre catálogo, garantías y uso de productos sin enviar datos a la nube.
- Routing de herramientas en un asistente local: con un 95,2 % de llamadas nativas, puede coexistir con un conjunto acotado de funciones (consulta de estado, ajustes de dispositivo, comandos) y evitar llamadas cuando no aplica (88 %).
- Generación de respuestas cortas para interfaces de voz o telegrama: la longitud mediana de respuesta (10 tokens en ARC, 86 en GSM8K) reduce el coste de síntesis de voz y el tiempo de turno.
- Despliegue en hosts con GPU consumer muy modestas o sin GPU: al pesar 398 MB en Q4_K_M y requerir ~732 MB de RAM pico en ThoxAir, permite pruebas y prototipos en portátiles modestos o incluso en un host de 8 GB.
- Entorno controlado con requisitos de privacidad: la licencia Apache-2.0 permite uso comercial y la inferencia local evita exponer datos de producto o usuario a servicios de terceros.
- Evaluación comparativa base vs. ajuste: útil como ejemplo reproducible de cómo un SFT específico degrada rendimiento generalista y mejora consistencia de dominio.

## Benchmarks y rendimiento

Evaluación estándar de THOX (mismas preguntas y semillas que el base; 150 ítems por conjunto; Ollama 0.40.26; sin modo thinking; hardware de medición: Apple M4 Pro):

| Test | Base (Qwen2.5-0.5B-Instruct) | ThoxAir-0.5B (ThoxQwen2.5-0.5B) |
|---|---|---|
| GSM8K accuracy | 32,0 % | 22,0 % |
| MATH L1–4 accuracy | 43,3 % | 40,0 % |
| ARC-Challenge accuracy | 44,7 % | 40,7 % |
| Tool calls: native call made | 93,2 % | 95,2 % |
| Tool calls: exact match | 24,7 % | 11,6 % |
| No call when no tool fits | 64,0 % | 88,0 % |
| GSM8K median reply tokens | 260 | 86 |
| MATH median reply tokens | 346 | 282 |
| ARC median reply tokens | 10 | 10 |

| Cuantización | Tamano | GSM8K | MATH L1–4 | ARC-C | Tool calls (native / exact) |
|---|---|---|---|---|---|
| Q4_K_M | 398 MB | 22,0 % | 40,0 % | 40,7 % | 95 % / 11,6 % |
| Q8_0 | 531 MB | no disponible | no disponible | no disponible | no disponible |

Notas de la model card: el modelo queda por debajo de su base en GSM8K, MATH L1–4, ARC-Challenge y coincidencia exacta de tool calling; el gate GATE49 (47 de 49) se midió anteriormente en un conjunto de desarrollo y no se repitió en esta evaluación. Los autores advierten de una incertidumbre aproximada de ±4 puntos en conjuntos de 150 ítems y ±7 en conjuntos de 50.

## Requisitos de hardware

- RAM pico medida en Ollama: 732 MB en ThoxAir (Q4_K_M, contexto 8 192) y 1 021 MB en ThoxMini, ThoxClip y ThoxKey (Q4_K_M, contexto 32 768).
- Tamaños de fichero: 398 MB (Q4_K_M), 531 MB (Q8_0), 988 MB (safetensors bf16).
- Dispositivos de referencia: Allwinner A733 con 4 GB o 12 GB de RAM, XIAO ESP32-S3 Sense como periférico, host PC de 8 GB para ThoxKey (el propio dispositivo RV1103 con 64 MB no ejecuta el modelo).
- No cabe en una ESP32-S3 Sense de forma autónoma: la placa Allwinner A733 del alojamiento ejecuta la inferencia; el ESP32-S3 actúa como periférico.
- Cabe con holgura en cualquier GPU consumer (RTX 2060 o superior) y también en CPU con llama.cpp u Ollama.
- Opciones de despliegue verificadas: Ollama (`Thox-ai/thoxqwen2.5-0.5b:latest`) y llama.cpp (GGUF). No hay datos publicados de vLLM ni TGI para este modelo, aunque la ficha de Hugging Face lo marca como compatible con text-generation-inference.
- Latencia y throughput: no disponibles en la información proporcionada; la evaluación se realizó en un Apple M4 Pro Mac, sin métricas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxAir-0.5B | 494 M | 8 192 – 32 768 segun dispositivo | GSM8K 22 %, MATH L1–4 40 %, ARC-C 40,7 %, tool exact 11,6 % | Apache-2.0 | Hugging Face, Ollama, GGUF |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494 M | 32 768 (modelo base) | GSM8K 32,0 %, MATH L1–4 43,3 %, ARC-C 44,7 %, tool exact 24,7 % | Apache-2.0 | Hugging Face, ampliamente soportado |
| Qwen/Qwen2.5-1.5B-Instruct | ~1 500 M | 32 768 | no disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| Otros ajustes SFT de 0,5 B para dominios de producto | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable con datos equivalentes en esta ficha es el propio modelo base: ThoxAir-0.5B rinde peor en tareas generales (matemáticas, razonamiento, coincidencia exacta de tool calls) pero mejor en consistencia de dominio y en evitar llamadas a herramientas innecesarias.

## Limitaciones y advertencias

- Rendimiento inferior al base en GSM8K (-10 puntos), MATH L1–4 (-3,3) y ARC-Challenge (-4,0): no usar como sustituto generalista de Qwen2.5-0.5B-Instruct.
- La coincidencia exacta de tool calls cae a 11,6 % frente al 24,7 % del base: el modelo tiende a emitir llamadas, pero el formato exacto no es fiable.
- Solo inglés: la ficha y los tags declaran `language: en`; no hay evidencia de capacidades multilingües.
- Sesgos no documentados; al ser un SFT sobre Qwen2.5-0.5B-Instruct hereda los sesgos del base, que no se han evaluado en esta ficha.
- Riesgo de alucinación presente en hechos de producto fuera del conjunto entrenado; la model card reporta 47/49 en un conjunto de desarrollo que no se ha re-medido.
- Limitación de contexto: 8 192 tokens en ThoxAir (4 GB) y 32 768 en los demás dispositivos; el contexto efectivo depende del despliegue.
- Licencia Apache-2.0, sin restricciones comerciales conocidas.
- El gate GATE49 se midió en desarrollo y no se ha replicado; la model card advierte también de incertidumbre estadística (±4 puntos con 150 ítems, ±7 con 50).
- Los números de la sección "About this model" proceden de una tarjeta anterior y no se re-midieron; solo los de la sección "Results" corresponden a la evaluación del 2026-12-29.
- El modelo es una fusión bf16 de un LoRA SFT; no se describen técnicas de mitigación de alucinación ni filtros de seguridad adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-0.5B
- Adapter Wave C.2: https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B-WaveC2
- Repositorio de pesos fusionados (registro de build): https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B-WaveC2-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset SFT: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Página de referencia de la tarjeta: https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B
