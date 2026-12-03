# netprojects/Qwen-Concept-27B-LayerFit-MLX-4bit

## Resumen

Qwen-Concept-27B-LayerFit-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo ConceptCountry/qwen-concept-27b, un derivado de Qwen3.8-27B editado a nivel de pesos por Concept Country. La publica netprojects (Paris Michalas, NetProjects), que no está afiliada al editor original, y su objetivo es hacer viable un modelo multimodal de 28.206.101.232 parámetros en Macs de 32 GB de memoria unificada, con un peso en disco de 16,5 GB.

La innovación diferencial es LayerFit, una búsqueda de precisión mixta por capa: en lugar de asignar el mismo número de bits a todas las capas, mide la degradación de cada bloque (MLP, atención, atención lineal, embeddings y cabeza de salida) y reparte el presupuesto de bits donde más ayuda. Según la model card, con el mismo tamaño que un 4-bit estándar eleva la coincidencia top-1 con bf16 del 92,6 % al 93,9 % y reduce el error KL de 0,0354 a 0,0224 (un 37 % menos).

El modelo conserva la torre de visión en bf16 y empaqueta la cabeza de predicción multi-token (MTP) de Qwen3.8-27B en 8 bits para acelerar la decodificación. Se carga con mlx-lm, mlx-vlm y LM Studio sin modificaciones, y la licencia es Apache-2.0. Es relevante para quien quiera ejecutar un modelo de razonamiento multimodal con capacidades de tool calling en hardware Apple Silicon de gama alta, sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen3_5, tag del repo), con atención lineal y torre de visión; pesos en MLX con precisión mixta por capa |
| Parametros totales | 28.206.101.232 (28,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits LayerFit (esta build); la familia incluye 2, 2.5, 3, 6 y 8 bits |
| Idiomas soportados | no disponible (la model card menciona pasajes de evaluación en inglés, otras lenguas, código, tool calls y matemáticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX; repo de 16,5 GB |

## Arquitectura y entrenamiento

El modelo base es ConceptCountry/qwen-concept-27b, descrito en la model card como un Qwen3.8-27B con edición de pesos ("weight-edited") que razona con menos tokens. La arquitectura, según las etiquetas del repositorio, corresponde a la familia qwen3_5 e incluye bloques de atención lineal además de atención estándar, una torre de visión y una cabeza de predicción multi-token (MTP). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El trabajo de netprojects es exclusivamente de cuantización. LayerFit realiza una búsqueda por capa que asigna distinto número de bits a cada bloque según su sensibilidad medida, con una receta documentada en el archivo `layerfit-recipe.json` y validada contra una build bf16 del modelo base. La torre de visión se mantiene en bf16 y la cabeza MTP se cuantiza a 8 bits, lo que permite decodificación especulativa mediante `--draft-kind mtp` en mlx-vlm. La evaluación de la receta se hizo solo con pesos de lenguaje, comparando coincidencia top-1 y divergencia KL frente a bf16.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento ("thinking"), con etiquetas think; la model card indica que el modelo base está ajustado para razonar con menos tokens.
- Entrada de imagen y texto (pipeline image-text-to-text): descripción y análisis de imágenes mediante mlx-vlm.
- Generación de código: la build supera una prueba de codificación 3/3 según la model card.
- Matemáticas: 47/50 en GSM8K-50 con el modo de pensamiento desactivado.
- Tool calling / function calling: la prueba de tool call se marca como superada.
- Decodificación especulativa mediante la cabeza MTP incluida en 8 bits.
- Capacidades multilingües: la evaluación de la receta incluye pasajes en varias lenguas, aunque no se publica una lista de idiomas soportados.

## Casos de uso

- Asistente local multimodal en Mac: cargar el modelo con mlx-vlm para describir y razonar sobre capturas de pantalla, diagramas o fotografías sin enviar datos a la nube, aprovechando que cabe en 32 GB de memoria unificada.
- Automatización de tareas con herramientas: usar el soporte de tool calling para que el modelo invoque funciones en flujos de trabajo locales (consulta de ficheros, APIs internas, cálculos) en un pipeline de agentes de un solo paso o varios.
- Generación de código en estaciones de trabajo Apple: integrar mlx-lm en scripts o en LM Studio para autocompletar y revisar código en un entorno de desarrollo local, con la ventaja de la decodificación MTP para reducir latencia.
- Razonamiento matemático asistido: resolver problemas de aritmética y álgebra con el modo de pensamiento desactivado para respuestas rápidas, o activado cuando se requiera una cadena de razonamiento más larga.
- Procesamiento de documentos con imágenes: extraer y razonar sobre contenido de PDFs escaneados o figuras combinando la torre de visión con texto, en un flujo por lotes ejecutado en local.
- Prototipado e investigación en cuantización: servir como referencia práctica para estudiar el efecto de la precisión mixta por capa, comparando esta build con las variantes de 2, 3, 6 y 8 bits del mismo autor sobre el mismo modelo base.
- Evaluación de modelos sin GPU dedicada: permitir a investigadores probar un modelo de 28 B con visión y tool calling en hardware de consumo Apple, algo inviable con cuantizaciones estándar de mayor tamaño.

## Benchmarks y rendimiento

Resultados publicados en la model card de esta build (no son benchmarks completos del modelo base):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 47/50 |
| Codificación | 3/3 |
| Tool call | pass |
| Thinking | 2/2 |
| Entrada de imagen | pass |

Comparación de la cuantización LayerFit frente a 4-bit estándar, medida por el autor contra su build bf16 (solo pesos de lenguaje):

| Métrica | 4-bit estándar | LayerFit 4-bit |
|---|---|---|
| Coincidencia top-1 con bf16 | 92,6 % | 93,9 % |
| Error KL | 0,0354 | 0,0224 (37 % menor) |

Para los resultados de benchmarks del editor original, la model card remite a la ficha de ConceptCountry/qwen-concept-27b, no incluida en la información disponible.

## Requisitos de hardware

- Memoria: 16,5 GB en disco; pensado para Macs con 32 GB de memoria unificada, dejando margen para macOS y prompts largos (la descarga es como máximo ~60 % de la memoria).
- Hardware: exclusivamente Apple Silicon (mlx); no hay builds para CUDA en este repositorio.
- Variantes por máquina según el autor: 2 bits (9,1 GB, solo texto) y 2.5 bits (11,5 GB) para 16 GB; 3 bits (13,1 GB) para 24 GB; 4 bits (16,5 GB) para 32 GB; 6 y 8 bits para 48 GB o más.
- Ajuste de memoria opcional: `sudo sysctl iogpu.wired_limit_mb=12800` para permitir que la GPU use más memoria (se pierde al reiniciar).
- Despliegue: mlx-vlm (imagen y texto), mlx-lm (texto) y LM Studio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no cargan pesos MLX.
- Latencia y throughput: no disponibles; la cabeza MTP en 8 bits está pensada para acelerar la decodificación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-Concept-27B-LayerFit-MLX-4bit | 28,2 B | no disponible | MLX, Apple Silicon | Apache-2.0 | Esta build; 16,5 GB; visión en bf16; MTP 8 bits |
| Qwen-Concept-27B-MLX-6bit / 8bit (netprojects) | 28,2 B | no disponible | MLX, Apple Silicon | Apache-2.0 | Mismo modelo base; 6 y 8 bits para 48 GB o más; LayerFit aporta poco por encima de 6 bits según el autor |
| Qwen-Concept-27B-LayerFit-MLX-3bit (netprojects) | 28,2 B | no disponible | MLX, Apple Silicon | Apache-2.0 | 13,1 GB, para Macs de 24 GB; menor fidelidad que la build de 4 bits |
| ConceptCountry/qwen-concept-27b (base) | 27 B (según nombre) | no disponible | safetensors (bf16) | Apache-2.0 | Modelo original sin cuantizar; requiere mucha más memoria; referencia de calidad |

No se dispone de datos para comparar con modelos de otros editores (por ejemplo, cuantizaciones GGUF del mismo Qwen3.8-27B), por lo que esa comparación se indica como no disponible.

## Limitaciones y advertencias

- Solo Apple Silicon: los pesos MLX no se cargan en CUDA ni en CPU x86 con las herramientas habituales; requiere mlx-lm, mlx-vlm o LM Studio.
- La cuantización a 4 bits introduce degradación: el propio autor mide un 6,1 % de desacuerdo top-1 con bf16, y el error KL, aunque menor que en 4-bit estándar, no es cero.
- Los benchmarks de la model card son pruebas reducidas (GSM8K-50, 3 pruebas de código, 2 de thinking) y no sustituyen a evaluaciones completas.
- El modelo base es una edición de pesos de Qwen3.8-27B realizada por un tercero (Concept Country); no hay información disponible sobre sesgos, datos de entrenamiento ni alineación de ese proceso.
- Riesgo de alucinación inherente a los modelos generativos, sin datos específicos publicados para este modelo.
- Idiomas soportados no documentados; la evaluación multilingüe se limita a pasajes de prueba sin lista de lenguas.
- Longitud de contexto no disponible, lo que impide planificar cargas con prompts muy largos; el autor advierte que en configuraciones ajustadas conviene limitar los prompts a unos pocos miles de tokens.
- Licencia Apache-2.0 permite uso comercial, pero el autor incluye un aviso NOTICE y no está afiliado al editor original; conviene revisar ambos ficheros antes de redistribuir.
- LayerFit es una marca registrada de NetProjects; la receta concreta está en `layerfit-recipe.json` y su reutilización puede estar sujeta a condiciones adicionales no detalladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Variante 2 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-2bit
- Variante 2.5 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-2.5bit
- Variante 3 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-3bit
- Variante 6 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-6bit
- Variante 8 bits: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-8bit
- Colección de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
