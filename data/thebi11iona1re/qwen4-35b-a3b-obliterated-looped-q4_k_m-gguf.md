# TheBi11iona1re/Qwen4-35B-A3B-OBLITERATED-Looped-Q4_K_M-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-Looped-Q4_K_M-GGUF es una cuantización de 4 bits en formato GGUF del modelo Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) desarrollada por Qwen. Esta variante concreta la publica el usuario TheBi11iona1re y combina tres linajes: el modelo base Qwen4-35B-A3B, la versión sin censura OBLITERATUS/Qwen4-35B-A3B-OBLITERATED y el adaptador de razonamiento en bucle de sliderforthewin/Looped-Qwen4-35B-A3B. El objetivo declarado del autor es reducir de forma drástica los tokens de "pensamiento" desperdiciados y los tiempos de generación en una única GPU de 16 GB, manteniendo o mejorando la precisión en benchmarks.

El modelo declara 55.518.065.792 parámetros totales en safetensors y una ventana de contexto de hasta 256K tokens (262.144). Incorpora un mecanismo de razonamiento en bucle (looped reasoning) de tres pasadas y un ajuste de pesos en las capas tardías (L28–38) para evitar divagaciones verbosas. Según la model card, el autor reporta una mejora del 5,53% en la media de 7 benchmarks frente al modelo original en FP8, con una reducción de tokens de pensamiento de entre el 20% y el 52% y una generación 1,6 veces más rápida en prompts pesados.

Es relevante ahora porque demuestra que una cuantización Q4_K_M ejecutable en hardware de consumo (RTX 5070 Ti de 16 GB) puede igualar o superar a un modelo FP8 ejecutado en una H100 en la mayoría de benchmarks evaluados, con un ahorro notable de cómputo y latencia. No obstante, conviene tratar estas cifras con cautela: proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con razonamiento en bucle (looped transformer) |
| Parametros totales | 55.518.065.792 (dato real en safetensors) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | hasta 262.144 tokens (256K) |
| Tipos de cuantizacion | Q4_K_M (4 bits) en formato GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 55.518 millones de parámetros totales, según los datos reales de safetensors. Sobre esa base, esta variante aplica dos modificaciones principales. Por un lado, hereda el comportamiento sin censura ("obliterated"/abliterated) del modelo OBLITERATUS, que elimina las direcciones de rechazo del espacio de activaciones. Por otro, incorpora el adaptador de razonamiento en bucle de sliderforthewin/Looped-Qwen4-35B-A3B, que ejecuta varias pasadas de razonamiento (T=2 o T=3) sobre las capas de razonamiento principales.

La innovación técnica más destacable es el ajuste de pesos en las capas tardías (L28–38), que deja intactas las capas de razonamiento principales (L12–27) y recorta la verbosidad repetitiva. Además, el autor afirma haber portado la inferencia en bucle a llama.cpp y haber añadido una caché de expertos MoE compartida con coincidencia bit a bit, que según la model card acelera la decodificación un 32% (hasta 94 tok/s). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables (low, medium, high, xhigh).
- Generación y corrección de código: la model card reporta resultados en HumanEval+, HumanEvalFix y LiveCodeBench v6.
- Razonamiento matemático competitivo: resultados en AIME 2024 y AIME 2025.
- Tool calling / function calling, evaluado en BFCL (Berkeley Function Calling Leaderboard).
- Planificación agéntica de estados (agentic_state_planner), orientada a flujos de agentes multi-paso.
- Comportamiento sin censura (abliterated): el modelo no aplica los rechazos habituales del modelo base.
- Soporte multilingüe: la model card solo declara inglés (en); no se confirman otros idiomas.
- Razonamiento en bucle configurable (T=2 o T=3) y caché de expertos MoE para acelerar la decodificación.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de competición tipo AIME con modo xhigh, útil para herramientas educativas o de verificación de demostraciones, gracias a su bucle de razonamiento y a los resultados reportados en AIME 2024/2025.
- Generación y corrección de código en producción: con soporte de tool calling y buenos resultados en HumanEval+ y HumanEvalFix, puede integrarse en pipelines de CI/CD para autocompletar, revisar parches o corregir tests fallidos.
- Agentes autónomos multi-paso: la capacidad de planificación de estados (agentic_state_planner) y el tool calling lo hacen adecuado para orquestar tareas encadenadas con llamadas a APIs y verificación intermedia.
- Despliegue en hardware de consumo: al caber en una GPU de 16 GB en Q4_K_M con contexto de hasta 256K, permite montar asistentes locales de contexto largo sin depender de infraestructura en la nube.
- Análisis de documentos extensos: la ventana de 256K tokens permite procesar informes, bases de código o expedientes completos en una sola pasada, manteniendo el contexto entre secciones.
- Investigación sobre alineación y censura: la variante abliterated sirve para estudiar el comportamiento del modelo sin rechazos, comparar respuestas frente al base y analizar sesgos residuales en entornos controlados.
- Prototipado rápido con llama.cpp: el formato GGUF y la caché de expertos compartida permiten iterar con latencias de 67–94 tok/s en una sola GPU, adecuado para demos y pruebas de concepto.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Problemas | Original Qwen4 (FP8 H100) | Looped FP8 (H100) | Este modelo (Q4_K_M, 16 GB) |
|---|---:|---:|---:|---:|
| humaneval_plus_direct (no-think) | 164 | 77,44% | 78,05% | 87,80% |
| aime_2025 (xhigh) | 30 | 86,67% | 90,00% | 93,33% |
| aime_2024 (xhigh) | 30 | 86,67% | 93,33% | 93,33% |
| bfcl_tool_calling (medium) | 120 | 90,00% | 93,33% | 93,33% |
| humanevalfix_think (xhigh) | 164 | 98,17% | 98,17% | 98,17% |
| agentic_state_planner (xhigh) | 80 | 97,50% | 98,75% | 97,50% |
| livecodebench_v6 (xhigh) | 60 | 48,33% | 66,67% | 60,00% |
| Media de 7 benchmarks | 648 | 83,54% | 88,33% | 89,07% |

Eficiencia de tokens y velocidad en RTX 5070 Ti de 16 GB, según el autor:

| Prueba | Original | Este modelo | Mejora |
|---|---:|---:|---|
| Prompt SVG low | 4.796 tokens | 3.762 tokens | 21,6% menos |
| Prompt SVG high | 8.782 tokens | 5.975 tokens | 32,0% menos |
| Prompt SVG xhigh (límite 60K) | 44.072 tokens (7,0 min) | 21.164 tokens (4,4 min) | 52,0% menos, 1,6 veces más rápido |
| Depuración multiarchivo (6 tareas) | 5/6 | 6/6 | Mayor precisión, ~20% menos tokens |
| Programación de sistemas (6 tareas) | 0/6 | 2/6 | Resueltas cola MPMC sin bloqueos, A* 3D y MVCC |

Velocidad de decodificación: 94,1 tok/s con contexto de 32K (caché MoE de 9.400 MiB), 109,0 tok/s en modo T=2, y 67–80 tok/s con contexto completo de 256K (15,6–16,3 GB de VRAM).

## Requisitos de hardware

- VRAM estimada: aproximadamente 15,6–16,3 GB para contexto completo de 256K en Q4_K_M; el repo ocupa 34,6 GB, por lo que el archivo GGUF completo requiere almacenamiento adicional.
- GPU recomendadas: RTX 5070 Ti de 16 GB (hardware de referencia del autor, arquitectura Blackwell); GPUs de 24 GB o más (RTX 4090, A100, H100) permiten mayor margen de contexto y caché.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB como la RTX 5070 Ti; en GPUs de 12 GB probablemente no quepa con contexto completo.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); la model card menciona compatibilidad con endpoints, pero no confirma vLLM, TGI u Ollama de forma explícita.
- Latencia y throughput: 94,1 tok/s a 32K, 109,0 tok/s en T=2, 67–80 tok/s a 256K; un prompt xhigh de ejemplo tarda 4,4 minutos frente a 7,0 del original.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 7 benchmarks | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo (Q4_K_M) | 55,5B totales | 256K | 89,07% | apache-2.0 | GGUF en HF |
| Looped FP8 (H100) | no disponible | no disponible | 88,33% | apache-2.0 | FP8 en HF |
| Qwen4-35B-A3B original (FP8) | no disponible | no disponible | 83,54% | apache-2.0 | FP8 en HF |
| Qwen4-35B-A3B-OBLITERATED | no disponible | no disponible | no disponible | apache-2.0 | HF (base sin cuantizar) |

## Limitaciones y advertencias

- Las cifras de benchmarks y velocidad proceden únicamente de la model card del autor y no han sido verificadas de forma independiente; deben tratarse como indicativas.
- El modelo es una variante "abliterated" sin censura: puede generar contenido que el modelo base rechazaría, lo que exige filtros adicionales en producción.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está confirmado.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por el modo de razonamiento en bucle y la ausencia de verificación externa.
- El ajuste de capas tardías y el bucle de razonamiento son modificaciones no estándar; pueden introducir comportamientos impredecibles fuera de los benchmarks evaluados.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base y de la variante abliterated antes de desplegar.
- El tamaño del repo (34,6 GB) y la VRAM necesaria (16 GB) limitan su despliegue en entornos con recursos ajustados.
- No se dispone de información sobre sesgos específicos medidos ni sobre evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheBi11iona1re/Qwen4-35B-A3B-OBLITERATED-Looped-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante sin censura: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- GGUF de la variante sin censura: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED-GGUF
- Adaptador de razonamiento en bucle: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
