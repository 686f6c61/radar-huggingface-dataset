# reaperdoesntknow/qwen3.5-4B-Code-GGUF

## Resumen

Qwen3.5-4B-Code-GGUF es un repositorio de cuantizaciones en formato GGUF para un supuesto modelo Qwen3.5 de 4B orientado a código, publicado por el usuario reaperdoesntknow. No se trata de un modelo original de Alibaba/Qwen, sino de una conversión comunitaria realizada con Unsloth a partir de un checkpoint que la propia model card no identifica con precisión. El repositorio contiene tres cuantizaciones del modelo de lenguaje (Q4_0, Q4_K_M y Q8_0) más un proyector multimodal BF16 separado, lo que indica que el modelo subyacente es de tipo vision-language.

La relevancia de esta ficha es limitada y debe leerse con cautela: el autor no documenta el checkpoint de origen exacto, la licencia, los idiomas soportados ni ningún benchmark. El número de parámetros declarado en safetensors (4.326.350.848) coincide con un modelo denso de ~4,3B. La model card advierte explícitamente de que el nombre "Code" no implica una mejora verificada en generación de código y de que no se ha realizado ninguna auditoría de calidad entre cuantizaciones.

Se trata, por tanto, de un artefacto para experimentación local con llama.cpp, no de una release oficial con garantías de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con componentes de texto y visión (clase `Qwen3_5ForConditionalGeneration` según config.json) |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0 (modelo de lenguaje); BF16 para el proyector multimodal (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el metadato GGUF no declara licencia ni modelo base) |
| Formato de pesos | GGUF (llama.cpp); config.json original en bfloat16 para el texto |

## Arquitectura y entrenamiento

La información disponible es muy escasa. El config.json incluido identifica la clase `Qwen3_5ForConditionalGeneration` con un componente de texto y otro de visión, y especifica bfloat16 para la configuración de texto (lo que no describe la precisión de almacenamiento de los GGUF cuantizados). La presencia de un archivo `BF16-mmproj.gguf` independiente confirma que el modelo subyacente es multimodal: para entradas de imagen se requiere cargar el proyector junto al modelo de lenguaje principal.

No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o instrucción específica para código. La conversión se realizó con Unsloth según la model card original, pero no se especifica la revisión exacta del checkpoint fuente, el comando de conversión ni la versión de la herramienta de cuantización. La model card es explícita: no se afirma una relación de conversión exacta con ningún checkpoint concreto, y el sufijo "Code" del nombre no está respaldado por ninguna evaluación publicada.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el repositorio).
- Procesamiento de imágenes mediante el proyector multimodal `BF16-mmproj.gguf`, siempre que el runtime GGUF soporte Qwen3.5 multimodal (por ejemplo, `llama-mtmd-cli`).
- Orientación a código declarada por el nombre del modelo, sin benchmark que la respalde.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere uso tras una API compatible con OpenAI en plataformas de despliegue.
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp, según los ejemplos de la model card original.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Experimentación local con modelos multimodales: cargar el Q4_K_M junto al proyector BF16 en `llama-mtmd-cli` para probar descripciones de imágenes y conversación sobre ellas en hardware de consumo, dado el tamaño de ~4,3B.
- Evaluación de cuantizaciones: comparar las salidas de Q4_0, Q4_K_M y Q8_0 sobre el mismo conjunto de prompts para medir la degradación introducida por la cuantización, tal como recomienda la propia model card.
- Asistente de código en local para tareas de autocompletado o explicación de fragmentos, con revisión humana obligatoria del código generado antes de ejecutarlo.
- Prototipado de pipelines RAG en local: el modelo puede servir como generador en un sistema de recuperación para pruebas de concepto, siempre que se valide la longitud de contexto real del checkpoint.
- Pruebas de integración con llama.cpp: validar que una revisión concreta del runtime soporta correctamente la arquitectura Qwen3.5 y el flujo multimodal con `--jinja`.
- Despliegue en endpoints compatibles: usar la etiqueta `endpoints_compatible` para probar el modelo detrás de una API tipo OpenAI en un entorno de staging, sin exponerlo a producción sin evaluación previa.
- Docencia y formación: ilustrar el proceso de conversión a GGUF y el uso de proyectores multimodales en talleres, dado que el repositorio incluye los artefactos separados necesarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no incluye benchmark de código, comparación entre cuantizaciones ni evaluación de seguridad, y que un nombre orientado a código no establece una mejora de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma documentada. Como referencia orientativa por tamaño (no medida para este modelo): Q4_0 y Q4_K_M de un modelo de ~4,3B suelen ocupar del orden de 2,5-3 GB en disco y VRAM; Q8_0 en torno a 4,5-5 GB; el proyector BF16 añade una cantidad no especificada.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar funcionamiento en GPUs de consumo con 8 GB o más de VRAM para las cuantizaciones Q4, y 12 GB o más para Q8_0, pero no hay medición publicada.
- Cabe en GPU de consumo: probablemente sí para Q4_0 y Q4_K_M en tarjetas de 8 GB (RTX 3060/4060 y superiores), sin confirmación del autor.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), y cualquier runtime GGUF que soporte explícitamente Qwen3.5. No se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del checkpoint base que permitan una comparación rigurosa con alternativas de la misma categoría. Como referencia estructural, el repositorio relacionado del mismo autor es [Qwen3.5-4B-Coder](https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder), pero no se dispone de sus especificaciones ni de benchmarks que permitan contrastarlos.

## Limitaciones y advertencias

- Licencia no declarada: el metadato GGUF no especifica licencia ni modelo base. Es imprescindible confirmar los términos del modelo fuente antes de redistribuir o usar comercialmente.
- Procedencia incompleta: no se identifica la revisión exacta del checkpoint fuente, el comando de conversión ni la versión de la herramienta de cuantización.
- Sin evaluación: no hay benchmarks de código, comparación entre cuantizaciones ni evaluación de seguridad publicados.
- El sufijo "Code" no garantiza mejor capacidad de programación; el código generado puede contener errores o vulnerabilidades y debe revisarse y probarse antes de ejecutarse.
- La cuantización puede alterar las salidas: hay que evaluar el archivo y el runtime exactos que se vayan a usar.
- El proyector multimodal no sustituye al modelo principal; sin él no hay entrada de imágenes.
- No se documentan sesgos, idiomas soportados ni longitud de contexto, lo que impide valorar su idoneidad para producción.
- La compatibilidad con `--jinja` y el modo multimodal depende de la revisión instalada de llama.cpp; no hay prueba de humo de inferencia documentada.
- No exponer secretos ni sistemas de producción a código generado sin revisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF/tree/main
- Repositorio relacionado (Transformers): https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp (documentación oficial): https://github.com/ggml-org/llama.cpp
- llama.cpp multimodal (mtmd): https://github.com/ggml-org/llama.cpp/tree/master/tools/mtmd
