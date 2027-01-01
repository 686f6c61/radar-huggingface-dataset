# netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit

## Resumen

Gemma 4 31B IT en cuantización mixta de 2,5 bits para Apple Silicon, publicada por NetProjects bajo el nombre `gemma-4-31B-it-LayerFit-MLX-2.5bit`. Se trata de una conversión cuantizada del modelo denso de 31.000 millones de parámetros de Google (`google/gemma-4-31B-it`), con entrada de texto e imagen y librería MLX, pensada para ejecutarse en Macs con memoria unificada de 24 GB.

La aportación diferencial es LayerFit, un procedimiento de búsqueda por capas que asigna presupuesto de bits de forma no uniforme: mide la degradación de cada bloque (atención, MLP, capas de expertos y embeddings) a baja precisión y concentra los bits donde más reduce el error. Con el mismo presupuesto que una cuantización estándar de 2,5 bits (12,9 GB de pesos de lenguaje), el autor reporta una concordancia top-1 frente a bf16 del 87,1 % frente al 77,5 % de la versión uniforme, y un KL de 0,3219 frente a 0,9041.

Es relevante porque permite cargar un modelo multimodal de 31B en portátiles Apple con 24 GB de RAM unificada manteniendo una fidelidad notablemente superior a la cuantización uniforme equivalente, a costa de un formato propietario de conversión y de un ecosistema de ejecución restringido a MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + imagen), según el modelo base Gemma 4; detalles internos de capas no disponibles |
| Parametros totales | 31B (modelo base denso, según denominación del autor); recuento sin verificar en el repo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 2,5 bits mixta por capas (LayerFit), con escalas refinadas por destilación desde bf16 (DWQ); torre de visión y embeddings en bf16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX, complemento `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo deriva del Gemma 4 31B IT de Google, un transformer denso con capacidad de entrada de imagen y texto. NetProjects no reentrena el modelo: aplica una cuantización de precisión mixta llamada LayerFit, que ejecuta una búsqueda por capas sobre atención, capas MLP, bloques de expertos y embeddings para decidir cuántos bits asigna a cada componente dentro de un presupuesto fijo de tamaño. Tras la búsqueda, las escalas de cuantización se pulen mediante destilación desde bf16 (DWQ) manteniendo el mismo número de bits y formato.

La torre de visión y los embeddings se conservan en bf16, por lo que el repositorio ocupa 14,1 GB aunque los pesos de lenguaje cuantizados sumen 12,9 GB. La receta exacta de la búsqueda está publicada en el archivo `layerfit-recipe.json` del repositorio. La evaluación del autor se realizó con su propio arnés (tokenización de plantilla de chat, acuerdo top-1 y divergencia KL sobre tokens de respuesta, GSM8K con modo thinking desactivado) frente a su conversión bf16 de referencia en MLX, y fue validada en un conjunto held-out de respuestas de chat de ultrachat `test_sft` e ítems GSM8K 20-69. Para el resto de detalles de entrenamiento del modelo base (datos, RLHF/DPO, número de tokens) no hay información en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno y ajuste de instrucciones (variante IT del modelo base).
- Entrada de imágenes junto con texto (pipeline `image-text-to-text`), procesada por una torre de visión en bf16.
- Razonamiento y matemáticas: el autor evalúa con GSM8K; el modelo base admite modo thinking, invocable mediante plantilla de chat.
- Generación de código: el ejemplo de uso de la model card consiste en escribir una función Python.
- Modo thinking: según la model card, disponible en el modelo base con etiquetas think y configuración de muestreo del modelo original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Inferencia local de un modelo de 31B en un MacBook Pro con 24 GB de memoria unificada: al ocupar 14,1 GB en disco y aproximadamente 12,9 GB de pesos de lenguaje, es viable en portátiles Apple que no pueden cargar la versión bf16 ni la de 4 bits sin aprietos, lo que permite disponer de un modelo de esta escala sin GPU dedicada.
- Asistente de programación offline: el modelo responde con calidad casi equivalente a bf16 en conversaciones de código (87,1 % de acuerdo top-1 en el arnés del autor) y se sirve mediante un endpoint compatible con OpenAI con `mlx_vlm.server`, pensado para integrarse en editores locales o herramientas que consuman la API de OpenAI.
- Análisis de imágenes en local: el flujo `mlx_vlm.generate --image` permite pasar una imagen junto a una instrucción de texto y obtener una respuesta en castellano, con la torre de visión intacta en bf16, lo que evita deterioros de la codificación visual adicionales a los del propio modelo.
- Evaluación de calidad de cuantizaciones: el repositorio incluye la receta de búsqueda y las métricas (top-1, KL) frente a bf16, de modo que sirve como referencia para reproducir y auditoriar el método LayerFit en otras arquitecturas.
- Investigación sobre precisión mixta por capas: el archivo `layerfit-recipe.json` y las variantes publicadas (4, 3 y 2,5 bits, más las versiones TCQ) permiten estudiar el compromiso entre tamaño y degradación con métricas objetivas por configuración.
- Servidor de chat interno sin nube: el servidor compatible con OpenAI puede desplegarse en una máquina Apple para el equipo de desarrollo y ofrecer un modelo multimodal de 31B a través de red local, con todo el procesamiento dentro de la máquina.
- Demo interactiva de visión y texto en Apple Silicon: la instalación con `mlx-vlm` es breve y el modelo provee respuestas con plantilla de chat, útil para demostraciones en eventos o prototipos que necesiten multimodalidad sin cloud.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la versión 2,5 bits LayerFit con una cuantización uniforme equivalente y con `unsloth/gemma-4-31b-it-UD-MLX-3bit`, usando su arnés (tokenización de plantilla de chat, top-1 y KL sobre tokens de respuesta frente a bf16, GSM8K con thinking desactivado, medido en un MacBook Pro M5 Max el 29 de noviembre de 2026).

| Prueba (chat + GSM8K) | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 2,5 bits (este build) | 12,9 GB | 87,1 % | 0,3219 | 20/20 |
| Cuantización uniforme 2,5 bits | 12,9 GB | 77,5 % | 0,9041 | 20/20 |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 19,5 GB | 90,6 % | 0,1851 | 20/20 |

| Conjunto held-out (chats nuevos + GSM8K 50) | Pesos de texto | Top-1 vs bf16 | Error (KL) | GSM8K |
|---|---|---|---|---|
| LayerFit 2,5 bits (este build) | 12,9 GB | 87,8 % | 0,1728 | 47/50 |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 19,5 GB | 91,5 % | 0,0801 | 47/50 |
| bf16 original (referencia) | — | 100 % | 0 | 47/50 |

No hay resultados públicos de MMLU, HumanEval, MMMU ni otros benchmarks estándar en la información disponible; la model card remite a la ficha original de `google/gemma-4-31B-it` para las puntuaciones publicadas del modelo base.

## Requisitos de hardware

- VRAM/memoria unificada: el autor recomienda 24 GB de memoria en Mac (los pesos de lenguaje cuantizados ocupan 12,9 GB y el total del repositorio es 14,1 GB, incluyendo torre de visión y embeddings en bf16); 32 GB es una opción más holgada. No se han publicado mediciones de pico de memoria con contextos largos.
- GPU recomendadas: el modelo es exclusivamente MLX, por lo que requiere Apple Silicon; se ha probado con `mlx-vlm` 0.7.11 en un MacBook Pro M5 Max. No hay soporte documentado para CUDA (A100, H100, RTX 4090) en este build.
- Compatibilidad con GPU de consumo: sí, en Macs Apple Silicon con 24 GB o más de memoria unificada. No aplica a GPUs de consumo de Nvidia ni AMD.
- Opciones de despliegue: `mlx-vlm` (generación por CLI con `python -m mlx_vlm.generate` y servidor compatible con OpenAI con `python -m mlx_vlm.server --port 8080`). No se mencionan soporte en vLLM, llama.cpp ni Ollama, ni formatos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño en disco / pesos | Precisión | Top-1 vs bf16 (chat) | KL (chat) | GSM8K (20) | Licencia | Plataforma |
|---|---|---|---|---|---|---|---|
| gemma-4-31B-it-LayerFit-MLX-2.5bit (este) | 14,1 GB / 12,9 GB | 2,5 bits mixta (LayerFit) | 87,1 % | 0,3219 | 20/20 | Apache-2.0 | Apple Silicon (MLX) |
| gemma-4-31B-it-LayerFit-MLX-3bit | 14,6 GB | 3 bits mixta (LayerFit) | No disponible | No disponible | No disponible | Apache-2.0 | Apple Silicon (MLX) |
| gemma-4-31B-it-LayerFit-MLX-4bit | 18,4 GB | 4 bits mixta (LayerFit) | No disponible | No disponible | No disponible | Apache-2.0 | Apple Silicon (MLX) |
| gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit | 11,1 GB | 2,5 bits TCQ (LayerFit) | No disponible | No disponible | No disponible | Apache-2.0 | Apple Silicon (MLX, requiere `--trust-remote-code`) |
| unsloth/gemma-4-31b-it-UD-MLX-3bit | 19,5 GB (pesos de texto) | 3 bits | 90,6 % (held-out 91,5 %) | 0,1851 (held-out 0,0801) | 20/20 (held-out 47/50) | No disponible en la información | Apple Silicon (MLX) |
| bf16 original (`google/gemma-4-31B-it`) | No disponible | bf16 | 100 % (referencia) | 0 | 47/50 (held-out) | Apache-2.0 | No especificado |

La comparativa usa únicamente datos publicados por el autor con su arnés; las cifras de las variantes LayerFit 3 y 4 bits y TCQ no aparecen en la información proporcionada. El tamaño de las variantes y la memoria sugerida son datos de la tabla del autor.

## Limitaciones y advertencias

- Cuantización agresiva: 2,5 bits por peso implican una pérdida de fidelidad no trivial; en el arnés del autor, la concordancia top-1 frente a bf16 es del 87,1 %, y la divergencia KL de 0,1728-0,3219 indica desviaciones apreciables en la distribución de probabilidad.
- Dependencia exclusiva de Apple Silicon y de MLX: el build no es portable a CUDA ni a GGUF; queda fuera de despliegues en servidores Linux con GPU o en stacks como vLLM, TGI o llama.cpp.
- Versión de librería: probado con `mlx-vlm` 0.7.11; no hay garantías con versiones distintas, y la evolución de la librería puede romper la carga del modelo.
- Métricas del autor: todas las cifras de calidad provienen del arnés de NetProjects (su conversión bf16 de referencia, plantilla de chat, GSM8K con thinking desactivado), no de evaluaciones independientes; no son comparables directamente con benchmarks públicos del modelo base.
- Torre de visión en bf16: el beneficio de LayerFit no se ha evaluado sobre las tareas de imagen; la calidad multimodal queda sin cuantificar en la información disponible.
- Recuento de parámetros sin verificar: el tamaño de pesos y la VRAM no deben inferirse del campo de parámetros del repositorio, según advierte la propia metadata de Hugging Face.
- Sesgos y alucinaciones: no hay análisis publicado en la información disponible; al ser un modelo derivado de Gemma 4 IT, hereda los posibles sesgos y riesgos del modelo base, que no se enumeran aquí.
- Idiomas: no se detallan los idiomas soportados; el autor no garantiza calidad multilingüe en castellano, solo la documentación del modelo base podría confirmarla.
- Formatos no estándar: las variantes TCQ requieren `--trust-remote-code`, lo que implica ejecutar código del repositorio; esta build 2,5 bits no lo indica, pero conviene revisar la model card original.
- Licencia: Apache-2.0 según la model card y el campo de licencia del repo, igual que el modelo base, por lo que el uso comercial está permitido reservando los avisos de atribución (`LICENSE` y `NOTICE`).
- Nombre y marca: LayerFit es marca de NetProjects; el build no está afiliado a Google.

## Enlaces

- Repositorio del modelo: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante 4 bits: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-4bit
- Variante 3 bits: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-3bit
- Variante TCQ 4 bits: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-4bit
- Variante TCQ 3 bits: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit
- Variante TCQ 2,5 bits: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit
- Referencia comparativa de terceros: https://huggingface.co/unsloth/gemma-4-31b-it-UD-MLX-3bit
- Colección de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Sitio del autor: https://netprojects.com
