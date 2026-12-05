# occ-ai/Qwen3.5-4B-Unloop-GGUF

## Resumen

Qwen3.5-4B-Unloop-GGUF es la versión cuantizada en formato GGUF del fine-tune occ-ai/Qwen3.5-4B-Unloop, desarrollado por OCC AI (Optimal Cognitive Core) a partir del modelo base Qwen3.5-4B de Alibaba Qwen. El objetivo del fine-tune es eliminar los bucles de razonamiento y el pensamiento ineficiente característicos de los modelos de la familia Qwen3.5, de modo que el modelo pueda generar cadenas de razonamiento largas sin repetirse ni degradarse. Esta versión GGUF está pensada para su uso en llama.cpp, Ollama, LM Studio y otros runtimes compatibles.

El modelo cuenta con 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) y mantiene la capacidad multimodal imagen-texto del modelo base, ya que el repositorio incluye un proyector de visión (`mmproj`) separado que debe cargarse junto al modelo para procesar imágenes. La licencia es Apache 2.0, tanto para este fine-tune como para el modelo base Qwen3.5-4B, lo que facilita su uso comercial.

La relevancia actual del modelo radica en su enfoque "anti-loop": según la model card, a diferencia del modelo base, Unloop no requiere penalización de presencia ni de repetición para evitar bucles, lo que simplifica la configuración de inferencia. El repositorio incluye múltiples cuantizaciones (Q4_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16 y BF16) y suma 2.189 descargas y 7 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto), fine-tune de Qwen3.5-4B; detalles de arquitectura interna no disponibles |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de uso emplean `-c 40960` y se recomiendan salidas de hasta 32.768 tokens (81.920 para matematicas y codigo de nivel competicion) |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16, BF16 (mas proyector de vision F16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat embebida en cada GGUF |

## Arquitectura y entrenamiento

La model card de esta versión GGUF no detalla la arquitectura interna del modelo, más allá de indicar que es un fine-tune de Qwen3.5-4B y que conserva la capacidad multimodal imagen-texto (pipeline `image-text-to-text`). El modelo base Qwen3.5-4B es un transformer de aproximadamente 4,3 mil millones de parámetros; los detalles sobre atención, capas y composición del dataset de preentrenamiento no se especifican en la información disponible.

El entrenamiento del fine-tune Unloop se describe de forma genérica como orientado a "eliminar bucles y razonamiento ineficiente". La model card remite a la ficha del modelo base occ-ai/Qwen3.5-4B-Unloop para conocer el enfoque de entrenamiento, las mediciones de bucles y los benchmarks, pero esos datos no están incluidos en la información proporcionada. Tampoco se detalla si se emplearon técnicas de RLHF, DPO u otras. Todas las cuantizaciones GGUF se derivan del archivo BF16, que a su vez es una conversión sin pérdida de los pesos publicados.

## Capacidades

- Generación de texto y razonamiento con cadenas de pensamiento largas, optimizadas para evitar bucles y repeticiones.
- Razonamiento matemático y de código de nivel competición, con salidas recomendadas de hasta 81.920 tokens en esos dominios.
- Procesamiento de imágenes junto con texto (image-text-to-text), mediante el proyector de visión `mmproj` en formato F16.
- Conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`), lo que permite integrarlo en servidores con API compatible con OpenAI mediante `llama-server`.
- Modo de pensamiento eficiente ("efficient-thinking"), orientado a reducir el coste de razonamiento sin penalizaciones de repetición.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Razonamiento matemático y resolución de problemas: el modelo permite salidas de hasta 81.920 tokens en matemáticas de nivel competición, lo que lo hace adecuado para problemas que requieren cadenas de demostración largas sin riesgo de bucles.
- Generación y revisión de código: con la misma ventana de salida extendida, puede abordar tareas de programación que exigen razonamiento prolongado y verificación de pasos intermedios.
- Asistente conversacional local: gracias a su tamaño de ~4,3B y a las cuantizaciones Q4_K_M (2,78 GB) y Q8_0 (4,61 GB), puede desplegarse en equipos de consumo mediante Ollama o llama.cpp para atención al usuario en local.
- Análisis de imágenes con descripción textual: usando `llama-mtmd-cli` con el proyector `mmproj`, se pueden enviar imágenes junto a una pregunta para obtener descripciones, extracción de información o respuestas contextualizadas.
- Despliegue en servidor compatible con OpenAI: `llama-server` con `--jinja` expone una API compatible con OpenAI, lo que permite integrar el modelo en aplicaciones existentes que ya consumen ese formato.
- Prototipado y experimentación en investigación: al ser un fine-tune anti-loop con licencia Apache 2.0, sirve para estudiar el comportamiento de razonamiento sin penalizaciones de repetición en entornos controlados.
- Inferencia en entornos con recursos limitados: la cuantización Q4_0 (2,61 GB) es la más pequeña y permite ejecutar el modelo en hardware modesto manteniendo la funcionalidad básica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha de occ-ai/Qwen3.5-4B-Unloop para consultar las mediciones de bucles y benchmarks, pero esos datos no forman parte de la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB con Q4_0, 2,8 GB con Q4_K_M, 3,2 GB con Q5_K_M, 3,6 GB con Q6_K, 4,6 GB con Q8_0 y 8,7 GB con F16/BF16, a los que hay que sumar 0,67 GB del proyector de visión si se procesan imágenes.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, el modelo cabe en GPUs de consumo con al menos 4-6 GB de VRAM en cuantizaciones de 4-5 bits, y en GPUs de datacenter (A100, H100) sin problema, aunque no se aportan recomendaciones oficiales.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_0, Q4_K_M, Q5_K_M y Q6_K para GPUs con 4-6 GB o más; Q8_0 requiere alrededor de 5-6 GB y F16/BF16 unos 9-10 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-mtmd-cli`), Ollama (`ollama run hf.co/occ-ai/Qwen3.5-4B-Unloop-GGUF:Q4_K_M`), LM Studio y otros runtimes compatibles con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Unloop-GGUF (este) | ~4,3B | no disponible | Apache 2.0 | GGUF | Fine-tune anti-loop, multimodal |
| Qwen3.5-4B (base) | ~4,3B | no disponible | Apache 2.0 | safetensors y otros | Modelo original de Qwen; requiere penalización de repetición según la model card |
| Qwen3.5-2B-Unloop-GGUF | ~2B (no confirmado) | no disponible | Apache 2.0 | GGUF | Variante menor de la misma familia |
| Qwen3.5-9B-Unloop-GGUF | ~9B (no confirmado) | no disponible | Apache 2.0 | GGUF | Variante mayor de la misma familia |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente en dominios especializados.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica en la model card; los idiomas soportados tampoco están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-4B y la ficha de occ-ai/Qwen3.5-4B-Unloop para conocer los cambios realizados.
- Configuración de inferencia: se recomienda `temperature 0.6`, `top_p 0.95`, `top_k 20` y `presence_penalty 0`; usar penalizaciones de repetición no es necesario y podría alterar el comportamiento previsto.
- Para entrada de imágenes es obligatorio cargar el proyector `mmproj-Qwen3.5-4B-Unloop-F16.gguf` además del archivo del modelo.
- La model card no documenta benchmarks, por lo que no se puede verificar cuantitativamente la mejora anti-loop frente al modelo base sin consultar la ficha del modelo no cuantizado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/occ-ai/Qwen3.5-4B-Unloop-GGUF
- Modelo base (fine-tune): https://huggingface.co/occ-ai/Qwen3.5-4B-Unloop
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Colección Qwen3.5-Unloop: https://huggingface.co/collections/occ-ai/qwen35-unloop
- Qwen3.5-0.8B-Unloop: https://huggingface.co/occ-ai/Qwen3.5-0.8B-Unloop
- Qwen3.5-0.8B-Unloop GGUF: https://huggingface.co/occ-ai/Qwen3.5-0.8B-Unloop-GGUF
- Qwen3.5-2B-Unloop: https://huggingface.co/occ-ai/Qwen3.5-2B-Unloop
- Qwen3.5-2B-Unloop GGUF: https://huggingface.co/occ-ai/Qwen3.5-2B-Unloop-GGUF
- Qwen3.5-9B-Unloop: https://huggingface.co/occ-ai/Qwen3.5-9B-Unloop
- Qwen3.5-9B-Unloop GGUF: https://huggingface.co/occ-ai/Qwen3.5-9B-Unloop-GGUF
- GitHub de OCC: https://github.com/optimal-cognitive-core
- Checksums SHA256: https://huggingface.co/occ-ai/Qwen3.5-4B-Unloop-GGUF/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/occ-ai/Qwen3.5-4B-Unloop-GGUF/blob/main/LICENSE
