# quantilimited/rune-1

## Resumen

Rune 1 es un modelo de lenguaje de código abierto especializado en programación profunda, publicado por Quanti AI (cuenta `quantilimited`) como un fine-tune de Qwen4-35B-A3B. Se distribuye en dos builds: un checkpoint fusionado cuantizado en 4 bits (NF4) en este repositorio, de 64,1 GB repartidos en dos shards, y un merge completo en 16 bits (BF16) en `quantilimited/rune-1-bf16`, de 114 GB en 33 shards. La arquitectura es un transformer con mezcla dispersa de expertos (MoE) de 35B parámetros totales y 3,2B activos por token.

El modelo resuelve el problema de asistencia de código a escala de repositorio sin depender de APIs alojadas: fue entrenado sobre un corpus privado de 400.000 ejemplos de trabajo de software real (lecturas de repositorio completo, ediciones entre ficheros, correcciones guiadas por tests y reparación de builds), con supervisión solo sobre la respuesta en filas empaquetadas de 24k tokens. Su relevancia actual radica en que ofrece inferencia rápida (solo 3,2B parámetros activos por token) y un formato de 4 bits que cabe en una GPU de 24 GB, algo que un modelo denso de calidad equivalente no permitiría.

La licencia es Apache 2.0, heredada del modelo base Qwen4-35B-A3B (© 2026 Alibaba Cloud), y se declara como una publicación independiente de Quanti AI, no oficial de Qwen ni de Alibaba Cloud.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla dispersa de expertos (MoE), tipo `qwen4_moe` |
| Parámetros totales | 35B |
| Parámetros activos | 3,2B por token |
| Longitud de contexto | no disponible (el entrenamiento usó filas empaquetadas de 24k tokens; la ventana de inferencia no se especifica) |
| Tipos de cuantización | 4-bit NF4 (este repo) y 16-bit BF16 (repo `rune-1-bf16`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`, requiere `bitsandbytes` para el build 4-bit) |

Datos adicionales: tamaño del repo 64,1 GB (dos shards); pipeline `text-generation`; etiquetas `image-text-to-text`, `code`, `coding`, `deep-coding`, `moe`, `4-bit`, `quantized`, `conversational`; compatibilidad con endpoints. El recuento de parámetros figura como no verificado en la información de Hugging Face.

## Arquitectura y entrenamiento

Rune 1 es un transformer de mezcla de expertos dispersa: de los 35B parámetros totales solo se activan 3,2B por token, lo que reduce el coste computacional por paso de decodificación frente a un modelo denso del mismo tamaño. El checkpoint de este repositorio es un merge cuantizado en 4 bits NF4 pensado para una GPU de 24 GB (unos 22 GB de memoria de GPU), mientras que el merge BF16 de 114 GB está pensado para una GPU de 80 GB con offload a CPU o para dos GPU de 80 GB. En ambos builds la tabla de n-gramas permanece en 16 bits en RAM de host (unos 41 GB), un detalle operativo importante para el despliegue.

El entrenamiento se realizó sobre un corpus privado de deep-coding con 400.000 ejemplos de trabajo de software real: lecturas de repositorio completo, ediciones entre ficheros, correcciones guiadas por tests y reparación de builds. La supervisión se aplicó únicamente sobre los tokens de respuesta, en filas empaquetadas de 24k tokens. La model card no detalla el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos figuran como no disponibles. Tampoco se documentan innovaciones técnicas específicas más allá de la propia arquitectura MoE y la cuantización NF4.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat (`apply_chat_template`).
- Programación y refactorización de código a través de múltiples ficheros.
- Razonamiento a escala de repositorio: localización del fichero, la función y la corrección adecuados.
- Corrección guiada por tests y reparación de builds, según el corpus de entrenamiento.
- Capacidad de "deep coding" declarada en las etiquetas del modelo.
- Etiqueta `image-text-to-text` presente en los metadatos de Hugging Face, aunque la model card no describe capacidades de visión ni se documenta su funcionamiento.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo de razonamiento (thinking): la evaluación de GPQA-Diamond se realizó con "thinking off"; no se documenta un modo thinking activable.

## Casos de uso

- Asistencia de código local y privada: el modelo puede ejecutarse en una GPU de 24 GB con el build 4-bit, de modo que el código del usuario no sale de la máquina ni se envía a una API alojada; es adecuado para entornos con requisitos de confidencialidad.
- Refactorización multi-fichero: el entrenamiento sobre ediciones entre ficheros y lecturas de repositorio completo permite pedirle cambios que abarcan varios módulos de un proyecto, no solo funciones aisladas.
- Corrección guiada por tests: el corpus incluye correcciones test-driven, por lo que encaja en flujos donde se le proporciona un test que falla y el código relevante para que proponga el arreglo.
- Reparación de builds: el entrenamiento cubre reparación de builds, útil para diagnosticar y corregir errores de compilación o de configuración en pipelines de integración continua.
- Localización de código en repositorios grandes: el modelo está entrenado para "encontrar el fichero, la función y la corrección correctos", lo que sirve para tareas de navegación y búsqueda semántica dentro de un repositorio.
- Generación de scripts y utilidades: con 3,2B parámetros activos por token la decodificación es rápida, adecuada para generar scripts puntuales (por ejemplo, deduplicar un JSONL por hash de registro, como en el ejemplo de la model card) con baja latencia.
- Despliegue en endpoints compatibles: el modelo está marcado como `endpoints_compatible`, por lo que puede servirse tras una interfaz compatible con la API de Hugging Face Endpoints.

## Benchmarks y rendimiento

La model card indica que no se ha publicado ninguna ejecución oficial de Terminal-Bench ni de FrontierCode-AA para Rune 1; su fila en Terminal-Bench 4.1 figura como pendiente. Las mediciones propias disponibles se hicieron sobre el build BF16 cargado en 4 bits en una A100-80GB con el harness del autor:

| Medición | Rune 1 (ciclo 1) | Configuración |
|---|---|---|
| GPQA-Diamond | 42,2% (19/45) | 45 de 198 preguntas antes de agotar el presupuesto de tiempo; 10 respuestas sin letra impresa (19 de 35 respuestas parseadas correctas); opciones barajadas por pregunta, thinking off, línea de respuesta primero |
| Holdout en dominio | loss 0,2799 · ppl 1,323 | 60 registros reservados, 211.531 tokens, tope de 4.096 tokens por registro, solo tokens de respuesta |
| Holdout de entrenamiento | loss 0,37 → 0,0144 | evaluación empaquetada de 8k del propio entrenamiento |

Contexto de Terminal-Bench 4.1 (tablero oficial de tbench.ai, 18 de diciembre de 2026; los harness, el esfuerzo de razonamiento y los agentes difieren por fila, por lo que las comparaciones entre harness son aproximadas):

| Modelo | Terminal-Bench 4.1 | Harness · esfuerzo | Fuente |
|---|---|---|---|
| Copilot Fusion | 71,2% | GitHub Copilot · max | tbench.ai |
| GPT-6.3 Astra | 68,2% | Codex · max | tbench.ai |
| Claude Opus 5.5 | 65,8% | Claude Code · max | tbench.ai |
| Claude Fable 5.2 | 65,8% | Claude Code · max | tbench.ai |
| Gemini 4 Carbon | 64,5% | Antigravity CLI · high | tbench.ai |
| Claude Sonnet 5.5 | 63,9% | Claude Code · max | tbench.ai |
| DeepSeek V4.1 Flash 1214 | 57,0% | Claude Code · max | tbench.ai |
| Claude Opus 5 | 53,3% | Claude Code · xhigh | tbench.ai |
| Qwen4 Max | 45,2% | mini-swe-agent · xhigh | tbench.ai |
| Claude Haiku 4.5 (Thinking) | 43,8% | Vals AI | Vals AI |
| Claude Haiku 5.5 | 40,0% | Claude Code · max | tbench.ai |
| Qwen3.8-Max-0902 | 27,0% | Claude Code · max | tbench.ai |
| Claude Opus 4.8 | 23,6% | Claude Code · max | tbench.ai |
| Qwen4-35B-A3B | 21,2% | Artificial Analysis · xhigh | Artificial Analysis |
| Rune 1 (ciclo 1) | pendiente | harness oficial: próximo ciclo | — |

Qwen3.8-27B no tiene fila en Terminal-Bench 4.1; su puntuación publicada de Terminal-Bench 2.1 es 73,0% (ejecución del proveedor, Alibaba) sobre un conjunto de tareas distinto, por lo que no es comparable directamente.

## Requisitos de hardware

- VRAM para inferencia: unos 22 GB de GPU con el build 4-bit NF4 en una tarjeta de 24 GB; el build BF16 (114 GB de pesos) requiere una GPU de 80 GB con offload a CPU o dos GPU de 80 GB.
- RAM de host: unos 41 GB en ambos builds, porque la tabla de n-gramas permanece en 16 bits en memoria de host.
- GPU recomendadas: A100-80GB (usada en las mediciones del autor), dos GPU de 80 GB para el build BF16; el build 4-bit está diseñado para una GPU de 24 GB.
- GPU de consumo: el build 4-bit cabe en tarjetas de 24 GB (por ejemplo, RTX 4090 o RTX 3090) siempre que se disponga de los ~41 GB de RAM de host para la tabla de n-gramas; el build BF16 no cabe en GPU de consumo.
- Opciones de despliegue: `transformers` con `bitsandbytes` para el build 4-bit (obligatorio en ese build); el build BF16 se carga igual sin `bitsandbytes`. El modelo está marcado como `endpoints_compatible`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no se publican cifras concretas; la model card solo afirma que la inferencia es rápida gracias a los 3,2B parámetros activos por token.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rune 1 (4-bit NF4) | 35B / 3,2B | no disponible | GPQA-Diamond 42,2% (19/45, thinking off); Terminal-Bench 4.1 pendiente | Apache 2.0 | Hugging Face, 64,1 GB en 2 shards |
| Rune 1 (BF16) | 35B / 3,2B | no disponible | igual que arriba (medido sobre este build cargado en 4 bits) | Apache 2.0 | Hugging Face, 114 GB en 33 shards |
| Qwen4-35B-A3B (base) | 35B / 3,2B | no disponible | Terminal-Bench 4.1: 21,2% (Artificial Analysis · xhigh) | Apache 2.0 | Hugging Face |
| Qwen4 Max | no disponible | no disponible | Terminal-Bench 4.1: 45,2% (mini-swe-agent · xhigh) | no disponible | no disponible |
| Claude Haiku 5.5 | no disponible | no disponible | Terminal-Bench 4.1: 40,0% (Claude Code · max) | propietaria | API |

La comparación directa más relevante es con su modelo base Qwen4-35B-A3B: Rune 1 es un fine-tune de deep-coding sobre el mismo esqueleto MoE de 35B/3,2B, pero no hay aún una fila propia en Terminal-Bench 4.1 que permita cuantificar la mejora. Frente a modelos frontera de código (Copilot Fusion, GPT-6.3 Astra, Claude Opus 5.5) las diferencias de tamaño son de un orden de magnitud (35B frente a 200B+ según la propia model card) y la comparación de rendimiento no es posible con los datos disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se publica una evaluación de alucinación; como modelo de código, existe riesgo de generar APIs, rutas de fichero o funciones inexistentes, especialmente fuera del dominio del corpus de entrenamiento.
- Idioma: el modelo declara únicamente inglés (`en`); no hay soporte documentado de castellano ni de otros idiomas.
- Contexto: la ventana de inferencia no está especificada; el entrenamiento usó filas de 24k tokens y la evaluación en dominio aplicó un tope de 4.096 tokens por registro.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B (Apache 2.0, © 2026 Alibaba Cloud) y se distribuye con ficheros LICENSE y NOTICE que deben conservarse; es una publicación independiente de Quanti AI, no oficial de Qwen ni de Alibaba Cloud.
- Requisito de memoria de host: la tabla de n-gramas en 16 bits exige unos 41 GB de RAM de host incluso con el build 4-bit, lo que puede impedir el despliegue en máquinas con menos memoria aunque la GPU sea suficiente.
- Dependencia de `bitsandbytes` en el build 4-bit: sin esa librería el checkpoint cuantizado no carga.
- Cifras de benchmark limitadas: la medición de GPQA-Diamond se hizo sobre 45 de 198 preguntas (19/45, con 10 respuestas sin letra parseable) y con thinking off; no debe extrapolarse como rendimiento completo del modelo.
- Estado de benchmarks: no hay ejecución oficial de Terminal-Bench ni de FrontierCode-AA para Rune 1; cualquier comparación con modelos frontera es prematura.
- Recuento de parámetros no verificado por Hugging Face y modelo con muy poca tracción en la plataforma (69 descargas, 0 likes en el momento de la consulta), lo que implica poca validación comunitaria.
- La etiqueta `image-text-to-text` aparece en los metadatos sin documentación que la respalde; no debe asumirse capacidad de visión.

## Enlaces

- Repositorio Hugging Face (build 4-bit): https://huggingface.co/quantilimited/rune-1
- Repositorio Hugging Face (build BF16): https://huggingface.co/quantilimited/rune-1-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tablero oficial de Terminal-Bench: tbench.ai (18 de diciembre de 2026, citado en la model card)
- Fuente de la fila de Qwen4-35B-A3B: Artificial Analysis (citada en la model card)
- Fuente de la fila de Claude Haiku 4.5 (Thinking): Vals AI (citada en la model card)
