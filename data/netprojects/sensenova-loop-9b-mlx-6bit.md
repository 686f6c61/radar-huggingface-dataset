# netprojects/SenseNova-Loop-9B-MLX-6bit

## Resumen

SenseNova-Loop-9B-MLX-6bit es una conversión a 6 bits en formato MLX del modelo SenseNova-Loop-9B, desarrollado originalmente por SenseTime/SenseNova y publicado el 17 de noviembre de 2026. Esta versión concreta la publica NetProjects (Internet Projects Ltd), un tercero no afiliado a SenseTime, y está pensada exclusivamente para ejecutarse en Apple Silicon mediante la librería mlx-lm. El modelo base es un transformer de tipo "looped" derivado de Qwen3.5, con aproximadamente 8.960 millones de parámetros y 56 pasadas de capa por token gracias a la reutilización de pesos.

La innovación principal del modelo base es la arquitectura de ejecución en bucle: las capas 0-3 se ejecutan una vez, las capas 4-27 se ejecutan dos veces compartiendo pesos y las capas 28-31 cierran el cómputo. Además, incorpora un esquema de dos flujos residuales denominado mHC en las capas 4-27, con enrutadores en float32 que no se cuantizan. El contexto se amplía mediante YaRN hasta 512K tokens, y el modelo incluye una cabeza MTP (multi-token prediction) que acelera la decodificación aproximadamente 1,7 veces.

Esta conversión resulta relevante porque permite ejecutar un modelo de casi 9.000 millones de parámetros con capacidades multimodales (texto e imagen) en un Mac de 16 GB de memoria unificada, ofreciendo una calidad cercana a la versión de 8 bits con un 25% menos de tamaño. El repo ocupa 8,7 GB y los pesos cuantizados pesan 7,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" basado en Qwen3.5, con atención completa y Gated DeltaNet, más mHC de dos flujos |
| Parametros totales | 8.956.947.840 (aprox. 8,96 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512K tokens con escalado YaRN (factor 2 sobre 262.144 posiciones) |
| Tipos de cuantizacion | 6 bits afín, group size 64; los 96 tensores de enrutadores y las 81 RMSNorm se mantienen en float32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con archivo adicional `model.fp32norms.safetensors` |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B es un transformer derivado de Qwen3.5 con dos modificaciones estructurales. La primera es la ejecución en bucle: 32 capas nominales que, al reutilizar las capas 4-27 dos veces, producen 56 pasadas de capa por token. Cada pasada dispone de su propia ranura de caché KV (para atención completa) o de estado convolucional y recurrente (para Gated DeltaNet). La segunda es el esquema mHC de dos flujos en las capas 4-27: el estado oculto se divide en dos flujos residuales enrutados por pequeños routers en float32 (puertas pre y post, más una matriz de mezcla Sinkhorn 2x2 con 20 iteraciones). Los 96 tensores de routers permanecen en float32 y no se cuantizan en esta conversión.

Esta versión MLX reproduce fielmente el código de SenseNova: el módulo `sensenova_loop.py` se incluye en el repo y se carga mediante `trust_remote_code=True`, mientras que las 81 RMSNorm se sirven en float32 para calcularse exactamente como en el código original. El contexto largo se implementa con escalado YaRN (factor 2 sobre 262.144 posiciones), tal como aparece en la configuración de SenseNova. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La cabeza MTP permite decodificación especulativa, con una aceleración reportada de aproximadamente 1,7 veces.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo "thinking" activable mediante `enable_thinking=True` en la plantilla de chat.
- Entrada multimodal de imagen y texto: el modelo acepta imágenes junto con prompts de texto (requiere el runtime `sensenova-loop-mlx` v0.3.0, no basta con mlx-lm).
- Razonamiento agéntico y tareas de múltiples pasos, evaluado en benchmarks como AutomationBench, Terminal-Bench 2.1 y GAIA.
- Generación y análisis de código, con resultados reportados en NL2Repo.
- Análisis de datos y consultas a bases de datos, evaluado en AIDABench y BIRD.
- Decodificación acelerada mediante cabeza MTP (multi-token prediction) con el runtime adecuado.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: con 7,3 GB de pesos y 512K tokens de contexto, el modelo puede mantener conversaciones multi-turno largas en un Mac de 16 GB, gestionando historiales extensos sin truncamiento agresivo.
- Análisis de documentos largos: la ventana de 512K tokens permite procesar informes, contratos o bases de código completas en una sola pasada; el propio autor verifica que la versión de 6 bits localiza un código de acceso oculto en un prompt de 64K tokens.
- Automatización de tareas agénticas: los resultados en AutomationBench (36,67) y GAIA (69,90) lo sitúan como candidato para pipelines de agentes que requieran planificación multi-paso y uso de herramientas.
- Asistencia en terminal y operaciones de sistema: Terminal-Bench 2.1 con 59,55 sugiere utilidad en tareas de línea de comandos y automatización de shell, integrable en flujos de trabajo de desarrollo.
- Generación y revisión de código en local: NL2Repo (41,36) indica capacidad para transformar especificaciones en repositorios; útil en entornos sin conexión o con requisitos de privacidad.
- Consultas sobre bases de datos: BIRD (72,34) respalda su uso para traducir preguntas en lenguaje natural a SQL y analizar esquemas de datos.
- Procesamiento de imágenes en local: con el runtime de visión, puede describir fotos, extraer texto de imágenes o responder preguntas visuales sin enviar datos a la nube, adecuado para entornos con restricciones de privacidad.
- Prototipado e investigación en arquitecturas looped: al incluir el código `sensenova_loop.py` y pesos en float32 para routers y normas, sirve como banco de pruebas para estudiar ejecución en bucle y mHC en Apple Silicon.

## Benchmarks y rendimiento

Los siguientes resultados son los reportados por SenseNova para el modelo original en BF16, copiados de la model card original. No corresponden a la versión MLX de 6 bits.

| Benchmark | SenseNova-Loop-9B | SenseNova-Loop-9B-Preview | Qwen3.8-27B |
|---|---|---|---|
| AutomationBench | 36,67 | 14,33 | 36,67 |
| Terminal-Bench 2.1 | 59,55 | 40,45 | no disponible |
| GAIA | 69,90 | 37,86 | no disponible |
| AIDABench | 65,31 | no disponible | 65,01 |
| NL2Repo | 41,36 | no disponible | 44,60 |
| BIRD | 72,34 | 71,38 | no disponible |

Además, el autor de la conversión reporta métricas de fidelidad frente al código PyTorch de SenseNova (Transformers 5.18, bf16) sobre 16 prompts, evaluando todas las posiciones:

| Build | Tamano | Mismo token top que el código de SenseNova | KL en el último token | Texto greedy idéntico (16 prompts) | Prompts con imagen: mismo token top que bf16 |
|---|---|---|---|---|---|
| 6-bit (esta versión) | 7,3 GB | 96,7% | 0,0056 | 4 / 16 | 98,0% |
| 8-bit | 9,5 GB | 98,6% | 0,0015 | 11 / 16 | 96,7% |
| 4-bit | 5,1 GB | 84,4% | 0,1038 | 2 / 16 | 95,4% |
| bf16 | 17,9 GB | 99,1% | 0,0005 | 12 / 16 | referencia |

Las pruebas se realizaron en un MacBook Pro M5 Max con 128 GB de memoria, entre el 17 y el 18 de noviembre de 2026.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,3 GB de pesos para la versión de 6 bits; el repo completo ocupa 8,7 GB. El autor recomienda que la descarga no supere el 60% de la memoria del equipo para dejar espacio a macOS y a prompts largos.
- Equipos compatibles: Mac de 16 GB (esta versión de 6 bits es la recomendada); Mac de 16 GB con menos margen puede usar la versión de 4 bits (6,4 GB); Mac de 24 GB puede usar la de 8 bits (10,9 GB); Mac de 48 GB o más puede usar bf16 (19,3 GB).
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4, M5 y variantes Pro/Max/Ultra). No es compatible con GPU NVIDIA ni AMD por el formato MLX.
- Cabe en GPU de consumo: sí, en Apple Silicon con 16 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-lm` 0.32 o superior con Python 3.11 o superior; servidor mediante `mlx_lm.server --trust-remote-code`; para entrada de imagen y decodificación MTP se requiere el runtime `sensenova-loop-mlx` v0.3.0.
- Latencia y throughput: no se proporcionan cifras absolutas de tokens por segundo. El autor reporta una aceleración de aproximadamente 1,7 veces en decodificación al usar la cabeza MTP, con salida greedy idéntica a la decodificación plana salvo cuando los dos mejores tokens están empatados dentro de 0,25 logits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-MLX-6bit (esta versión) | 8,96 mil millones | 512K (YaRN) | Apache 2.0 | Hugging Face, formato MLX | Solo Apple Silicon; incluye visión y MTP |
| SenseNova-Loop-9B (bf16 original) | 8,96 mil millones | 512K (YaRN) | Apache 2.0 | Hugging Face, safetensors | Referencia de calidad; requiere más memoria |
| SenseNova-Loop-9B-Preview | no disponible | no disponible | no disponible | Hugging Face | Versión previa; peor en los siete benchmarks comparados |
| Qwen3.8-27B | 27 mil millones (aprox.) | no disponible | no disponible | no disponible | Comparable en AutomationBench y AIDABench; superior en NL2Repo |

La comparación con Qwen3.8-27B solo está disponible para tres benchmarks en la información proporcionada; no se dispone de datos de licencia, contexto ni disponibilidad de ese modelo en esta ficha.

## Limitaciones y advertencias

- La cuantización a 6 bits introduce divergencias frente al modelo original: solo el 96,7% de las posiciones coinciden en token top con el código de SenseNova y solo 4 de 16 prompts generan texto greedy idéntico. Para tareas sensibles a la fidelidad exacta, considerar la versión de 8 bits o bf16.
- El modelo está limitado a Apple Silicon y al ecosistema MLX; no puede desplegarse en GPU NVIDIA, AMD ni en servidores x86 convencionales.
- La entrada de imagen y la decodificación MTP no funcionan con `mlx_lm.load` ni `mlx_lm.server` estándar; requieren el runtime externo `sensenova-loop-mlx` v0.3.0, lo que añade complejidad operativa.
- El uso de `trust_remote_code=True` implica ejecutar código Python incluido en el repo (`sensenova_loop.py`); conviene auditar dicho código antes de desplegarlo en producción.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación específico ni cobertura de idiomas; la model card no los detalla.
- Los benchmarks reportados corresponden al modelo BF16 original evaluado por SenseNova, no a esta conversión de 6 bits; el rendimiento real de la versión cuantizada puede diferir.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la conversión (NetProjects) no está afiliado a SenseTime/SenseNova; para cuestiones de soporte o garantías, la referencia es el modelo base.
- El contexto de 512K tokens depende del escalado YaRN con factor 2; el rendimiento en ventanas muy largas no está cuantificado en la información disponible.
- La decodificación con MTP puede diferir del greedy plano cuando los dos mejores tokens están empatados dentro de 0,25 logits, lo que afecta a la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-6bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Versión de 4 bits: https://huggingface.co/netprojects/SenseNova-Loop-9B-LayerFit-MLX-4bit
- Versión de 8 bits: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-8bit
- Versión bf16: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-bf16
- Runtime para visión y MTP: https://github.com/internet-projects/sensenova-loop-mlx/releases/tag/v0.3.0
- Otros modelos del autor: https://huggingface.co/netprojects
- Sitio del autor de la conversión: https://netprojects.com
