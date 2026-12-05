# occ-ai/Qwen3.5-2B-Unloop-GGUF

## Resumen

Qwen3.5-2B-Unloop-GGUF es la versión cuantizada en formato GGUF de Qwen3.5-2B-Unloop, un ajuste fino (fine-tune) desarrollado por OCC AI sobre el modelo base Qwen3.5-2B de Alibaba Qwen. El objetivo declarado del ajuste es eliminar los bucles de razonamiento y la ineficiencia en la generación de cadenas de pensamiento (thinking), un problema habitual en modelos pequeños con modo de razonamiento extendido. El modelo conserva la naturaleza multimodal del base (pipeline image-text-to-text) y está empaquetado para su uso en llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF.

El modelo cuenta con 1.942.653.248 parámetros (~1,94B, etiquetado comercialmente como "2B") y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio GGUF incluye ocho archivos de cuantización distintos, desde Q4_0 (1,24 GB) hasta BF16 (3,90 GB), además de un proyector de visión (mmproj) en F16 de 0,67 GB necesario para el procesamiento de imágenes.

Su relevancia actual radica en dos factores: por un lado, ofrece capacidades multimodales (texto e imagen) en un tamaño que cabe holgadamente en GPUs de consumo; por otro, aborda un problema específico de los modelos con razonamiento extendido (los bucles repetitivos en el pensamiento) sin necesidad de aplicar penalizaciones de presencia o repetición, lo que simplifica la configuración de inferencia. Forma parte de la familia Unloop de OCC AI, que cubre los tamaños 0,8B, 2B, 4B y 9B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-2B; detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 1.942.653.248 (~1,94B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en el ejemplo de llama-server; salidas recomendadas de hasta 32.768 tokens (81.920 para matemáticas y código de nivel competición) |
| Tipos de cuantización | Q4_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16, BF16; proyector de visión F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible indica que Qwen3.5-2B-Unloop es un fine-tune de Qwen3.5-2B, un modelo multimodal de la familia Qwen3.5 que acepta entradas de texto e imagen (pipeline image-text-to-text). El ajuste se centra en la eliminación de bucles y la eficiencia del razonamiento: según la model card, el modelo ha sido entrenado para no necesitar penalizaciones de presencia ni de repetición para evitar repeticiones patológicas, a diferencia del modelo base. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

El repositorio GGUF incluye un proyector de visión independiente (`mmproj-Qwen3.5-2B-Unloop-F16.gguf`, 0,67 GB) que debe cargarse junto al modelo para habilitar la entrada de imágenes. Todas las cuantizaciones derivan del archivo BF16, que a su vez es una conversión sin pérdida de los pesos publicados. La plantilla de chat está embebida en cada archivo GGUF. No se detallan innovaciones arquitectónicas adicionales (decodificación especulativa, atención lineal, SSM) en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking) activable mediante `enable_thinking` en la plantilla de chat.
- Procesamiento de imágenes junto a texto (image-text-to-text) mediante el proyector de visión mmproj.
- Razonamiento matemático y de código de nivel competición, con soporte para salidas de hasta 81.920 tokens en estos dominios.
- Generación sin bucles: el modelo está ajustado para evitar repeticiones en cadenas de razonamiento sin necesidad de penalización de presencia o repetición.
- Conversación multi-turno con contexto de hasta 40.960 tokens.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático asistido: el modelo admite salidas de hasta 81.920 tokens en problemas de matemáticas de nivel competición, lo que permite cadenas de razonamiento largas sin degradación por bucles, adecuado para tutoría o verificación de demostraciones.
- Generación y revisión de código: con el mismo presupuesto extendido de tokens, puede abordar tareas de programación complejas y explicar el razonamiento paso a paso sin entrar en repeticiones.
- Descripción y análisis de imágenes en local: cargando el mmproj junto al modelo, se pueden procesar capturas, diagramas o fotos y generar descripciones o respuestas en un equipo de consumo, sin depender de servicios en la nube.
- Asistentes conversacionales de contexto largo: con 40.960 tokens de ventana, puede mantener conversaciones multi-turno con documentos extensos adjuntos, útil para atención al cliente o soporte técnico.
- Despliegue en dispositivos con recursos limitados: la cuantización Q4_K_M (1,31 GB) permite ejecutar el modelo en portátiles y mini-PC sin GPU dedicada mediante llama.cpp u Ollama, habilitando prototipos de IA generativa local.
- Procesamiento por lotes de documentos con imágenes: pipelines que combinen OCR o extracción de información de facturas, formularios o capturas pueden usar el modelo vía API compatible con OpenAI de llama-server.
- Evaluación de modelos de razonamiento: el ajuste anti-bucle lo hace útil como referencia para comparar la estabilidad de cadenas de pensamiento frente al base Qwen3.5-2B en tareas de razonamiento largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la ficha del modelo base (`occ-ai/Qwen3.5-2B-Unloop`) para consultar las mediciones de bucles y benchmarks, pero esos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q4_0 ~1,24 GB; Q4_K_M ~1,31 GB; Q5_K_M ~1,45 GB; Q6_K ~1,61 GB; Q8_0 ~2,08 GB; F16/BF16 ~3,90 GB. Para entrada de imagen, añadir ~0,67 GB del proyector mmproj.
- El contexto de 40.960 tokens incrementa el consumo de memoria KV; en configuraciones de contexto largo se recomienda GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090) para cuantizaciones Q4-Q8; A100/H100 no son necesarias para este tamaño, aunque pueden usarse para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, holgadamente en todas las cuantizaciones; también puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-mtmd-cli`), Ollama (`ollama run hf.co/occ-ai/Qwen3.5-2B-Unloop-GGUF:Q4_K_M`), LM Studio y otros runtimes compatibles con GGUF. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Configuración recomendada de muestreo: `temperature 0.6`, `top_p 0.95`, `top_k 20`, `presence_penalty 0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Unloop-GGUF (este) | ~1,94B | 40.960 tokens (ejemplo) | Texto + imagen | Apache 2.0 | GGUF en HF |
| Qwen3.5-2B (base) | ~1,94B | No disponible | Texto + imagen | Apache 2.0 | HF |
| Qwen3.5-0.8B-Unloop | ~0,8B | No disponible | No disponible | Apache 2.0 | HF + GGUF |
| Qwen3.5-4B-Unloop | ~4B | No disponible | No disponible | Apache 2.0 | HF + GGUF |

La comparación con alternativas de otros fabricantes (Llama, Gemma, Phi en tamaño ~2B) no está disponible en la información proporcionada. Dentro de la propia familia Unloop, el 2B ocupa el punto intermedio entre el 0,8B (más ligero) y el 4B/9B (mayor capacidad), todos con licencia Apache 2.0 y versiones GGUF.

## Limitaciones y advertencias

- Al tratarse de un fine-tune de un modelo de ~1,94B, su capacidad de razonamiento y conocimiento factual es limitada en comparación con modelos de mayor tamaño; puede producir alucinaciones en dominios especializados.
- No se dispone de información sobre los sesgos del modelo ni sobre la composición del dataset de ajuste, por lo que no se pueden evaluar sesgos específicos.
- Los idiomas soportados no están documentados; se desconoce el rendimiento en castellano y en idiomas distintos del inglés o chino.
- Aunque el ajuste reduce los bucles, no los elimina por completo en todos los escenarios; conviene monitorizar la longitud de las salidas en producción.
- El uso de imagen requiere cargar el proyector mmproj además del archivo del modelo; olvidarlo deshabilita la entrada visual.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la ficha del modelo base para conocer los cambios exactos introducidos por el ajuste.
- No se han publicado benchmarks en la información disponible, por lo que las afirmaciones de mejora anti-bucle no pueden verificarse de forma independiente con los datos aportados.
- El repositorio ocupa 16,1 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario para evitar consumo innecesario de disco.

## Enlaces

- Repositorio GGUF: https://huggingface.co/occ-ai/Qwen3.5-2B-Unloop-GGUF
- Modelo base (fine-tune): https://huggingface.co/occ-ai/Qwen3.5-2B-Unloop
- Modelo original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Colección Unloop: https://huggingface.co/collections/occ-ai/qwen35-unloop
- Qwen3.5-0.8B-Unloop: https://huggingface.co/occ-ai/Qwen3.5-0.8B-Unloop
- Qwen3.5-0.8B-Unloop GGUF: https://huggingface.co/occ-ai/Qwen3.5-0.8B-Unloop-GGUF
- Qwen3.5-4B-Unloop: https://huggingface.co/occ-ai/Qwen3.5-4B-Unloop
- Qwen3.5-4B-Unloop GGUF: https://huggingface.co/occ-ai/Qwen3.5-4B-Unloop-GGUF
- Qwen3.5-9B-Unloop: https://huggingface.co/occ-ai/Qwen3.5-9B-Unloop
- Qwen3.5-9B-Unloop GGUF: https://huggingface.co/occ-ai/Qwen3.5-9B-Unloop-GGUF
- GitHub de OCC AI: https://github.com/optimal-cognitive-core
- Checksums SHA256: https://huggingface.co/occ-ai/Qwen3.5-2B-Unloop-GGUF/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/occ-ai/Qwen3.5-2B-Unloop-GGUF/blob/main/LICENSE
