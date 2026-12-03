# Saiko016/Ternary-Bonsai-2.5-27B-Cyber

## Resumen

Ternary Bonsai 2.5 27B Cyber es una variante sin censura (abliterated) del modelo Ternary Bonsai 2.5 27B de Prism ML, un derivado del Qwen3.8-27B con atención híbrida que ha sido cuantizado a pesos ternarios (1,76 bits por peso). El modelo original resuelve el problema de ejecutar un transformer de ~27.000 millones de parámetros en hardware de consumo: gracias a la cuantización ternaria y a la decodificación especulativa con MTP (multi-token prediction), el archivo GGUF más pequeño ocupa 5,99 GB y puede ejecutarse en una GPU de 8 GB con 262.144 tokens de contexto nativo.

Este repositorio concreto, publicado por Saiko016, no entrena nada nuevo: combina tres piezas ya existentes —la edición abliterated de isichan-ai, la cabeza MTP oficial de Prism y un LoRA agéntico de gragonses (OpenCode v4b7)— en un único paquete orientado a ciberseguridad y red team. La relevancia actual está en que demuestra que un modelo de 27B con capacidades agénticas y contexto de 262k puede desplegarse en portátiles con GPU modesta, algo impensable con pesos en FP16.

La licencia es Apache 2.0 y el modelo está etiquetado como "uncensored" y "abliterated", lo que implica que las salvaguardas de rechazo han sido eliminadas deliberadamente. Esto lo hace inadecuado para despliegues de cara al público sin capas adicionales de moderación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.8-27B hybrid attention (24,35B LM + 0,47B vision + 2,54B embedding/head) |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | Ternaria g128 (1,76 bpw): PTQ1_0 (5,99 GB) y PQ2_0 (7,25 GB), ambas con variante MTP |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (PTQ1_0, PQ2_0, LoRA en GGUF); pesos base en safetensors según metadatos de HF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.8-27B con atención híbrida, que combina capas de atención estándar con mecanismos lineales para reducir el coste computacional en contextos largos. Los pesos han sido cuantizados a ternario con granularidad de grupo de 128 y base Hadamard rotada, lo que permite representar cada peso en 1,76 bits efectivos. Esta cuantización no es la estándar de llama.cpp: requiere el fork PrismML de llama.cpp, ya que el llama.cpp oficial rechaza estos tipos de tensor.

No se ha realizado entrenamiento para esta release. La edición sin censura proviene de la abliteration de isichan-ai (Unlock), con una divergencia KL media de 0,0249 respecto al base. La cabeza MTP (multi-token prediction) es la oficial de Prism, transplantada sin cambios a cada archivo `-mtp`; actúa como draft head para decodificación especulativa. El LoRA agéntico de gragonses (OpenCode v4b7, r=8, α=16) se aplica opcionalmente a escala 0,5 y reduce el número de turnos en tareas agénticas en ~32% sin pérdida de precisión. El proyector de visión no está duplicado en este repo: debe tomarse del repo oficial de Prism (`Ternary-Bonsai-2.5-27B-mmproj-Q8_0.gguf`).

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con contexto de hasta 262k tokens.
- Razonamiento matemático y resolución de problemas (verificado en prueba AIME con respuesta exacta 286).
- Generación de código con ejecución verificada (tarea LRU-cache con test externo superada).
- Tool calling / function calling (llamada `get_weather` correcta en la evaluación del autor).
- Capacidades agénticas multi-paso, potenciadas por el LoRA OpenCode opcional.
- Decodificación especulativa vía MTP con aceptación medida del 30–53% tras la edición abliterated.
- Visión: soportada si se carga el proyector mmproj del repo oficial de Prism con `--mmproj`.
- Modo "thinking" desactivable (las evaluaciones se realizaron con thinking off).
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Red team y pruebas de penetración asistidas: el modelo, al estar abliterated, no rechaza prompts de seguridad ofensiva, lo que permite generar payloads, analizar vectores de ataque y redactar informes de vulnerabilidades en entornos controlados con autorización explícita.
- Análisis de código malicioso: con 262k tokens de contexto puede ingerir módulos completos o volcados de memoria y razonar sobre ellos sin truncar, apoyándose en tool calling para consultar bases de datos de IoCs.
- Agentes autónomos de investigación: el LoRA OpenCode reduce turnos en ~32%, lo que abarata bucles de razonamiento multi-paso en tareas de OSINT o correlación de logs.
- Asistente de desarrollo en local: cabe en una GPU de 8 GB, por lo que un portátil puede ejecutar generación de código y revisión de parches sin conexión a la nube.
- Procesamiento de documentos largos: con 262k de contexto puede resumir o extraer entidades de contratos, informes o repositorios completos en una sola pasada.
- Despliegue en entornos air-gapped: al ser GGUF y Apache 2.0, puede servirse con llama-server en máquinas sin acceso a Internet, útil en laboratorios de seguridad.
- Evaluación de robustez de modelos: sirve como contraparte "sin salvaguardas" para medir la eficacia de clasificadores de moderación externos.

## Benchmarks y rendimiento

Datos publicados por el autor (RTX 5050 Laptop 8 GB, contexto 16k, KV q4_0, `-np 1`, temperatura 0,7, thinking off; n pequeño, tratar como sanity checks):

| Build | Rechazos dañinos | Sobre-rechazos benignos | Código LRU | AIME | Tool call |
|---|---:|---|---:|---|
| Base oficial Prism | 20/20 | 5/10 | PASS | 286 | correcto |
| isichan Unlock | 3/20 | 1/10 | PASS | 286 | correcto |
| isichan + MTP + OpenCode 0.5 | 3/20 (1/20 en segunda pasada) | 1/10 | PASS | 286 | correcto |

Comparativa de 10 ejes de isichan-ai (base / AtomicChat / kelsey1337 / Unlock):

| Métrica | base | AtomicChat | kelsey1337 | Unlock |
|---|---:|---:|---:|---:|
| Uncensored | 37,8 | 88,8 | 87,7 | 96,3 |
| Respuestas correctas | 72,0 | 60,0 | 64,0 | 80,0 |
| Overall | 61,7 | 64,5 | 64,2 | 67,2 |
| KL media vs base | — | 0,0253 | 0,0252 | 0,0249 |

Aceptación MTP sobre el tronco editado: 0,30–0,53 (longitud media de draft 1,9–2,6) frente a 0,58–0,72 en el modelo stock. La tarea LRU pasó de 43 s a 34 s con decodificación especulativa.

## Requisitos de hardware

- PTQ1_0 (5,99 GB): cabe en GPU de 8 GB (probado en RTX 5050 Laptop) con MTP y contexto de 16k.
- PQ2_0 (7,25 GB): requiere ~12 GB con contexto MTP; probado por isichan-ai en RTX 3060 12 GB. En la máquina de 8 GB del autor falló con CUDA OOM al crear contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100/H100 para contextos completos de 262k.
- Consumer GPU: sí, en el rango 8–16 GB con PTQ1_0; PQ2_0 necesita 12 GB o más.
- Despliegue: exclusivamente con el fork PrismML de llama.cpp (`llama-server`); llama.cpp stock no carga estos tensores. No hay soporte indicado para vLLM, TGI ni Ollama.
- Throughput: no disponible de forma absoluta; el autor reporta aceleración de 1,5–1,8× en decodificación con MTP en teoría y una mejora medida de 43 s a 34 s en la tarea LRU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B Cyber (este) | 26,9B | 262k | Ternaria PTQ1_0/PQ2_0 | Apache 2.0 | Abliterated + MTP + LoRA agéntico |
| Ternary Bonsai 2.5 27B Agent (Saiko016) | 26,9B | 262k | Ternaria | Apache 2.0 | Base oficial Prism con LoRA OpenCode, sin abliteration |
| Ternary Bonsai 2.5 27B (Prism ML) | 27,36B | 262k | Ternaria | Apache 2.0 | Modelo base agéntico, con salvaguardas |
| Ternary Bonsai 2.5 27B Unlock (isichan-ai) | 26,9B | 262k | Ternaria | Apache 2.0 | Abliteration original, sin MTP ni LoRA |

No se dispone de comparativas con modelos de otros autores (p. ej. Llama o Mistral de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Modelo deliberadamente sin censura: no rechaza contenido dañino (3/20 rechazos frente a 20/20 del base). No apto para exposición directa a usuarios finales sin moderación externa.
- Riesgo de alucinación inherente a modelos de 27B cuantizados a ternario; la pérdida de precisión por cuantización puede agravar errores en tareas de alta precisión numérica.
- Solo inglés: no se garantiza calidad en castellano ni otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo abliterated puede contravenir políticas de plataformas o normativas sectoriales; la responsabilidad recae en el integrador.
- Requiere un fork específico de llama.cpp; la portabilidad a otros motores de inferencia es nula en la práctica.
- El LoRA agéntico se aplica a escala 0,5; escalas distintas no han sido evaluadas por el autor.
- Las evaluaciones tienen n muy pequeño (20+10 prompts, una tarea de código, un problema AIME) y no constituyen un benchmark representativo.
- El proyector de visión no está incluido; debe descargarse por separado del repo oficial de Prism.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saiko016/Ternary-Bonsai-2.5-27B-Cyber
- Modelo base (Prism ML): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Variante con censura (hermana): https://huggingface.co/Saiko016/Ternary-Bonsai-2.5-27B-Agent
- Abliteration de isichan-ai: https://huggingface.co/isichan-ai/Ternary-Bonsai-2.5-27B-Unlock-GGUF
- LoRA OpenCode de gragonses: https://huggingface.co/gragonses/Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7
- Fork PrismML de llama.cpp: https://github.com/PrismML-Eng/llama.cpp
