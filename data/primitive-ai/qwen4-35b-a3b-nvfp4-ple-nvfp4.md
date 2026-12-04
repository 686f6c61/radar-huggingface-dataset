# primitive-ai/Qwen4-35B-A3B-NVFP4-PLE-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4-PLE-NVFP4 es una compilación cuantizada del modelo multimodal Qwen4-35B-A3B publicado por Qwen, preparada por primitive-ai. Se trata de un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, al que se le añade una tabla de embeddings n-gram de 20B parámetros y una capa MTP (multi-token prediction) de 2B. El objetivo de esta build es reducir el peso del checkpoint de 113,65 GB en BF16 a 37,92 GB manteniendo un rendimiento cercano al original, lo que permite servir el modelo en una única GPU de 96 GB como la RTX PRO 6000 Blackwell.

La innovación principal es la cuantización NVFP4 de los 256 expertos enrutados de cada una de las 40 capas, junto con la tabla n-gram de 20B parámetros también en NVFP4. El resto de módulos (atención, expertos compartidos, routers, hiper-conexiones, capa MTP, embeddings, LM head y codificador visual) se mantienen en BF16 e idénticos byte a byte a la release original. El resultado es un modelo image-text-to-text con licencia Apache 2.0, formato compressed-tensors y pensado para servirse con vLLM.

Esta build es relevante porque demuestra que es posible cuantizar a 4 bits un MoE multimodal de gran tamaño con una deriva (drift) de solo +34,01×10⁻³ nats por token respecto a BF16 y una concordancia top-1 del 93,5%, al tiempo que mejora el throughput hasta 1.073 tok/s a concurrencia 32 frente a los 700 tok/s de la versión BF16 en la misma tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido con 30 capas de atención lineal Gated DeltaNet y 10 capas de atención dispersa; incluye tabla de embeddings n-gram y capa MTP |
| Parametros totales | 46.583.032.467 (35B del modelo base + 20B de tabla n-gram + 2B de capa MTP, según model card) |
| Parametros activos | 3B (top-8 de 256 expertos enrutados por capa, más un experto compartido) |
| Longitud de contexto | 32.768 tokens en la configuración de servicio medida |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala E4M3 por cada 16 valores y escala global FP32) en expertos enrutados y tabla n-gram; resto en BF16; caché KV en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors, etiquetado como 8-bit en Hugging Face |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parámetros con 3B activos organizado en 40 capas: 30 capas de atención lineal Gated DeltaNet y 10 capas de atención dispersa. Cada capa contiene 256 expertos enrutados con enrutamiento top-8 más un experto compartido, e incorpora hiper-conexiones de 4 flujos. A esto se le suma una tabla de embeddings n-gram de 20B parámetros y una capa MTP de 2B, además de un codificador visual de 27 bloques que habilita la modalidad image-text-to-text. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La build de primitive-ai aplica cuantización NVFP4 únicamente a los expertos enrutados (pesos y activaciones, W4A4) y a la tabla n-gram (pesos), manteniendo el resto de módulos en BF16 sin alteración. La cuantización se realizó con compressed-tensors y el checkpoint está pensado para el motor vLLM con la imagen `vllm/vllm-openai:qwen4`. La model card reporta una deriva de +34,01×10⁻³ nats por token frente a BF16 sobre 400 trazas de razonamiento, con una concordancia top-1 del 93,5%, y menciona soporte de decodificación especulativa MTP con 3 tokens borrador.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (thinking) activable y separación de la traza de razonamiento mediante etiquetas think.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias al codificador visual de 27 bloques.
- Llamada a herramientas y function calling, con parser `qwen4` en vLLM y modo de elección automática de herramienta.
- Uso como agente: razonamiento multi-paso, tool calling y decodificación especulativa MTP para reducir latencia en flujos agénticos.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de abstención: la model card reporta una métrica específica de "abstain" (68,3), lo que sugiere comportamiento calibrado para no responder cuando no dispone de información.
- Servicio con caché KV en NVFP4 y indexador de atención en FP8, soportado por la configuración de vLLM indicada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para hilos largos con historial e imágenes adjuntas, y el modo de abstención ayuda a evitar respuestas inventadas cuando la consulta queda fuera de su alcance.
- Asistentes con acceso a herramientas: el soporte nativo de tool calling con parser `qwen4` y elección automática permite integrar el modelo en flujos donde debe consultar APIs, bases de datos o sistemas internos antes de responder.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o formularios escaneados junto con el texto, útil en back office financiero o legal.
- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD como revisor o generador de parches, con la ventaja de que la build NVFP4 cabe en una sola GPU de 96 GB y deja espacio para un pool KV de más de 4,4 millones de tokens.
- Agentes autónomos multi-paso: la capa MTP con 3 tokens borrador y el throughput de 1.073 tok/s a concurrencia 32 lo hacen adecuado para bucles agénticos donde la latencia acumulada importa.
- Despliegue en hardware de gama profesional: al ocupar 37,9 GB, permite servir un MoE multimodal de 35B en una RTX PRO 6000 Blackwell sin recurrir a múltiples GPUs, lo que reduce coste de infraestructura en equipos pequeños.
- Evaluación e investigación de cuantización: la model card publica métricas de drift, concordancia top-1 y rendimiento frente a BF16 y otras builds (NVFP4A16, mixed NVFP4/FP8), lo que lo convierte en un punto de referencia para estudiar el impacto de la cuantización 4-bit en MoE multimodales.

## Benchmarks y rendimiento

Datos medidos en una RTX PRO 6000 Blackwell (96 GB), con 8K de entrada y 512 de salida, sin prefix cache, dos semillas por celda. La precisión procede de una suite de conocimiento de 1.170 ítems y una suite de tool calling de 200 ítems, a temperature 0.6, top_p 0.95, top_k 20, thinking activado, presupuesto de 16.384 tokens y concurrencia 32.

| Build | Formato | Tamano | Drift (×10⁻³ nats/token) | Top-1 agreement | Knowledge | Tool call | Abstain | Finished | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (release de Qwen) | BF16 | 113,65 GB | 0 (referencia) | 100% | 92,1 | 83,1 | 66,7 | 99,6% | 139,0 | 700 |
| Esta build | NVFP4 W4A4 expertos enrutados, tabla NVFP4, resto BF16 | 37,92 GB | +34,01 | 93,5% | 92,6 | 82,1 | 68,3 | 99,7% | 148,2 | 1.073 |
| NVFP4A16, tabla NVFP4 | NVFP4 W4A16 expertos enrutados, tabla NVFP4, resto BF16 | 37,91 GB | +21,00 | 94,5% | 92,1 | 81,7 | 67,5 | 99,6% | 157,9 | 1.002 |
| Mixed NVFP4/FP8, tabla NVFP4 | FP8 W8A8 en capas 10-29, NVFP4 W4A16 en el resto, tabla NVFP4 | 45,02 GB | +12,67 | 95,1% | 92,4 | 82,3 | 66,7 | 99,6% | 157,8 | 962 |

El error estándar del drift sobre trazas es de 1,95 para esta build. El tool calling se midió con tres ejecuciones por build y las diferencias entre ejecuciones de la misma build llegan a 4,0 puntos en la puntuación agregada. La métrica de conocimiento es una sola ejecución por build.

## Requisitos de hardware

- VRAM estimada: 37,9 GB de pesos; con caché KV en NVFP4 y ventana de 32.768 tokens, la model card reporta un pool KV de 4.436.614 tokens en una tarjeta de 96 GB con `--gpu-memory-utilization 0.92`.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) como referencia medida; cualquier GPU con al menos 48 GB de VRAM podría alojar los pesos, aunque el pool KV disponible se reduce proporcionalmente.
- Cabe en GPU de consumo: no de forma holgada; una RTX 4090 de 24 GB no puede alojar los 37,9 GB de pesos. Sería necesario repartir entre varias GPU o usar cuantizaciones adicionales no publicadas en esta build.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` es la vía soportada y la única documentada. La model card no menciona soporte para llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput medidos: 148,2 tok/s en single-stream y 1.073 tok/s a concurrencia 32 en una RTX PRO 6000 Blackwell, con decodificación especulativa MTP de 3 tokens borrador y sin prefix cache.
- Memoria host: la imagen de vLLM mantiene la tabla n-gram en memoria del host por defecto, lo que requiere unos 11,5 GB de RAM adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| primitive-ai/Qwen4-35B-A3B-NVFP4-PLE-NVFP4 (esta build) | 46,58B totales / 3B activos | 32.768 | NVFP4 W4A4 + tabla NVFP4, resto BF16 | Apache 2.0 | 37,92 GB; 1.073 tok/s @32; drift +34,01×10⁻³ |
| primitive-ai/Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4 | 46,58B totales / 3B activos | 32.768 | NVFP4 W4A16 + tabla NVFP4, resto BF16 | Apache 2.0 | 37,91 GB; 1.002 tok/s @32; drift +21,00×10⁻³; mayor fidelidad, menor throughput |
| primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4 | 46,58B totales / 3B activos | 32.768 | FP8 W8A8 en capas 10-29, NVFP4 W4A16 en el resto | Apache 2.0 | 45,02 GB; 962 tok/s @32; drift +12,67×10⁻³; mejor fidelidad al coste de tamaño y velocidad |
| Qwen/Qwen4-35B-A3B (release original) | 46,58B totales / 3B activos | 32.768 | BF16 | Apache 2.0 | 113,65 GB; 700 tok/s @32; referencia de precisión |

## Limitaciones y advertencias

- La cuantización NVFP4 introduce una deriva medible de +34,01×10⁻³ nats por token frente a BF16 y una concordancia top-1 del 93,5%, lo que implica que aproximadamente un 6,5% de las predicciones del siguiente token difieren del modelo original.
- La puntuación de tool calling baja de 83,1 (BF16) a 82,1 en esta build, con una variabilidad entre ejecuciones de hasta 4,0 puntos, por lo que las diferencias deben interpretarse con cautela.
- La model card no documenta sesgos conocidos, composición del dataset de entrenamiento ni evaluación de seguridad.
- Riesgo de alucinación: no se han publicado métricas específicas de factualidad más allá de la suite de conocimiento y la tasa de abstención; el modelo puede generar contenido incorrecto en dominios no cubiertos.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe ni la cobertura de lenguas distintas del inglés.
- El despliegue está ligado a vLLM con la imagen `vllm/vllm-openai:qwen4`; no se documenta compatibilidad con otros motores de inferencia.
- La tabla n-gram en memoria host añade unos 11,5 GB de RAM y puede afectar al dimensionamiento de servidores.
- La licencia Apache 2.0 permite uso comercial, pero al derivar del modelo base Qwen4-35B-A3B conviene verificar los términos de la release original y de los datos de entrenamiento subyacentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de las métricas reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4-PLE-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build NVFP4A16: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4
- Build mixed NVFP4/FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4
- Sitio del autor: https://primitive.com
