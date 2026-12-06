# netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit es una cuantización de precisión mixta del modelo harness-hub/Qwen3.8-27B-pi-adapted, una adaptación del Qwen3.8-27B de Alibaba para el agente de programación "pi". La publica netprojects (Paris Michalas) bajo licencia Apache-2.0, empaquetada en formato MLX para Apple Silicon y orientada a Macs de 16 GB de memoria unificada. El repositorio ocupa 11,5 GB y contiene 27.781.427.952 parámetros según los safetensors publicados.

La innovación principal es LayerFit, una búsqueda por capas que asigna distintos anchos de bits a cada bloque (MLP, atención, atención lineal, embeddings y cabeza de salida) midiendo previamente la sensibilidad de cada uno a la cuantización. Según la model card, con el mismo presupuesto de tamaño que un 2,5 bits uniforme, LayerFit eleva la concordancia top-1 con el modelo bf16 del 76,3% al 83,5% y reduce la divergencia KL de 0,3825 a 0,1842 (un 52% menos). Mantiene la torre de visión en bf16 y una ventana de contexto de 262.144 tokens.

El modelo es relevante porque permite ejecutar un modelo multimodal de ~27,8B parámetros con capacidades de agente, código y visión en hardware de consumo Apple, algo imposible con los pesos originales. Es una build de tipo "stretch": exige cerrar aplicaciones y limitar la longitud del prompt para caber en 16 GB, y se apoya en la cabeza de predicción multi-token (MTP) incluida a 4 bits para acelerar la decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal (familia Qwen3.5), torre de visión y cabeza MTP; pesos en MLX |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | 2,5 bits de precisión mixta (LayerFit); torre de visión en bf16; cabeza MTP a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (compatible con mlx-lm, mlx-vlm y LM Studio) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 con bloques de atención estándar y de atención lineal, más una torre de visión que permite entrada image-text-to-text. La adaptación "pi" del modelo base lo ajusta como agente de programación (harness-adapter), y esta build conserva esa adaptación sin cambios en los pesos de alto rango: solo aplica cuantización. La cabeza de predicción multi-token (MTP) del modelo original se incluye a 4 bits y se usa como modelo borrador para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, más allá de las etiquetas que lo describen como adaptado para agentes y código. La contribución técnica de esta build es LayerFit: un procedimiento que perfila cada subbloque (MLP, atención, atención lineal, embeddings y cabeza de salida) con un harness propio en inglés, otros idiomas, código, tool calls y matemáticas, y reparte el presupuesto de bits donde más reduce el error. La receta exacta está en `layerfit-recipe.json` del repositorio.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262K tokens.
- Razonamiento con modo "thinking" (la model card reporta 2/2 en su prueba de thinking).
- Generación de código y tareas de programación dentro de un agente (harness pi).
- Tool calling y function calling (3/3 en la prueba de tool call y coding de la model card).
- Entrada de imágenes: pipeline image-text-to-text con torre de visión en bf16.
- Razonamiento matemático básico (GSM8K-50 con thinking desactivado: 44/50).
- Decodificación especulativa mediante la cabeza MTP incluida a 4 bits.
- Capacidades multilingües: no disponible el detalle de idiomas.

## Casos de uso

- Asistente de programación local en un Mac de 16 GB: el modelo puede integrarse en el agente pi o en LM Studio para autocompletar, explicar y refactorizar código sin conexión, aprovechando el ajuste específico para agentes de programación.
- Automatización de tareas de agente con tool calling: en pipelines que requieran llamadas a funciones (shell, APIs, editores), el modelo mantiene la capacidad de tool call verificada en la model card, útil para orquestadores locales.
- Análisis de capturas de pantalla e imágenes en local: al conservar la torre de visión en bf16, puede describir imágenes o extraer texto de ellas con `mlx_vlm.generate`, sin enviar datos a la nube.
- Generación de código asistida con decodificación especulativa: activando la cabeza MTP como draft model se reduce la latencia en la generación de funciones y tests, un escenario típico en estaciones de trabajo Apple.
- Procesamiento de documentos largos: con 262K tokens de contexto puede resumir o consultar repositorios, logs o documentación extensa en una sola pasada, siempre que el prompt se mantenga dentro del límite práctico de memoria.
- Prototipado e investigación en local: sirve para evaluar el comportamiento de un modelo de ~27,8B multimodal con cuantización agresiva antes de invertir en hardware mayor, comparando su salida con las builds de 4, 6 u 8 bits del mismo autor.
- Educación y experimentación con cuantización: el recetario LayerFit y los distintos anchos publicados permiten estudiar el compromiso entre tamaño, calidad y velocidad en Apple Silicon.

## Benchmarks y rendimiento

Datos publicados en la model card de esta build (harness propio del autor, no benchmarks oficiales del modelo base):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 44/50 |
| Tool call y coding | 3/3 (pass) |
| Thinking | 2/2 (pass) |
| Concordancia top-1 con bf16 (LayerFit 2,5 bits) | 83,5% |
| Concordancia top-1 con bf16 (2,5 bits uniforme) | 76,3% |
| Divergencia KL (LayerFit 2,5 bits) | 0,1842 |
| Divergencia KL (2,5 bits uniforme) | 0,3825 |

No se han publicado en la información disponible resultados de MMLU, HumanEval u otros benchmarks estándar para esta build; el autor remite a la model card del modelo base para sus cifras propias.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,5 GB de pesos; la build está pensada para Macs de 16 GB, dejando margen para macOS y prompts largos (el autor recomienda que la descarga no supere ~60% de la memoria).
- Modo "stretch" en 16 GB: cerrar aplicaciones, limitar el prompt a unos miles de tokens y ejecutar `sudo sysctl iogpu.wired_limit_mb=12800` para permitir que la GPU use más memoria (hasta reiniciar).
- GPU recomendadas: Apple Silicon exclusivamente (MLX); no está pensada para CUDA. Para 24 GB existe la build de 3 bits (13,1 GB), para 32 GB la de 4 bits (16,5 GB) y para 48 GB o más las de 6 y 8 bits.
- Cabe en GPU de consumo: sí, en Macs de 16 GB en modo ajustado; en 24 GB o más con holgura.
- Opciones de despliegue: mlx-lm (texto), mlx-vlm (imagen-texto), LM Studio; no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Latencia y throughput: no disponibles; la decodificación especulativa con la cabeza MTP puede reducirlos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (LayerFit MLX 2,5 bits) | 27,78B | 262K | 2,5 bits mixta, 11,5 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit | 27,78B | 262K | 3 bits, 13,1 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit | 27,78B | 262K | 4 bits, 16,5 GB | Apache-2.0 | Hugging Face, MLX |
| Qwen3.8-27B-pi-adapted (base bf16) | 27,78B | 262K | bf16 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Cuantización agresiva: a 2,5 bits la concordancia top-1 con bf16 es del 83,5%, por lo que se esperan degradaciones en tareas complejas frente al modelo original.
- Modo "stretch" en 16 GB: requiere cerrar aplicaciones y limitar el prompt; los prompts largos pueden provocar intercambio de memoria o fallos.
- Solo Apple Silicon: el formato MLX no es portable a CUDA ni a CPU x86 sin conversión.
- Sesgos: no disponibles en la información proporcionada; hereda los del modelo base Qwen3.8-27B.
- Riesgo de alucinación: no cuantificado en la model card; se recomienda validación en producción.
- Idiomas: no se detalla la cobertura; el harness de LayerFit incluyó pasajes en varios idiomas, pero no se garantiza paridad con el modelo original.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte que no está afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; conviene revisar LICENSE y NOTICE del repositorio.
- LayerFit es una marca registrada de NetProjects; el uso del nombre en derivados puede estar restringido.
- Fecha de creación (2026-11-27) y actualización (2026-12-01) según Hugging Face; verificar que la build siga mantenida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Build de 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Colección LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
