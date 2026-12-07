# PatrickBLB/smollm3-3b-fpl-query

## Resumen

SmolLM3-3B FPL assistant es un ajuste fino del modelo base HuggingFaceTB/SmolLM3-3B, desarrollado por el usuario PatrickBLB, orientado a dos tareas concretas dentro del dominio de Fantasy Premier League (FPL): la búsqueda de jugadores mediante consultas en lenguaje natural y el asesoramiento de transferencias a partir de una plantilla en JSON. El modelo resuelve el problema de traducir preguntas de usuarios sobre jugadores a llamadas de herramienta estructuradas y de razonar, en modo agéntico, qué movimientos realizar en un plazo de fichajes.

Tecnicamente es un transformer denso de 3.075.098.624 parámetros (aproximadamente 3,1 mil millones), derivado de SmolLM3-3B, con dos rondas de ajuste LoRA fusionadas en los pesos finales en bf16. No requiere cargar adaptadores ni alternar entre modelos: el system prompt selecciona la tarea. La primera ronda se entrenó con QLoRA sobre una versión MLX de 4 bits y se des-cuantizó a bf16; la segunda se entrenó con PEFT LoRA en fp16 sobre esa base.

Su relevancia radica en que demuestra un flujo de destilación de profesor fuerte a alumno débil (de un modelo de 120B a uno de 3B) para una tarea agéntica con tool calling, manteniendo la habilidad original mediante mezcla de ejemplos. La licencia Apache 2.0 y el tamaño compacto lo hacen desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (SmolLM3-3B), ajuste LoRA fusionado |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de SmolLM3-3B) |
| Tipos de cuantizacion | Pesos publicados en bf16; el entrenamiento partio de una base MLX de 4 bits; no se listan GGUF ni otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, dos shards, aproximadamente 6,2 GB); compatible con transformers y mlx-lm |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer denso de unos 3,1 mil millones de parámetros. Sobre él se aplicaron dos rondas de ajuste LoRA fusionadas en los pesos. La primera ronda (tarea 1, búsqueda de jugadores) usó QLoRA con mlx-lm sobre una base MLX de 4 bits, entrenada con 5.032 preguntas escritas por un profesor y verificadas; el adaptador se fusionó y se des-cuantizó a bf16. La segunda ronda (tarea 2, asesor de transferencias) empleó destilación de profesor fuerte a alumno débil: un profesor de 120B (`nvidia/nemotron-3.5-super-vl-120b-a12b`) generó trazas agénticas completas (razonamiento, búsquedas y decisión) sobre plantillas reales, y se entrenó un nuevo LoRA PEFT en fp16 sobre la base bf16 de la tarea 1, con mezcla de ejemplos de la tarea 1 (0,3 por traza) para evitar olvido catastrófico.

La destilación es off-policy y a nivel de secuencia: el profesor se usó vía API, sin acceso a logits, de modo que el alumno aprende a reproducir el texto del profesor. Los datos de la tarea 2 provienen de 5.000 mánagers muestreados de la liga general de FPL de la temporada 2026-27, con entradas point-in-time calculadas solo hasta el plazo de decisión, y una etiqueta con veto retrospectivo (una transferencia solo se conserva si supera en al menos 2 puntos por transferencia al hecho de no mover en las 3 jornadas siguientes). El entrenamiento LoRA usó r 16, alpha 32, dropout 0,05, en las proyecciones q, k, v, o, gate, up y down de las 36 capas, con AdamW, lr 1e-4, schedule coseno con 5% de warmup, batch 1 con acumulación 8, 1,63 épocas (501 de 614 actualizaciones), precisión fp16 con GradScaler y gradient checkpointing, sobre 2× T4 de Kaggle y semilla 42. La plantilla de chat es la nativa de SmolLM3, con la fecha fijada a 2026-01-01.

## Capacidades

- Generación de texto y razonamiento en modo agéntico con etiquetas think para la tarea 2.
- Tool calling: emite llamadas a la herramienta `run_query` con un esquema JSON definido por tarea.
- Búsqueda de jugadores en lenguaje natural: devuelve una llamada `run_query` o una negativa breve, en modo `/no_think` y un solo turno.
- Asesor de transferencias: hasta 8 búsquedas con `run_query`, razonamiento y una decisión JSON final (mantener o entre 1 y `free_transfers` transferencias).
- Razonamiento multi-paso y multi-turno en la tarea 2 (traza de aproximadamente 4 turnos de asistente).
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas.

## Casos de uso

- Asistente de consulta de jugadores en una app de FPL: el modelo recibe una pregunta en lenguaje natural y devuelve una llamada `run_query` que la aplicación ejecuta contra su base de datos, con una tasa del 99,1% de coincidencia exacta en el conjunto de prueba de 580 preguntas.
- Recomendación de transferencias en el plazo de fichajes: dado el JSON de plantilla, banco y transferencias libres, el modelo ejecuta búsquedas y emite una decisión JSON legal (posiciones, presupuesto, límite de clubes), con una ganancia media de +6,84 puntos por equipo en 3 jornadas frente a no mover en 200 equipos reales reservados.
- Automatización de un bot de liga privada: integración en un backend que construye el system prompt de la tarea 2 y ejecuta la herramienta, usando el modelo como planificador de movimientos.
- Enrutado de intenciones en un chatbot deportivo: la tarea 1 actúa como capa de text-to-query para preguntas de estadísticas, filtrando consultas no soportadas con una negativa breve.
- Evaluación de estrategias de gestión: simulación de decisiones sobre plantillas históricas para comparar políticas (mantener frente a transferir) con datos point-in-time.
- Despliegue en hardware de consumo: al ser un modelo de 3,1B en bf16 (aproximadamente 6,2 GB), puede ejecutarse en una GPU consumer para prototipos y demos locales vía transformers o mlx-lm.
- Generación de datos sintéticos de trazas agénticas: reutilizar el formato de traza (razonamiento, búsquedas, decisión) como plantilla para otros dominios con tool calling.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado |
|---|---|---|
| Tarea 1: busqueda de jugadores | Coincidencia exacta en 580 preguntas | 99,1% (adaptador de tarea 1 solo: 95,7%) |
| Tarea 2: asesor de transferencias | Ganancia de puntos por equipo en 3 GW frente a mantener, 200 equipos reales reservados | +6,84 (mánagers reales: +2,65; profesor: +5,59 en los primeros 100) |
| Tarea 2: validacion | Perdida de validacion (tarea 2 / tarea 1) | 2,21 / – al inicio; 0,444 / 0,017 tras la época 1; 0,418 / 0,017 en la actualización 501 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, alrededor de 8-10 GB según longitud de contexto y batch.
- GPU recomendadas: cualquier GPU con al menos 8-10 GB de VRAM para bf16; el entrenamiento se realizó en 2× T4 (16 GB cada una) con el modelo repartido.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti/4060 Ti de 8 GB con margen ajustado, RTX 4070/4080/4090 con holgura); no se documentan cuantizaciones GGUF para reducir aún más el requisito.
- Opciones de despliegue: transformers y mlx-lm (soportados explícitamente); no se confirman vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SmolLM3-3B FPL assistant | 3,1B | No disponible | Apache 2.0 | Ajuste especializado en FPL con tool calling; 99,1% de coincidencia exacta en tarea 1 |
| HuggingFaceTB/SmolLM3-3B | 3,1B | No disponible | Apache 2.0 | Modelo base generalista; sin habilidades específicas de FPL |
| Profesor `nvidia/nemotron-3.5-super-vl-120b-a12b` | 120B (MoE, 12B activos según nomenclatura) | No disponible | No disponible | Profesor usado para destilación; +5,59 puntos en los primeros 100 equipos |

No se dispone de datos de benchmarks comparables con otras alternativas especializadas en FPL en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para dos tareas de FPL; su rendimiento fuera de ese dominio no está evaluado.
- Solo inglés: no se documenta soporte de castellano ni otros idiomas.
- Riesgo de alucinación en nombres de jugadores y cifras: el pipeline de datos del profesor verificaba nombres inventados y números no soportados, pero el alumno puede reproducir errores; la aplicación debe validar las llamadas `run_query` y las decisiones JSON.
- La destilación es off-policy y a nivel de secuencia, sin logits del profesor, lo que puede limitar la fidelidad de la imitación.
- Dependencia del system prompt y del esquema de herramienta: el cambio de tarea se realiza mediante el prompt, por lo que un prompt mal construido puede degradar el comportamiento.
- Sesgos de los datos: las plantillas provienen de mánagers reales de la temporada 2026-27 y las etiquetas usan un veto retrospectivo, lo que puede introducir sesgo hacia decisiones conservadoras o hacia el estilo del profesor.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las condiciones del modelo base.
- No se documentan cuantizaciones GGUF ni soporte en motores de inferencia de alto rendimiento, lo que limita el despliegue en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PatrickBLB/smollm3-3b-fpl-query
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Profesor de destilación: https://huggingface.co/nvidia/nemotron-3.5-super-vl-120b-a12b
- Prompts y esquemas de herramienta: `prompts/task1_system.txt`, `prompts/task2_system.txt`, `tools/run_query_task1.json`, `tools/run_query_task2.json` (en el repositorio del modelo)
