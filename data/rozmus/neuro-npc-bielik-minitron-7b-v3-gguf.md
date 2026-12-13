# rozmus/neuro-npc-bielik-minitron-7b-v3-GGUF

## Resumen

neuro-npc-bielik-minitron-7b-v3-GGUF es una cuantización GGUF de un modelo de lenguaje de 7.477 millones de parámetros afinado específicamente para actuar como "mente" de una aventura de texto en polaco llamada Neuro Processor. Lo desarrolla Sebastian Rozmus (usuario `rozmus` en Hugging Face) partiendo de Bielik-Minitron-7B-v3.0-Instruct de SpeakLeash, sobre el que aplica un pipeline de SFT y DPO con datos propios del juego. El modelo cubre tres roles simultáneos: voz de personajes no jugadores (NPC), narrador o máster de juego y ejecutor de tareas estructuradas en JSON.

La relevancia del modelo es acotada y muy específica: demuestra cómo un modelo de 7B puede sustituir a uno de 11B en un bucle de juego con restricciones de latencia y VRAM, manteniendo una tasa de errores automáticos estadísticamente equivalente (2,2 % de respuestas con error frente a 2,1 % del 11B). No obstante, el propio autor reconoce que no es mejor que el 11B y que la decisión de producción del juego se mantiene en el modelo grande.

El contexto de uso es de 8192 tokens con plantilla ChatML, licencia Apache 2.0 y un único idioma soportado: polaco. No está pensado para uso generalista, sino para integrarse vía Ollama en un motor de juego que valida cada respuesta antes de mostrarla al jugador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Bielik-Minitron-7B-v3.0-Instruct; detalles de atención no disponibles) |
| Parametros totales | 7.477.727.232 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (configuración de juego indicada por el autor) |
| Tipos de cuantizacion | Q8_0 (7,95 GB), Q6_K (6,14 GB), Q5_K_M (5,29 GB), Q4_K_M (4,50 GB) |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); safetensors bf16 en el repo base |

## Arquitectura y entrenamiento

El modelo parte de Bielik-Minitron-7B-v3.0-Instruct, un modelo de la familia Bielik de SpeakLeash obtenido mediante destilación tipo Minitron (pruning y recuperación de un modelo mayor). Sobre esa base, el autor aplica el mismo recetario que en su variante de 11B: un ajuste supervisado (SFT) seguido de optimización por preferencias (DPO) con datos generados a partir del propio juego Neuro Processor. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni los hiperparámetros del DPO.

La innovación técnica no reside en la arquitectura, sino en el diseño del prompt y en el reparto de responsabilidades: el motor del juego decide resultados (precios, aciertos, quién sabe qué) y el modelo solo verbaliza o rellena esquemas JSON. Cada respuesta del NPC comienza con una etiqueta de estado de ánimo, y las tareas de "mente" usan un prompt de sistema con un esquema JSON cuyo orden de claves debe respetarse. Los GGUF llevan `add_bos_token = false` para que llama.cpp no inserte `<s>`, igual que el GGUF oficial de Minitron.

## Capacidades

- Generación de diálogo breve de personajes (comerciantes, mercenarios, compañeros, testigos) en polaco, con etiqueta de estado de ánimo al inicio de cada intervención.
- Narración de rondas de combate como máster de juego, siguiendo un protocolo predefinido por el motor del juego.
- Ejecución de tareas estructuradas en JSON: interpretación de intenciones del jugador (oferta, venta, persuasión), extracción de hechos de la conversación, generación de objetos inventados por un comerciante y registro de lo que un personaje ha contado sobre sí mismo.
- Cumplimiento de restricciones de formato: límite de frases, cifras en números, ausencia de preguntas prohibidas, supresión de repeticiones.
- Conversación multi-turno dentro de la ventana de 8192 tokens con el formato ChatML.
- No se documentan capacidades de tool calling genérico, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Diálogo de NPC en aventuras de texto: el modelo genera intervenciones cortas de comerciantes y compañeros a partir de un mensaje de sistema que describe al personaje y un bloque `[GRA]` con la decisión del motor, lo que encaja con la ventana de 8192 tokens y la latencia de ~1,4 s por intervención.
- Narración automática de combate: el motor resuelve tiradas y daños y el modelo redacta la descripción de cada ronda siguiendo el protocolo del juego, evitando que el modelo invente cifras.
- Extracción de intenciones en JSON: interpretar si el jugador quiere comprar, vender o persuadir, con validación posterior por el motor para descartar alucinaciones en importes o nombres.
- Generación de contenido diegético: inventar objetos que un comerciante ofrece, con nombre y descripción coherentes con el mundo, y almacenarlos en el estado del juego.
- Memoria de personaje: resumir y estructurar en JSON lo que un NPC ha revelado sobre sí mismo, para mantener consistencia en conversaciones largas.
- Prototipado de juegos conversacionales en polaco: al ser Apache 2.0 y caber en GPU de consumo, sirve para iterar sobre mecánicas de diálogo sin coste de API.
- Despliegue local en estaciones de trabajo: con Q4_K_M (4,50 GB) o Q5_K_M (5,29 GB) se puede ejecutar en Ollama junto al resto del motor del juego en una sola máquina.

## Benchmarks y rendimiento

El autor publica una evaluación interna sobre 96 escenarios, 4 semillas y 2280 intervenciones (test TEST29), comparando con su variante de 11B. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica | 11B (run23) | Este modelo (7B) | Diferencia (pp) [IC 95 %] |
|---|---|---|---|
| Intervenciones con error, % | 2,1 | 2,2 | +0,18 [−0,64; +0,99] |
| Intervenciones con error grave, % | 1,1 | 1,0 | −0,13 [−0,72; +0,47] |
| Repeticiones, % | 0,7 | 0,9 | +0,26 [−0,18; +0,72] |
| Estilo, % | 0,3 | 0,4 | +0,09 [−0,22; +0,42] |
| Errores gramaticales según Rarog, % | 0,1 | 0,4 | +0,22 [−0,09; +0,54] |
| Tareas de "mente": falsos positivos, % (n = 164) | 7,3 | 5,5 | −1,83 [−6,25; +2,45] |
| Tareas de "mente": omisiones (n = 192) | 0 | 2 | — |
| Longitud media de intervención (caracteres) | 110 | 105 | — |

Ninguna diferencia es estadísticamente significativa. En la comparación por pares con dos jueces LLM (Claude y GPT), la tasa de victorias del 7B fue de 0,458 [0,378; 0,539], con un 32,5 % de veredictos contradictorios entre jueces, por lo que el resultado se considera no concluyente. El autor indica explícitamente que el modelo no es mejor que el 11B y que la decisión de producción se mantiene en el 11B.

## Requisitos de hardware

- VRAM estimada: ~8,4 GB para Q8_0, ~6,5 GB para Q6_K, ~5,7 GB para Q5_K_M y ~4,9 GB para Q4_K_M (cifra de 5,7 GB indicada por el autor para Q5_K_M).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q5_K_M; RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070/4080/4090, A100 o H100 para despliegues concurrentes.
- Cabe en GPU de consumo: sí, desde una RTX 3060 de 12 GB con Q5_K_M o Q4_K_M; también en GPUs de 8 GB con Q4_K_M ajustando contexto.
- Opciones de despliegue: Ollama (vía `ollama pull hf.co/rozmus/neuro-npc-bielik-minitron-7b-v3-GGUF:Q5_K_M`), llama.cpp y cualquier runtime compatible con GGUF. El autor no documenta vLLM ni TGI para esta variante.
- Latencia: ~1,4 s por intervención con Q5_K_M frente a ~2,1 s del 11B, según el autor. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| neuro-npc-bielik-minitron-7b-v3 (este) | 7,48 B | 8192 | Apache 2.0 | NPC y máster de juego en polaco | GGUF + safetensors |
| neuro-npc-bielik-11b-v3 | ~11 B (no confirmado) | No disponible | No disponible | Mismo pipeline y datos, mayor tamaño | GGUF |
| Bielik-Minitron-7B-v3.0-Instruct | 7 B (base) | No disponible | No disponible | Modelo instructivo generalista en polaco | Safetensors y GGUF |
| Bielik 11B (familia SpeakLeash) | ~11 B | No disponible | No disponible | Modelo generalista en polaco | Safetensors y GGUF |

La comparación relevante es interna: el 7B ofrece una reducción de ~2,7 GB de VRAM y ~0,7 s de latencia por intervención frente al 11B, a costa de un rendimiento ligeramente inferior según los jueces y sin diferencias significativas en los errores automáticos. Frente a los modelos base de SpeakLeash, la diferencia está en el ajuste específico para el juego, no en capacidad generalista.

## Limitaciones y advertencias

- El autor reconoce que el modelo no supera al 11B y que, por regla de decisión predefinida, la producción del juego se queda en el 11B.
- Solo soporta polaco; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación en importes, nombres y citas: el motor del juego debe validar cada respuesta antes de mostrarla al jugador.
- Los benchmarks publicados son internos, con intervalos de confianza amplios y sin significación estadística; la comparación por pares entre jueces LLM resultó no concluyente (32,5 % de veredictos contradictorios).
- Solo Q5_K_M ha pasado la batería completa de pruebas; el resto de cuantizaciones solo superó una prueba de humo, y el autor advierte que Q4_K_M puede rendir peor.
- El formato de prompt es rígido (ChatML sin `<s>`, bloque `[GRA]`, etiqueta de estado de ánimo, orden de claves JSON); fuera de ese formato el rendimiento puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos específicos ni evaluaciones de seguridad.
- No se documentan capacidades de tool calling genérico, agentes autónomos ni razonamiento multi-paso fuera del protocolo del juego.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rozmus/neuro-npc-bielik-minitron-7b-v3-GGUF
- Pesos bf16 en safetensors: https://huggingface.co/rozmus/neuro-npc-bielik-minitron-7b-v3
- Variante 11B: https://huggingface.co/rozmus/neuro-npc-bielik-11b-v3-GGUF
- Modelo base: https://huggingface.co/speakleash/Bielik-Minitron-7B-v3.0-Instruct
- Juego Neuro Processor: https://github.com/sebastianrozmus/neuro-processor
