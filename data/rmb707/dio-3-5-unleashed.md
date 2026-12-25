# rmb707/Dio-3.5-Unleashed

## Resumen

Dio 3.5 Unleashed es un adaptador LoRA de rango 16 publicado por el usuario rmb707 (NorfBay) sobre el modelo base ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF, una versión cuantizada a 2,5 bits por peso del modelo Muse Glimmer 1.5 30B de Meta. El adaptador se distribuye en formato GGUF (148 MB) y está pensado para cargarse junto al archivo base IQ2_XS mediante llama.cpp, de modo que el conjunto completo quepa en una GPU de 12 GB.

El modelo está orientado al desarrollo de videojuegos y a la generación de código, con un ajuste adicional que incorpora el adaptador "uncensored" público de AtomicChat, por lo que no aplica filtros de rechazo. Incluye soporte para un parámetro `reasoning_effort` con cuatro niveles (low, medium, high, xhigh) y una ventana de contexto que llama.cpp ajusta dinámicamente según la VRAM disponible; el autor reporta haber procesado textos de hasta 378.537 tokens en una RTX 3080 Ti de 12 GB.

Su relevancia radica en que demuestra que un modelo de 30B cuantizado agresivamente puede ejecutarse en hardware de consumo con un adaptador especializado y mantener rendimiento competitivo en matemáticas y programación de competición, a costa de una mayor tasa de errores derivada de la cuantización a 2,5 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse Glimmer 1.5 30B; el adaptador es LoRA de rango 16) |
| Parametros totales | 30B (modelo base); adaptador LoRA de 148 MB |
| Parametros activos | no disponible |
| Longitud de contexto | Dinámica según VRAM; el autor reporta 378.537 tokens en una RTX 3080 Ti de 12 GB y un uso diario de 128K tokens para dos chats |
| Tipos de cuantizacion | Base IQ2_XS (2,5 bits por peso, GSQ-RCO); adaptador Q8_0; modelo draft Q3_K_S |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA GGUF + modelo base GGUF) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 (escala de carga 1) entrenado sobre el archivo cuantizado IQ2_XS de Muse Glimmer 1.5 30B producido por ISTA-DASLab con cuantización GSQ-RCO a 2,5 bits por peso. El adaptador incorpora además el adaptador "uncensored" público de AtomicChat, lo que elimina los mecanismos de rechazo del modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el adaptador.

Como innovación técnica destacable, el autor publica un modelo draft opcional (`dflash-Muse-Glimmer-1.5-30B-Q3_K_S.gguf`, comprimido de 1.884 MB a 1.205 MB) para decodificación especulativa, junto con kernels propios en su repositorio de GitHub. El autor advierte que, en llama.cpp estándar, el modelo draft ralentiza la inferencia (de 42-45 a 13-20 tokens por segundo en una RTX 3080 Ti) porque solo acierta entre el 21% y el 31% de sus predicciones; solo resulta ventajoso con los kernels parcheados del repositorio.

## Capacidades

- Generación de texto en inglés con modo de razonamiento configurable mediante `reasoning_effort` (low, medium, high, xhigh).
- Razonamiento matemático de nivel avanzado: el autor reporta 59/60 aciertos en problemas de niveles 4 y 5 de MATH-500.
- Generación de código de competición: 52/60 problemas resueltos de LiveCodeBench 2025 en una ejecución.
- Desarrollo de videojuegos: scripts para Godot 4, Roblox y Blender (el autor recomienda `reasoning_effort` en `high` para código).
- Sin mecanismos de rechazo (uncensored): no filtra peticiones.
- Soporte de tool calling y function calling: no disponible explícitamente en la documentación; depende de las capacidades del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente en la model card.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidad de contexto largo verificada: recuperación de tres hechos ocultos en un texto de 378.537 tokens.

## Casos de uso

- Generación de scripts para Godot 4 en producción: el autor validó que con `reasoning_effort` en `high` los scripts se cargan correctamente en Godot, mientras que con `low` tres de cada cuatro fallaban por firmas de función incorrectas o variables duplicadas. Es adecuado porque el adaptador fue entrenado específicamente para trabajo de juego.
- Automatización de tareas de programación de videojuegos: los 12 trabajos de juego propios del autor obtuvieron 10 aprobados en todas las comprobaciones, lo que lo hace útil para pipelines de generación de código auxiliar (scripts de comportamiento, utilidades de editor).
- Resolución de problemas matemáticos complejos offline: 59/60 aciertos en MATH-500 con un 26% menos de tokens que el modelo base sin el adaptador, ejecutándose en una sola GPU de 12 GB.
- Programación de competición y práctica algorítmica: 52/60 problemas de LiveCodeBench 2025 resueltos, con 15/20 en el subconjunto de problemas difíciles frente a 10/20 del modelo base.
- Análisis de documentos muy largos: la ventana dinámica de llama.cpp permite procesar textos de cientos de miles de tokens en hardware de consumo, útil para revisión de código o documentación extensa en una sola pasada.
- Asistente de código local sin restricciones de contenido: al no aplicar filtros de rechazo, es adecuado para entornos de desarrollo internos donde se necesita libertad creativa en la generación de contenido (por ejemplo, narrativa o mecánicas de juego violentas), siempre que el operador añada su propia capa de moderación si lo expone a terceros.
- Despliegue en estaciones de trabajo con GPU de 12 GB: el conjunto base + adaptador + draft ocupa aproximadamente 11 GB descargados, lo que permite ejecutar un modelo de 30B en tarjetas como RTX 3080 Ti, RTX 3060 de 12 GB o RTX 4070.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados una vez en una RTX 3080 Ti comparando el adaptador frente al mismo modelo base cuantizado sin entrenamiento adicional:

| Test | Dio 3.5 Unleashed | Base sin adaptador |
|---|---|---|
| Matemáticas difíciles: 60 problemas de niveles 4 y 5 de MATH-500 | 59 correctos, 78.738 tokens | 59 correctos, 106.524 tokens |
| Código de competición: 60 problemas de LiveCodeBench 2025 | 52 resueltos, 145.236 tokens | 48 resueltos, 169.026 tokens |
| Subconjunto de los 20 problemas difíciles de LiveCodeBench | 15 resueltos | 10 resueltos |
| 12 trabajos de juego propios (todas las comprobaciones superadas) | 10 | 10 |

Notas del autor sobre la validez de los resultados: la diferencia en LiveCodeBench (4 problemas más) no alcanza significación estadística (test exacto de McNemar, p = 0,29) y debe tomarse como indicio, no como prueba. Las comprobaciones de los trabajos de juego son estáticas (un script analiza el código) y no abren Godot, Roblox ni Blender. El autor advierte explícitamente de que no se debe evaluar el modelo en HumanEval ni MBPP porque parte de esos problemas estaban en los datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11 GB para el conjunto base IQ2_XS + adaptador LoRA Q8_0; el autor confirma ejecución en una GPU de 12 GB.
- GPU recomendadas: RTX 3080 Ti (validada por el autor), RTX 3060 12 GB, RTX 4070; GPUs de datacenter como A100 o H100 no están documentadas para este formato GGUF.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM. Sin GPU funciona, pero el autor indica que tarda minutos por línea generada.
- Opciones de despliegue: llama.cpp (llama-server b13707 o superior) con `--lora` y `--jinja`; los scripts `start.sh` y `start.ps1` automatizan la descarga y verificación SHA-256. Otras aplicaciones solo pueden ejecutarlo si soportan cargar adaptadores GGUF junto a modelos GGUF.
- Throughput: 42-45 tokens por segundo en una RTX 3080 Ti con llama.cpp estándar sin modelo draft; 13-20 tokens por segundo con el modelo draft en llama.cpp estándar; 16 tokens por segundo al final de una sesión de contexto de 378.537 tokens. El adaptador reduce la velocidad aproximadamente un quinto en llama.cpp estándar y un 12% con los kernels propios del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dio 3.5 Unleashed (adaptador sobre Muse Glimmer 1.5 30B IQ2_XS) | 30B base, LoRA rango 16 | Dinámico hasta 378.537 tokens reportados | MATH-500 59/60; LiveCodeBench 52/60 | Apache 2.0 | Hugging Face (GGUF) |
| Muse Glimmer 1.5 30B GSQ-RCO (modelo base sin adaptador) | 30B | Igual que Dio | MATH-500 59/60; LiveCodeBench 48/60 | Apache 2.0 | Hugging Face (GGUF) |
| Muse Glimmer 1.5 30B (versión completa de Meta) | 30B | no disponible | No documentado en la información disponible | no disponible | Hugging Face |
| AtomicChat Muse-Glimmer-1.5-30B-Uncensored-GGUF | 30B (adaptador sin filtros) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa directa más relevante es frente al modelo base sin adaptador: Dio iguala en matemáticas con un 26% menos de tokens y mejora ligeramente en código de competición, aunque la mejora no es estadísticamente significativa. No se dispone de datos para comparar con modelos de otros fabricantes de tamaño similar.

## Limitaciones y advertencias

- El adaptador elimina los mecanismos de rechazo del modelo base (incorpora el adaptador uncensored de AtomicChat). Si se expone a terceros, es imprescindible añadir una capa de moderación propia.
- La cuantización a 2,5 bits por peso introduce errores que el modelo completo no comete; el autor recomienda verificar las salidas.
- Para generación de código se debe usar `reasoning_effort` en `high`; en `low` se observaron fallos en tres de cada cuatro scripts de Godot 4 probados.
- El adaptador solo ha sido probado con el archivo base `Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS.gguf`; usarlo con otro archivo no está validado.
- El modelo draft recomendado para decodificación especulativa ralentiza la inferencia en llama.cpp estándar (13-20 tokens/s frente a 42-45 tokens/s); solo es ventajoso con los kernels parcheados del autor.
- El adaptador añade sobrecoste de velocidad: aproximadamente un quinto en llama.cpp estándar y un 12% con los kernels propios.
- Idiomas: solo inglés, sin capacidades multilingües documentadas.
- Riesgo de alucinación: no cuantificado en la documentación; la cuantización agresiva y la ausencia de filtros aumentan el riesgo en producción.
- Los resultados de benchmarks provienen de una única ejecución en una sola GPU y algunos no son estadísticamente significativos.
- Compatibilidad: solo las aplicaciones capaces de cargar adaptadores GGUF junto a modelos GGUF pueden ejecutarlo.

## Enlaces

- [Modelo en Hugging Face: rmb707/Dio-3.5-Unleashed](https://huggingface.co/rmb707/Dio-3.5-Unleashed)
- [Repositorio del autor con código de entrenamiento, kernels y resultados brutos](https://github.com/rmb707/dio)
- [Modelo base cuantizado: ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF)
- [Muse Glimmer 1.5 30B (Meta)](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Adaptador uncensored de AtomicChat](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)
- [llama.cpp (releases)](https://github.com/ggml-org/llama.cpp/releases)
- [Sitio de NorfBay](https://norfbay.com)
