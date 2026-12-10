# saidthefox/systema-v6-qwen3-4b-GGUF

## Resumen

Systema v6 4B es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario saidthefox, diseñado específicamente para jugar a Systema Constructum, una taxonomía pública de todo lo que la humanidad ha creado. El modelo no es un asistente general, sino un componente especializado que archiva entradas, propone vínculos entre ellas y vota sobre los archivos de otros jugadores, emitiendo cada acción como una única línea de JSON.

El modelo parte de la base instructiva Qwen3-4B-Instruct-2507 (Apache-2.0) y se ha entrenado mediante LoRA de rango 16 sobre 3.740 ejemplos del registro público del juego, fusionados posteriormente en el modelo base. Se distribuye en formato GGUF cuantizado a 4 bits (Q4_K_M, aproximadamente 2,5 GB), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp. La versión de formato es v6 y data de diciembre de 2026.

Su relevancia es acotada pero clara: demuestra cómo un modelo pequeño de 4B parámetros puede especializarse en una tarea estructurada y con formato rígido (clasificación, propuesta de relaciones y juicio) con un conjunto de entrenamiento relativamente modesto. No obstante, el propio autor advierte de limitaciones serias: las etiquetas de entrenamiento son ruidosas y el modelo tiende a inventar ejemplos, por lo que "aceptado" no equivale a "verdadero".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4B (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información; la configuración de ejemplo usa 4096 tokens (`-c 4096`) |
| Tipos de cuantización | GGUF Q4_K_M (archivo `systema-v6-qwen3-4b-all-Q4_K_M.gguf`, ~2,5 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Qwen3-4B-Instruct-2507. El ajuste se realizó mediante LoRA de rango 16 sobre 3.740 ejemplos extraídos del registro público del juego Systema Constructum, y los adaptadores se fusionaron en el modelo base. El entrenamiento se hizo con el modo de razonamiento desactivado (thinking off), y la plantilla de chat incluida mantiene ese modo desactivado.

La tarea es de formato rígido: cada salida es una línea de JSON que representa un archivado, una propuesta de vínculo o un voto. El conjunto de evaluación consta de 426 ejemplos reservados (247 dictámenes, 97 entradas y 82 vínculos). No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO. La innovación principal no es arquitectónica, sino de especialización: adaptar un modelo instructivo pequeño a un protocolo de juego concreto mediante LoRA y cuantización a 4 bits para despliegue ligero.

## Capacidades

- Archivado de entradas en la taxonomía Systema Constructum, con salida en una línea de JSON.
- Propuesta de vínculos entre entradas existentes.
- Votación (dictamen) sobre los archivos de otros jugadores, emitiendo un juicio estructurado.
- Generación de JSON válido y completo dentro del límite de 420 tokens (según el autor: dictámenes 247/247, entradas 96/97, vínculos 82/82 en la versión de 4 bits).
- Modo de razonamiento desactivado por diseño; la plantilla de chat incluida lo mantiene apagado.
- No soporta tool calling ni function calling de propósito general.
- No está diseñado para agentes multi-step fuera del protocolo del juego.
- Capacidades multilingües limitadas al inglés.
- No dispone de visión ni audio.

## Casos de uso

- Automatización del archivado en Systema Constructum: el modelo recibe el prompt v6 del juego y devuelve una entrada bien formada en JSON, lista para validarse en la "puerta" del sistema.
- Propuesta de relaciones entre entradas: dado un par de entradas, genera un vínculo estructurado que los jugadores pueden revisar; útil para mantener la taxonomía conectada a escala.
- Votación asistida sobre dictámenes: el modelo emite un juicio balanceado (72% de precisión balanceada frente al tribunal en precisión completa) que puede usarse como segunda opinión o como filtro previo a la revisión humana.
- Integración en el panel de juego: al cargarse en cualquier aplicación basada en llama.cpp, el panel de juego puede apuntar directamente al GGUF y usar el modelo como oponente o asistente.
- Evaluación de pipelines de formato estructurado: sirve como banco de pruebas para medir la fiabilidad de JSON de un modelo 4B cuantizado en una tarea con protocolo estricto.
- Despliegue en hardware modesto: con un archivo de ~2,5 GB y contexto de 4096 tokens, puede ejecutarse en portátiles y equipos sin GPU dedicada mediante llama.cpp.
- Investigación sobre ruido en etiquetas: el caso documenta cómo un modelo aprende los sesgos de su fuente de supervisión (el tribunal del juego), útil para estudiar la propagación de errores en ajustes finos supervisados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 426 ejemplos reservados (247 dictámenes, 97 entradas, 82 vínculos). Las cifras de dictamen son precisión balanceada (media entre detectar un avance y detectar una huelga; una moneda al aire puntúa 50%).

| Métrica | Precisión completa | Q4_K_M (llama.cpp) |
|---|---|---|
| Dictamen vs. el tribunal | 72% | 66% |
| Dictamen vs. auditoría ciega | 58% | no disponible |
| Dictamen donde ambos coinciden | 77% | no disponible |
| Entradas aceptadas por la puerta | 81% | no disponible |
| JSON completo y válido (dictámenes) | no disponible | 247/247 |
| JSON completo y válido (entradas) | no disponible | 96/97 |
| JSON completo y válido (vínculos) | no disponible | 82/82 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa ~2,5 GB; con contexto de 4096 tokens y overhead de llama.cpp, se estima un uso de memoria en torno a 3-4 GB (estimación, no dato del autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles, aunque el modelo es pequeño y no requiere hardware de gama alta.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (llama-server, con `--jinja`), y por extensión cualquier aplicación basada en llama.cpp que cargue GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Systema v6 4B | 4B | no disponible | Juego Systema Constructum (JSON) | apache-2.0 | GGUF |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Asistente general | apache-2.0 | safetensors, GGUF |
| Qwen3-8B-Instruct | 8B | no disponible | Asistente general | apache-2.0 | safetensors, GGUF |

La comparación directa con alternativas especializadas en la misma tarea no está disponible, ya que Systema Constructum es un juego concreto sin otros modelos publicados conocidos. Frente a su modelo base, Systema v6 4B sacrifica generalidad a cambio de adherencia al formato v6 y de un rendimiento medido en la tarea específica.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento son ruidosas: una reauditoría ciega coincidió con el tribunal en solo el 59% de los 247 dictámenes, y el modelo copia ese hábito.
- "Aceptado" no significa "verdadero": la puerta valida el formato, pero el modelo inventa ejemplos; hay que revisar lo que archiva antes de aprobarlo.
- Los vínculos no tienen respuesta de "sin relación": ante dos entradas no relacionadas, el modelo propondrá un vínculo de todos modos.
- Un solo formato: espera los prompts v6 del juego y no es un asistente general.
- Las entradas que superan los 420 tokens se truncan y no se parsean; hay que elevar el límite de tokens si la aplicación lo permite.
- La cuantización a 4 bits reduce la precisión de dictamen (del 72% al 66%).
- Idioma limitado al inglés.
- Riesgo de alucinación en los ejemplos que genera dentro de las entradas.
- Licencia Apache-2.0: permite uso comercial, pero el modelo hereda las limitaciones descritas y no debe usarse como asistente general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saidthefox/systema-v6-qwen3-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Juego Systema Constructum: https://systema.quartermachines.website
- Contacto del autor: systema@quartermachines.website
