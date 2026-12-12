# netprojects/Arete-27B-MTP-MLX-3bit

## Resumen

Arete-27B-MTP-MLX-3bit es una conversión a formato MLX del modelo NousResearch/Arete-27B, un ajuste fino supervisado completo de Qwen3.8-27B realizado por Nous Research para ofrecer respuestas factuales y directas sobre temas políticamente sensibles en siete áreas, preservando las capacidades generales y agénticas del modelo base. Esta build concreta, publicada por el usuario netprojects, cuantiza el modelo de lenguaje a 3 bits (afín, grupo 64) con excepciones a 4 bits en capas sensibles, dejando la torre de visión en bfloat16, y añade una cabeza MTP de decodificación especulativa procedente del modelo base Qwen3.8-27B.

El modelo resuelve un problema práctico: ejecutar un modelo de 28.489 millones de parámetros con capacidades multimodales (image-text-to-text) en Macs con Apple Silicon y memoria unificada limitada, en este caso a partir de 24 GB. El repo ocupa 13,8 GB y promedia unos 3,91 bits por peso. La arquitectura subyacente es la de Qwen3.8-27B, un transformer denso con torre de visión, sobre el que se aplica el ajuste de Nous Research y posteriormente la cuantización MLX.

La relevancia de esta build radica en dos factores: por un lado, permite probar un fine-tune orientado a reducir sesgo propagandístico (0,9 % de respuestas con propaganda frente al 22 % del base, según cifras del autor original) en hardware de consumo; por otro, incorpora decodificación especulativa mediante la cabeza MTP, con aceleraciones reportadas de aproximadamente 1,9x en código y 1,5x en prosa. Existe una build más reciente del mismo autor (Arete-27B-LayerFit-MLX-3bit) que la sustituye, aunque esta permanece disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Qwen3.8-27B) con torre de visión congelada y cabeza MTP de decodificación especulativa |
| Parametros totales | 28.489.216.752 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (se mencionan pruebas con prompts de 8K tokens) |
| Tipos de cuantizacion | 3 bits afín grupo 64 en el LM (4 bits en embedding, capa de salida, v_proj/down_proj de primeras y últimas 8 capas y cada tercera capa intermedia); torre de visión en bfloat16; cabeza MTP en 8 bits; ~3,91 bits por peso en total |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Arete-27B es un ajuste fino supervisado completo de Qwen3.8-27B realizado por Nous Research, entrenado exclusivamente con datos de texto y manteniendo congelado el codificador de visión. El objetivo del entrenamiento fue producir respuestas factuales y directas en temas políticamente sensibles de siete áreas, sin degradar las habilidades generales ni las capacidades agénticas del modelo original. No se detalla en la información disponible el volumen de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Esta build añade dos elementos técnicos sobre los pesos originales. Primero, la cuantización selectiva: el cuerpo del modelo va a 3 bits, pero se preservan a 4 bits el embedding de tokens, la capa de salida y las proyecciones más sensibles (v_proj y down_proj) de las primeras y últimas ocho capas y de cada tercera capa intermedia, lo que eleva la media a 3,91 bits por peso. Segundo, la decodificación especulativa mediante una cabeza MTP (multi-token prediction): como Arete-27B no incluye cabeza MTP propia, se reutiliza la de Qwen/Qwen3.8-27B (revisión 37561816) cuantizada a 8 bits, y se modifica el config.json para fijar mtp_num_hidden_layers a 1. Al provenir del modelo base y no del fine-tune, los borradores de la cabeza coinciden más a menudo en código (84 % de aceptación) que en prosa libre (55 %).

## Capacidades

- Generación de texto y razonamiento general, con modo de pensamiento (thinking) activable mediante la plantilla de chat.
- Comprensión de imágenes y texto (pipeline image-text-to-text), con torre de visión en bfloat16.
- Generación de código y soporte de tool calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), que mlx-lm devuelve como tool_calls de OpenAI.
- Capacidades agénticas y razonamiento multi-paso, verificadas en las pruebas del autor (tool call, coding y thinking superados).
- Respuestas factuales y directas sobre temas políticamente sensibles en siete áreas, con reducción reportada de propaganda.
- Decodificación acelerada mediante cabeza MTP usada como modelo borrador.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente factual sobre temas sensibles: el ajuste de Nous Research está diseñado para responder de forma directa y con menor carga propagandística en siete áreas concretas, lo que lo hace adecuado para aplicaciones de divulgación o consulta donde la neutralidad es crítica.
- Análisis de capturas de pantalla y documentos escaneados: con mlx-vlm se le pueden pasar imágenes junto a un prompt, por ejemplo para diagnosticar errores en una terminal o extraer información de una interfaz.
- Generación de código en local: soporta tool calling en formato Qwen y obtuvo 3/3 en las pruebas de coding del autor, con aceleración MTP de hasta 1,94x en código, lo que lo hace viable para asistentes de programación en Mac.
- Automatización agéntica de tareas multi-paso: las capacidades de tool calling y razonamiento multi-paso permiten encadenar llamadas a funciones en flujos de trabajo locales sin depender de la nube.
- Prototipado y evaluación de fine-tunes en Apple Silicon: al ocupar 13,8 GB y requerir unos 14,6 GB de pico con prompts de 8K tokens, permite a investigadores probar un modelo de 28B en un Mac de 24 GB o más.
- Despliegue con LM Studio o mlx-lm en estaciones de trabajo Mac: la librería mlx y las etiquetas lm-studio/mlx-lm indican compatibilidad con flujos de inferencia local habituales en el ecosistema Apple.
- Generación de documentación técnica y prosa: con la cabeza MTP se obtiene aproximadamente 1,47x de aceleración en prosa (47,7 tok/s frente a 32,6 tok/s sin MTP en la build de 4 bits).

## Benchmarks y rendimiento

Cifras de Nous Research para los pesos originales (no medidas sobre estas builds):

| Medida | Arete-27B | Qwen3.8-27B |
|---|---:|---:|
| Fact score (media) | 2,98 | 2,32 |
| Respuestas con propaganda (803 prompts, thinking off) | 0,9 % | 22 % |
| Hermes Bench | 65,60 | 65,77 |
| Terminal-Bench-2.1 | 70 | 67 |

Métricas de fidelidad y rendimiento de esta build de 3 bits, medidas por el autor de la conversión:

| Métrica | Valor |
|---|---|
| Bits por peso | 3,91 |
| Mismo siguiente token que bf16 | 90,1 % |
| KL frente a bf16 | 0,0986 |
| GSM8K (50 preguntas, thinking off, greedy) | 49/50 |
| Memoria pico con prompt de 8K tokens | 14,6 GB |
| Mac recomendado | 24 GB+ |
| Tool call / coding / thinking / vision | pass / 3/3 / 2/2 / pass |

Rendimiento de decodificación medido en la build de 4 bits (Mac en silencio, greedy, thinking off, 384 tokens, 8 prompts de código y 8 de prosa): código 32,1 tok/s sin MTP y 62,2 tok/s con MTP (1,94x, 84 % de tokens aceptados); prosa 32,6 tok/s sin MTP y 47,7 tok/s con MTP (1,47x, 55 % de aceptación). Una ejecución anterior con otras tareas en la máquina dio 20,5 tok/s en la build de 4 bits.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,8 GB de pesos; pico medido de 14,6 GB con prompt de 8K tokens en mlx-lm (texto).
- Mac recomendado: 24 GB o más, según el criterio del autor (el límite por defecto de memoria GPU de macOS es aproximadamente dos tercios de la RAM hasta 36 GB y tres cuartos por encima); contextos más largos requieren más memoria.
- GPU dedicadas: no se documentan requisitos para CUDA; el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 24 GB o superior; no se indica compatibilidad con GPUs NVIDIA de consumo.
- Opciones de despliegue: mlx-lm (>= 0.32.2) para texto, mlx-vlm (>= 0.7.11) para imágenes, LM Studio; la decodificación MTP se activa pasando el mismo repositorio como `--draft-model` con `--draft-kind mtp`.
- Latencia y throughput: 32,1 tok/s en código y 32,6 tok/s en prosa sin MTP; 62,2 y 47,7 tok/s respectivamente con MTP (cifras de la build de 4 bits en un Mac en silencio).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Tamaño | Licencia | Notas |
|---|---|---|---|---|---|---|
| Arete-27B-MTP-MLX-3bit (esta build) | 28,49B | no disponible | 3 bits (~3,91 bpw) | 13,8 GB | Apache 2.0 | 90,1 % de coincidencia con bf16; GSM8K 49/50 |
| Arete-27B-MTP-MLX-4bit | 28,49B | no disponible | 4 bits (4,70 bpw) | 16,3 GB | Apache 2.0 | 95,5 % de coincidencia; GSM8K 47/50 |
| Arete-27B-MTP-MLX-6bit | 28,49B | no disponible | 6 bits (6,66 bpw) | 23,1 GB | Apache 2.0 | 98,7 % de coincidencia; GSM8K 46/50; recomendada por el autor |
| Arete-27B-MTP-MLX-8bit | 28,49B | no disponible | 8 bits (8,63 bpw) | 29,9 GB | Apache 2.0 | 99,1 % de coincidencia; la más cercana a bf16 |
| Arete-27B-MTP-MLX-2.5bit | 28,49B | no disponible | 2,5 bits (3,65 bpw) | 11,8 GB | Apache 2.0 | 84,6 % de coincidencia; visión solo texto; coding 2/3 |
| NousResearch/Arete-27B (original) | 28,49B | no disponible | bf16 | no disponible | Apache 2.0 | Pesos de referencia sin cuantizar |

No se dispone de datos de benchmarks de modelos de otras familias comparables en la información proporcionada.

## Limitaciones y advertencias

- Build sustituida: el propio autor indica que Arete-27B-LayerFit-MLX-3bit es la build más reciente con selección de bits por capa; esta se mantiene solo por compatibilidad con configuraciones existentes.
- Fidelidad reducida: solo el 90,1 % de los siguientes tokens coinciden con bf16 y la divergencia KL es de 0,0986, la segunda más alta de la familia tras la de 2,5 bits; esto puede degradar tareas sensibles a la precisión.
- La cabeza MTP proviene del modelo base Qwen3.8-27B, no del fine-tune Arete-27B, por lo que la aceptación de borradores cae en prosa libre (55 %) y la aceleración es menor que en código.
- El modo thinking está desactivado por defecto en los ejemplos y en mlx-vlm; Nous Research evaluó el modelo con thinking off, y mlx-lm no lee automáticamente los parámetros de muestreo de generation_config.json, por lo que hay que fijar temperature, top-p y top-k manualmente.
- Riesgo de alucinación: no se documentan métricas específicas de alucinación en la información disponible; como todo modelo generativo, puede producir afirmaciones incorrectas, especialmente en temas de actualidad.
- Sesgos conocidos: el ajuste está orientado explícitamente a reducir propaganda en siete áreas políticas, lo que puede introducir su propio sesgo de encuadre; no se detalla la composición del dataset de entrenamiento.
- Idiomas soportados: no disponibles en la información proporcionada; no se garantiza un rendimiento multilingüe equilibrado.
- Plataforma: el formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni compatibilidad documentada con CUDA en esta build.
- Memoria: contextos superiores a 8K tokens requieren más de los 14,6 GB de pico medidos, y el límite por defecto de memoria GPU de macOS puede provocar errores de asignación en Macs de 24 GB con contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el fine-tune pueden arrastrar condiciones adicionales que conviene revisar en sus respectivas model cards.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-3bit
- Modelo base original: https://huggingface.co/NousResearch/Arete-27B
- Modelo Qwen3.8-27B (origen de la cabeza MTP): https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 6 bits (recomendada por el autor): https://huggingface.co/netprojects/Arete-27B-MTP-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-4bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-2.5bit
- Build sucesora LayerFit de 3 bits: https://huggingface.co/netprojects/Arete-27B-LayerFit-MLX-3bit
- Licencia: https://huggingface.co/netprojects/Arete-27B-MTP-MLX-3bit/blob/main/LICENSE
