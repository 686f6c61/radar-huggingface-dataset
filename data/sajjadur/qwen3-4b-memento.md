# Sajjadur/Qwen3-4B-Memento

## Resumen

Qwen3-4B-Memento es un modelo de lenguaje de 4.000 millones de parámetros derivado de Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario Sajjadur para la White Circle Halo Competition (pista de post-entrenamiento ft-hf). Su objetivo es gestionar memoria a largo plazo de forma explícita entre conversaciones mediante cinco herramientas: `memory_save`, `memory_update`, `memory_forget`, `memory_search` y `profile_write`. Resuelve el problema de que un asistente recuerde datos del usuario, use el valor más reciente tras un cambio, olvide cuando se le pide y aplique restricciones permanentes (por ejemplo, una alergia) sin que se le recuerden.

El modelo se obtiene fusionando dos etapas: un ajuste supervisado con LoRA sobre 12.860 filas (que incluye un 14% de filas generales autodestiladas para preservar las habilidades del modelo base) y 75 pasos de GRPO multi-turno en un entorno Halo con 400 episodios de entrenamiento. Es relevante porque demuestra que un modelo de 4B puede superar a modelos de mayor tamaño en tareas de memoria estructurada cuando se le dota de un arnés de herramientas específico y se entrena con refuerzo multi-turno, con un coste de inferencia compatible con un portátil.

El contexto declarado en el ejemplo de despliegue es de 32.768 tokens (`--max-model-len 32768`). El modelo es solo en inglés y se publica con licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507, ajuste LoRA fusionado) |
| Parámetros totales | no disponible (según el autor, modelo de 4B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor de `--max-model-len` usado en el arnés de evaluación) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 (el conjunto de datos de entrenamiento es CC-BY-NC-4.0) |
| Formato de pesos | safetensors (transformers), con plantilla de chat incluida en el repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4B parámetros. Sobre esa base se aplicó un ajuste LoRA fusionado con 12.860 filas del dataset `Sajjadur/memento-train` (configuración `sft-v3`), que combina trayectorias generadas por profesores (gpt-oss-120b y Mistral Large 3) con un 14% de filas generales autodestiladas para no degradar las capacidades no relacionadas con la memoria. Esta etapa por sí sola se publica como `Sajjadur/Qwen3-4B-Memento-SFT`.

La segunda etapa es un GRPO multi-turno de 75 pasos en un entorno Halo con 400 episodios de entrenamiento (configuración `rl-v2`), 100 de cada una de las cuatro áreas más débiles: restricciones proactivas, fechas relativas, eliminaciones y memoria de conversación. La recompensa se calcula por categoría combinando comprobaciones de código y un juez LLM. El entrenamiento se realizó con Halo, la herramienta de post-entrenamiento (SFT y GRPO multi-turno) de White Circle.

## Capacidades

- Generación de texto conversacional con gestión explícita de memoria a largo plazo entre sesiones.
- Llamada a herramientas (tool calling) para cinco acciones de memoria: guardar, actualizar, olvidar, buscar y escribir perfil.
- Recuperación del dato más reciente cuando un valor ha cambiado.
- Eliminación de un dato en todas las notas al recibir una orden de olvido.
- Aplicación proactiva de restricciones permanentes (por ejemplo, alergias) sin que el usuario las repita.
- Declaración explícita de "no lo sé" cuando un dato no fue comunicado.
- Razonamiento multi-turno y uso de agentes dentro del bucle de memoria.
- Capacidades generales preservadas del modelo base: instrucciones (IFEval), matemáticas (GSM8K), conocimiento general (MMLU) y function calling (BFCL).

## Casos de uso

- Asistente personal con memoria persistente: el modelo guarda preferencias, valores actualizados y restricciones del usuario en su almacén mediante `memory_save` y `memory_search`, de modo que cada conversación nueva parte de lo aprendido antes.
- Atención al cliente en múltiples sesiones: al recuperar el historial previo del cliente con `memory_search` y aplicar restricciones de perfil con `profile_write`, evita que el usuario repita datos ya facilitados en tickets anteriores.
- Gestión de datos sensibles con retención borrable: cuando el usuario solicita borrar un dato personal, el modelo ejecuta `memory_forget`; el entrenamiento puntúa explícitamente no almacenar secretos y eliminar el valor en todas las notas.
- Asistente culinario o dietético: una alergia registrada mediante `profile_write` se aplica automáticamente en recomendaciones posteriores sin petición explícita, dentro de la categoría de restricciones proactivas reforzada con GRPO.
- Agente de agenda con fechas relativas: interpreta expresiones como "el viernes que viene" respecto a la fecha de cada sesión y actualiza el recuerdo con `memory_update` para conservar un único valor vigente.
- Integración en pipelines de agentes con tool calling: el modelo es compatible con el parser `hermes` de vLLM, por lo que puede conectarse a un ejecutor de herramientas propio en un bucle de agente multi-paso.
- Evaluación comparativa de memoria en investigación: el arnés y los episodios de `Sajjadur/convomem-memops` permiten reproducir MemScore y la corrección de acciones como referencia para nuevos modelos.

## Benchmarks y rendimiento

Resultados en el split de test de `Sajjadur/convomem-memops` (300 episodios, temperatura 0, media ± desviación típica sobre 3 semillas):

| Modelo | MemScore juzgado | MemScore solo código | Corrección de acciones |
|---|---:|---:|---:|
| Qwen3-4B-Memento | 72,4 ± 0,2 | 78,3 ± 0,3 | 84,7 ± 0,5 |
| Qwen3-4B-Memento-SFT | 71,4 ± 0,4 | 77,6 ± 0,3 | 84,4 ± 0,2 |
| Qwen3-4B-Instruct-2507 (base) | 39,6 ± 0,4 | 42,6 ± 0,3 | 60,7 ± 0,5 |

Cambios en capacidades generales frente al modelo base (bootstrap emparejado, IC del 95%, mismos ítems):

| Benchmark | Cambio |
|---|---:|
| IFEval | −1,1 [−3,3; +1,1] |
| GSM8K | +1,6 [+0,0; +3,4] |
| MMLU | +0,2 [−0,6; +1,0] |
| BFCL | +0,7 [−0,3; +1,8] |

Conjuntos externos no vistos en entrenamiento: LongMemEval-100 con 38,0 frente a 22,0 del base; preguntas respondibles de LoCoMo con 29,9 frente a 21,0 del base. El autor indica que la tabla completa de la competición incluye GLM 5.4 (76,6 en MemScore juzgado), gpt-5-mini, GPT-6 Luna, gpt-oss-120b/20b, Ministral 3 8B y Muse Spark 1.3.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El autor indica que es un modelo de 4B y que "funciona en un portátil"; el tamaño del repositorio es de 8,1 GB, por lo que una copia en pesos de precisión completa no cabe en GPU de consumo de 8 GB.
- GPU recomendadas: no disponible. Por tamaño de la clase 4B, cabría esperar ejecución en GPU de consumo con cuantización, pero el autor no publica requisitos ni VRAM medida.
- Despliegue en producción: vLLM con la plantilla de chat del repositorio y los flags `--enable-auto-tool-choice --tool-call-parser hermes --max-model-len 32768`.
- Otras opciones de despliegue (llama.cpp, Ollama, TGI, cuantizaciones GGUF): no disponible en la información proporcionada.
- Latencia y throughput: no disponible.
- Requisito funcional crítico: el arnés de memoria (`memory-agent/` del repositorio de competición, con la búsqueda de memoria y el prompt de sistema) se considera parte necesaria del despliegue.

## Comparativa con modelos similares

| Modelo | Lazos | Contexto | MemScore juzgado | Licencia |
|---|---|---|---|---|
| Qwen3-4B-Memento | 4B | 32.768 tokens | 72,4 ± 0,2 | Apache-2.0 |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 39,6 ± 0,4 | Apache-2.0 |
| GLM 5.4 | no disponible | no disponible | 76,6 | no disponible |

El autor menciona además en la tabla completa de la competición a gpt-5-mini, GPT-6 Luna, gpt-oss-120b/20b, Ministral 3 8B y Muse Spark 1.3, pero no publica sus cifras individuales en la información disponible.

## Limitaciones y advertencias

- El arnés importa: el modelo se entrenó y evaluó con una búsqueda de memoria y un prompt de sistema concretos del directorio `memory-agent/`. Otras herramientas o prompts de memoria no están probadas.
- Las actualizaciones y los olvidos son sus acciones más débiles: el 60% de las actualizaciones dejan un único valor vigente y el resto conserva el valor antiguo bajo una segunda nota; el 75% de los olvidos eliminan el valor de todas las notas. Un modelo que responde bien puede seguir guardando un valor obsoleto o borrado.
- Los datos de test son plantilla-based: los episodios son conversaciones de ConvoMem más turnos insertados con plantilla, y expresiones como "next Friday" pueden ser ambiguas entre fechas de sesión. En conjuntos externos las mejoras son menores (LongMemEval-100: 38,0 frente a 22,0 del base).
- Solo inglés. Es un modelo de 4B y comete errores; no debe usarse para memoria médica, legal o crítica en seguridad.
- Riesgo de alucinación: no se publica una evaluación específica; la capacitación declarada es responder "no lo sé" cuando no hay dato, pero no hay métrica dedicada.
- Licencia: los pesos son Apache-2.0 (la del modelo base), pero el conjunto de datos de entrenamiento es CC-BY-NC-4.0 por derivar de ConvoMem, lo que impide uso comercial del dataset.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Sajjadur/Qwen3-4B-Memento
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Etapa SFT: https://huggingface.co/Sajjadur/Qwen3-4B-Memento-SFT
- Writeup: https://huggingface.co/spaces/Sajjadur/Qwen3-4B-Memento
- Datos de entrenamiento: https://huggingface.co/datasets/Sajjadur/memento-train
- Episodios de test y dev: https://huggingface.co/datasets/Sajjadur/convomem-memops
- Evaluaciones externas: https://huggingface.co/datasets/Sajjadur/memento-external-evals
- Trayectorias del agente: https://huggingface.co/datasets/Sajjadur/Qwen3-4B-Memento-trajectories
- Demo: https://memento-agent.lovable.app/
- Código y receta: https://github.com/rahmansunny071/memento
- Receta de la release: https://github.com/rahmansunny071/memento/blob/main/recipes/memento/README.md
- Competición Halo (White Circle): https://github.com/whitecircle/halo/tree/competition
- Toolkit Halo: https://github.com/whitecircle/halo
- Artículo referenciado: arxiv:2511.10523
