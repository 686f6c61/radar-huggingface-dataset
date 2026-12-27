# zenlm/zen-pro

## Resumen

Zen Pro (`zenlm/zen-pro`) es un preset de dominio de 8.190.735.360 parámetros (~8,2 B) publicado por Zen LM, proyecto co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. Es un modelo de generación de texto en inglés, empaquetado para la librería `transformers` y con licencia Apache-2.0, que la documentación describe como un preset de pesos compartidos (*shared-weight domain preset*).

El aviso de la model card es relevante para cualquier evaluación: `zen-pro`, `zen-finance`, `zen-legal`, `zen-medical`, `zen-multilingual`, `zen-sql` y `zen-translate` son presets construidos sobre el mismo checkpoint base de 8B, no siete modelos entrenados de forma independiente. Para modelos propios del proyecto, la documentación remite a Zen 7 (`zenlm/zen7`) y Zen 6 (`zenlm/zen6`).

Su interés práctico se limita a un caso concreto: una base de 8B con licencia permisiva, etiquetada como conversacional y compatible con endpoints, para despliegues ligeros en inglés. La ficha pública no documenta arquitectura interna, longitud de contexto, datos de entrenamiento ni benchmarks, por lo que esas dimensiones quedan como "no disponible" y deben verificarse antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag de la librería: qwen3; documentación de transformador más allá de eso no disponible) |
| Parametros totales | 8.190.735.360 (~8,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repositorio usa safetensors (se asume compatibilidad estándar con cuantización de transformers, no confirmada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura: únicamente etiqueta el modelo con `qwen3` y `transformers` y lo declara de tipo `text-generation`. El recuento de pesos completos registrado en los metadatos del Hub es de 8.190.735.360 parámetros, coherente con un modelo denso de ~8B, y el repositorio ocupa 16,4 GB, lo que corresponde aproximadamente a pesos en bfloat16/float16 (unos 2 bytes por parámetro).

No hay información sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF, DPO u otras etapas de alineamiento, ni sobre innovaciones técnicas (atención lineal, decodificación especulativa o modo de razonamiento). El aviso de "shared-weight domain preset" indica que este checkpoint comparte pesos con otras variantes de dominio del mismo catálogo, pero no detalla el procedimiento de ajuste aplicado (fine-tuning, prompting de sistema u otro) para dar lugar a la variante "pro".

## Capacidades

- Generación de texto conversacional en inglés, según el pipeline y la etiqueta `conversational`.
- Compatibilidad con la librería `transformers` mediante `AutoModelForCausalLM` y `AutoTokenizer`, con carga estándar (`torch_dtype="auto"`, `device_map="auto"`).
- Etiqueta `endpoints_compatible`, orientada a su despliegue en endpoints gestionados compatibles con el formato de la API de text-generation.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponibles; la model card declara únicamente inglés.
- Capacidades de visión, audio, modo de pensamiento o razonamiento explícito: no disponibles.

## Casos de uso

- Chatbot de asistencia en inglés para dominios internos: el modelo puede servir como back-end de conversaciones multi-turno mediante `transformers` o un endpoint compatible; su tamaño de 8B permite desplegarlo en una sola GPU consumer. La ventana de contexto real debe validarse empíricamente porque el autor no la publica.
- Primer punto de integración en pipelines de `transformers`: el script de arranque publicado (`AutoModelForCausalLM.from_pretrained`) permite incluirlo en prototipos de generación de texto y evaluación con licencia Apache-2.0, sin negociación de términos propietarios.
- Generación de texto para prototipado de producto: para equipos que necesitan un modelo en inglés con licencia permisiva y pesos en safetensors, sirve como tarea de referencia antes de escalar a un modelo propio del proyecto como Zen 7.
- Redacción de borradores en inglés en flujos de contenido: resúmenes, paráfrasis y primeros borradores en un punto final compatible con text-generation, con revisión humana previa a publicación.
- Comparación dentro del catálogo Zen LM: al ser un preset de pesos compartidos, puede usarse como línea base para medir la diferencia funcional frente a `zen-finance`, `zen-legal`, `zen-medical`, `zen-sql` o `zen-translate` sobre el mismo backbone de 8B.
- Laboratorio de cuantización y despliegue: un checkpoint de 8,2 B con licencia Apache-2.0 y licencia permisiva es una muestra razonable para medir memoria, latencia y compatibilidad con servidores de inferencia, siempre que se documenten los resultados obtenidos, dado que el autor no los publica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni otras evaluaciones, y tampoco cifras de latencia o throughput. El recuento de descargas (140) y de likes (0) en el Hub no constituye una medida de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 16 a 17 GB solo para pesos, más memoria para la caché KV y los estados de activación; el repositorio de safetensors ocupa 16,4 GB, lo que confirma el orden de magnitud.
- GPU de centro de datos: A100 (40/80 GB) y H100 (80 GB) permiten cargar bloques de fp16 con margen amplio; L40S (48 GB) también con holgura.
- GPU consumer: un checkpoint de ~8,2 B en fp16 no cabe cómodamente en una RTX 4090 (24 GB) si se requiere contexto largo o lotes amplios; en cuantizaciones de 8 bits o inferiores (no publicadas por el autor) el encaje en 24 GB y en tarjetas de 16 GB se vuelve plausible y debe medirse.
- Opciones de despliegue: `transformers` (soporte declarado), text-generation-inference (etiqueta del Hub), endpoints compatibles; vLLM, llama.cpp u Ollama no están confirmados por la documentación, y no hay ficheros GGUF en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zenlm/zen-pro | ~8,2 B | no disponible | no disponible | Apache-2.0 | Hugging Face, 140 descargas |
| zenlm/zen7 | no disponible | no disponible | no disponible | no disponible | Hugging Face (citado como modelo principal) |
| zenlm/zen6 | no disponible | no disponible | no disponible | no disponible | Hugging Face (citado como modelo principal) |
| Otros presets del mismo backbone (`zen-finance`, `zen-legal`, etc.) | ~8,2 B (pesos compartidos) | no disponible | no disponible | Apache-2.0 | Hugging Face |

La propia documentación advierte de que los presets comparten pesos con el mismo checkpoint base de 8B; compararlos entre sí mide, como mucho, la capa de ajuste o de configuración, no modelos independientes. Fuera del catálogo Zen LM no se han aportado modelos comparables en la información disponible.

## Limitaciones y advertencias

- No es un modelo entrenado de forma independiente: comparte pesos con seis presets hermanos, según el aviso oficial; no debe presentarse como un modelo diferenciado en evaluaciones comparativas.
- Ausencia total de benchmarks publicados: sin MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, no hay evidencia cuantitativa de calidad frente a alternativas de 8B.
- Idiomas: solo inglés declarado; el uso en castellano u otros idiomas no está respaldado por la documentación.
- Longitud de contexto desconocida: cualquier diseño que dependa de ventanas largas requiere medición previa; no se debe asumir el contexto típico de la familia Qwen3 solo por la etiqueta.
- Riesgo de alucinación: no se documentan mecanismos de mitigación, etapas de alineamiento ni tasas de error medidas; en producción se recomienda validación de salidas y citas.
- Sesgos: no disponible; no se publica información sobre datos de entrenamiento ni auditorías.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución y conservación del NOTICE; conviene revisar `LICENSE` y `NOTICE` del repositorio antes de redistribuir.
- Trazabilidad: la model card mezcla información de producto (organización, cargos, enlaces) con la ficha técnica y no incluye detalles de arquitectura ni de entrenamiento, lo que dificulta la reproducibilidad.
- Cuantizaciones y formatos alternativos (GGUF, AWQ, GPTQ) no están publicados; cualquier cifra de VRAM o latencia en esos formatos deberá obtenerse mediante pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen-pro
- Colección Zen Pro 8B: https://huggingface.co/collections/zenlm/zen-pro-8b-language-model
- Zen 7: https://huggingface.co/zenlm/zen7
- Zen 6: https://huggingface.co/zenlm/zen6
- Sitio del proyecto: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Publicaciones: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
