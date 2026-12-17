# netprojects/Inkling-2-Mini-MLX-2bit-mixed

## Resumen

Inkling-2-Mini-MLX-2bit-mixed es una cuantización en formato MLX del modelo Inkling 2 Mini de Thinking Machines, publicada por el usuario netprojects y orientada a equipos Apple Silicon con 16 GB de memoria unificada. El modelo base es un transformer de mezcla de expertos (MoE) con arquitectura "looped": 26,4 mil millones de parámetros totales, unos 3,4 mil millones activos por token, 24 capas de las cuales las doce centrales se ejecutan tres veces (48 pasadas de capa por token), entrada de texto e imagen y hasta 1 millón de tokens de contexto.

La cuantización emplea una receta de precisión mixta por capas denominada LayerFit, con cuantización afín estándar de MLX: los expertos enrutados se recuantizan desde NVFP4/MXFP8 a 2 o 3 bits según la capa, la atención va de 4 a 6 bits, los embeddings y la capa de salida a 4 bits y el codificador de visión a 2 bits. El resultado pesa 9,5 GB más 0,64 GB del borrador de decodificación especulativa DSpark incluido (`mtp.safetensors`), lo que permite cargarlo en Macs de 16 GB con margen para macOS y prompts largos.

Es relevante porque demuestra que un MoE de 26,4B con visión y contexto de 1M puede ejecutarse en hardware de consumo Apple con una pérdida de fidelidad medida y acotada: el mismo siguiente token que la implementación de referencia en el 90,2 % de las posiciones y KL media de 0,1066 frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle ("looped"), 24 capas con las 12 centrales repetidas 3 veces (48 pasadas por token) |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | ~3,4B por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | MLX affine con receta LayerFit mixta: expertos 2-3 bits (grupo 128), atención 4-6 bits (grupos 64 y 128), embeddings 4 bits (grupo 128), capa de salida 4 bits (grupo 64), codificador de visión 2 bits (grupo 128) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), más borrador especulativo `mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un MoE "looped" de Thinking Machines: 24 capas en las que las doce intermedias se ejecutan tres veces, totalizando 48 pasadas de capa por token. Tiene 26,4B de parámetros con unos 3,4B activos por token, lo que reduce el coste de inferencia frente a un denso del mismo tamaño. Incorpora codificador de visión para entrada image-text-to-text y soporta contextos de hasta 1M tokens. El borrador de decodificación especulativa DSpark (`mtp.safetensors`, 0,64 GB) viene incluido para acelerar la generación.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La cuantización de netprojects parte de los pesos liberados en NVFP4/MXFP8 y aplica LayerFit: cada grupo de capas recibe su propio número de bits y tamaño de grupo, elegidos midiendo cuánto altera cada opción la salida del modelo. La receta completa por capa está en `quant-recipe.json` del repositorio. El build se generó para el presupuesto de ~10,7 GB que un Mac de 16 GB cede a la GPU por defecto.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de hasta 1M tokens.
- Entrada de imagen (pipeline image-text-to-text) mediante codificador de visión incluido, aunque cuantizado a 2 bits.
- Razonamiento y matemáticas: el autor reporta 47/50 en GSM8K (50 preguntas) con este build.
- Soporte de tool calling / function calling con MLX-VLM 0.8.1+ estándar de PyPI.
- Decodificación especulativa mediante el borrador DSpark incluido, con el runtime opcional `inkling2-mlx` v0.2.9.
- Capacidades multilingües: no disponibles en la información.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información.

## Casos de uso

- Asistente local en Mac de 16 GB: el modelo cabe con 9,5 GB de pesos más 0,64 GB de borrador, dejando margen para macOS y prompts de varios miles de tokens; adecuado para chat conversacional privado sin conexión.
- Análisis de documentos largos: la ventana de hasta 1M tokens permite resumir o consultar contratos, informes o código extenso en una sola pasada, aunque en 16 GB conviene limitar el prompt a unos pocos miles de tokens según el autor.
- Preguntas sobre imágenes en local: el codificador de visión incluido permite describir capturas o diagramas; al estar a 2 bits, la exactitud en detalles finos (colores, formas) es menor, por lo que es apto para tareas aproximadas.
- Automatización con herramientas: el soporte de tool calling en MLX-VLM permite integrar el modelo en flujos que llaman a APIs o ejecutan funciones, por ejemplo asistentes de escritorio que consultan calendarios o ficheros.
- Generación y revisión de código en el portátil: con 3,4B parámetros activos y decodificación especulativa, es viable para autocompletado y explicación de fragmentos en editores locales.
- Prototipado de agentes multi-paso: la combinación de contexto largo, tool calling y ejecución local permite probar bucles de razonamiento con herramientas sin coste de API ni envío de datos a terceros.
- Evaluación de cuantizaciones: el repositorio publica métricas de fidelidad (porcentaje de mismo siguiente token, KL, GSM8K) frente a la implementación de referencia, útil para comparar recetas de cuantización en Apple Silicon.

## Benchmarks y rendimiento

Datos publicados por el autor para este build y los demás de la familia LayerFit:

| Build | Tamano | Mismo siguiente token que el codigo de Thinking Machines | KL vs su codigo | GSM8K (50 preguntas) | Memoria pico, prompt de 8K tokens |
|---|---|---|---|---|---|
| 4/8-bit | 19,5 GB + 0,64 GB | 98,4 % | 0,0018 | 47/50 | 27,8 GB |
| 3-bit | 14,1 GB + 0,64 GB | 95,9 % | 0,0157 | 48/50 | 21,4 GB |
| 2,5-bit | 10,8 GB + 0,64 GB | 91,0 % | 0,0656 | 46/50 | 18,25 GB |
| 2-bit (este build) | 9,5 GB + 0,64 GB | 90,2 % | 0,1066 | 47/50 | 17,05 GB |
| 4-bit | 16,5 GB + 0,64 GB | 98,6 % | 0,0023 | 48/50 | 23,6 GB |

Además, el autor reporta que las respuestas greedy de este build coinciden con las de la implementación de referencia durante los primeros 6, 10 y 5 de 24 tokens (frente a 6, 14 y 24 del build de 2,5 bits). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 9,5 GB de pesos más 0,64 GB de borrador; memoria pico de 17,05 GB con un prompt de 8K tokens según el autor, por lo que en 16 GB exige cerrar aplicaciones y limitar el prompt a unos pocos miles de tokens.
- GPU recomendadas: Apple Silicon con 16 GB o más; el autor indica que con 24 GB conviene el build de 2,5 bits, con 32 GB el de 3 bits y con 64 GB o más el de 4/8 bits.
- En GPU consumer NVIDIA: no disponible; el formato MLX está orientado a Apple Silicon.
- Ajuste en 16 GB: sí, con la configuración de "stretch" indicada por el autor (`sudo sysctl iogpu.wired_limit_mb=12800`, que persiste hasta reiniciar).
- Opciones de despliegue: MLX-VLM 0.8.1+ desde PyPI, runtime opcional `inkling2-mlx` v0.2.9, LM Studio (etiqueta `lm-studio` en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-2bit-mixed (este) | 26,4B totales, ~3,4B activos | 1M | Apache-2.0 | MLX, Apple Silicon 16 GB | 9,5 GB + 0,64 GB; 90,2 % de mismo siguiente token, KL 0,1066 |
| Inkling-2-Mini-LayerFit-MLX-2.5bit | 26,4B totales, ~3,4B activos | 1M | Apache-2.0 | MLX, Apple Silicon 24 GB | 10,8 GB + 0,64 GB; 91,0 % de mismo siguiente token, KL 0,0656 |
| Inkling-2-Mini-LayerFit-MLX-4bit | 26,4B totales, ~3,4B activos | 1M | Apache-2.0 | MLX, Apple Silicon 32-48 GB | 16,5 GB + 0,64 GB; 98,6 % de mismo siguiente token, KL 0,0023 |
| thinkingmachines/Inkling-2-Mini (original) | 26,4B totales, ~3,4B activos | 1M | No disponible en la información | Pesos originales NVFP4/MXFP8 | Implementación de referencia en Transformers |

No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits degrada la fidelidad: KL media de 0,1066 frente al original y coincidencia del siguiente token del 90,2 %, con divergencia en respuestas greedy a partir de unos 5-10 tokens en algunos casos.
- El codificador de visión está a 2 bits, por lo que las respuestas sobre imágenes son menos exactas; el autor reporta que el modelo acertó colores y posiciones pero llamó "óvalo" a un círculo.
- En Mac de 16 GB la memoria pico con prompt de 8K tokens (17,05 GB) supera la memoria del equipo, por lo que hay que cerrar aplicaciones y acortar prompts.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información proporcionada, pero aplican los habituales en modelos generativos.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de la licencia (atribución, inclusión del aviso).
- Los datos de GSM8K (50 preguntas) son una muestra pequeña y no constituyen una evaluación exhaustiva.
- El recuento de parámetros del repositorio no está verificado según la propia ficha de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-2bit-mixed
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Runtime opcional inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Build de 2,5 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build de 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-4bit
- Build de 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Colección de builds para Mac: https://huggingface.co/netprojects
