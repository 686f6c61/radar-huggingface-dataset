# SLM-Records/basically-ai__Pebble-25M

## Resumen
Pebble-25M es un modelo de lenguaje autoregresivo de arquitectura híbrida entre Mamba2 (modelos de espacio de estados) y Transformer, desarrollado por basically-ai y distribuido a través de la cuenta SLM-Records en Hugging Face. Con unos 25,7 millones de parámetros (el autor indica ~24,5 millones), está pensado como un modelo base de escala muy reducida para tareas de generación de texto en inglés.

Su interés radica en la combinación arquitectónica: utiliza un patrón repetido de tres bloques Mamba2 por cada bloque de atención (8 capas en total, 6 Mamba2 y 2 de atención), lo que reduce el coste frente a un Transformer puro manteniendo cierta capacidad de atención explícita. Se entrenó con aproximadamente 25.000 millones de tokens sobre una mezcla de corpus académicos y web filtrados, usando un optimizador personalizado que combina Muon y AdamW.

Es relevante como punto de partida experimental para investigadores que estudian escalado de arquitecturas híbridas SSM-atención con presupuestos mínimos, y como referencia de cómo se comportan modelos de ~25M de parámetros entrenados con un ratio de tokens por parámetro cercano a 1.000. La ventana de contexto es de 2048 tokens y el vocabulario es muy reducido (2048 tokens, BPE a nivel de byte).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón 3 bloques Mamba2 : 1 bloque de atención) |
| Parámetros totales | 25.731.894 (metadatos del Hub); el autor indica ~24.500.000 |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | No disponible (el ejemplo de uso carga en fp32; entrenamiento en fp32 con autocast bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado, requiere trust_remote_code) |

Detalles adicionales de arquitectura: dimensión oculta 608, 8 capas (6 Mamba2 y 2 de atención), vocabulario de 2048 tokens con BPE a nivel de byte personalizado.

## Arquitectura y entrenamiento
Pebble-25M emplea una arquitectura híbrida en la que se intercalan bloques de espacio de estados Mamba2 con bloques de atención en una proporción de 3:1. Con 8 capas y dimensión oculta de 608, el modelo repite el patrón hasta completar 6 bloques Mamba2 y 2 bloques de atención. Esta combinación busca aprovechar la eficiencia computacional y de memoria de los SSM en secuencias largas y la capacidad de modelado relacional de la atención. La implementación de Mamba2 incluida depende de kernels CUDA/Triton y requiere una GPU compatible con CUDA (se recomiendan Ampere o posteriores).

El entrenamiento cubrió aproximadamente 25.000 millones de tokens (un ratio cercano a 1.000 tokens por parámetro) sobre una mezcla documentada: FineWeb-Edu (7,5B, 30%), DCLM (5B, 20%), Cosmopedia-v2 (3,75B, 15%), FineMath-4+ (3,75B, 15%), FinePhrase (3B, 12%) y NPset (2B, 8%). El optimizador es un reparto personalizado: Muon para los pesos ocultos 2D y AdamW para embeddings, normalizaciones y escalares. Los pesos maestros se mantienen en fp32 con autocast bf16. No se indica en la información disponible si hubo fases de RLHF, DPO u otro ajuste por alineamiento; el modelo se presenta como base model.

## Capacidades
- Generación de texto autoregresiva en inglés con ventana de 2048 tokens.
- Modelado de lenguaje base: continuación de texto, no un asistente conversacional instruido.
- Razonamiento básico y tareas de sentido común limitadas (puntuaciones cercanas al azar en ARC-Challenge y HellaSwag, ver benchmarks).
- Aritmética elemental medida con ArithMark-2.0 y ArithMark-3.0 (rendimiento modesto).
- Evaluación zero-shot en formato de opción múltiple sin ajuste específico por tarea.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.
- Capacidad multilingüe: no disponible; la model card declara únicamente inglés.
- Se menciona una variante "Pebble-25M Chat" en los benchmarks, pero no hay detalles adicionales sobre su entrenamiento o disponibilidad en la información proporcionada.

## Casos de uso
- Experimentación académica con arquitecturas híbridas SSM-atención: Pebble-25M sirve como banco de pruebas de bajo coste para estudiar el equilibrio entre bloques Mamba2 y bloques de atención en modelos pequeños.
- Prototipado de pipelines de generación en local: con ~25M de parámetros y un repo de 0,1 GB, se puede cargar en una GPU de consumo para validar código de inferencia antes de escalar a modelos mayores.
- Investigación en eficiencia de vocabulario: su vocabulario de 2048 tokens (BPE a nivel de byte) permite estudiar el impacto de vocabularios reducidos en calidad y velocidad de decodificación.
- Generación de texto de dominio restringido en inglés: útil para tareas muy acotadas (autocompletado de plantillas, generación de texto corto) siempre que se acepte la baja calidad esperable a esta escala.
- Evaluación comparativa de optimizadores: el uso de Muon + AdamW lo convierte en un caso práctico para reproducir y comparar esquemas de optimización en modelos pequeños.
- Docencia y formación: ejemplo didáctico de implementación Mamba2 con kernels Triton y carga con trust_remote_code en transformers.
- Filtrado y clasificación ligera por puntuación de log-verosimilitud: puede usarse para puntuar continuaciones en inglés en tareas de selección, aunque con fiabilidad limitada.

## Benchmarks y rendimiento

| Benchmark | Pebble-25M | Pebble-25M Chat | Pebble-10M | BananaMind-2-Mini | Random |
|---|---:|---:|---:|---:|---:|
| PIQA | 59,25% | 53,37% | 58,43% | **59,63%** | 50,00% |
| ARC-Easy | 38,17% | 26,68% | 37,29% | **39,86%** | 25,00% |
| ARC-Challenge | 18,60% | 19,62% | 18,60% | **25,68%** | 25,00% |
| HellaSwag | 27,62% | 25,63% | 26,81% | **29,72%** | 25,00% |
| ArithMark-2.0 | 27,60% | 26,20% | **27,64%** | 27,52% | 25,00% |
| ArithMark-3.0 | 33,80% | 28,80% | 32,80% | **34,90%** | 25,00% |

Notas de evaluación (según el autor): PIQA, ARC-Easy, ARC-Challenge y HellaSwag se evaluaron en sus splits de test; ArithMark-2.0 y ArithMark-3.0 se evaluaron en el split de entrenamiento ante la ausencia de un split de test adecuado. La evaluación fue zero-shot de opción múltiple y sin ajuste específico por tarea. Los resultados en ARC-Challenge y HellaSwag están en el nivel del azar (25%), lo que indica una capacidad de razonamiento y sentido común muy limitada a esta escala.

## Requisitos de hardware
- VRAM estimada para inferencia: con 25,7M de parámetros, el peso en fp32 ocupa aproximadamente 0,1 GB; en bf16 o fp16, en torno a 0,05 GB. A ello hay que sumar la memoria de activaciones, caché y kernels de Mamba2.
- GPU recomendadas: el autor indica GPUs CUDA de clase Ampere o superiores (por ejemplo A100, H100, RTX 3090/4090) debido a los kernels Triton de Mamba2.
- Cabe en GPU de consumo: sí, con toda probabilidad en cualquier GPU NVIDIA con soporte CUDA moderno; la información no detalla requisitos mínimos de VRAM ni compatibilidad confirmada con GPUs de gama baja.
- Opciones de despliegue: transformers con trust_remote_code=True (ruta soportada según la model card). No se documentan soporte para llama.cpp, Ollama, vLLM ni TGI; además, el uso de código personalizado y kernels CUDA/Triton hace poco probable el despliegue en CPU.
- Dependencias específicas: causal-conv1d y mamba-ssm, además de torch, transformers y huggingface_hub.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
La propia model card incluye dos modelos comparables de la misma escala: Pebble-10M (versión anterior de 10M de parámetros) y BananaMind-2-Mini. No se dispone de datos de otros modelos de referencia como parámetros totales, contexto o licencia de los comparados.

| Modelo | Parámetros | Contexto | Licencia | PIQA | ARC-Easy | HellaSwag | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Pebble-25M | ~25M | 2048 | Apache 2.0 | 59,25% | 38,17% | 27,62% | Hugging Face (SLM-Records/basically-ai__Pebble-25M) |
| Pebble-10M | ~10M | No disponible | No disponible | 58,43% | 37,29% | 26,81% | No disponible en la información |
| BananaMind-2-Mini | No disponible | No disponible | No disponible | 59,63% | 39,86% | 29,72% | No disponible en la información |

## Limitaciones y advertencias
- Escala muy reducida: con ~25M de parámetros y vocabulario de 2048 tokens, la calidad de generación será baja; los resultados en ARC-Challenge y HellaSwag están en el nivel del azar.
- Riesgo elevado de alucinación y de texto incoherente; no es apto para producción sin validación humana ni para tareas que requieran fiabilidad factual.
- Solo inglés: no hay soporte multilingüe documentado.
- Contexto limitado a 2048 tokens.
- Es un modelo base, no instruido: no responde a instrucciones de forma fiable sin ajuste adicional; existe una variante Chat mencionada en los benchmarks, pero sin documentación disponible.
- Licencia Apache 2.0: permite uso comercial, pero el código personalizado cargado con trust_remote_code debe revisarse antes de desplegarlo, porque implica ejecución de código del repositorio.
- Requiere GPU CUDA y las dependencias causal-conv1d y mamba-ssm; no hay guía de cuantización documentada y el ejemplo carga en fp32.
- Evaluación parcial: ArithMark-2.0 y ArithMark-3.0 se midieron en el split de entrenamiento, por lo que esas cifras pueden estar infladas.
- Repositorio recién creado (31 de diciembre de 2026) con 0 descargas y 0 likes; no hay comunidad ni soporte conocido.
- Datos inconsistentes de parámetros entre la model card (~24,5M) y los metadatos del Hub (25.731.894); considerar el valor del Hub como referencia más precisa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SLM-Records/basically-ai__Pebble-25M
- Repositorio del autor referenciado en el código de ejemplo (ID en model card): https://huggingface.co/basically-ai/Pebble-25M
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
