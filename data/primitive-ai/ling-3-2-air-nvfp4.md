# primitive-ai/Ling-3.2-air-NVFP4

## Resumen

Ling-3.2-air-NVFP4 es una compilación cuantizada en NVFP4 del modelo multimodal inclusionAI/Ling-3.2-air, publicada por primitive-ai. Se trata de un modelo MoE (mezcla de expertos) de 124 000 millones de parámetros totales y 5 500 millones activos, con 42 capas (35 de atención lineal KDA y 7 de MLA con compuerta), 512 expertos enrutados con top-8 y un experto compartido por capa, además de una torre de visión y una capa MTP. El checkpoint reduce el tamaño de 129,28 GB (versión FP8 de referencia) a 77,89 GB, lo que permite servirlo en una única GPU de 96 GB.

La cuantización aplica NVFP4 (formato E2M1 con escala E4M3 por cada 16 valores y escala global FP32) a los pesos y activaciones de los 512 expertos enrutados de cada capa MoE, incluida la capa MTP; el resto de componentes (atención, expertos compartidos, MLPs densos, routers, torre de visión, embeddings, LM head y normas) permanece en BF16. La deriva medida frente a la versión FP8 es de +18,85×10⁻³ nats por token, con una concordancia top-1 del 95,9 %.

Es relevante porque demuestra que un modelo MoE multimodal de 124 B puede ejecutarse en una sola tarjeta Blackwell de 96 GB con un rendimiento de 593 tok/s a concurrencia 32, manteniendo puntuaciones de conocimiento (89,9 frente a 90,3 en FP8) y de llamada a herramientas (79,8 frente a 75,8) dentro del ruido experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 35 capas KDA (atención lineal) + 7 capas MLA con compuerta, 512 expertos enrutados (top 8) + 1 compartido por capa, torre de visión y capa MTP |
| Parametros totales | 124 000 millones |
| Parametros activos | 5 500 millones |
| Longitud de contexto | 32 768 tokens (ventana configurada en la guía de despliegue) |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos enrutados; BF16 en el resto del modelo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con compressed-tensors |
| Tamano del repositorio | 77,89 GB |
| Modelo base | inclusionAI/Ling-3.2-air |
| Tamaño de oculto / ancho de experto | 2560 / 768 |
| Biblioteca de despliegue | vLLM (v0.34.0 recomendada) |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-air combina atención lineal KDA (Kernel/Dynamic Attention) en 35 de sus 42 capas con atención MLA (Multi-head Latent Attention) con compuerta en las 7 restantes. Cada capa MoE contiene 512 expertos enrutados con selección top-8 y un experto compartido, con tamaño de oculto 2560 y ancho de experto 768. Incluye torre de visión (el pipeline es image-text-to-text) y una capa de predicción multi-token (MTP). El total es de 124 B de parámetros con 5,5 B activos por token.

En esta compilación cuantizada, inclusionAI no ha publicado pesos BF16 del modelo base: los expertos se de-cuantizaron desde la versión FP8 (bloques de 128×128) y se re-cuantizaron a NVFP4. Las activaciones que entran a los expertos se cuantizan a NVFP4 en tiempo de ejecución. La atención, el experto compartido, los routers, la torre de visión, los embeddings y los MLPs densos de las capas 0-1 son BF16. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) activable mediante `enable_thinking: true` en `chat_template_kwargs`, recomendado por inclusionAI con temperatura 1,0, top_p 0,95 y top_k 20.
- Capacidad de visión: pipeline image-text-to-text con torre de visión incluida en BF16.
- Llamada a herramientas y funciones con soporte de parsers nativos de vLLM (`--enable-auto-tool-choice`, `--tool-call-parser ling3`). Puntuación de 79,8 en la suite de 200 ítems de llamada a herramientas.
- Reconocimiento de abstención / conocimiento calibrado: puntuación de 80,0 en abstención y 89,9 en conocimiento (suite de 1170 ítems).
- Razonamiento de múltiples pasos y agentes, con parser de razonamiento `ling3` incluido en vLLM.
- Capacidades multilingües: no disponibles (no se han publicado los idiomas soportados).
- Predicción multi-token (MTP) para decodificación especulativa a nivel arquitectónico.

## Casos de uso

- Atención al cliente automatizada con contexto largo: el modelo gestiona conversaciones multi-turno de hasta 32 768 tokens en una sola GPU de 96 GB, con un pool KV de 937 398 tokens a ventana completa y throughput de 593 tok/s a concurrencia 32.
- Asistentes con uso de herramientas en producción: la puntuación de 79,8 en la suite de llamada a herramientas y el soporte nativo de parsers en vLLM permiten integrarlo en pipelines de agentes que invocan APIs, bases de datos o funciones internas.
- Procesamiento de documentos con imágenes: la torre de visión integrada permite pasar capturas, formularios escaneados o gráficos junto con consultas textuales para extracción y resumen.
- Despliegue en infraestructura de un solo nodo: los 77,89 GB encajan en una RTX PRO 6000 Blackwell (96 GB), lo que reduce el coste frente a la versión FP8 que requiere tensor parallel 2, útil para laboratorios con presupuesto de una tarjeta.
- Investigación de cuantización: comparar NVFP4 (W4A4) frente a NVFP4A16 (W4A16) con las métricas de deriva, concordancia top-1 y puntuaciones proporcionadas permite estudiar el compromiso entre ahorro de memoria y fidelidad numérica en MoE.
- Evaluación de razonamiento y abstención: el modo thinking y las métricas de abstención (80,0) hacen que el modelo sea adecuado para entornos donde debe reconocer cuándo no sabe, como asistentes médicos o legales de primera capa.
- Generación de código con pipeline de integración continua: el modo thinking y la llamada a herramientas facilitan tareas de revisión, generación de pruebas y corrección automática dentro de flujos de CI/CD.

## Benchmarks y rendimiento

| Build | Formato | Tamano | Deriva (×10⁻³ nats/token) | Concordancia top-1 | Conocimiento | Herramientas | Abstención | Finalizado | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|---|
| Ling-3.2-air FP8 (referencia) | FP8 W8A8, bloques 128×128 | 129,28 GB | 0 (referencia) | 100 % | 90,3 | 75,8 | 79,2 | 98,8 % | n/d (2 tarjetas) | n/d (2 tarjetas) |
| este repo | NVFP4 W4A4 en expertos enrutados | 77,89 GB | +18,85 | 95,9 % | 89,9 | 79,8 | 80,0 | 98,1 % | 100,6 | 593 |
| NVFP4A16 | NVFP4 W4A16 en expertos enrutados | 77,88 GB | +10,51 | 96,5 % | 90,2 | 80,0 | 76,7 | 97,9 % | 104,9 | 555 |

| vLLM | Deriva (×10⁻³ nats/token) | Concordancia top-1 | tok/s @1 | tok/s @32 | Pool KV (tokens) |
|---|---|---|---|---|---|
| nightly `a2bcb565` | +18,85 | 95,9 % | 100,6 | 593 | 1 022 829 |
| `v0.34.0` | +18,59 | 95,8 % | 96,3 | 579 | 937 398 |

Notas: la deriva y la concordancia se midieron sobre 400 trazas de razonamiento (156 720 tokens de finalización) generadas por la versión FP8, con error estándar de 0,84 sobre trazas. La pasada de inferencia de vLLM para este modelo no es reproducible bit a bit: dos ejecuciones coinciden en aproximadamente el 96,5 % de los tokens top-1 y su deriva media difiere hasta 0,7×10⁻³. Las puntuaciones de llamada a herramientas son la media de tres ejecuciones; ejecuciones únicas del mismo build pueden diferir hasta 5,5 puntos. El conocimiento es una única ejecución por build. Todo medido en una RTX PRO 6000 Blackwell (96 GB); throughput con 8K de entrada / 512 de salida, sin caché de prefijo, dos semillas por celda.

## Requisitos de hardware

- VRAM estimada: ~78 GB para los pesos (77,89 GB de repositorio). En inferencia real cabe en una tarjeta de 96 GB con `--gpu-memory-utilization 0.92` y ventana de 32 768 tokens, con un pool KV de 937 398 tokens medido en vLLM v0.34.0.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) validada por el autor; cualquier GPU Blackwell con 96 GB o más. Con la versión FP8 (129,28 GB) se requiere tensor parallel 2 o GPUs de 141 GB (H200, B200) aproximadamente.
- ¿Cabe en GPU consumer? No: ni las RTX 4090 (24 GB) ni las RTX 5090 (32 GB) pueden sostener los pesos en BF16/NVFP4 sin offloading agresivo a CPU, que degradaría gravemente la latencia.
- Opciones de despliegue: vLLM (v0.34.0 o nightly; el modelo está empaquetado con compressed-tensors y requiere `--trust-remote-code`). No se indica compatibilidad con llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput medidos: 100,6 tok/s en flujo único (single-stream) y 593 tok/s a concurrencia 32 con vLLM nightly; 96,3 y 579 tok/s con v0.34.0. Contexto de 8K entrada / 512 salida, sin caché de prefijo.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Rendimiento / deriva | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ling-3.2-air-NVFP4 (este repo) | NVFP4 W4A4, resto BF16 | 77,89 GB | 32 768 (ventana de despliegue) | 89,9 conocimiento; 593 tok/s @32 | MIT | Hugging Face, vLLM |
| Ling-3.2-air-NVFP4A16 | NVFP4 W4A16, resto BF16 | 77,88 GB | no disponible | 90,2 conocimiento; 555 tok/s @32 | no disponible | Hugging Face |
| inclusionAI/Ling-3.2-air (FP8) | FP8 W8A8, bloques 128×128 | 129,28 GB | no disponible | 90,3 conocimiento; referencia de deriva 0 | no disponible | Hugging Face |
| inclusionAI/Ling-3.2-air (BF16) | no publicado por inclusionAI | no disponible | no disponible | no disponible | no disponible | no publicado |

## Limitaciones y advertencias

- Calidad numérica: la deriva de +18,85×10⁻³ nats/token frente a la referencia FP8 y una concordancia top-1 del 95,9 % implican pérdida medible de fidelidad frente a la versión no cuantizada. La variante NVFP4A16 tiene menor deriva (+10,51×10⁻³) si la memoria permite el mismo tamaño, aunque a costa de un 3,3 % menos de throughput a concurrencia 32 (555 frente a 593 tok/s).
- No determinismo: la pasada de inferencia en vLLM no es reproducible bit a bit; dos ejecuciones del mismo build difieren en ~3,5 % de los tokens top-1 y hasta 0,7×10⁻³ en deriva media. No debe usarse para tareas con garantías deterministas.
- Riesgo de alucinación: pese a la puntuación de abstención del 80,0, cualquier salida debe validarse en producción; inclusionAI no publica información sobre sesgos conocidos ni sobre composición del dataset de entrenamiento.
- Idiomas: no disponible; no se han documentado los idiomas soportados, por lo que el uso en castellano no puede garantizarse sin evaluación propia.
- Licencia MIT heredada: permisiva para uso comercial según la model card; sin embargo, inclusionAI no ha publicado pesos BF16 y la compilación parte de la versión FP8, por lo que la cadena de derivación depende de esa publicación.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código no auditado por el equipo de despliegue: conviene revisarlo en entornos de producción.
- La cuantización solo cubre los expertos enrutados; los demás módulos en BF16 no se benefician de la reducción de memoria, por lo que el tamaño final (77,89 GB) no puede reducirse más sin re-cuantizar atención, embeddings o torre de visión.
- El modo thinking consume tokens adicionales; con un presupuesto típico de 16 384 tokens de generación y ventana de 32 768 hay margen, pero configuraciones más ajustadas pueden truncar el razonamiento.
- No se indica compatibilidad con llama.cpp, Ollama ni TGI; el despliegue está orientado exclusivamente a vLLM.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/primitive-ai/Ling-3.2-air-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Variante NVFP4A16: https://huggingface.co/primitive-ai/Ling-3.2-air-NVFP4A16
- Sitio del autor: https://primitive.com
- Revisión concreta del modelo base referenciada en la model card: https://huggingface.co/inclusionAI/Ling-3.2-air/tree/3916830cb103
- Imagen de vLLM para el despliegue: `vllm/vllm-openai:v0.34.0`
