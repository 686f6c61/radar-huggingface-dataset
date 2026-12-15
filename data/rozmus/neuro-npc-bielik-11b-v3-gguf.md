# rozmus/neuro-npc-bielik-11b-v3-GGUF

## Resumen

`rozmus/neuro-npc-bielik-11b-v3-GGUF` es una cuantización GGUF de un ajuste fino sobre `speakleash/Bielik-11B-v3.0-Instruct`, un modelo de 11 000 millones de parámetros orientado a polaco. El autor lo ha entrenado con QLoRA y DPO para desempeñar tres roles simultáneos dentro de un RPG de texto para terminal llamado Neuro Processor: dar voz a personajes (NPC), narrar rondas de combate como máster de juego y resolver tareas estructuradas de "mente" (comprensión de la intención del jugador, extracción de hechos, detección de objetos inventados) devolviendo JSON.

La relevancia del modelo es de nicho pero muy concreta: demuestra que un único modelo local de 11B puede sustituir a varios modelos especializados en un juego, con un protocolo de prompts muy definido (ChatML con bloques `[GRA]` que inyectan las decisiones ya tomadas por el motor del juego) y verificación determinista de la salida. El autor reporta mejoras significativas frente a la versión anterior del mismo setup en conversaciones, prompts de otros juegos y un conjunto de test independiente, aunque no hay benchmarks académicos publicados.

El modelo está publicado bajo licencia Apache 2.0, solo soporta polaco y se distribuye en formato GGUF con plantilla y parámetros listos para Ollama (contexto 8192, temperatura 0.7, top_p 0.9, sin penalización de repetición).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Bielik-11B-v3.0-Instruct); detalles internos no disponibles |
| Parametros totales | 11B (según el nombre del modelo base; no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens (configurado en la plantilla de Ollama) |
| Tipos de cuantizacion | GGUF; el ejemplo de uso emplea Q5_K_M, no se listan todas las variantes |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamaño del repo: 7.9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `speakleash/Bielik-11B-v3.0-Instruct`, un transformer decoder-only de 11B parámetros entrenado para polaco. Sobre esa base, el autor aplica un ajuste fino con QLoRA y una etapa de DPO (etiquetas declaradas en el repositorio). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni los hiperparámetros de QLoRA/DPO.

La innovación técnica no está en la arquitectura sino en el protocolo de interacción: el motor del juego decide todos los resultados (precios, impactos, quién sabe qué) y el modelo solo verbaliza la decisión o rellena un esquema JSON. Los prompts de personaje usan ChatML y cada mensaje del jugador termina con un bloque `[GRA]` que describe la decisión del juego, el estado de la conversación y restricciones de formato (por ejemplo, "responde como máximo en tres frases cortas, escribe los números con cifras"). Las tareas de "mente" reciben su propio system prompt con un esquema JSON cuyas claves deben mantenerse en el orden enviado. El juego valida la salida (importes, nombres, citas) antes de mostrarla al jugador. Aproximadamente una quinta parte de los datos de entrenamiento proviene de convenciones de NPC de otros juegos y mods (Skyrim/Mantella, cartas de SillyTavern, NPC que responden en JSON, narrador de aventura).

## Capacidades

- Generación de texto en polaco con registro de personaje: líneas breves precedidas de una etiqueta de estado de ánimo (`[kpina]`, `[spokój]`, etc.).
- Narración de rondas de combate como máster de juego a partir de un protocolo estructurado.
- Tareas JSON de "mente": interpretar la intención del jugador (oferta, venta, persuasión), registrar hechos nuevos de una conversación, detectar objetos inventados por un tendero, recordar lo que un personaje dijo sobre sí mismo y detectar una petición de rescate.
- Mantenimiento de la persona gramatical solicitada en el prompt (tuteo o tercera persona) en el narrador de aventura.
- Comprensión de intenciones del jugador con una tasa de acierto del 100 % en el conjunto de evaluación del autor.
- Compatibilidad con prompts de otros juegos y mods (seis convenciones polacas de NPC según la model card, aunque el texto se corta en la información disponible).
- No se declaran capacidades de tool calling genérico, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- NPC conversacionales en RPG de texto para terminal: el modelo recibe la ficha del personaje y un bloque `[GRA]` con la decisión del motor, y devuelve una réplica breve con etiqueta de ánimo. Es adecuado porque el juego valida importes y nombres antes de mostrar la respuesta, lo que reduce el riesgo de alucinación en datos críticos.
- Narrador de combate: a partir del protocolo de la ronda (atacante, objetivo, daño, estado), el modelo redacta la descripción manteniendo la persona gramatical solicitada. El autor reporta una caída de errores graves de 74,8 a 11,3 sobre 88 prompts en esta tarea.
- Extracción de hechos de conversación en JSON: el modelo rellena un esquema con hechos nuevos mencionados por el jugador o el NPC, y el juego los almacena en la memoria del personaje. En el conjunto retenido, acierta 55/56 con 4/90 falsos positivos (frente a 29/56 y 13/90 de la versión anterior).
- Detección de objetos inventados por un tendero: el modelo señala si el NPC ha mencionado un objeto que no estaba en su inventario, con 6/6 aciertos y 0/14 falsos positivos en la evaluación del autor.
- Interpretación de la intención del jugador: clasificar si una frase es oferta, venta o intento de persuasión para que el motor aplique las reglas correspondientes; el autor reporta un 100 % de acierto en el conjunto evaluado.
- Integración en mods de otros juegos: el modelo funciona con prompts de convenciones NPC polacas de Skyrim/Mantella, cartas de SillyTavern y NPC que responden en JSON; en el conjunto de 320 prompts de otros juegos y mods, los errores graves bajan de 141,3 a 61,2.
- Uso como modelo local en Ollama: el autor documenta `ollama pull hf.co/rozmus/neuro-npc-bielik-11b-v3-GGUF:Q5_K_M` y una configuración de tres variables de entorno para asignar el mismo modelo a los roles de conversación, mundo y diálogo.

## Benchmarks y rendimiento

El autor publica una comparación ciega frente a la versión anterior del setup (run21), evaluada por dos jueces Claude (Opus y Sonnet) con un tercero para dirimir desacuerdos. Los "errores graves" incluyen importe incorrecto, regla incumplida, evento inventado, contradicción, galimatías o frase repetida.

| Parte | Ítems | Errores graves, anterior / este modelo | Pares ganados / perdidos / empatados | p |
|---|---|---|---|---|
| Conversaciones | 420 | 148,2 / 92,0 | 210 / 133 / 77 | < 0,0001 |
| Rondas de combate | 669 | 40,0 / 26,0 | 35 / 22 / 612 | 0,11 |
| Pares de conversación (el jugador comprueba días después lo que dijo un personaje) | 32 | 14,2 / 5,5; contradicciones 5,5 / 2,0 | 17 / 9 / 6 | 0,17 |
| Prompts de otros juegos y mods | 320 | 141,3 / 61,2 | 169 / 90 / 61 | < 0,0001 |
| Conjunto de test independiente escrito por otro modelo (GPT) | 240 | 86,5 / 57,5 | 110 / 74 / 56 | 0,0097 |

Tareas de "mente" (situaciones retenidas del juego, con los filtros propios del juego):

| Tarea | Anterior | Este modelo |
|---|---|---|
| Recordar hechos propios: aciertos / falsas alarmas | 29/56 / 13/90 | 55/56 / 4/90 |
| Hechos propios de respuestas cortas y elípticas: aciertos / falsas alarmas | 14/23 / 1/29 | 20/23 / 1/29 |
| Anotar un hecho: falsas alarmas | 0/14 | 0/14 |
| Objeto inventado: aciertos / falsas alarmas | 6/6 / 0/14 | 6/6 / 0/14 |
| Lectura del jugador: acción correcta | 95 % | 100 % |

Las falsas alarmas de hechos propios (4/90 y 1/29) se midieron con el filtro nuevo del juego; sin él fueron 8/90 y 3/29. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 8,7 GB de memoria de GPU con contexto de 8192 tokens en cuantización Q5_K_M, según el autor.
- GPU recomendadas: el autor cita una RTX 4060 Ti con una latencia media de 1,9 s por respuesta; no se especifican otras GPU.
- Cabe en GPU de consumo: sí, al menos en una RTX 4060 Ti con Q5_K_M y contexto 8192.
- Opciones de despliegue: Ollama (documentado con `ollama pull` y plantilla/params incluidos), GGUF compatible con llama.cpp; no se mencionan vLLM ni TGI.
- Latencia y throughput: ~1,9 s por respuesta en RTX 4060 Ti (Q5_K_M, contexto 8192); no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rozmus/neuro-npc-bielik-11b-v3-GGUF` | 11B (no verificado) | 8192 (configurado) | Comparativa ciega frente a run21; sin benchmarks académicos | Apache 2.0 | GGUF en Hugging Face, Ollama |
| `rozmus/neuro-npc-bielik-minitron-7b-v3-GGUF` | 7B (según nombre) | no disponible | Misma receta y datos sobre Bielik-Minitron-7B-v3.0-Instruct; el autor lo describe como más rápido y con menos VRAM | no disponible en la información | GGUF y pesos completos en Hugging Face |
| `speakleash/Bielik-11B-v3.0-Instruct` | 11B (según nombre) | no disponible | Modelo base instructivo en polaco; sin datos de benchmarks en la información | no disponible en la información | Hugging Face |

No se dispone de comparativas con modelos de NPC de otros fabricantes ni con benchmarks estandarizados.

## Limitaciones y advertencias

- Solo soporta polaco; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- El modelo está entrenado para un protocolo de prompts muy específico (ChatML con bloques `[GRA]` y esquemas JSON con orden de claves fijo); fuera de esas formas de prompt el rendimiento puede degradarse.
- Riesgo de alucinación en importes, nombres y eventos: el propio autor indica que el juego valida la salida (importes, nombres, citas) antes de mostrarla al jugador, lo que implica que no se debe confiar en la salida sin verificación.
- En la comparativa ciega, las rondas de combate (p = 0,11) y los pares de conversación (p = 0,17) no alcanzan significación estadística; la mejora demostrada se concentra en conversaciones, prompts de otros juegos y el test independiente.
- Las falsas alarmas en hechos propios (4/90 y 1/29 con el filtro nuevo; 8/90 y 3/29 sin él) muestran que la extracción de memoria no es perfecta.
- La información disponible no detalla restricciones adicionales de la licencia Apache 2.0 más allá de las estándar; el modelo base es de Speakleash y su licencia no se explicita en la información proporcionada.
- El tamaño de parámetros (11B) proviene del nombre del modelo base y no está verificado; el recuento de parámetros del repo no debe usarse para inferir tamaño ni VRAM.
- La model card se corta en la sección de otros juegos y mods, por lo que no se dispone de la lista completa de convenciones soportadas.

## Enlaces

- Hugging Face: https://huggingface.co/rozmus/neuro-npc-bielik-11b-v3-GGUF
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3.0-Instruct
- Versión 7B (GGUF): https://huggingface.co/rozmus/neuro-npc-bielik-minitron-7b-v3-GGUF
- Versión 7B (pesos completos): https://huggingface.co/rozmus/neuro-npc-bielik-minitron-7b-v3
- Repositorio del juego Neuro Processor: https://github.com/sebastianrozmus/neuro-processor
