# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Muse-Glimmer-1.5-30B de Meta, preparada por netprojects para ejecutarse en Macs con Apple Silicon. El modelo base es un transformer denso de 30.000 millones de parámetros orientado a programación y flujos agénticos, con ventana de contexto de 1M de tokens y esfuerzo de razonamiento ajustable. Esta build concreta aplica la receta LayerFit v3 de NetProjects y ocupa 24,3 GB en disco, pensada para equipos con 48 GB de memoria unificada.

La relevancia de esta ficha radica en que permite ejecutar localmente en hardware de consumo (MacBook Pro con chip M5 Max, por ejemplo) un modelo de 30B con visión y tool calling, algo que con pesos BF16 requeriría bastante más memoria. La build conserva el codificador visual con los pesos de 4 y 8 bits originales de Meta y es un build MLX estándar, sin runtime personalizado.

El pipeline declarado es image-text-to-text, la licencia es Apache 2.0 y el repo tiene 313 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (muse_glimmer) con codificador visual |
| Parametros totales | 30B (según model card; recuento sin verificar) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 6-bit MLX (LayerFit v3); el repo ofrece variantes de 2 a 8 bits y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros diseñado por Meta para tareas de código y agentes, con esfuerzo de razonamiento configurable y contexto de 1M tokens. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación destacable de esta build es la receta LayerFit v3: busca el rango de redondeo de cada grupo de pesos ponderando la importancia de cada entrada sobre texto de muestra, redondea y después evalúa si asignar más bits a ciertas capas mejora el resultado. En Muse Glimmer 1.5, el mismo número de bits en todas las capas resultó óptimo en 3 y 4 bits, por lo que esta build usa 6 bits uniformes. El codificador visual mantiene los pesos de 4 y 8 bits originales de Meta sin modificar. La build requiere una versión concreta de MLX-VLM (commit `fe418e09`) porque Muse Glimmer 1.5 lee las posiciones de imagen en un orden distinto al de la versión 1.0.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable (modo de razonamiento configurable).
- Generación de código y tareas de programación, su objetivo principal según la model card.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el codificador visual incluido.
- Tool calling / function calling, verificado en las pruebas del autor.
- Flujos agénticos y razonamiento multi-paso, dado su enfoque en "agent work".
- Contexto largo de hasta 1M tokens.
- Capacidades multilingües: no disponible (los idiomas no están declarados en el repo).

## Casos de uso

- Asistente de programación local en Mac: el modelo puede autocompletar, refactorizar y explicar código directamente en el portátil gracias a sus 30B parámetros y contexto de 1M tokens, sin enviar código a la nube.
- Agentes autónomos con tool calling: al soportar function calling verificado, puede integrarse en bucles de agente que consulten APIs, ejecuten comandos o manipulen archivos en un entorno local.
- Análisis de documentos largos con imágenes: la ventana de 1M tokens y la entrada de imagen permiten procesar informes, capturas o diagramas junto a texto extenso en una sola pasada.
- Atención al cliente automatizada: conversaciones multi-turno con contexto muy largo, útil para historiales de cliente o bases de conocimiento extensas.
- Extracción de información de capturas y formularios: el pipeline image-text-to-text permite convertir imágenes en datos estructurados en local, útil en entornos con requisitos de privacidad.
- Prototipado de investigación en Apple Silicon: investigadores pueden evaluar un modelo de 30B con visión en un MacBook Pro M5 Max (128 GB) con 25,6 GB de memoria pico medida, sin infraestructura GPU.
- Generación de código en pipelines de CI/CD: con tool calling y contexto largo puede revisar diffs, sugerir parches o responder consultas sobre el repositorio.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a la versión BF16 de Meta ejecutada en MLX, medidas en un MacBook Pro M5 Max (128 GB) del 19 al 21 de diciembre de 2026. "Mismo siguiente token en las respuestas propias" se midió sobre 5.142 tokens generados por el modelo BF16 para 32 prompts de chat; "documentos" sobre 13.845 posiciones de prosa, código, matemáticas y otros idiomas no usados para construir la build. GSM8K se ejecutó con decodificación greedy y respuesta directa, sin razonamiento privado.

| Build | Tamano | Mismo token (respuestas propias) | Mismo token (documentos) | KL en documentos | GSM8K (200) | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,011 | 193/200 | 34,6 GB |
| **6-bit LayerFit (esta build)** | 24,3 GB | 98,1% | 95,4% | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1% | 92,9% | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0% | 88,4% | 0,086 | 193/200 | 18,8 GB |
| 4-bit INT4 de Meta | 16,5 GB | 93,3% | 84,4% | 0,133 | 194/200 | 17,9 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0% | 91,3% | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2% | 80,7% | 0,220 | 195/200 | 15,3 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5% | 85,6% | 0,129 | 192/200 | 14,2 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0% | 81,3% | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5% | 76,6% | 0,322 | 187/200 | 10,6 GB |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, etc.) del modelo base frente a terceros.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB para esta build de 6 bits (24,3 GB de descarga; 25,6 GB de memoria pico medida en las pruebas del autor).
- La tabla del autor asigna builds según la memoria del Mac: 16 GB (2-bit TCQ text-only), 24 GB (3-bit), 32 GB (4-bit), 36 GB (5-bit), 48 GB (6-bit) y 64 GB o más (8-bit).
- GPU recomendadas: Apple Silicon con memoria unificada; las pruebas se hicieron en un MacBook Pro M5 Max de 128 GB. No se indican GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo Apple (MacBook Pro, Mac Studio) con 48 GB o más de memoria unificada; no aplica a GPU de consumo NVIDIA por ser un build MLX.
- Opciones de despliegue: MLX-VLM (para imagen y texto) y mlx-lm (para builds text-only); existe un repo GGUF para llama.cpp. Las builds TCQ requieren `--trust-remote-code`.
- Latencia y throughput: no disponible (no se publican cifras en la información proporcionada).

## Comparativa con modelos similares

La información disponible solo permite comparar entre las propias builds de cuantización del mismo modelo (ver tabla de benchmarks). No se proporcionan datos de modelos alternativos de 30B con visión y tool calling para comparar parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16, Meta) | 30B | 1M | Apache 2.0 (según repo derivado) | Hugging Face |
| Esta build (6-bit LayerFit MLX) | 30B | 1M | Apache 2.0 | Hugging Face (MLX) |
| Builds 2-8 bits y GGUF del mismo modelo | 30B | 1M | Apache 2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El recuento de parámetros (30B) no está verificado por la plataforma; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Los idiomas soportados no están declarados; no hay garantía documentada de cobertura multilingüe.
- La model card no detalla datos de entrenamiento, sesgos conocidos ni tasas de alucinación del modelo base.
- Las builds TCQ (2, 2,5, 3 y 4 bits) requieren `--trust-remote-code`, lo que implica ejecutar código remoto; esta build de 6 bits no lo requiere.
- Requiere una versión concreta de MLX-VLM (commit `fe418e09`) por el cambio en el orden de lectura de posiciones de imagen respecto a Glimmer 1.0.
- Las builds text-only no procesan imágenes directamente; para imagen hay que usar MLX-VLM con el add-on de visión (1,7 GB) o la build completa.
- El rendimiento de cuantización se midió en un único hardware (MacBook Pro M5 Max); no hay datos de latencia ni throughput para otros equipos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base de Meta por si difiere.
- "LayerFit" es marca registrada de NetProjects; la receta está en un repositorio de GitHub externo.

## Enlaces

- Repo Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Build 2-bit TCQ text-only: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Add-on de visión: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Catálogo de builds para Mac: https://huggingface.co/netprojects
- MLX-VLM (versión probada): https://github.com/Blaizzy/mlx-vlm (commit fe418e09cfbade5e3629ef0c4b3961571c6c8ebf)
- PR de MLX-VLM con corrección del token de inicio duplicado: PR #3026 en el repositorio de MLX-VLM (enlace incompleto en la información proporcionada)
