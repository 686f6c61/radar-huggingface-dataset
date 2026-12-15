# nenadg/crow-4b-deslop-v1

## Resumen

`crow-4b-deslop-v1` es un ajuste fino mediante LoRA del modelo base `Crownelius/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5`, una variante híbrida de Qwen3.5 con 4.000 millones de parámetros. Lo desarrolla el usuario nenadg y su objetivo es eliminar los "tics" de escritura típicos de los modelos de lenguaje (guiones largos, estructuras "no es X, es Y", listas de tres elementos, señalizaciones retóricas y similares), un fenómeno conocido en inglés como *slop*.

El modelo parte del experimento de Erik Kannike sobre Qwen3-4B, que demostró que la receta de eliminación de *slop* no depende del tamaño del modelo. Sobre esa base, nenadg generó 1.500 respuestas con un modelo profesor de 35B (MoE con 3B activos) y conservó 535 tras aplicar un detector ponderado de *slop* y una comprobación de fidelidad a la instrucción. El resultado es un modelo de 4B con licencia Apache 2.0, distribuido en GGUF Q6_K (3,5 GB) y como adaptador LoRA (130 MB), pensado para ejecutarse en hardware modesto.

Su relevancia radica en que ataca un problema concreto y medible (la calidad estilística de las respuestas largas) con un método reproducible y barato, y en que ofrece una alternativa ligera para despliegues en local sin GPU dedicada.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido derivado de Qwen3.5 (4B) |
| Parámetros totales | 4.000 millones (4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 32000` |
| Tipos de cuantización | GGUF Q6_K (3,5 GB); adaptador LoRA en safetensors (130 MB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida de Qwen3.5 en su variante de 4B parámetros. Sobre esa base se aplicó un ajuste fino LoRA con rango 16, alfa 32, tasa de aprendizaje 2e-4, 2 épocas y longitud máxima de secuencia 2.048, lo que supone 54 pasos de entrenamiento. El adaptador se fusionó posteriormente en el modelo base y se cuantizó a Q6_K para su distribución en GGUF.

Los datos de entrenamiento proceden de un modelo profesor denominado `Qwen4-35B-A3B` (MoE de 35B con 3B parámetros activos), servido en GGUF Q4_K_M sobre una RTX 4090. Se generaron 1.500 respuestas y se conservaron 535 (36%) tras dos filtros: un detector ponderado de *slop* y una comprobación de fidelidad que verificaba que la respuesta cumplía lo pedido. La innovación técnica principal no está en la arquitectura sino en el pipeline de destilación y filtrado, orientado a eliminar patrones estilísticos indeseados de forma medible.

## Capacidades

- Generación de texto en inglés con un estilo deliberadamente libre de tics de escritura (sin guiones largos, sin estructuras "no es X, es Y", sin listas de tres, sin señalizaciones retóricas).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.5.
- Capacidad de escritura larga (narrativa, diálogos, enumeraciones) con control de repeticiones mediante parámetros de muestreo.
- Soporte de *tool calling* y *function calling*: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo *thinking*, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- **Generación de contenido editorial en inglés**: el modelo está entrenado para evitar muletillas y estructuras repetitivas, lo que lo hace adecuado para redactar artículos, boletines o documentación donde el estilo "de IA" resulta indeseable. El detector de *slop* reporta 4,2 por cada 1.000 palabras frente a 29,1 del modelo base.
- **Escritura narrativa y diálogos**: con los parámetros de muestreo recomendados (`--temp 0.4 --top-p 0.9 --top-k 20 --repeat-penalty 1.1`) el modelo evita bucles de repetición en generaciones largas (0 de 16 casos en la batería de pruebas, frente a 4 de 16 del base sin penalización).
- **Despliegue en local sin GPU dedicada**: el GGUF Q6_K de 3,5 GB se ejecuta en llama.cpp con Vulkan sobre una iGPU Ryzen 680M a aproximadamente 22 tokens por segundo, lo que permite usar el modelo en portátiles o equipos de escritorio sin tarjeta gráfica.
- **Prototipado rápido de asistentes conversacionales**: al ser un modelo de 4B con licencia Apache 2.0, puede integrarse en entornos de desarrollo para probar flujos conversacionales antes de escalar a modelos mayores.
- **Filtrado y reescritura de textos generados por IA**: el modelo puede emplearse como etapa de post-procesado para reescribir respuestas de otros sistemas eliminando patrones estilísticos repetitivos.
- **Investigación sobre estilística de modelos**: el adaptador LoRA de 130 MB permite re-fusionarlo sobre otras bases o cuantizarlo de nuevo, lo que facilita experimentos comparativos sobre eliminación de *slop* en distintos modelos.
- **Generación de documentación técnica en inglés**: la combinación de contexto configurable (hasta 32.000 tokens en el ejemplo de despliegue) y ausencia de muletillas lo hace útil para manuales y guías.

## Benchmarks y rendimiento

| Evaluación | Modelo base | crow-4b-deslop-v1 |
|---|---|---|
| Slop score (por 1.000 palabras, 24 prompts A/B) | 29,1 | 4,2 (−86%) |
| Bucles en generación larga (16 prompts, sin penalización) | 4/16 | no disponible |
| Bucles en generación larga (16 prompts, `--repeat-penalty 1.1`) | no disponible | 0/16 |
| Tasa de repetición de 4-gramas (media) | no disponible | 0,018 |
| Slop score con `--repeat-penalty 1.1` | no disponible | 4,7 por 1.000 palabras |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el GGUF Q6_K ocupa 3,5 GB en disco; la VRAM necesaria para inferencia es aproximadamente esa cifra más el espacio para la caché KV, que depende del contexto configurado.
- **GPU recomendadas**: el autor lo ejecuta en una iGPU Ryzen 680M con Vulkan a ~22 tok/s. No se especifican GPU dedicadas recomendadas.
- **Consumer GPU**: cabe en cualquier GPU con 4-6 GB de VRAM o superior, y también en iGPU mediante llama.cpp con Vulkan.
- **Opciones de despliegue**: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/nenadg/crow-4b-deslop-v1:Q6_K`). vLLM y TGI no están mencionados en la información disponible.
- **Latencia y throughput**: ~22 tokens por segundo en Ryzen 680M con llama.cpp Vulkan. No se proporcionan datos para GPU dedicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| crow-4b-deslop-v1 | 4B | no disponible (ejemplo usa 32k) | Apache 2.0 | Hugging Face (GGUF + LoRA) | Slop score 4,2/1.000 palabras |
| erikkannike/qwen3-4b-deslop-v4 | 4B | no disponible | no disponible | Hugging Face | Experimento original; slop 121 → 12,5 |
| Crownelius/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5 | 4B | no disponible | no disponible | Hugging Face | Modelo base sin ajuste de *slop*; slop score 29,1 |

## Limitaciones y advertencias

- **Solo inglés**: la model card declara únicamente `en` como idioma soportado; el rendimiento en castellano no está evaluado.
- **Riesgo de bucles en generación larga**: sin `--repeat-penalty 1.1`, las generaciones extensas pueden entrar en bucles de repetición severos que no emiten token de fin de secuencia (se observó una generación de 13.705 tokens). El propio autor advierte que es un parche a nivel de muestreo y que el atractor narrativo sigue presente en los pesos.
- **Entrenamiento solo con respuestas cortas**: las 535 respuestas de entrenamiento promediaban 274 tokens, por lo que la autorregulación en formato largo nunca se reforzó. Está previsto un reentrenamiento v2 con ejemplos largos y un filtro de bucles.
- **Sesgos**: no se documentan sesgos específicos en la información disponible, pero al derivar de Qwen3.5 y de un modelo profesor, hereda los sesgos de ambos.
- **Riesgo de alucinación**: no evaluado en la información disponible.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del modelo profesor, no detalladas en la model card.
- **Penalizaciones de repetición superiores**: el autor probó `--repeat-penalty 1.2` y la rechazó porque trunca enumeraciones; las penalizaciones por frecuencia y DRY dejaron pasar algunos bucles.
- **Contexto**: la longitud de contexto nativa del modelo no está documentada; el ejemplo de despliegue usa 32.000 tokens, pero no se garantiza su calidad a esa longitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nenadg/crow-4b-deslop-v1
- Modelo base: https://huggingface.co/Crownelius/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5
- Experimento original de Erik Kannike: https://100toolkit.com/blog/deslop-model/
- Modelo de referencia de Erik Kannike: `erikkannike/qwen3-4b-deslop-v4`
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
