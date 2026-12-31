# reaperdoesntknow/qwen3.5-4B-Code-GGUF

## Resumen
qwen3.5-4B-Code-GGUF es una cuantización en formato GGUF de un modelo de la familia Qwen3.5 de 4B orientado a código, publicada por el usuario reaperdoesntknow. El paquete incluye tres cuantizaciones del modelo de lenguaje (Q4_0, Q4_K_M y Q8_0) más un proyector multimodal BF16, lo que indica que el checkpoint subyacente es un modelo de visión y lenguaje (Qwen3_5ForConditionalGeneration) según el config.json incluido.

La relevancia de esta publicación es práctica: permite ejecutar localmente un modelo de 4.326.350.848 parámetros en entornos llama.cpp con soporte explícito de Qwen3.5, y también con entrada de imágenes si se combina con el proyector mmproj. Sin embargo, la model card no documenta licencia, idiomas, benchmarks, ni comparación de calidad entre cuantizaciones, por lo que debe tratarse como un artefacto de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (componentes de texto y visión) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (más BF16 mmproj para el proyector multimodal) |

## Arquitectura y entrenamiento
El config.json incluido identifica la arquitectura Qwen3_5ForConditionalGeneration, con componentes de texto y visión; la configuración de texto especifica bfloat16, aunque eso no describe la precisión de almacenamiento de los GGUF cuantizados. El proyector multimodal BF16-mmproj.gguf es un artefacto separado que no funciona como modelo de lenguaje autónomo y requiere un runtime multimodal compatible junto con el archivo principal.

La conversión se realizó con Unsloth, según la card original. No se documenta el checkpoint fuente exacto, la revisión de la herramienta de conversión, el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se reporta una auditoría tensorial ni una comparación de calidad entre cuantizaciones.

## Capacidades
- Generación de texto conversacional en runtime llama.cpp (tag conversational).
- Orientación a código por nombre del release, aunque sin benchmarks que lo verifiquen.
- Entrada de imágenes mediante el proyector mmproj en un runtime multimodal compatible (llama-mtmd-cli).
- Compatible con endpoints según los tags del Hub.
- Soporte de plantilla Jinja (--jinja en los ejemplos originales), dependiente de la revisión del runtime.
- Tool calling, agentes, razonamiento multi-paso y capacidades multilingües: no disponibles como capacidades documentadas.

## Casos de uso
- Autocompletado y asistencia de código en local: cargar Q4_K_M en llama.cpp u Ollama para sugerencias en el editor sin depender de la nube, aceptando revisión manual de las salidas.
- Experimentación multimodal: combinar el archivo de lenguaje con BF16-mmproj y usar llama-mtmd-cli para describir capturas o diagramas de arquitectura, validando primero el soporte de Qwen3.5 en el runtime.
- Evaluación de cuantizaciones: comparar Q4_0, Q4_K_M y Q8_0 con el mismo prompt set para medir degradación de calidad antes de elegir un archivo definitivo.
- Prototipado de pipelines CI/CD: integrar el GGUF en scripts de revisión de diffs o generación de tests, siempre con tests automáticos ante el riesgo de código erróneo o vulnerable.
- Educación y demos offline: ejecutar un modelo de 4B en portátiles con GPU consumer para talleres de IA local, aprovechando el tamaño reducido de las cuantizaciones.
- Banchmarking interno de runtimes: usar los tres archivos como referencia para medir throughput y latencia de llama.cpp en el hardware del equipo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no incluye benchmark de código, comparación entre cuantizaciones ni evaluación de seguridad, y advierte que el nombre orientado a código no demuestra mejora en capacidad de programación.

## Requisitos de hardware
- VRAM estimada: no documentada por el autor; el repo ocupa 10,7 GB en total con los cuatro archivos. Como referencia de tamaño, un modelo de 4.326.350.848 parámetros en Q4_K_M suele requerir del orden de 2,5-3 GB de memoria de pesos más overhead de contexto, y en Q8_0 del orden de 4,5-5 GB, aunque son estimaciones no verificadas para estos archivos.
- GPU recomendadas: no disponibles; el autor no documenta requisitos específicos.
- GPU consumer: previsiblemente asequible para cuantizaciones Q4 en tarjetas con 6-8 GB de VRAM, sujeto a prueba real con el runtime elegido.
- Despliegue: llama.cpp (llama-cli y llama-mtmd-cli con --jinja), runtimes GGUF compatibles con Qwen3.5; Ollama u otros no están confirmados en la card.
- Latencia y throughput: no disponibles; no se documenta ninguna prueba de humo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4B-Code-GGUF | 4.326.350.848 | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| Qwen3.5-4B-Coder (Transformers, mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras cuantizaciones GGUF de Qwen3.5 4B | no disponible | no disponible | no disponible | no disponible | no verificada |

No hay datos suficientes para establecer una comparativa cuantitativa; la información disponible solo permite emparejar este repo con el repositorio Transformers relacionado Qwen3.5-4B-Coder del mismo autor.

## Limitaciones y advertencias
- Licencia y modelo base no declarados en los metadatos GGUF: confirmar los términos del modelo fuente antes de redistribuir o usar comercialmente.
- Sin documentación de datos de entrenamiento ni evaluación de seguridad.
- El nombre "Code" no garantiza mejora en programación; el código generado puede contener errores y vulnerabilidades y debe revisarse y probarse antes de ejecutarlo.
- No exponer secretos ni sistemas de producción a código generado sin revisión.
- La cuantización altera las salidas: evaluar el archivo exacto y el runtime concretos antes de usar en producción.
- Soporte de Qwen3.5 en llama.cpp depende de la revisión instalada; los ejemplos originales con llama-cli y --jinja pueden no funcionar en versiones antiguas.
- El proyector mmproj no sustituye al archivo principal; sin él no hay entrada de imágenes.
- No se ha verificado la calidad multimodal ni el rendimiento real de ninguna de las tres cuantizaciones.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
- Archivos: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF/tree/main
- Repo relacionado Qwen3.5-4B-Coder: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación multimodal de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/master/tools/mtmd
