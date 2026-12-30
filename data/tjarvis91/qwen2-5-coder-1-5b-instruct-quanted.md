# tjarvis91/Qwen2.5-Coder-1.5B-Instruct-quanted

## Resumen

Qwen2.5-Coder-1.5B-Instruct-quanted es una cuantización del modelo Qwen2.5-Coder-1.5B-Instruct desarrollada por JE Horizon LLC (autor del repositorio: tjarvis91). Se trata de un modelo de generación de texto orientado a código, resultado de aplicar la librería LookAtMyQuant (LAMQ) con transformada de Hadamard y cuantización row-trellis sobre los pesos originales en BF16. El objetivo es reducir la huella en memoria hasta 0,541 GiB manteniendo un comportamiento cercano al modelo original.

El modelo base pertenece a la familia Qwen2.5-Coder de Alibaba/Qwen, con 1.540 millones de parámetros (146.219.392 contabilizados en los metadatos del Hub) y arquitectura transformer Qwen2. Los pesos se empaquetan en un único `model.safetensors` con un archivo de configuración `lamq.json`, y su uso requiere un runtime compatible con LookAtMyQuant. La licencia es Apache-2.0.

Su relevancia radica en que permite ejecutar un modelo de código de 1.5B en entornos con poca VRAM mediante una compresión de 5,31× respecto a BF16 (2,875 GiB → 0,541 GiB), a costa de un aumento medido de perplejidad del +4,97 % y una divergencia KL de 0,33604 nats/token frente al modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base Qwen2.5-Coder-1.5B-Instruct), cuantizado con LAMQ (Hadamard + row-trellis) |
| Parámetros totales | 1.540 M (146.219.392 en metadatos del Hub; el autor declara 1,54B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | LAMQ trellis (3,013 bits por peso efectivos, 197 matrices cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (LAMQ) + `lamq.json` |

## Arquitectura y entrenamiento

El modelo es una cuantización de Qwen2.5-Coder-1.5B-Instruct, un transformer de la familia Qwen2, probablemente con 28 capas y mecanismo de atención estándar (los detalles exactos del base no se incluyen en la información proporcionada). No es un MoE ni un modelo híbrido SSM; mantiene la arquitectura densa del modelo base.

El proceso de cuantización aplicado por JE Horizon emplea la transformada de Hadamard junto con cuantización row-trellis, generando un paquete de 0,541 GiB con 3,013 bits por peso efectivos. No se añadieron datos de entrenamiento adicionales ni etapas de RLHF/DPO específicas en este repositorio: es una conversión post-entrenamiento de los pesos originales. Se cuantizaron 197 matrices y se reportaron métricas de degradación controlada (perplejidad 48,6556 → 51,0715, divergencia KL 0,33604 nats/token).

## Capacidades

- Generación de texto y código, heredadas del modelo base Qwen2.5-Coder-1.5B-Instruct, con pipeline `text-generation` y modo conversacional.
- Soporte de instrucciones y formato chat. No se detallan más capacidades específicas en la información proporcionada.
- Capacidades multilingües limitadas al inglés según los metadatos del Hub; no se documenta soporte de otros idiomas.
- No hay capacidades de visión, audio, tool calling ni agentes documentadas en este repositorio.
- No se describe un modo de razonamiento ni etiquetas think.

## Casos de uso

- Autocompletado de código en entornos locales con poca VRAM: con 0,541 GiB de pesos, el modelo cabe en GPUs integradas o de gama baja y permite asistencia de código en el editor sin conexión.
- Generación de snippets en pipelines de integración continua: por su tamaño reducido y licencia Apache-2.0, puede ejecutarse en runners con recursos limitados para tareas de autocompletado y corrección de fragmentos puntuales.
- Prototipado de asistentes de programación en portátiles: al requerir un runtime específico (LAMQ), es adecuado para pruebas locales en máquinas con 4-8 GB de RAM/VRAM sin dependencia de servicios en la nube.
- Educación y demostraciones de cuantización: sirve como caso de estudio para medir el impacto de la cuantización trellis (perplejidad y divergencia KL frente a BF16) en modelos pequeños de código.
- Exploración de despliegues en escenarios aislados: la licencia Apache-2.0 permite uso comercial y su formato compacto facilita la distribución en medios con espacio limitado (0,6 GB de repositorio).
- Evaluación comparativa de runtimes: útil para validar la compatibilidad y el rendimiento de runtimes LookAtMyQuant frente a alternativas GGUF con el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento publicados son métricas de cuantización:

| Medición | Resultado |
|---|---:|
| Pesos BF16 originales | 2,875 GiB |
| Pesos LAMQ | 0,541 GiB |
| Compresión | 5,31× |
| Bits por peso efectivos | 3,013 |
| Perplejidad en held-out | 48,6556 → 51,0715 (+4,97 %) |
| Divergencia KL (next-token) vs. BF16 | 0,33604 nats/token |
| Matrices cuantizadas | 197 |

No hay comparación publicada con modelos similares en esta información.

## Requisitos de hardware

- VRAM estimada de los pesos: 0,541 GiB; el consumo total depende de la longitud de contexto, la caché KV y el backend, según indica el autor.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPUs de consumo y en tarjetas con 2-4 GB de VRAM o incluso en CPU, siempre que el runtime LAMQ esté soportado.
- Opciones de despliegue: únicamente runtimes compatibles con LookAtMyQuant (`https://github.com/ShinMegamiBoson/lookatmyquant`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/cuantización | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct-quanted (este) | 1,54B | No disponible | LAMQ safetensors, 3,013 bpw, 0,541 GiB | Apache-2.0 | Perplejidad +4,97 % vs. BF16 |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 1,54B | No disponible | BF16 safetensors, 2,875 GiB | Apache-2.0 | Referencia BF16 |
| Qwen3-4B-Instruct-2507-quanted (mismo autor) | 4B | 16K (según su card) | LAMQ, 1,118 GiB, 2,39 bpw | No disponible | No disponible |
| Llama-3.2-1B-Instruct-quanted (mismo autor) | 1B (aprox.) | No disponible | LAMQ | No disponible | No disponible |

## Limitaciones y advertencias

- Requiere un runtime específico (LookAtMyQuant). No es cargable con transformers estándar, llama.cpp, Ollama ni vLLM sin soporte LAMQ.
- La cuantización introduce degradación medible: +4,97 % de perplejidad y 0,33604 nats/token de KL frente al BF16.
- El modelo solo está etiquetado para inglés; el rendimiento en otros idiomas no está documentado.
- Al ser un modelo de 1.5B, su capacidad de razonamiento y generación de código complejo es limitada en comparación con modelos de mayor tamaño.
- Riesgo de alucinación en código: al estar cuantizado, puede generar APIs o fragmentos incorrectos; conviene validar las salidas en producción.
- La licencia Apache-2.0 se conserva en el repositorio, pero el proyecto depende de una librería comunitaria (LookAtMyQuant) sin documentación de estabilidad a largo plazo.
- Los datos de contexto y el soporte de tool calling del modelo base no se detallan en este repositorio, por lo que no deben asumirse.
- El número de parámetros discrepa entre los metadatos del Hub (146.219.392) y el autor (1,54B); conviene verificarlo si el dimensionamiento es crítico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Qwen2.5-Coder-1.5B-Instruct-quanted
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- JE Horizon (autor de la cuantización): https://jehorizon.com/
- Research JE Horizon: https://jehorizon.com/research/
- Repositorio de investigación y citas: https://github.com/jarvist0254/research
- Colección de investigación en HF: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
