# tomcupr/DeepSeek-V4.1-Flash-1214-Surgical-Code-Patch

## Resumen

DeepSeek-V4.1-Flash-1214-Surgical-Code-Patch es un parche de pesos de 298,5 MiB publicado por el usuario tomcupr sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un modelo MoE de 763B parámetros orientado a generación de código y agentes de programación. El parche modifica directamente el 0,028% de los pesos del checkpoint oficial mediante edición de pesos (weight editing), sin necesidad de volver a descargar los 480 GB del modelo completo ni de introducir kernels personalizados.

El problema que aborda es el exceso de pasos en bucles agénticos: según la model card, el modelo base emite 5,9 veces más llamadas a herramientas que GPT-6.1-Sol (130 llamadas medianas frente a 22). El parche reduce un 5,3% los turnos de agente en SWE-bench Pro V2 y acelera la decodificación un 4,0% en vLLM estándar, manteniendo la tasa de resolución y la estabilidad hasta 150 turnos y 509k tokens de contexto.

Es relevante porque demuestra una técnica de ajuste quirúrgico de pesos aplicable a modelos de frontera sin reentrenamiento, con resultados verificados en 193 ensayos emparejados y despliegue directo en vLLM, SGLang y TensorRT-LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags del repositorio; detalles internos no disponibles) |
| Parametros totales | 763B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | Verificada hasta 509.699 tokens en pruebas del autor |
| Tipos de cuantizacion | FP8 (tag del repositorio); otras no disponibles |
| Idiomas soportados | Inglés, checo, chino y alemán (tags de la model card); el campo de idioma declara solo inglés |
| Licencia | MIT |
| Formato de pesos | Safetensors (parche de 298,5 MiB aplicable sobre los shards del checkpoint oficial) |

## Arquitectura y entrenamiento

El parche actúa como adaptador sobre deepseek-ai/DeepSeek-V4.1-Flash-1214, un modelo MoE de 763B parámetros. La edición afecta al 0,028% de los pesos y se aplica directamente dentro de los shards oficiales, por lo que se conserva la arquitectura original y se mantiene la compatibilidad con vLLM, SGLang y TensorRT-LLM sin sobrecarga en tiempo de ejecución (0,0%).

Los datos empleados para derivar el parche proceden de los datasets nebius/Longtail-SWE-trajectories, nebius/SWE-rebench-leaderboard-trajectories y nebius/SWE-rebench-V2. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO. Entre las innovaciones declaradas están la reducción de turnos en bucles de agente sin recortar las etiquetas think nativas (longitud intacta, -0,7%), la mejora de la aceptación especulativa DSpark (+5,9%) y la reducción de fugas de contenido en turnos 91-150 en un factor de 5,7 (de 10,9% a 1,9%).

## Capacidades

- Generación de texto y código en tareas de ingeniería de software agéntica (SWE-bench Pro V2, SWE-rebench-V2).
- Edición de código tipo surgical patch: correcciones localizadas en repositorios reales.
- Ejecución de bucles de agente multi-paso verificada hasta 150 turnos y 509.699 tokens de contexto.
- Razonamiento de largo alcance con deducción en caja negra sin pistas (21/24 en la prueba del autor).
- Recuperación de información en contextos largos: 4/4 passcodes en Needle-in-a-Haystack hasta 154k tokens.
- Soporte multilingüe declarado en inglés, checo, chino y alemán.
- Compatibilidad directa con motores de inferencia estándar (vLLM, SGLang, TensorRT-LLM).
- Estabilidad sometida a 7/7 ejes de estrés adversariales.

## Casos de uso

- Resolución automática de incidencias en repositorios: el modelo recorre el árbol de código, aplica parches quirúrgicos y verifica con pruebas; el parche reduce los turnos necesarios en un 5,3%, lo que ahorra presupuesto de pasos en repositorios difíciles.
- Agentes de CI/CD para corrección de builds rotos: al mantener la tasa de resolución (93,78% en SWE-bench Pro V2 pooled-91) con menos llamadas a herramientas, encaja en pipelines con límite de turnos.
- Migración y refactorización multilingüe: cobertura verificada en Python, TypeScript, Go, JavaScript y Vuls con cero regresiones por lenguaje.
- Asistentes de programación en producción con vLLM: el parche funciona sobre el servidor estándar sin kernels propios y acelera la decodificación un 4,0% (554,2 tok/s en 4× B300), lo que reduce coste por token servido.
- Análisis de repositorios de gran tamaño: con contexto verificado hasta 509.699 tokens y Needle-in-a-Haystack 4/4 hasta 154k, sirve para auditorías de código extenso.
- Deducción y depuración en caja negra: bucles de 120 turnos sin pistas mantienen 21/24 aciertos con 0,0% de fugas de contenido, útil para tareas de diagnóstico sin especificación previa.
- Despliegue en clústeres con presupuesto ajustado: al aplicar el parche de 298,5 MiB sobre los shards existentes se evita la redistribución de 480 GB, lo que simplifica la actualización en entornos ya servidos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros):

| Benchmark / metrica | Base oficial-1214 | Con parche | Delta / nota |
|---|---:|---:|---|
| SWE-bench Pro V2, HARD-51 (3 seeds, 153 ensayos): tasa de resolución | 89,54% (137/153) | 92,16% (141/153) | +2,61 pp; McNemar p = 0,388 |
| SWE-bench Pro V2, pooled-91 (193 ensayos emparejados): tasa de resolución | 91,71% (177/193) | 93,78% (181/193) | +2,07 pp; 40/40 sin regresiones fuera de HARD-51 |
| SWE-bench Pro V2: turnos de agente por tarea | 43,48 | 41,18 | -5,3% (t = -2,84, p = 0,0050) |
| SWE-bench Pro V2 (HARD-51): pasos medios | no disponible | 45,41 | — |
| SWE-rebench-V2 (Certified hard31, 4 lenguajes): tasa de resolución | no disponible | 12,9% | — |
| Velocidad vLLM en 4× B300 (sin contención) | 533,1 tok/s | 554,2 tok/s | +4,0% |
| Aceptación especulativa DSpark (pantalla de 5 dominios) | 3,84 | 4,07 | +5,9% |
| Bucles de 150 pasos en 12 repos Docker de 4 lenguajes | 3/12 resueltos, 83,2 pasos | 4/12 resueltos, 74,1 pasos | -10,9% pasos, -8,7% tiempo |
| Perplejidad (NLL) en 5 dominios no vistos | — | mejora en todos | GSM8K -0,082; SWE -0,066; WikiText -0,048; Kimi -0,027; Long-Repo -0,017 |
| GSM8K en DGX Station | — | 99/100 | — |
| Conjunto mixto adversario en DGX Station | — | 48/48 | — |
| Ejes de estrés adversarial | 1214-Uncensored: 6/7 | 7/7 | — |

## Requisitos de hardware

- VRAM para inferencia: el modelo base tiene 763B parámetros en FP8, lo que implica cientos de GB de memoria; no disponible el desglose exacto por GPU.
- GPU recomendadas: el autor midió en 4× B300 (554,2 tok/s) y en DGX Station con GB300 y RTX PRO 6000 (+5,7% en C1 con T=1,0 y +2,4% en C24).
- GPU consumer: no disponible si cabe en una GPU consumer; por el tamaño del modelo base, no es viable en una tarjeta de consumo individual.
- Despliegue: vLLM, SGLang y TensorRT-LLM estándar, apuntando el directorio parcheado; la aplicación del parche lleva unos 5 minutos en CPU o en una GPU.
- Latencia y throughput: 554,2 tok/s en 4× B300 sin contención; en DGX Station las mejoras relativas son +5,7% en concurrencia 1 y +2,4% en concurrencia 24.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SWE-bench Pro V2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 763B | no disponible | 89,54% (HARD-51) / 91,71% (pooled-91) | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Surgical-Code-Patch (este) | 763B + parche 298,5 MiB | verificado a 509k tokens | 92,16% (HARD-51) / 93,78% (pooled-91) | MIT | Hugging Face, 97 descargas |
| 1214-Uncensored | no disponible | no disponible | no disponible | no disponible | variante citada en la model card |
| GPT-6.1-Sol | no disponible | no disponible | no disponible | propietaria | cerrado |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados; la mejora en HARD-51 no alcanza significación estadística (McNemar p = 0,388).
- En SWE-rebench-V2 hard31 la tasa de resolución es de solo 12,9%, lo que indica dificultad alta en ese subconjunto pese a los buenos resultados en Pro V2.
- Riesgo de alucinación en código no evaluado de forma independiente; las pruebas de estrés son del propio autor.
- Los idiomas declarados de forma inconsistente (campo de idioma solo inglés frente a los tags con checo, chino y alemán); cobertura real de idiomas no verificada.
- La licencia MIT del parche no aclara las condiciones de uso del modelo base, cuya licencia no se detalla en la información disponible.
- Requiere disponer de los shards oficiales del modelo base y aplicar la edición sobre ellos; no es un checkpoint autónomo.
- El rendimiento medido se ha obtenido en hardware de gama alta (B300, DGX Station); no hay datos en GPUs de menor capacidad.
- La reducción de turnos se mide en bucles agénticos concretos de SWE-bench; extrapolar a otros flujos no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/tomcupr/DeepSeek-V4.1-Flash-1214-Surgical-Code-Patch
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Dataset nebius/Longtail-SWE-trajectories: https://huggingface.co/datasets/nebius/Longtail-SWE-trajectories
- Dataset nebius/SWE-rebench-leaderboard-trajectories: https://huggingface.co/datasets/nebius/SWE-rebench-leaderboard-trajectories
- Dataset nebius/SWE-rebench-V2: https://huggingface.co/datasets/nebius/SWE-rebench-V2
- Benchmark ScaleAI/SWE-bench_Pro: https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro
