# Twu31/Inkling-2-Mini-AWQ-INT4

## Resumen
Inkling-2-Mini AWQ INT4 es una cuantización de 4 bits (W4A16) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por Thinking Machines. Se trata de un modelo multimodal image-text-to-text de arquitectura denominada "inkling2_loop" (según los tags del repositorio) con 5.197.888.512 parámetros en su checkpoint cuantizado, si bien la model card del autor de la cuantización cita un modelo base de 26.4B parámetros. Esta discrepancia debe tenerse en cuenta al planificar el despliegue.

La cuantización la firma el usuario Twu31 y está empaquetada en formato `compressed-tensors` para su uso con vLLM. El objetivo es claro: permitir que un modelo multimodal con soporte de tool calling y sesiones de agente de contexto largo se ejecute en una única GPU de consumo, en concreto una RTX 4090 de 24 GB. El checkpoint ocupa aproximadamente 16.1 GiB en disco.

La relevancia actual reside en la combinación de cuantización INT4 con decodificación especulativa (drafter DSpark K7), caché KV en FP8 y prefix caching, que según la model card reduce la latencia p50 de sesiones de agente de 74.3 s a 23.7 s en RTX 4090. Está publicado bajo licencia Apache 2.0 y soporta inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (transformer multimodal image-text-to-text; detalles internos no disponibles) |
| Parametros totales | 5.197.888.512 en el checkpoint cuantizado; la model card cita 26.4B para el modelo base |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (límite usado en las recetas y benchmarks) |
| Tipos de cuantizacion | AWQ INT4 W4A16, group size 128, expertos enrutados asimétricos; caché KV en BF16 o FP8 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), ~16.1 GiB en disco; repo de 17.3 GB |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal de tipo image-text-to-text con una torre de visión que se conserva intacta en esta cuantización. La model card menciona "expertos enrutados" (routed experts) en el proceso de cuantización, lo que sugiere componentes de mezcla de expertos en el modelo base, aunque no se detalla el número de parámetros activos ni la proporción de expertos. El checkpoint conserva la plantilla de chat original, la torre de visión y un drafter DSpark K7 en BF16 para decodificación especulativa.

El proceso de cuantización aplica AWQ asimétrico W4A16 con group size 128 sobre los expertos enrutados, usando diálogos de tareas en chino e inglés como conjunto de calibración. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable de este empaquetado es la integración con vLLM mediante un overlay local que habilita caché KV en FP8, prefix caching y decodificación especulativa con el drafter incluido.

## Capacidades
- Generación de texto conversacional multi-turno en inglés y chino.
- Procesamiento de imágenes (pipeline image-text-to-text): entrada conjunta de imagen y texto.
- Tool calling / function calling, con soporte para sesiones de agente con herramientas simuladas (lectura de código, edición, verificación).
- Razonamiento multi-paso orientado a agentes, con historiales de contexto largos (hasta 32.768 tokens).
- Modo de respuesta directa opcional mediante `/v1/completions` que omite el razonamiento generado para respuestas cortas de texto y JSON validables por la aplicación.
- Decodificación especulativa mediante el drafter DSpark K7 incluido.
- Soporte de prefix caching para reutilización de prompts en turnos posteriores.

## Casos de uso
- Sesiones de agente de reparación de código: la model card documenta ocho sesiones simuladas de reparación de Python con cuatro clientes concurrentes, comenzando con 30.720 tokens de historial y usando herramientas para leer código, elegir una edición permitida y verificar el resultado. El modelo es adecuado por su soporte de tool calling y su ventana de 32K.
- Extracción de campos y respuestas JSON: mediante la ruta directa `/v1/completions` se obtienen latencias p95 de 367–378 ms en RTX 4090 con ocho clientes cortos, lo que lo hace apto para pipelines de validación estructurada.
- Atención al cliente automatizada multi-turno: la ventana de 32.768 tokens y el prefix caching (95.3% de tokens reutilizados en turnos posteriores con FP8 KV) permiten mantener conversaciones largas sin reprocesar el historial.
- Despliegue en una sola GPU de consumo: con ~16.1 GiB en disco y un pico de 22.22 GiB con caché FP8, cabe en una RTX 4090 de 24 GB, lo que habilita prototipos y entornos de desarrollo sin infraestructura de datacenter.
- Servicio de alto throughput en GPUs profesionales: en RTX 6000 Ada con 32 clientes cortos concurrentes se alcanzan 61.6–62.8 req/s con p95 de 704–719 ms en la ruta directa.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede emplearse para tareas que combinen capturas, diagramas o imágenes con instrucciones textuales, aunque la model card no detalla benchmarks específicos de visión.
- Evaluación e investigación de cuantización: sirve como referencia para comparar AWQ INT4 frente a BF16 en latencia de agentes y throughput (5–10% de mejora en RTX 4090 y 17–21% en RTX 6000 Ada frente a otra AWQ de la comunidad).

## Benchmarks y rendimiento

Sesiones de agente en RTX 4090 (ocho sesiones, cuatro clientes concurrentes, presupuesto KV de 5 GiB, contexto de 32.768 tokens, prefix caching, drafter DSpark K7):

| Checkpoint y cache KV | Completadas en 90 s | Sesion p50 | Sesion mas lenta | Tokens de prompt servidos de cache |
|---|---:|---:|---:|---:|
| Este checkpoint, BF16 KV | 8/8 | 74.3 s | 84.6 s | 4.2% |
| Este checkpoint, FP8 KV | 8/8 | 23.7 s | 42.7 s | 95.3% |
| AWQ de la comunidad, FP8 KV | 8/8 | 24.6 s | 43.0 s | 95.3% |

Latencia de respuestas cortas bajo carga (ruta estándar frente a ruta directa):

| GPU | Carga | Chat estandar p95 | Completado directo p95 | Correctas en 500 ms (estandar → directo) |
|---|---|---:|---:|---:|
| RTX 4090 | 8 clientes cortos | 1.73–1.79 s | 367–378 ms | 0/36 → 36/36 |
| RTX 6000 Ada | 16 clientes cortos | 2.36 s | 411 ms | 0/36 → 36/36 |
| RTX 5090 | 8 clientes cortos | 1.71–2.04 s | 182–185 ms | 5/28 → 28/28 |
| RTX 5090 | 4 recuperaciones de ~32K + 12 peticiones cortas (pico 29.36 GiB) | 1.83–1.94 s | 241–249 ms | 0/48 → 48/48 |

Throughput comparado con otra AWQ de la comunidad (DSpark K7, ocho clientes concurrentes, 96 tokens de entrada y salida):

| GPU | AWQ comunidad | Este checkpoint | Mejora |
|---|---:|---:|---:|
| RTX 4090 | 580–632 tokens/s | 640–662 tokens/s | 5–10% |
| RTX 6000 Ada | 592–663 tokens/s | 719–775 tokens/s | 17–21% |

En RTX 6000 Ada con 32 clientes cortos concurrentes: 61.6–62.8 req/s y p95 de 704–719 ms en ruta directa, con 112 comprobaciones cortas superadas por ejecución. En una repetición serial de 12 peticiones en RTX 4090, este checkpoint alcanzó ~173 tokens/s de salida frente a ~190 de la AWQ de la comunidad.

## Requisitos de hardware
- VRAM: pico de 22.22 GiB con caché KV en FP8 en RTX 4090; perfil de 8K con 5 GiB de KV BF16 con pico de 22.5 GiB en RTX 4090 y 22.8 GiB en RTX 5090; carga mixta en RTX 5090 con 11 GiB de KV BF16 y pico de 29.36 GiB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 6000 Ada, RTX 5090. No se documentan pruebas en A100 ni H100.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 5090 con los perfiles indicados.
- Despliegue: vLLM con una build parcheada y fijada; se requiere un overlay local para soportar caché KV en FP8 (commit de vLLM referenciado en la model card). El archivo de receta incluye `prepare_agent.sh` y `serve_agent.sh`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de sesión de agente de 23.7 s con FP8 KV en RTX 4090; p95 de 367–378 ms en respuestas cortas por ruta directa; 640–662 tokens/s en RTX 4090 y 719–775 tokens/s en RTX 6000 Ada con ocho clientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini AWQ INT4 (este) | 5.197.888.512 en checkpoint cuantizado; 26.4B en el base según model card | 32.768 | Apache 2.0 | AWQ W4A16, compressed-tensors, drafter DSpark K7, FP8 KV |
| AWQ de la comunidad (Ar4ikov/Inkling-2-Mini-AWQ-W4A16-ASYM-INT4) | mismo modelo base | no disponible | no disponible en la informacion | Sesión p50 de 24.6 s y ~190 tokens/s en repetición serial en RTX 4090; este checkpoint lo supera en 5–10% (4090) y 17–21% (6000 Ada) |
| Inkling-2-Mini base (BF16) | 26.4B según model card | no disponible | Apache 2.0 | Referencia sin cuantizar; no se aportan métricas de este formato en la información disponible |

No se dispone de comparaciones con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias
- Discrepancia de parámetros: el checkpoint declara 5.197.888.512 parámetros mientras la model card cita 26.4B para el modelo base; conviene verificar el tamaño real antes de dimensionar infraestructura.
- Solo se documentan inglés y chino; el rendimiento en castellano no está evaluado.
- La ruta directa `/v1/completions` omite el razonamiento generado y solo debe usarse para respuestas cortas que la aplicación pueda validar; no es apta para chat general, imágenes ni herramientas.
- Requiere una build de vLLM parcheada y fijada, con overlay local para FP8 KV; no es un despliegue estándar y puede romperse con actualizaciones de vLLM.
- Los benchmarks de la model card proceden del propio autor de la cuantización, con tareas sintéticas y repeticiones limitadas (8 sesiones, 36–112 comprobaciones); deben tomarse como orientativos.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de sesgo ni de robustez.
- El rendimiento con caché BF16 es notablemente peor en sesiones de agente (p50 de 74.3 s frente a 23.7 s con FP8), por lo que el perfil BF16 no es recomendable para cargas interactivas.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución y las condiciones del modelo base.

## Enlaces
- Hugging Face del checkpoint: https://huggingface.co/Twu31/Inkling-2-Mini-AWQ-INT4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- AWQ de la comunidad referenciada: https://huggingface.co/Ar4ikov/Inkling-2-Mini-AWQ-W4A16-ASYM-INT4/tree/cefb5471184f37ce459877174e234b651f1d4773
- Commit de soporte FP8 KV en vLLM: https://github.com/vllm-project/vllm/commit/43b5a7585b9fec9465d4a2440de0b0d869702ed7
- Receta de agente 24 GB: ./Inkling-2-Mini-24GB-Agent-Recipe.tar.gz (incluida en el repositorio)
- Receta de replay: ./Inkling-2-Mini-AWQ-INT4%20Recipe.tar.gz (incluida en el repositorio)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
