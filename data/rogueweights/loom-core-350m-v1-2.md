# RogueWeights/Loom-Core-350M-v1.2

## Resumen

Loom-Core-350M-v1.2 es un modelo de lenguaje de 338,5 millones de parámetros desarrollado por RogueWeights, entrenado desde cero con una arquitectura de transformer con bucle interno (looped transformer) denominada `LoomVResLoopV12`. Su particularidad es que combina una profundidad efectiva variable —de 12 a 68 capas según el número de iteraciones del núcleo en bucle— con cinco "cartuchos de conocimiento" (Knowledge Cartridges) de intercambio en caliente que no consumen FLOPs adicionales: `chat_instruct`, `tensor_math`, `mlx_pytorch`, `exp_design` y `bash_git_sql`.

El modelo está pensado para ejecutarse en Apple Silicon mediante MLX, con un runtime propio (`rogueweights/loom`, v0.7.0+) y un auditor de pesos estático (`rogueweights/scry`, v0.4.0+). Incluye pesos en FP32 (1,35 GB) y una cuantización de 4 bits específica denominada `GeoQ4` (261 MB), además de los cinco cartuchos plegados en FP32 de 14-19 MB cada uno.

Es relevante ahora como caso de estudio de arquitecturas con profundidad dinámica y adaptadores modulares de bajo coste, no como modelo de propósito general: la propia model card lo marca como un checkpoint de archivo de investigación, superado por Loom-Core-350M-v1.5, y recomienda usar esta versión solo para análisis cruzado entre versiones con `scry`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LoomVResLoopV12`: transformer con bucle (2 capas de prelude + 4 capas de núcleo en bucle × k + 2 capas de salida), `d=1536`, 24 cabezas de query / 6 de KV, vocabulario BPE de 32K, puerta de transición Cartan–Dieudonné Householder |
| Parametros totales | 338,5 M |
| Parametros activos | no disponible (no es MoE; el coste varía con k iteraciones del núcleo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (1,35 GB) y `GeoQ4` de 4 bits (261 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos propios del runtime `rogueweights-loom` (FP32 y GeoQ4); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucle de profundidad variable: 2 capas de prelude, un núcleo de 4 capas que se aplica k veces y 2 capas de salida, lo que da una profundidad efectiva de 12 capas (k=2) hasta 68 capas (k=16). El bucle se controla con una puerta de transición basada en la descomposición Cartan–Dieudonné con transformaciones de Householder, y el runtime admite "cached dynamic looping" con parada adaptativa (`--adaptive-halt`) y sondas de salida en caché, lo que según la model card aporta una aceleración de 2,0-2,5×.

Sobre el entrenamiento, la model card solo indica que el modelo se entrenó desde cero y reporta una perplejidad de validación de 6,67 sobre 3,67 mil millones de tokens, 2,77 puntos mejor que Loom-Core-150M-v1 (9,44). No se detallan la composición del dataset, el número total de tokens de entrenamiento ni si hubo RLHF o DPO. Los cinco cartuchos de conocimiento son adaptadores plegados en FP32 de 14-19 MB que, según el autor, no producen deriva sobre el modelo base (`0.0` base drift). La auditoría estática con `scry` reporta 0 cabezas muertas de 192 y un regulador de cartuchos 5×5 con valor 0,97494.

## Capacidades

- Generación de texto conversacional cuando se monta el cartucho `chat_instruct` (que reduce la perplejidad en SmolTalk un 20,6 % con un KL neutro de 0,00102 en WikiText).
- Razonamiento multi-salto: la model card reporta 100 % en razonamiento de 1, 2 y 3 saltos no vistos, y 51,6 % / 37,5 % en 4 y 5 saltos fuera de distribución.
- Copia de contexto corta y 3× larga con 100 % de acierto, estable en todo el rango k=2..16.
- Trazas de código Python de 4 pasos (53,1 %) y de 8 pasos OOD (29,7 %) sobre trazas ejecutables retenidas.
- Dominios especializados mediante cartuchos: matemáticas tensoriales (`tensor_math`), MLX/PyTorch (`mlx_pytorch`), diseño de experimentos (`exp_design`) y bash/Git/SQL (`bash_git_sql`).
- Enrutado automático de cartuchos de dominio y parada adaptativa del bucle en el runtime.
- Telemetría JSON en generación one-shot (`--json`).
- No se documentan tool calling, function calling, modo thinking, visión ni audio en esta versión.

## Casos de uso

- Investigación sobre profundidad dinámica: usar el rango k=2..16 para estudiar cómo escala la precisión con la profundidad efectiva sin cambiar el número de parámetros, aprovechando que el modelo reporta métricas planas de copia y razonamiento entre 12 y 68 capas.
- Auditoría de mecanismos internos: el comando `scry --loop` permite analizar cabezas de atención, reguladores de cartuchos y transiciones del bucle en un modelo pequeño (338,5 M) que cabe en memoria de un portátil Apple Silicon.
- Generación de código asistida en local: con `mlx_pytorch` y `bash_git_sql` montados, el modelo puede producir fragmentos de PyTorch/MLX y comandos de shell en un flujo de desarrollo sin conexión, a 165-172 tok/s en GeoQ4.
- Análisis comparativo entre versiones: la model card indica explícitamente que este checkpoint se conserva para análisis cruzado con `scry` frente a v1.5, por lo que sirve como línea base en estudios de regresión entre versiones.
- Prototipado de asistentes conversacionales ligeros: con `chat_instruct` montado y parada adaptativa, se puede desplegar un chat de bajo consumo (261 MB en GeoQ4) para pruebas de interfaz o demos en Apple Silicon.
- Validación de integridad de pesos en CI: `loom native inspect --verify` ejecuta verificación SHA-256 en CPU pura en cualquier sistema operativo, útil como paso de comprobación en pipelines de publicación de modelos.
- Enseñanza de arquitecturas looped transformer: el modelo y su runtime sirven como ejemplo reproducible de bucle con puerta de transición y adaptadores plegados sin deriva.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad de validación (3,67B tokens) | 6,67 | -2,77 PPL frente a Loom-Core-150M-v1 (9,44) |
| Razonamiento 1 / 2 / 3 saltos no vistos | 100 / 100 / 100 % | Constante de k=4 (20 capas) a k=16 (68 capas) |
| Razonamiento OOD 4 / 5 saltos zero-shot | 51,6 % / 37,5 % | 45,3 % en 5 saltos OOD en la fase 1 |
| Copia corta / 3× larga | 100 % / 100 % | Constante en k=2..16 (12..68 capas) |
| Trazas Python de 4 pasos / 8 pasos OOD | 53,1 % / 29,7 % | Trazas ejecutables retenidas |
| Auditoría estática `scry` | 0 / 192 cabezas muertas | Split-RAM V0 emergente 62,1×; regulador de cartuchos 5×5 = 0,97494 |
| Cartucho `chat_instruct` (18,9 MB) | -20,6 % PPL en SmolTalk | KL neutro de 0,00102 en WikiText; 0,0 de deriva base |
| Throughput en Apple Silicon (GeoQ4) | 165-172 tok/s | Bucle dinámico con sonda de salida en caché (2,0-2,5× de aceleración) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 1,35 GB para pesos FP32; 261 MB para GeoQ4, más 14-19 MB por cartucho montado (hasta unos 95 MB con los cinco).
- GPU recomendadas: Apple Silicon con MLX para inferencia en vivo; la model card no menciona GPU NVIDIA ni CUDA.
- Cabe en equipos Apple Silicon de gama consumer (Mac con chip de la serie M) por el tamaño reducido del modelo en GeoQ4.
- Verificación en CPU pura (`loom native inspect --verify`) y auditoría estática (`scry --loop`) funcionan en cualquier sistema operativo.
- Despliegue: runtime propio `rogueweights/loom` (v0.7.0+) con extra `mlx`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 165-172 tok/s en Apple Silicon con GeoQ4 y bucle dinámico en caché.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loom-Core-350M-v1.2 | 338,5 M | no disponible | PPL 6,67; 100 % en 1-3 saltos; 165-172 tok/s en Apple Silicon | Apache-2.0 | Hugging Face, runtime propio |
| Loom-Core-350M-v1.5 | no disponible | no disponible | no disponible (versión recomendada por el autor) | no disponible | Hugging Face |
| Loom-Core-150M-v1 | no disponible | no disponible | PPL 9,44 | no disponible | Hugging Face (referenciado) |

No se dispone de datos de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Escala de 338,5 M parámetros: la model card advierte de que la recuperación de hechos poco comunes y la programación multiarchivo larga están limitadas por el tamaño; el modelo produce estructura conversacional fluida y patrones de código limpios solo con los cartuchos montados.
- Checkpoint de archivo: el autor lo marca como superado por Loom-Core-350M-v1.5 y recomienda usar v1.5 o posterior para chat, serving, Knowledge Cartridges, bancos de memoria B y Vision Sensory.
- Inferencia en vivo restringida a Apple Silicon con MLX; no hay soporte documentado para CUDA ni para runtimes estándar de la industria.
- Riesgo de alucinación en conocimiento factual: no se reportan benchmarks de conocimiento del mundo (MMLU u similares), y el propio autor acota la recuperación de hechos.
- Idiomas soportados no disponibles: no se puede asumir multilingüismo.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones o documentos largos sin medirla.
- Rendimiento OOD degradado: 37,5 % en razonamiento de 5 saltos y 29,7 % en trazas Python de 8 pasos OOD, insuficiente para producción en tareas de razonamiento profundo.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse LICENSE y NOTICE según la model card.
- Dependencia de un ecosistema propietario del autor (`loom`, `scry`, `rogueweights.com`): riesgo de mantenimiento y de compatibilidad entre versiones.

## Enlaces

- Hugging Face: https://huggingface.co/RogueWeights/Loom-Core-350M-v1.2
- Versión recomendada: https://huggingface.co/RogueWeights/Loom-Core-350M-v1.5
- Runtime: https://github.com/rogueweights/loom
- Auditor: https://github.com/rogueweights/scry
- Sitio del autor: https://rogueweights.com
