# WithinUsAI/Liquid.Claude5.Thinking.1B-GGUF

## Resumen

Liquid.Claude5.Thinking.1B-GGUF es la cuantización Q8_0 del modelo WithinUsAI/Liquid.Claude5.Thinking.1B, un fine-tune en dos fases derivado de LiquidAI/LFM2.5-1.2B-Thinking de Liquid AI y publicado por el usuario WithinUsAI en Hugging Face. El modelo está diseñado para generación de texto con razonamiento encadenado permanente ("thinking mode" siempre activo), con cuatro niveles de esfuerzo de razonamiento seleccionables mediante el parámetro `reasoning_effort` de la plantilla de chat: `med`, `high` (predeterminado), `xhigh` y `xhyper`.

El modelo base es de tipo `lfm2` (Lfm2ForCausalLM), con 16 capas (10 de convolución corta y 6 de atención completa), dimensión oculta 2048, vocabulario de 65536 tokens y embeddings atados. El archivo GGUF ocupa aproximadamente 1,25 GB y contiene 148 tensores (55 en F32 y 93 en Q8_0). Su interés para desarrolladores reside en que ofrece un modelo pequeño de razonamiento con licencia LFM Open License v1.0, desplegable en hardware de consumo y con una plantilla de chat que fuerza el modo thinking, lo que permite construir pipelines de razonamiento sin lógica adicional en el cliente.

Es relevante por su tamaño reducido y su enfoque en trazas de razonamiento y agentes (el entrenamiento combina datasets de trazas de razonamiento y de agentes). Sin embargo, no ha publicado resultados de benchmarks oficiales; el autor solo reporta pérdidas en validación y pruebas de humo internas, por lo que cualquier evaluación de rendimiento debe realizarse por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (arquitectura `lfm2`): 16 capas (10 de convolución corta y 6 de atención completa), dimensión oculta 2048, embeddings atados, vocabulario 65536 (longitud de tokenizer 64402) |
| Parametros totales | 1.170.340.608 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (pesos 2D cuantizados; normas y tensores pequeños en F32) |
| Idiomas soportados | no disponible (la model card no lista idiomas) |
| Licencia | LFM Open License v1.0 (licencia `other`, con umbral de ingresos anuales de 10 M USD para uso comercial) |
| Formato de pesos | GGUF (archivo `Liquid.Claude5.Thinking.1B-Q8_0.gguf`, 1.246.262.912 bytes, SHA-256 `b8e2841f0ddf592d89d80d67deec32327ba311992f25b77defd8283c42da1aec`); modelo base en bf16 safetensors |

## Arquitectura y entrenamiento

La arquitectura es `lfm2`, implementada en llama.cpp como Lfm2ForCausalLM, con 16 capas que alternan 10 capas de convolución corta y 6 capas de atención completa, dimensión oculta 2048, vocabulario de 65536 tokens y embeddings atados. El tokenizer tiene longitud 64402 con BOS 1, EOS 7 y PAD 0; la plantilla de chat no emite `bos_token` (el runtime debe añadirlo una sola vez con `tokenizer.ggml.add_bos_token=true`). El GGUF contiene 148 tensores, de los cuales 93 están cuantizados en Q8_0 y 55 permanecen en F32.

El modelo es un derivado de LiquidAI/LFM2.5-1.2B-Thinking, afinado por WithinUsAI en dos fases. La fase 2 se entrenó con 10.708 ejemplos y 670 pasos de optimizador, con 2.742.808 tokens de pérdida acumulada, reduciendo la pérdida en validación de 2,699889 a 1,995967. Posteriormente, una fase de corrección (fix2) partió del modelo fix1 y se entrenó con 6800 ejemplos (de un conjunto de 6900, con 100 reservados) durante 425 pasos, con 1.039.004 tokens de pérdida y una caída de la pérdida en validación de 2,0475 a 0,1602. Los datasets empleados incluyen trazas de razonamiento y agentes de terceros (TeichAI, armand0e, greghavens, lordx64, AlinCiocan, drkylj, atmike), entre ellos `claude-sonnet-4.5-high-reasoning-250x`, `claude-4.5-opus-high-reasoning-250x`, `Claude-Opus-4.6-Reasoning-887x`, `Claude-Sonnet-4.6-Reasoning-1100x`, `lordx64-claude-opus-4.7-max-cleaned`, `claude-opus-4.8-pi-traces`, `fable-5-coding-and-debugging-traces`, `agentic-distill-fable-5-sft`, `Fable-5-Chat`, `fable-5-claude-code-traces`, `prophet-claude-traces` y `fable-5.1-premium`. Además, el autor indica que el modelo incorpora entrenamiento de comportamiento de razonamiento "autonomous adaptive meta-learning" (400 ejemplos: monitorizar, detectar una ruta bloqueada o incorrecta, cambiar de estrategia, autocorregirse, extraer una regla reutilizable y aplicarla a un caso nuevo), y aclara explícitamente que se trata de entrenamiento de comportamiento y no de meta-aprendizaje con actualización de pesos en línea.

Una innovación destacable es el modo de razonamiento permanente: la plantilla de chat siempre inyecta la instrucción de thinking y el prompt de generación siempre abre con la etiqueta think. El usuario selecciona la profundidad mediante el argumento `reasoning_effort` de la plantilla (`med`, `high`, `xhigh`, `xhyper`); los valores inválidos, incluido `"off"`, lanzan un error por diseño. Los runtimes que no permiten pasar argumentos a la plantilla usan el modo `high` por defecto.

## Capacidades

- Generación de texto conversacional con razonamiento encadenado permanente (etiquetas think siempre presentes).
- Cuatro niveles de profundidad de razonamiento seleccionables: `med` (razonamiento breve y directo), `high` (predeterminado, razonamiento paso a paso con comprobación del resultado), `xhigh` (alternativas exhaustivas, casos límite y autocrítica) y `xhyper` (razonamiento multi-pasada de máxima profundidad).
- Comportamiento de razonamiento adaptativo entrenado: detección de caminos bloqueados o incorrectos, cambio de estrategia, autocorrección y extracción de reglas reutilizables.
- Generación orientada a agentes y trazas de herramientas, según los datasets de agentes y trazas de código empleados en el entrenamiento.
- Generación de código y depuración, según los datasets de código y depuración presentes en el conjunto de entrenamiento.
- Capacidades multilingües: no disponible (la model card no especifica idiomas).
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Capacidades de visión o audio: no disponibles.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en las etiquetas).

## Casos de uso

- Asistente de razonamiento local en estación de trabajo: con un GGUF Q8_0 de 1,25 GB, el modelo puede ejecutarse en un portátil o un equipo sin GPU dedicada mediante llama.cpp. El modo `high` permite obtener razonamientos paso a paso en tareas de análisis o explicación sin depender de servicios en la nube.
- Generación y revisión de código en pipelines locales: los datasets de trazas de código y depuración empleados en el entrenamiento permiten usar el modelo para proponer funciones, detectar errores en fragmentos y explicar correcciones, con la opción `xhigh` para casos complejos donde interesa explorar alternativas.
- Construcción de agentes de razonamiento con razonamiento visible: la plantilla siempre emite etiquetas think, lo que facilita registrar y auditar el proceso de razonamiento del agente en el log del sistema, útil para depurar decision trees en prototipos de agentes.
- Prototipado de ajuste de profundidad de razonamiento: el parámetro `reasoning_effort` permite medir coste frente a calidad con un mismo modelo, ajustando `med` o `high` para tareas de baja latencia y `xhigh` o `xhyper` para tareas críticas.
- Educación y explicaciones paso a paso: el modo `med` o `high` produce razonamiento compacto y verificable, adecuado para generar explicaciones de problemas matemáticos o lógicos mostrando el proceso intermedio.
- Procesado por lotes con requisitos de privacidad: al ser desplegable localmente y con una licencia que permite el uso comercial por debajo del umbral de 10 M USD de ingresos anuales, el modelo encaja en entornos donde los datos no pueden salir de la infraestructura (análisis de documentos internos con razonamiento).
- Experimentación académica con modelos pequeños de razonamiento: el modelo base LFM2.5-1.2B-Thinking y sus derivados son útiles para estudiar comportamiento de razonamiento forzado y entrenamiento con trazas, con un coste de cómputo bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas en validación (held-out loss) y pruebas de humo internas (12/12 en smoke y EOS para la versión fix2), y advierte explícitamente de que la pérdida en validación no constituye una afirmación de rendimiento de benchmark.

| Metrica | Valor reportado | Comentario |
|---|---|---|
| Held-out loss (fase 2) | 2,699889 -> 1,995967 | Conjuntos de validación distintos por fase, no comparables entre fases |
| Held-out loss (fix2) | 2,0475 -> 0,1602 | 6800 ejemplos, 425 pasos, 1.039.004 tokens de pérdida |
| Pruebas de humo | 12/12 (smoke y EOS) | Pruebas internas del autor, no benchmarks públicos |
| MMLU, HumanEval, GSM8K, etc. | no disponible | No publicados |

## Requisitos de hardware

- VRAM estimada para el GGUF Q8_0: aproximadamente 1,25 GB de pesos, por lo que cabe en prácticamente cualquier GPU con 2 GB o más de memoria; con KV cache y contexto extendido conviene disponer de 2 a 4 GB según longitud de contexto (la longitud de contexto no está documentada).
- Cabe en GPU de consumo: sí, en cualquier GPU reciente con 4 GB o más (GTX 1650, RTX 3060, RTX 4090, etc.), así como en CPU vía llama.cpp.
- GPU recomendadas por escenario: RTX 4090 o A100 no son necesarias para el tamaño de pesos, pero proporcionan mayor throughput y contexto; para despliegues en servidor se recomienda una L4 o A10 con holgura de VRAM si se busca concurrencia.
- Opciones de despliegue: llama.cpp (requiere una compilación con soporte de arquitectura `lfm2`; las versiones anteriores sin soporte lfm2 rechazan el archivo), o cualquier runtime GGUF que implemente `lfm2`; no se documenta compatibilidad oficial con vLLM, TGI, Ollama u otros.
- Consideración de configuración: el chat template no emite `bos_token`, por lo que el runtime debe añadirlo una sola vez (`tokenizer.ggml.add_bos_token=true`).
- Latencia y throughput estimados: no disponibles. El modo de razonamiento permanente incrementa el número de tokens generados frente a modelos sin thinking, especialmente en `xhigh` y `xhyper`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WithinUsAI/Liquid.Claude5.Thinking.1B-GGUF (este modelo) | 1.170.340.608 | no disponible | Thinking permanente con 4 niveles de `reasoning_effort`; GGUF Q8_0 | LFM Open License v1.0 (uso comercial bajo umbral de 10 M USD) | Hugging Face, 317 descargas, 2 likes |
| LiquidAI/LFM2.5-1.2B-Thinking | aproximadamente 1,2 B | no disponible en esta ficha | Thinking (modelo base del fine-tune) | LFM Open License v1.0 | Hugging Face (repo oficial de Liquid AI) |
| WithinUsAI/Liquid.Claude5.Thinking.1B (bf16) | 1.170.340.608 | no disponible | Thinking permanente con 4 niveles; safetensors bf16 | LFM Open License v1.0 | Hugging Face (modelo base del GGUF) |

Las dos alternativas son el modelo base oficial y la versión bf16 del mismo fine-tune; no se dispone de datos públicos de benchmarks para comparar rendimiento frente a otros modelos de tamaño similar.

## Limitaciones y advertencias

- No existen benchmarks públicos publicados; el autor solo reporta pérdidas en validación y pruebas de humo, y advierte de que la pérdida en validación no es una afirmación de rendimiento. Cualquier decisión de uso en producción debe basarse en evaluación propia.
- El modo thinking es permanente: no existe modo desactivado y pasar `"off"` u otro valor inválido a `reasoning_effort` lanza un error por diseño. Esto aumenta la latencia y el consumo de tokens frente a modelos con razonamiento opcional.
- Riesgo de alucinación: no se ha evaluado ni documentado; un modelo de 1 B con razonamiento forzado puede producir cadenas de razonamiento plausibles pero incorrectas. Requiere validación en el caso de uso.
- Licencia LFM Open License v1.0: el uso comercial está condicionado al umbral de 10 M USD de ingresos anuales; la redistribución exige atribución. La licencia del dataset `lordx64/agentic-distill-fable-5-sft` es AGPL-3.0, lo que el propio autor señala como advertencia, y las licencias de los datasets de origen siguen aplicando.
- Idiomas soportados no documentados; no hay garantía de calidad en castellano ni en idiomas distintos del inglés.
- Compatibilidad de runtime limitada: solo funciona en compilaciones de llama.cpp (u otro runtime GGUF) con soporte de arquitectura `lfm2`. Las compilaciones anteriores rechazan el archivo.
- Requiere añadir el BOS correctamente (`tokenizer.ggml.add_bos_token=true`); la plantilla de chat no lo emite.
- El repositorio fue actualizado el 28 de diciembre de 2026 reemplazando el archivo fix1 por el fix2 bajo el mismo nombre de fichero; verificar el SHA-256 (`b8e2841f0ddf592d89d80d67deec32327ba311992f25b77defd8283c42da1aec`) al descargar.
- El "meta-learning adaptativo" mencionado por el autor es entrenamiento de comportamiento de razonamiento con 400 ejemplos y no actualización de pesos en línea; no debe interpretarse como capacidad de aprendizaje continuo.
- Repositorio con pocas descargas (317) y 2 likes en el momento de la ficha; no hay evaluación independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/WithinUsAI/Liquid.Claude5.Thinking.1B-GGUF
- Modelo base bf16: https://huggingface.co/WithinUsAI/Liquid.Claude5.Thinking.1B
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Licencia LFM Open License v1.0: disponible en el fichero `LICENSE` del repositorio
- Script de conversión y publicación incluido: `LiquidClaude5_GGUF_Publish_Kaggle_Cell.py`
- Plantilla de chat: `chat_template.jinja` en el repositorio
- Fichero GGUF: `Liquid.Christ.Thinking.1B-Q8_0.gguf` (denominación exacta: `Liquid.Claude5.Thinking.1B-Q8_0.gguf`)
- Papers, blogs o demos adicionales: no disponibles
