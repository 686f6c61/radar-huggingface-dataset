# p-hoep/jevma-4-E2B-it-4bit

## Resumen

Jevma-4-E2B-it-4bit es la variante cuantizada a 4 bits (NF4 mediante bitsandbytes) de Jevma, un modelo de decisión probabilística de un solo paso desarrollado por p-hoep. Se construye podando el modelo multimodal `google/gemma-4-E2B-it` (licencia Apache 2.0) hasta un decoder de texto puro y acoplándole una cabeza MLP de decisión en `float32` que mapea representaciones de 1536 dimensiones a 10 clases, con enmascaramiento dinámico de logits para entre 2 y 10 opciones. El resultado es un clasificador de decisiones calibrado, no un generador de texto libre.

La propuesta encaja en la categoría de modelos "System 1": dado un contexto y un conjunto de opciones, devuelve una decisión con probabilidad asociada, priorizando baja latencia sobre razonamiento profundo. El modelo declara 4.628.569.379 parámetros totales y un repo de 6,5 GB, con 6,06 GB en disco y 6,46 GB de VRAM en su configuración de referencia sobre CUDA.

Es relevante ahora porque ofrece una alternativa ligera y desplegable en GPU de consumo para enrutado, triaje y toma de decisiones automatizada con calibración explícita (ECE), un nicho donde los LLM generativos resultan caros y difíciles de calibrar. La información pública es escasa (18 descargas, 0 likes) y todos los benchmarks proceden del autor, sin verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma4TextModel podado, 35 capas) con cabeza MLP de decisión en float32 (1536 → 512 → 10) y enmascaramiento dinámico de logits |
| Parametros totales | 4.628.569.379 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes); existen variantes 8-bit, bf16 y MLX (3/4/6/8-bit) en la familia |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (incluye `decision_head.safetensors` en float32); variantes ONNX y MLX en otros repos de la familia |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, al que se le eliminan las capacidades multimodales para quedarse con un decoder de texto (`Gemma4TextModel`) de 35 capas. Sobre las representaciones del decoder se monta una cabeza MLP de dos capas (`1536 → 512 → 10`) en `float32` que produce logits sobre un máximo de 10 opciones, con una máscara dinámica que restringe la salida al número real de alternativas presentes en cada consulta. La inferencia es de un solo paso (single-pass): no hay generación autoregresiva ni cadena de pensamiento.

El entrenamiento se basa en el dataset `SargeDev/jev-distill-corpus-v3`, un corpus de destilación orientado a decisiones probabilísticas. La model card no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible. La innovación principal es la separación entre el backbone (que puede cuantizarse agresivamente) y la cabeza de decisión (que se mantiene en precisión completa para preservar la calibración), junto con la evaluación estandarizada sobre JevBench.

## Capacidades

- Clasificación y toma de decisiones probabilística: elige entre 2 y 10 opciones dado un contexto, devolviendo una distribución de probabilidad.
- Calibración de confianza explícita, medida mediante Expected Calibration Error (ECE) y Brier score.
- Razonamiento de "System 1": decisión en un solo paso, sin razonamiento multi-paso ni generación de texto libre.
- Enmascaramiento dinámico de opciones, lo que permite reutilizar el mismo modelo con distinto número de alternativas por consulta.
- Procesamiento de texto en inglés únicamente.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo thinking, según la información disponible.
- Integración como microservicio mediante `serve.py` (FastAPI) con endpoint nativo `/v1/systemone`.

## Casos de uso

- Triaje de incidentes en producción: dado un contexto de alerta (por ejemplo, CPU al 100 % en la réplica primaria y pool de conexiones agotado) y un conjunto de acciones posibles, el modelo devuelve la opción más probable con su probabilidad, útil para enrutar a runbooks automatizados.
- Enrutado de consultas en atención al cliente: clasificar un mensaje entrante entre un conjunto acotado de departamentos o intenciones, aprovechando la baja latencia (117,8 ms p50 en L4) para decidir en tiempo real.
- Automatización de failover y remediación: seleccionar entre acciones de infraestructura predefinidas con umbrales de confianza calibrados, de modo que decisiones con ECE alto se escalen a un humano.
- Clasificación de tickets y priorización: asignar categoría y severidad a incidencias con una cabeza de decisión de 10 clases, sustituyendo reglas heurísticas frágiles.
- Sistemas de recomendación de siguiente acción: en asistentes de operaciones, proponer la acción más probable entre alternativas y usar la distribución para desempatar o pedir confirmación.
- Investigación en calibración y evaluación de modelos de decisión: servir como baseline reproducible sobre JevBench para comparar técnicas de cuantización frente a precisión completa.
- Despliegue en el borde o en GPU de consumo: al ocupar 6,46 GB de VRAM, puede ejecutarse en una única GPU consumer para decisiones de baja latencia en local.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre JevBench Public (231 tareas: 48 easy, 72 original, 111 hard). No verificados de forma independiente.

| Dataset | Accuracy | ECE | Brier (↓) |
|---|---|---|---|
| JevBench easy (48 tareas) | 1,0000 | 0,1438 | no disponible |
| JevBench original (72 tareas) | 0,7778 | 0,1371 | no disponible |
| JevBench hard (111 tareas) | 0,3604 | no disponible | no disponible |

Comparativa interna de la familia L35 declarada por el autor:

| Variante | Disco (GB) | easy Acc | original Acc | hard Acc | p50 (ms) |
|---|---|---|---|---|---|
| L35 bf16 | 8,65 | 100,00 % | 81,94 % | 41,44 % | 73,0 |
| L35 8-bit | 6,91 | 97,92 % | 81,94 % | 41,44 % | 322,8 |
| L35 4-bit (este modelo) | 6,06 | 100,00 % | 77,78 % | 36,04 % | 117,8 |
| L35 MLX-4bit | 2,46 | 100,00 % | 81,94 % | 39,64 % | 572,1 |
| L35 MLX-8bit | 4,61 | 100,00 % | 81,94 % | 36,94 % | 1638,5 |

## Requisitos de hardware

- VRAM estimada: 6,46 GB en la configuración CUDA de referencia (4-bit NF4); 6,06 GB en disco.
- GPU recomendadas: el autor reporta ejecución en Colab L4; la familia L25 alcanza 18,1 ms en RTX 5090 (variante bf16 de 6,19 GB).
- Cabe en GPU de consumo con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti/4060 Ti en adelante), aunque la cifra exacta por tarjeta no está publicada.
- Opciones de despliegue: loader propio `jevmma.py` y microservicio FastAPI `serve.py`; no se recomienda `pipeline("text-classification")` genérico por la cabeza de decisión personalizada. Existen variantes MLX para Apple Silicon y ONNX Q4 para WebGPU en la familia.
- Latencia declarada: 117,8 ms p50 en JevBench original sobre Colab L4 (4-bit); 73,0 ms para bf16. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it-4bit | 4,63 B | no disponible | Decisión probabilística (2-10 opciones) | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it-L25-4bit | no disponible | no disponible | Decisión probabilística | Apache 2.0 | Hugging Face (recomendado por el autor) |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | Generación multimodal | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it-MLX-4bit | no disponible | no disponible | Decisión probabilística (Apple Silicon) | Apache 2.0 | Hugging Face |

No se dispone de comparación con modelos de decisión de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Todos los benchmarks proceden del autor y figuran como no verificados; la muestra pública es pequeña (231 tareas) y la precisión cae al 36,04 % en el conjunto hard.
- Calibración moderada: ECE de 0,1438 en easy y 0,1371 en original, lo que implica desviaciones apreciables entre confianza declarada y acierto real.
- Solo inglés; no admite otros idiomas según la model card.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso, por lo que no debe usarse como sustituto de un LLM conversacional.
- Requiere el loader propio y la cabeza de decisión en float32; usar pipelines genéricos puede romper la inferencia o la calibración.
- La cuantización a 4 bits degrada el rendimiento frente a bf16 (77,78 % vs 81,94 % en original; 36,04 % vs 41,44 % en hard).
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Gemma; conviene revisar los términos de Google para el modelo original.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de decisiones erróneas con alta confianza en dominios fuera de distribución.
- Ecosistema muy incipiente (18 descargas, 0 likes) y sin validación externa; no recomendable para producción crítica sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-4bit
- Modelo base (bf16): https://huggingface.co/p-hoep/jevma-4-E2B-it
- Variante 8-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-8bit
- Variante MLX 4-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-MLX-8bit
- Familia L25 recomendada: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio GitHub: https://github.com/P-Hoep/Jevmma-2b
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/p-hoep/jevma-playground
- Demo en Cloudflare: https://jevma-playground.pages.dev
- Repositorio JevBench: https://github.com/fstandhartinger/jevbench
- Dataset de destilación: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Perfil del autor: https://huggingface.co/p-hoep
