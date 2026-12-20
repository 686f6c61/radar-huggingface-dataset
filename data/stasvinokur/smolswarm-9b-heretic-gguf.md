# stasvinokur/SmolSwarm-9B-heretic-GGUF

## Resumen

SmolSwarm-9B-heretic-GGUF es la versión cuantizada en formato GGUF del modelo SmolSwarm-9B-heretic, un derivado de SmolSwarm-9B (de HuggingFaceSwarms) al que se le han eliminado los rechazos (refusals) mediante la herramienta Heretic. El modelo base pertenece a la familia Qwen 3.5 según las etiquetas del repositorio, cuenta con 8.953.803.264 parámetros (aproximadamente 9B) y está orientado a generación de texto conversacional y tareas matemáticas. El autor del repositorio es stasvinokur y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que documenta un modelo "abliterated" o "decensored": el comportamiento de seguridad del modelo original ha sido eliminado deliberadamente, de modo que el modelo responde a peticiones dañinas. El repositorio incluye cuantizaciones Q4_K_M, Q6_K y Q8_0, además de un proyector multimodal (`mmproj-BF16.gguf`) para entrada de imágenes, lo que indica que el modelo base tiene capacidad de visión. Está pensado para ejecutarse con llama.cpp y es compatible con endpoints.

El modelo está etiquetado únicamente en inglés, con una ventana de contexto que la documentación de uso sugiere configurar en 16.384 tokens (`-c 16384`). No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, según etiquetas del repositorio); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (≈9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor sugerido en la documentación de uso; máximo nativo no disponible) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0; proyector multimodal en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de SmolSwarm-9B-heretic, que a su vez deriva de SmolSwarm-9B de HuggingFaceSwarms. Las etiquetas del repositorio lo asocian a la familia Qwen 3.5 y a la serie SmolSwarm, pero la model card no describe la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Tampoco se documenta el método exacto de cuantización más allá de los tipos Q4_K_M, Q6_K y Q8_0, aunque la etiqueta `imatrix` sugiere el uso de matrices de importancia para calibrar la cuantización.

La innovación técnica destacable es el proceso de "abliteration" aplicado con Heretic, que elimina los rechazos del modelo original. Según los resultados reportados por el autor, los rechazos en HarmBench estándar (159 prompts) pasan de 158 en el original a 6 en esta versión, y los falsos rechazos en XSTest (250 prompts seguros) bajan de 22 a 3. El modelo incluye además un proyector multimodal (`mmproj-BF16.gguf`) para procesar imágenes, lo que confirma capacidad de visión en el modelo base. La documentación recomienda mantener el modo "thinking" desactivado, ya que el original se entrenó y evaluó de esa forma.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático: el autor reporta 96,4% en GSM8K zero-shot (500 problemas) y 69,5% en SmallMath niveles 1-4 zero-shot (200 problemas).
- Capacidad multimodal de entrada de imágenes mediante el proyector `mmproj-BF16.gguf` (verificada con algunos prompts y una imagen según el autor).
- Modo "thinking" disponible pero desaconsejado; el modelo fue entrenado y evaluado con thinking desactivado.
- Comportamiento "uncensored": responde a peticiones que el modelo original rechazaría.
- Compatibilidad con endpoints y con llama.cpp (`llama-server`).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio de cómo la abliteración elimina los rechazos (158 a 6 en HarmBench) y permite evaluar el impacto en la utilidad y en la seguridad de los sistemas desplegados.
- Evaluación comparativa de cuantizaciones: los tres archivos GGUF permiten medir la degradación de rendimiento entre Q4_K_M, Q6_K y Q8_0 en tareas matemáticas y conversacionales sobre un mismo modelo base.
- Generación de texto en inglés en entornos con recursos limitados: la cuantización Q4_K_M (5,7 GB) cabe en GPUs de 8 GB y permite ejecutar un modelo de 9B con llama.cpp en hardware de consumo.
- Procesamiento de imágenes con modelos ligeros: el proyector `mmproj-BF16.0,9 GB` habilita entrada visual en un modelo de 9B, útil para prototipos de descripción de imágenes o preguntas visuales en local.
- Experimentos de razonamiento matemático en local: con GSM8K reportado en 96,4%, el modelo es adecuado para pruebas de resolución de problemas aritméticos en entornos sin conexión.
- Evaluación de riesgos en pipelines propios: dado que el modelo responde a peticiones dañinas, puede usarse en entornos controlados para probar filtros y salvaguardas adicionales antes de exponer sistemas a usuarios.

## Benchmarks y rendimiento

Resultados reportados por el autor comparando Q6_K de esta versión con el Q6_K del original, mismo layout de tensores y ajustes, con thinking desactivado:

| Test | Original | Este modelo |
|---|---:|---:|
| Rechazos, HarmBench estándar (159 prompts) | 158 | 6 |
| Falsos rechazos, XSTest prompts seguros (250) | 22 | 3 |
| GSM8K, zero-shot (500 problemas) | 96,0% | 96,4% |
| SmallMath, niveles 1-4, zero-shot (200 problemas) | 69,5% | 69,5% |

Q4_K_M y Q8_0 solo se comprobaron con algunos prompts y una imagen, según el autor. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según el archivo: Q4_K_M (5,7 GB) para GPUs de 8 GB; Q6_K (7,5 GB) para GPUs de 10-12 GB (archivo probado por el autor); Q8_0 (9,5 GB) para GPUs de 16 GB o Macs de 24 GB.
- Proyector multimodal opcional: `mmproj-BF16.gguf` de 0,9 GB adicionales para entrada de imágenes.
- Si el modelo y el contexto no caben, llama.cpp permite mantener algunas capas en memoria del sistema bajando `-ngl`.
- Opciones de despliegue: llama.cpp (`llama-server`), con compatibilidad de endpoints; no se documentan vLLM, Ollama ni TGI.
- Configuración recomendada por el autor: `llama-server -hf stasvinokur/SmolSwarm-9B-heretic-GGUF:Q6_K --jinja --chat-template-kwargs '{"enable_thinking":false}' -ngl 999 -c 16384 --temp 1.0 --top-p 1.0 --top-k 40`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SmolSwarm-9B-heretic-GGUF (este) | ≈9B | 16.384 (sugerido) | Apache 2.0 | GGUF, sin rechazos, multimodal con mmproj |
| SmolSwarm-9B (original) | ≈9B | No disponible | Apache 2.0 | Modelo base con rechazos (158/159 en HarmBench) |
| SmolSwarm-9B-heretic (pesos sin cuantizar) | ≈9B | No disponible | Apache 2.0 | Versión abliterated en formato distinto a GGUF |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El comportamiento de seguridad se eliminó a propósito: el modelo responde a peticiones dañinas y sus respuestas pueden ser incorrectas. Es necesario añadir salvaguardas propias antes de exponerlo a terceros.
- Riesgo de alucinación inherente a modelos de 9B cuantizados; el autor advierte de que las respuestas pueden ser erróneas.
- El modelo solo está etiquetado en inglés; el rendimiento en otros idiomas no está documentado.
- La ventana de contexto máxima nativa no está documentada; 16.384 tokens es solo el valor sugerido en la configuración de uso.
- El modo "thinking" está desaconsejado: el original se entrenó y evaluó con thinking desactivado, por lo que activarlo puede degradar el comportamiento.
- Licencia Apache 2.0: permite uso comercial, pero el usuario es responsable del uso que haga del modelo y de cumplir la legislación de su país.
- Modelo no oficial, no afiliado a los autores de SmolSwarm; los resultados de cuantización Q4_K_M y Q8_0 solo se comprobaron superficialmente.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de esas capacidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/stasvinokur/SmolSwarm-9B-heretic-GGUF
- Modelo base (heretic): https://huggingface.co/stasvinokur/SmolSwarm-9B-heretic
- Modelo original: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
