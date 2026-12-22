# wiltodelta/raiw-text-rewriter-4b

## Resumen

raiw-text-rewriter-4b es un modelo de reescritura de texto orientado a la transferencia de estilo factual, desarrollado por wiltodelta como un fine-tuning del modelo base google/gemma-4-E4B-it. Su proposito es reescribir textos generados por IA para que suenen mas naturales y humanos sin alterar los hechos, cifras ni el significado original, una tarea conocida como humanizacion de texto o eliminacion de marcas de agua de IA.

El modelo se presenta como una solucion compacta (etiquetada como 4B, aunque los metadatos del Hub indican 7.941.100.874 parametros totales) pensada para entornos con memoria limitada, con builds cuantizados en MLX (4-bit, 3,94 GiB) y GGUF (Q4_K_M de 4,94 GiB y Q8_0 de 7,43 GiB). Soporta nueve idiomas (ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano) y se distribuye bajo licencia Apache-2.0.

Su relevancia actual radica en que aborda un problema creciente: la deteccion de texto generado por IA y la necesidad de producir contenido que mantenga la fidelidad factual mientras reduce los patrones estilisticos reconocibles como artificiales. El modelo incluye un checkpoint entrenado con DPO (Direct Preference Optimization) y se acompana de un benchmark propio y una demo interactiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B) |
| Parametros totales | 7.941.100.874 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (original), MLX 4-bit, GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, MLX, GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo de la familia Gemma 4 con arquitectura transformer y capacidad multimodal (etiquetado como image-text-to-text en los tags del Hub). Sobre esta base se ha realizado un fine-tuning especifico para reescritura de texto y transferencia de estilo factual, seguido de un ajuste con DPO (Direct Preference Optimization), segun indica el checkpoint gemma4-e4b-v11-2-dpo.

El entrenamiento se apoya en el dataset wiltodelta/ai-text-humanizer-bench, un conjunto orientado a evaluar la humanizacion de texto generado por IA. La model card menciona evaluaciones en modo API con "RAIW guards" (guardas de fidelidad factual) y un modo de "fact-masked" que verifica que las cifras y hechos se preserven tras la reescritura. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni detalles de la innovacion tecnica del ajuste.

## Capacidades

- Generacion de texto y reescritura con transferencia de estilo factual.
- Humanizacion de texto generado por IA (eliminacion de marcas de agua estilisticas).
- Preservacion de hechos, cifras y listas durante la reescritura (verificado con guardas RAIW).
- Soporte multilingue en nueve idiomas: en, ru, de, fr, es, pt, zh, ja, ko.
- Capacidad multimodal de entrada (image-text-to-text) heredada del modelo base Gemma 4.
- Modo conversacional (pipeline text-generation, tag conversational).
- Compatibilidad con endpoints del Hub.
- Soporte de despliegue via Transformers, MLX (Apple Silicon), GGUF y Ollama.
- Integracion con la CLI remove-ai-watermarks para flujos de reescritura automatizados.

## Casos de uso

- Humanizacion de articulos y posts de blog: el modelo reescribe borradores generados por IA manteniendo cifras y hechos intactos, util para editores que quieren reducir los patrones estilisticos reconocibles como artificiales sin revisar manualmente cada dato.
- Reescritura de documentacion tecnica: en pipelines de documentacion donde el texto se genera automaticamente, el modelo puede aplicar un estilo mas natural preservando listas y valores exactos (verificado con la metrica list_preserved al 100% en el benchmark del autor).
- Preparacion de contenido para publicacion en multiples idiomas: gracias a sus nueve idiomas, un mismo flujo de reescritura puede aplicarse a textos en espanol, frances, aleman, etc., manteniendo coherencia estilistica.
- Integracion en pipelines editoriales automatizados: mediante la CLI remove-ai-watermarks, el modelo puede ejecutarse como paso de post-procesado en un CMS o flujo de publicacion, con opciones de backend MLX para Mac o Transformers para servidores.
- Prototipado en equipos con hardware limitado: con builds MLX 4-bit (3,94 GiB) y GGUF Q4_K_M (4,94 GiB), es viable ejecutar la reescritura en un Mac de 8 GB o en GPUs de consumo, lo que facilita pruebas locales sin infraestructura dedicada.
- Evaluacion comparativa de humanizacion: el modelo se acompana de un leaderboard interactivo (wiltodelta/ai-text-humanizer-leaderboard) que permite comparar resultados frente a otros modelos en la tarea de humanizacion de texto.

## Benchmarks y rendimiento

El autor publica resultados de evaluacion en la model card (1-shot, 9 idiomas):

| Metrica | Resultado |
|---|---|
| H2H multilingue (28 textos, NLI bidireccional mDeBERTa-v3) | 0,910 |
| NLI no-ingles | 0,998 |
| Cifras exactas en posts/blogs largos en ingles | 9/12 (75%) |
| Probabilidad media de IA (Desklib) | 0,077 |
| doc_fact_ok (modo API fact-masked, 18 documentos) | 18/18 (100%) |
| num_exact (modo API fact-masked) | 18/18 (100%) |
| list_preserved (modo API fact-masked) | 18/18 (100%) |
| Rechazos completos | 0 |
| Fallos de hechos candidatos | 7 (3x menos que v7 con 21) |
| Spans sin reescribir | 25,0% |
| NLI (modo API fact-masked) | 0,969 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,94 GiB con MLX 4-bit; 4,94 GiB con GGUF Q4_K_M; 7,43 GiB con GGUF Q8_0; el checkpoint bf16 original ocupa 24,3 GB en el repositorio (pesos completos).
- GPU recomendadas: no se especifican modelos concretos; el autor menciona un Mac de 8 GB como objetivo minimo para el build MLX 4-bit.
- Cabe en GPU de consumo: si, en configuraciones cuantizadas (4-bit MLX o GGUF Q4_K_M) cabe en equipos con 8 GB de memoria unificada o VRAM.
- Opciones de despliegue: Transformers (bf16), MLX (Apple Silicon), GGUF via llama.cpp/Ollama (Modelfile incluido), CLI remove-ai-watermarks.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raiw-text-rewriter-4b | 7.941.100.874 (metadatos Hub) | no disponible | Reescritura/humanizacion de texto | Apache-2.0 | Hugging Face, Ollama, MLX, GGUF |
| raiw-text-rewriter-12b | no disponible | no disponible | Reescritura/humanizacion (version flagship) | no disponible | Hugging Face, Ollama |
| google/gemma-4-E4B-it | no disponible | no disponible | Modelo base multimodal | no disponible | Hugging Face |

El modelo se posiciona como la variante compacta de la familia raiw-text-rewriter, frente a la version 12B del mismo autor. No se dispone de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion y alteracion de hechos: la propia model card advierte que "cualquiera de los modelos puede cometer errores" y que un cambio de significado puede ocurrir aunque las cifras coincidan; se recomienda verificar la fidelidad factual tras la reescritura.
- El modelo puede dejar spans sin reescribir (25,0% en el benchmark del autor), lo que implica que parte del texto original permanece intacto.
- No se dispone de informacion sobre sesgos conocidos, longitud de contexto maxima ni detalles de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (Gemma 4) puede tener sus propias condiciones que conviene revisar.
- El uso orientado a "eliminacion de marcas de agua de IA" puede entrar en conflicto con politicas de plataformas o requisitos de transparencia sobre contenido generado por IA; conviene evaluar implicaciones eticas y legales antes de usarlo en produccion.
- Los metadatos del Hub indican 7.941.100.874 parametros, lo que no coincide con la denominacion "4B" del nombre del modelo; conviene verificar el tamano real antes de planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Build MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Build GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Version 12B: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Ollama: https://ollama.com/wiltodelta/ai-text-humanizer
- Leaderboard interactivo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer-leaderboard
- Demo: https://huggingface.co/spaces/wiltodelta/ai-text-humanizer
- Dataset: wiltodelta/ai-text-humanizer-bench
- Modelo base: google/gemma-4-E4B-it
