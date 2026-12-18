# siddid-soni/nameless-journey-s2

## Resumen

Nameless Journey S2 es un modelo de lenguaje especializado en el diálogo y la toma de decisiones de NPC (personajes no jugadores) para el prototipo de RPG "The Nameless Journey", desarrollado por el usuario siddid-soni. Se construye sobre Qwen3.5-4B mediante QLoRA y un ajuste posterior con RPO-DPO sobre 704 pares contrastivos de conversación-acción, con una calibración de pesos LoRA a escala lambda = 0,65 para evitar repeticiones y fugas de prompt-injection observadas a intensidad completa.

La tarea concreta que resuelve es recibir una descripción compacta de escena y responder con una o dos líneas en personaje más una acción seleccionada de una lista fija de 28 verbos (multar, arrestar, abrir tienda, aceptar apuesta, rechazar servicio, etc.) en formato JSON. Se distribuye en cuantización Q4_K_M GGUF (unos 2,7 GB) y está pensado para ejecutarse con llama.cpp, con soporte de decodificación especulativa emparejada con un modelo draft DFlash.

Su relevancia es acotada: no es un asistente general, sino un componente de inferencia embebido en un bucle de juego, con presupuesto de razonamiento desactivado y un formato de prompt muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), ajuste QLoRA + RPO-DPO |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecución usa -c 8192 |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B (variante de texto) y se adapta en dos fases: primero un ajuste QLoRA y después un ajuste RPO-DPO sobre 704 pares contrastivos de conversación-acción, es decir, ejemplos donde una respuesta y acción correctas se contrastan con alternativas peores. La calibración del espacio de pesos LoRA se fija en lambda = 0,65 porque a intensidad completa el modelo presentaba repeticiones y una fuga de prompt-injection.

El objetivo de entrenamiento es doble: generar diálogo breve en personaje y emitir una acción estructurada en JSON seleccionada de un vocabulario cerrado de 28 verbos. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo otras fases de alineamiento. Se recomienda ejecutarlo con presupuesto de razonamiento a cero (`--reasoning-budget 0`) y con decodificación especulativa emparejada con el draft `Anbeeld/Qwen3.5-4B-DFlash-GGUF` mediante `--spec-type draft-dflash` en llama.cpp b13331.

## Capacidades

- Generación de diálogo breve en personaje (una o dos líneas) a partir de una descripción de escena.
- Selección de acción de juego entre 28 verbos fijos, emitida como JSON.
- Soporte de decodificación especulativa con modelo draft DFlash en llama.cpp.
- Ejecución compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- Razonamiento extenso desactivado por diseño (`--reasoning-budget 0`).
- Capacidades multilingües: no disponibles.
- Visión, audio, tool calling general y agentes multi-paso: no disponibles; el modelo no está entrenado para ellos.

## Casos de uso

- Diálogo de NPC en un RPG: el motor del juego envía una descripción compacta de la escena y el modelo devuelve una réplica en personaje más una acción JSON, que el servidor del juego interpreta para actualizar el estado.
- Sistemas de comercio y servicios dentro del juego: el verbo "open shop" o "refuse service" permite que el NPC decida si atiende al jugador según el contexto de la escena.
- Aplicación de la ley en el mundo del juego: los verbos "fine" y "arrest" permiten que guardias y autoridades reaccionen de forma coherente a las acciones del jugador.
- Apuestas y juegos de azar: el verbo "place bet" cubre interacciones de taberna o casino sin necesidad de lógica dedicada por NPC.
- Prototipado rápido de comportamiento de NPC: al estar en GGUF y ejecutarse con llama.cpp, se puede integrar en un servidor local que el propio juego arranca y detiene, sin dependencias de la nube.
- Evaluación de decodificación especulativa en un caso real: el par con el draft DFlash sirve como banco de pruebas para medir latencia y throughput en un modelo de 4B cuantizado a Q4_K_M.
- Investigación sobre calibración de LoRA: el ajuste a lambda = 0,65 documentado en la model card es un punto de referencia para estudiar el equilibrio entre adherencia al formato y aparición de repeticiones o fugas de prompt-injection.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 4,8 GB en ejecución con el modelo draft DFlash según la model card; el GGUF Q4_K_M ocupa aproximadamente 2,7 GB en disco.
- GPU recomendadas: no disponibles de forma explícita; el ejemplo usa `-ngl 99`, lo que implica descargar todas las capas en GPU.
- Cabe en GPU de consumo: sí, con 4,8 GB de VRAM cabe en tarjetas de 6 GB o superiores (por ejemplo, RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090).
- Opciones de despliegue: llama.cpp (llama-server), con decodificación especulativa `--spec-type draft-dflash`; el modelo está etiquetado como `endpoints_compatible`.
- Latencia y throughput: no disponibles; la model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nameless Journey S2 | 4.205.751.296 | no disponible (ejemplo con 8192) | Diálogo de NPC + acción JSON en un juego concreto | apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (base) | 4B (aproximado) | no disponible | Modelo generalista de texto | no disponible | Hugging Face |
| Anbeeld/Qwen3.5-4B-DFlash-GGUF | no disponible | no disponible | Modelo draft para decodificación especulativa | no disponible | GGUF en Hugging Face |

La comparativa se limita al modelo base y al draft DFlash porque no se dispone de información sobre otros modelos especializados en diálogo de NPC con acción estructurada.

## Limitaciones y advertencias

- El modelo está ajustado para el formato de prompt y la lista de 28 verbos de un juego concreto; fuera de ese contexto se comporta como un modelo pequeño y escueto en personaje, no como un asistente general.
- A intensidad completa del LoRA (lambda = 1,0) aparecían repeticiones y una fuga de prompt-injection; la versión publicada usa lambda = 0,65, pero el riesgo de prompt-injection no desaparece.
- Riesgo de alucinación en diálogo fuera de distribución: no hay benchmarks publicados que lo cuantifiquen.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones propias que conviene revisar antes de redistribuir.
- No está diseñado para tool calling general, agentes multi-paso, visión ni audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/siddid-soni/nameless-journey-s2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo draft DFlash: https://huggingface.co/Anbeeld/Qwen3.5-4B-DFlash-GGUF
