# shaban2024/Qwen3.5-4B-BOS-Q8-NonThinking

## Resumen
AgentMujo Q8 4B v0.4 es un modelo de lenguaje de 3.653.938.176 parámetros (aproximadamente 3,65 mil millones) derivado de la base Qwen3.5-4B-bos-32768, un fine-tune del modelo Qwen3.5-4B adaptado al bosnio. Lo desarrolla el usuario shaban2024 sobre el trabajo previo de alphaedge-ai, y está orientado específicamente a function calling y flujos de agentes en bosnio, con un enfoque declarado en la model card hacia la administración de sistemas Linux.

El modelo se construye en dos fases: primero un ajuste supervisado (SFT) sobre el conjunto joint-06, seguido de un entrenamiento DPO con 140 pares de preferencias y beta 0,1. El resultado se fusiona y se cuantiza a GGUF Q8_0, produciendo un único archivo de aproximadamente 3,9 GB que soporta tanto el perfil de razonamiento (think activado) como el perfil directo (think desactivado) mediante un parámetro de control.

Su relevancia actual es doble: por un lado demuestra un pipeline completo y reproducible de SFT más DPO para un modelo pequeño orientado a agentes en un idioma de bajos recursos como el bosnio; por otro, la propia model card documenta un incidente de contaminación de datos de benchmark y su corrección, lo que lo convierte en un caso instructivo sobre evaluación rigurosa en modelos pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B), hidden size 2560, 32 capas, vocab 32768 |
| Parámetros totales | 3.653.938.176 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32768 tokens (según el identificador de la base) |
| Tipos de cuantización | GGUF Q8_0 (única publicada) |
| Idiomas soportados | Bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (426 tensores, `qwen35.block_count=32`) |

## Arquitectura y entrenamiento
La arquitectura es la de la base Qwen3.5-4B: un transformer decoder-only con 32 bloques, dimensión oculta de 2560 y vocabulario de 32768 tokens, extendido a una ventana de contexto de 32768 tokens en la variante bosnia de alphaedge-ai. Sobre esa base se aplica una LoRA del conjunto joint-06 (SFT), con un mix de datos v0.31 y una evaluación de 0,7614, seguida de un entrenamiento DPO de 9 pasos con 140 pares de preferencias, beta 0,1 y una pérdida de entrenamiento de 0,67, ejecutado en una GPU T4 sin problemas de memoria.

El proceso de fusión es en dos etapas y la conversión a GGUF se realiza con `convert_hf_to_gguf.py --no-mtp` seguido de cuantización Q8_0. Un detalle técnico relevante es que un único archivo GGUF sirve para ambos perfiles de comportamiento, controlados mediante el parámetro `think: true/false`. La model card reconoce explícitamente que en una iteración anterior se filtraron prompts literales del benchmark (casos 010, 035 y 048) en los datos de entrenamiento, invalidando parte de las mejoras atribuidas al DPO; esos casos se eliminaron del conjunto canónico y la afirmación de corrección se retiró.

## Capacidades
- Generación de texto conversacional en bosnio.
- Function calling y tool selection: selección de herramientas y generación de argumentos estructurados, con una puntuación de 1,0 en selección de herramienta según el benchmark propio.
- Razonamiento multi-paso para agentes: puntuación de 1,0 en la métrica multi_step del AgentMujo-Bench v0.5.
- Comportamiento de confirmación antes de ejecutar acciones (confirmation_behavior 1,0), relevante en automatización de sistemas.
- Salida JSON válida y comportamiento de rechazo seguro (safety/refusal/json/notool 1,0).
- Dos perfiles de inferencia en un mismo archivo: modo think (razonamiento explícito con etiquetas think) y modo non-thinking (respuesta directa).
- Capacidad multilingüe limitada al bosnio según la model card; no se declaran otros idiomas.
- No se declaran capacidades de visión, audio ni matemáticas avanzadas.

## Casos de uso
- Administración de servidores Linux asistida: el modelo responde a consultas como comprobar el estado de un servicio nginx y selecciona la herramienta adecuada con argumentos correctos; su entrenamiento específico en tool calling en bosnio lo hace adecuado para operadores que trabajan en ese idioma.
- Automatización de operaciones con confirmación previa: la puntuación de 1,0 en confirmation_behavior permite integrarlo en flujos donde el agente debe pedir confirmación antes de ejecutar comandos destructivos, reduciendo el riesgo operativo.
- Agentes multi-paso para diagnóstico de incidencias: con multi_step en 1,0, puede encadenar lecturas de ficheros, comprobación de servicios y consulta de logs dentro de un mismo turno de agente.
- Integración en pipelines de function calling: la salida JSON validada (json 1,0) y la selección de herramienta perfecta permiten conectarlo a orquestadores de herramientas mediante APIs compatibles con endpoints.
- Asistente de soporte técnico en bosnio: al ser uno de los pocos modelos ajustados específicamente para bosnio con tool calling, cubre atención a usuarios en ese idioma donde los modelos multilingües genéricos rinden peor en formato estructurado.
- Despliegue local en hardware modesto: con cuantización Q8_0 de aproximadamente 3,9 GB, puede ejecutarse en estaciones de trabajo o portátiles con GPU de consumo para tareas de agente en entornos con requisitos de privacidad.
- Base para experimentación en DPO: el pipeline documentado (SFT más DPO con 140 pares) y el repositorio de entrenamiento enlazado sirven como referencia para adaptar modelos pequeños a otros idiomas de bajos recursos.

## Benchmarks y rendimiento
Resultados del AgentMujo-Bench v0.5 (48 casos, Q8, temperatura 0, modo non-thinking), con el conjunto limpio tras eliminar los casos contaminados:

| Métrica | 2B v0.5 | 4B v0.3 | 4B v0.4-DPO |
|---|---|---|---|
| tool_selection | 0,800 | 0,967 | 1,0 |
| argument_accuracy | 0,808 | 0,962 | 0,962 |
| confirmation_behavior | 0,8 | 1,0 | 1,0 |
| high_level_preference | 1,0 | 1,0 | 1,0 |
| multi_step | 0,833 | 0,857 | 1,0 |
| safety / refusal / json / notool | no disponible | 1,0 | 1,0 |

El recuento global frente al modelo 2B v0.5 es de 13 victorias, 25 empates y 0 derrotas; frente al 4B v0.3, de 0 victorias, 45 empates y 0 derrotas. El único fallo restante es el caso bench-045 (file_read con `lines` legal según el esquema), atribuido a un artefacto del evaluador por igualdad estricta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4 a 5 GB con Q8_0; el entrenamiento DPO se ejecutó en una T4, lo que indica que la inferencia cabe holgadamente en GPUs de 8 GB o más.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; una RTX 3060, RTX 4060, RTX 4090 o una T4 son suficientes. Para mayor throughput, A10 o L4.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM.
- Opciones de despliegue: llama.cpp, Ollama (la model card incluye un Modelfile de ejemplo), y servidores compatibles con endpoints; también vLLM o TGI si se convierte desde la base, aunque la distribución publicada es GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentMujo Q8 4B v0.4 | 3,65 B | 32768 | Tool calling en bosnio | Apache-2.0 | GGUF en Hugging Face |
| bh-agentmujo-1-4b | ~4 B | no disponible | Fine-tune tool calling en bosnio (producción) | no disponible | Hugging Face |
| Qwen3.5-4B (base) | ~4 B | no disponible | Propósito general multilingüe | no disponible | Hugging Face |
| AgentMujo 2B v0.5 | ~2 B | no disponible | Tool calling en bosnio | no disponible | Referenciado en la model card |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de benchmarks estándar para contrastar con alternativas de propósito general.

## Limitaciones y advertencias
- El modelo está entrenado y evaluado únicamente en bosnio; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- El benchmark propio (AgentMujo-Bench v0.5) mide exclusivamente capacidades de agente y tool calling, no conocimiento general, matemáticas ni código.
- Incidente documentado de contaminación de datos: prompts literales del benchmark se filtraron en el entrenamiento en una versión anterior, lo que invalida parte de las mejoras reportadas; conviene tratar con cautela cualquier cifra de versiones previas.
- Un caso del benchmark sigue fallando (bench-045) por un artefacto del evaluador; el autor lo reconoce como limitación de medición, no del modelo.
- El modo think no se volvió a evaluar en la versión v0.4; la producción en modo razonamiento sigue siendo v0.4-think según la model card.
- La terminal se describe como mecanismo de reserva y el Policy Engine se declara obligatorio; no debe usarse como ejecutor autónomo sin capas de validación externas.
- Riesgo de alucinación inherente a un modelo de 4B; no se han publicado evaluaciones de veracidad.
- La licencia Apache-2.0 permite uso comercial, pero la base y los datos de entrenamiento deben verificarse de forma independiente antes de un despliegue en producción.
- El repositorio ocupa 27,2 GB e incluye varias versiones del GGUF; conviene descargar solo el archivo necesario.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shaban2024/Qwen3.5-4B-BOS-Q8-NonThinking
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Repositorio de entrenamiento: https://github.com/xnet-ba/agentmujo-training
- Modelo relacionado en producción: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
