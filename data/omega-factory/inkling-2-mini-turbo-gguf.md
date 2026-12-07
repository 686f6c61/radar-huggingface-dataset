# Omega-Factory/Inkling-2-Mini-Turbo-GGUF

## Resumen

Inkling-2-Mini-Turbo-GGUF es una compilación cuantizada y comprimida del modelo base thinkingmachines/Inkling-2-Mini, publicada por Omega-Factory. El modelo original emplea una arquitectura de mezcla de expertos con bucles (denominada inkling2_loop por el autor de la cuantización), con 24 capas de las cuales las capas centrales 6 a 17 se reejecutan tres veces. Esta versión Turbo reduce el peso en disco de 52,23 GB (BF16) a 15,86 GB en su variante Q4_K_M, un 69,6 % menos, manteniendo el mismo espacio de parámetros.

El modelo cuenta con 23.011.852.416 parámetros totales según los pesos safetensors del repositorio, aunque la model card indica 23,33 B (comprimido desde 26,39 B del original). Incorpora 112 expertos enrutados por capa (reducidos desde 128) con activación top-8. La ventana de contexto declarada en la model card es de 1.048.576 tokens, si bien el propio autor indica que las evaluaciones se realizaron con contexto de 8192 tokens.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un MoE de más de 23 B en hardware de una sola GPU mediante llama.cpp u Ollama, con cuantizaciones Q8_0 y Q4_K_M verificadas mediante SHA-256 y evaluaciones emparejadas. No obstante, las propias métricas publicadas muestran degradación en tareas matemáticas (GSM8K y MATH-500) respecto al modelo base, lo que conviene tener en cuenta antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos con bucles (inkling2_loop), transformer MoE |
| Parametros totales | 23.011.852.416 (23,01 B); la model card indica 23,33 B comprimido desde 26,39 B |
| Parametros activos | No disponible (top-8 expertos enrutados por token, 112 expertos retenidos por capa) |
| Longitud de contexto | 1.048.576 tokens declarados; evaluado a 8192 tokens según el autor |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada), Q2_K |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors BF16 |
| Capas | 24 (capas centrales 6-17 reejecutadas 3 veces) |
| Expertos enrutados | 112 por capa (comprimidos desde 128), top-8 activos |
| Tamano del repo | 40,4 GB |
| Descargas | 675 |
| Fecha de creacion | 2026-12-02 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con bucles: 24 capas en total, de las cuales el núcleo central (capas 6 a 17) se ejecuta tres veces, lo que incrementa la profundidad efectiva sin aumentar proporcionalmente el número de parámetros. Cada capa retiene 112 expertos enrutados de los 128 originales, con activación top-8 por token. El modelo base parte de 26,39 B de parámetros y se comprime a 23,33 B en esta build, presumiblemente mediante poda de expertos y posterior cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal más allá del esquema de bucles. La model card de esta versión se centra en el proceso de compresión y verificación, no en el entrenamiento original.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de conversaciones multi-turno.
- Razonamiento matemático y aritmético (evaluado en GSM8K y MATH-500, con degradación respecto al base).
- Razonamiento de sentido común y conocimiento general (evaluado en ARC-Challenge).
- Compatibilidad con endpoints OpenAI mediante llama-server.
- Ejecución local con llama.cpp y Ollama.
- Capacidad de razonamiento multi-paso implícita por la arquitectura de bucles, aunque no se documenta un modo thinking explícito.
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes en la información disponible.
- Capacidades multilingües limitadas al inglés según el campo `language`.

## Casos de uso

- Despliegue local en una sola GPU: la variante Q4_K_M (15,86 GB) cabe en GPUs de 24 GB como la RTX 4090 o la A10G, permitiendo servir el modelo con llama-server en un endpoint compatible con OpenAI sin infraestructura en la nube.
- Prototipado de aplicaciones conversacionales: la ventana de contexto declarada de más de un millón de tokens (aunque evaluada a 8192) permite mantener historiales largos en pruebas de concepto con llama-cli u Ollama.
- Evaluación comparativa de cuantizaciones: el repositorio incluye benchmarks emparejados Q8_0 y Q4_K_M con intervalos de confianza y pruebas de McNemar, útil para decidir qué rung usar en función del presupuesto de memoria.
- Investigación sobre compresión de MoE: los datos de poda de expertos (128 a 112) y las métricas de degradación sirven para estudiar el impacto de la compresión en tareas matemáticas frente a sentido común.
- Razonamiento de sentido común en inglés: la mejora reportada en ARC-Challenge (60,5 % en Q4_K_M frente a 16 % del base) sugiere utilidad en tareas de opción múltiple, aunque el propio autor advierte que no se replicó.
- Servicio de bajo coste en hardware consumer: con Q4_K_M y offload completo (`-ngl 99`), se puede montar un servidor de inferencia en una estación de trabajo con una sola GPU de 24 GB para cargas moderadas.

## Benchmarks y rendimiento

Datos publicados por Omega-Factory (evaluación emparejada de 200 ítems, temperatura 0.0, seed 42):

| Variante | ARC-MC | GSM8K | MATH-500 | Tamano en disco |
|---|---:|---:|---:|---:|
| Base-BF16 | 16,00 % | 63,50 % | 48,00 % | 52,23 GB |
| Q8_0 | 53,00 % (+37,00 pp) | 53,50 % (-10,00 pp) | 42,00 % (-6,00 pp) | 24,57 GB |
| Q4_K_M (recomendada) | 60,50 % (+44,50 pp) | 54,00 % (-9,50 pp) | 37,00 % (-11,00 pp) | 15,86 GB |

Análisis de volteos McNemar para Q4_K_M: en ARC-Challenge 91 ítems pasaron de incorrectos a correctos y 2 al revés; en GSM8K 33 pasaron de correctos a incorrectos y 14 al revés; en MATH-500 38 pasaron de correctos a incorrectos y 16 al revés. El autor advierte que la mejora en ARC no se replicó y que las diferencias con intervalos de confianza que cruzan cero no son estadísticamente significativas a ese tamaño de muestra.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 15,86 GB en disco; Q8_0, 24,57 GB; Q2_K no se detalla pero sería inferior a Q4_K_M. El autor advierte que el tamaño en disco no equivale al consumo de VRAM en tiempo de ejecución, que depende del backend, batch y longitud de contexto.
- GPU recomendadas: NVIDIA H200 (host evaluado por el autor) para BF16; RTX 4090, A10G o L4 (24 GB) para Q4_K_M; A100 40 GB o H100 para Q8_0.
- Cabe en GPU consumer: sí, Q4_K_M en GPUs de 24 GB (RTX 4090, RTX 3090); Q8_0 requiere 32 GB o más.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (`ollama run hf.co/Omega-Factory/Inkling-2-Mini-Turbo-GGUF`), endpoints compatibles con OpenAI.
- Parámetros de sampling: temperatura 0.0 y seed 42 para evaluación determinista; temperatura 0.6-0.7 y min_p 0.01 para chat interactivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Inkling-2-Mini-Turbo Q4_K_M | 23,01 B | 1.048.576 (evaluado a 8192) | Apache 2.0 | GGUF | Cuantización verificada con benchmarks emparejados |
| Inkling-2-Mini (base BF16) | 26,39 B | No disponible | No disponible en la información | safetensors | Modelo original; mejor GSM8K y MATH-500 |
| Alternativas de ~20-30 B MoE | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias

- Degradación en matemáticas: GSM8K baja 9,50 pp y MATH-500 baja 11,00 pp respecto al base BF16 en Q4_K_M; usar con cautela en tareas aritméticas o de razonamiento matemático.
- La mejora reportada en ARC-Challenge (+44,50 pp) no se replicó en una segunda ejecución y el autor la atribuye a varianza de evaluación, no a una mejora real.
- Solo inglés: el campo `language` declara únicamente `en`; no hay soporte multilingüe documentado.
- Contexto efectivo limitado: aunque la model card declara 1.048.576 tokens, las evaluaciones se hicieron a 8192 tokens y el autor no garantiza el rendimiento a contextos mayores.
- El tamaño en disco no equivale al consumo de VRAM; es necesario perfilar la memoria pico según backend, batch y contexto.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini, que no se detalla en la información disponible.
- Riesgo de alucinación no cuantificado: no se publican métricas de fidelidad ni de tasa de alucinación.
- No se documenta soporte de tool calling, agentes, visión ni audio, lo que limita su uso en pipelines agénticos.
- Modelo con pocas descargas (675) y un solo like: ecosistema de validación comunitaria reducido.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Inkling-2-Mini-Turbo-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Página de release y benchmarks: https://omega-factory.ai/models/inkling-2-mini-turbo-gguf-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio llama.cpp (referenciado por la model card): no disponible en la información proporcionada
- Ollama (referenciado por la model card): no disponible en la información proporcionada
