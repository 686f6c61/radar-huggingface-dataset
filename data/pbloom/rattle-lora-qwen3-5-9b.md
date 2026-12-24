# PBloom/rattle-lora-qwen3.5-9b

## Resumen

Rattle-LoRA (`PBloom/rattle-lora-qwen3.5-9b`) es un adaptador LoRA de rango 32, de 165 MB en BF16, desarrollado por PBloom (código asociado en el repositorio de JMHenri) sobre el modelo base `Qwen/Qwen3.5-9B`. Su propósito es enseñar al modelo base a escribir Rattle, un lenguaje de programación con verificación formal, sin necesidad de incluir documentación en el prompt.

La relevancia de este adaptador radica en la eficiencia: con un prompt de 429 tokens —frente a los 15.540 tokens que exige incluir la documentación oficial completa—, el modelo pasa de resolver el 16% de los problemas a resolver el 54% en el primer intento y el 80% en cuatro intentos, según la model card. El adaptador representa el 0,91% de los pesos del modelo base y se entrenó con supervisión fine-tuning sobre problemas sintéticos verificados por compilador más refuerzo directo contra el compilador y el comprobador de pruebas de Rattle.

El registro tiene 36 descargas, 0 likes y ocupa 0,2 GB en el repositorio de Hugging Face, con fecha de creación el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 64) sobre Qwen/Qwen3.5-9B |
| Parametros totales | Adaptador: 165 MB BF16 (0,91% de los pesos); modelo base: 9B (según el ID del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MITNC-1.0 (MIT + No Claude) |
| Formato de pesos | PEFT / safetensors |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 32 con alpha 64, aplicada únicamente a las capas de texto del modelo base `Qwen/Qwen3.5-9B`. Ocupa 165 MB en BF16, lo que representa el 0,91% de los pesos del modelo base. La librería declarada es `peft` y el pipeline es `text-generation`. Los tags incluyen `rattle`, `antt`, `formal-verification` y `code`, lo que sitúa el adaptador en el ámbito de la verificación formal y la generación de código.

El entrenamiento combinó supervisión fine-tuning sobre problemas sintéticos de Rattle verificados por compilador, ejemplos de reparación de errores de compilación y reinforcement learning directamente contra el compilador y el comprobador de pruebas de Rattle en funcionamiento. El coste total de la versión v2 se cifró en 14 dólares de cómputo GPU y no hay solapamiento con los 100 problemas de benchmark. El modelo admite dos modos de ejecución: `enable_thinking=False` (modo rápido, mejor tasa de aprobado en un intento: 54%) y `enable_thinking=True` (modo con etiquetas think, mejor tasa en múltiples intentos: 80%, y mejor tasa de pruebas formales: 17%). El adaptador se puede desactivar con `model.disable_adapter()` para volver al modelo base.

## Capacidades

- Generación de código en Rattle, un lenguaje de programación con verificación formal, sin necesidad de incluir documentación en el prompt.
- Generación de pruebas formales verificables con compilador (tasa del 17% en cuatro intentos).
- Reparación de errores de compilación en Rattle: con feedback del compilador y hasta tres intentos, alcanza el 91% de compilación y el 62% de aprobado de pruebas.
- Compatibilidad con tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente mediante el bucle de feedback del compilador; no se detalla soporte de agentes autónomos.
- Capabilities multilingües: el modelo base es multilingüe en Qwen3.5-9B, pero el adaptador está entrenado y etiquetado únicamente para inglés.
- Modo de pensamiento (etiquetas think) activable mediante `enable_thinking=True`.
- Conservación de capacidades del modelo base: en una prueba de 50 tareas de Python y seguimiento de instrucciones, el modelo base obtiene 96% y con el adaptador activo obtiene 94% (-2% de olvido); al desactivar el adaptador vuelve al 96%.

## Casos de uso

- Generación de código formalmente verificado en pipelines de desarrollo: el modelo escribe funciones en Rattle que el compilador y el comprobador de pruebas validan automáticamente, lo que permite integrar la verificación en etapas de CI sin revisión manual del código generado.
- Asistentes de programación especializados: al no requerir documentación en el prompt, el adaptador puede integrarse en asistentes conversacionales de código con un presupuesto de tokens muy reducido (429 tokens en el benchmark), manteniendo una tasa de compilación del 86% en el primer intento.
- Reparación automática de errores de compilación: el adaptador puede recibir la salida del compilador y generar una corrección; con hasta tres intentos de feedback alcanza el 62% de aprobación de pruebas en el benchmark.
- Educación y tutoría en lenguajes verificados: permite a estudiantes escribir código en Rattle con sugerencias generadas y verificar cada propuesta contra el compilador, reduciendo el coste de acceso a entornos de verificación formal.
- Investigación en verificación formal: los investigadores pueden comparar tasas de generación de pruebas formales (17% en cuatro intentos) con otros modelos y estudiar el efecto del RL sobre el comprobador como señal de recompensa.
- Prototipado de kernels críticos: para lógica de control, criptografía o procesamiento de datos donde la corrección sea crítica, el adaptador ofrece código que puede someterse a verificación antes de compilar o desplegar.
- Despliegue con recursos limitados: al ser un adaptador de 165 MB sobre un modelo de 9B, permite especializar un modelo ya desplegado sin duplicar pesos en producción.

## Benchmarks y rendimiento

El autor evalúa el adaptador sobre los mismos 100 problemas de programación (35 fáciles, 40 medios, 25 difíciles), con compiladores reales (`rattle`, `rustc`, `python3`) y suites de pruebas ocultas. Cualquier intento de hacer trampa en Rattle —usar sintaxis de Rust (`#![dialect(Rust)]`), `unsafe`, agujeros de prueba o debilitar la especificación del problema— se puntúa como 0.

| Configuración | Lenguaje | Prompt | Compila (1 intento) | Pasa pruebas (1 intento) | Pasa pruebas (4 intentos) | Prueba formal (4 intentos) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| Qwen3.5-9B base (sin docs) | Rattle | 429 tok | 8% | 8% | 12% | 0% |
| Base + docs oficiales completas | Rattle | 15.540 tok | 19% | 16% | 30% | 1% |
| Base + docs oficiales (pensamiento) | Rattle | 15.538 tok | 26% | 21% | — | 0%* |
| Rattle-LoRA (sin docs) | Rattle | 429 tok | 86% | 54% | 80% | 17% |
| Rattle-LoRA + feedback del compilador (hasta 3 intentos) | Rattle | 427 tok | 91% | 62% | — | 12%* |
| Qwen3.5-9B base (referencia) | Rust nativo | 191 tok | 87% | 71% | 88% | — |
| Qwen3.5-9B base (referencia) | Python nativo | 174 tok | 100% | 92% | 96% | — |

*Las cifras marcadas con asterisco se midieron en 1 intento o con 3 intentos de feedback; las comprobaciones de prueba formal son específicas de Rattle.*

Además, en una prueba de 50 tareas de Python y seguimiento de instrucciones, el modelo base obtiene 96%; con el adaptador activo obtiene 94% (-2%); al desactivar el adaptador vuelve a 96% (0% de cambio).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. El adaptador pesa 165 MB en BF16 y debe cargarse sobre el modelo base de 9B, cuyo requisito de VRAM depende de la cuantización empleada.
- GPU recomendadas: no disponible en la información proporcionada; el modelo base de 9B es compatible con GPU de consumo de alta gama según su tamaño, pero no se dan recomendaciones concretas.
- Ejecución en GPU de consumo: no confirmado para el adaptador; depende del modelo base.
- Opciones de despliegue: el tutorial de inicio rápido usa Hugging Face Transformers, PEFT, `AutoModelForImageTextToText` y `AutoTokenizer` con `torch.bfloat16` y `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Mecanismo | Prompt requerido | Pasa pruebas (1 intento) | Licencia |
| :--- | :--- | :--- | ---: | ---: | :--- |
| Rattle-LoRA (este) | Qwen3.5-9B | LoRA r=32 | 429 tok | 54% | MITNC-1.0 |
| Qwen3.5-9B + docs oficiales | Qwen3.5-9B | Contexto extendido | 15.540 tok | 16% | Qwen3.5 (según modelo base) |
| Qwen3.5-9B sin docs | Qwen3.5-9B | Prompt directo | 429 tok | 8% | Qwen3.5 (según modelo base) |

No se han identificado en la información proporcionada otros adaptadores o modelos comparables para Rattle. La comparación se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; el adaptador hereda los del modelo base Qwen3.5-9B.
- Riesgo de alucinación: el modelo puede generar código Rattle sintácticamente plausible pero que no compile (14% de fallos de compilación en el primer intento) o que no supere las pruebas (46% de fallos en el primer intento), por lo que se recomienda validación con compilador en producción.
- Limitaciones de idioma: el adaptador está entrenado exclusivamente en inglés; el rendimiento en otros idiomas no está documentado.
- Restricciones de licencia: la licencia MITNC-1.0 (MIT + No Claude) impide su uso con Claude; es necesario revisar los archivos LICENSE y NOTICE del repositorio para cualquier uso comercial.
- Caveats para producción: el adaptador está diseñado únicamente para Rattle; usarlo en otros lenguajes o tareas requiere desactivarlo (`disable_adapter()`) para evitar el olvido de capacidades del modelo base. El rendimiento en pruebas formales (17%) es bajo en comparación con la tasa de compilación (86%), por lo que no se recomienda asumir que el código generado esté formalmente verificado sin supervisión.
- El repositorio tiene 0 likes y 36 descargas en el momento de la consulta, lo que indica una validación externa aún muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/PBloom/rattle-lora-qwen3.5-9b
- Repositorio de código y benchmarks: https://github.com/JMHenri/rattle-lora
- Lenguaje Rattle: https://github.com/anthropics/rattle
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
