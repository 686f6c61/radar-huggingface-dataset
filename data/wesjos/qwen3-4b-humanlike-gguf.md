# wesjos/Qwen3-4B-humanlike-GGUF

## Resumen

Qwen3-4B-humanlike-GGUF es una cuantización en formato GGUF del modelo Qwen3-4B-humanlike, un ajuste fino de Qwen/Qwen3-4B realizado por el usuario wesjos mediante ORPO (Odds-Ratio Preference Optimization) con TRL y Unsloth. El objetivo del ajuste es que las respuestas del modelo suenen a una persona real —contracciones, emojis, primera persona— en lugar de a una plantilla impersonal. El repositorio distribuye los pesos ya convertidos a GGUF para su uso directo con llama.cpp.

El modelo base Qwen3-4B tiene 4.022 millones de parámetros y una ventana de contexto de 40.960 tokens, y este ajuste conserva esa arquitectura y longitud de contexto. La distribución en GGUF reduce la barrera de entrada: el archivo `model_q5km.gguf` ocupa 2,69 GiB en cuantización Q5_K_M, lo que permite ejecutarlo en hardware de consumo.

Su relevancia actual radica en que ofrece una alternativa de 4B parámetros con tono conversacional natural y licencia Apache 2.0, apta para despliegues locales y prototipado rápido en entornos con recursos limitados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (4.022,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q5_K_M (GGUF); fp16 en safetensors del modelo base |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de 4.022 millones de parámetros con 40.960 tokens de contexto. Sobre esa base, el autor aplicó un ajuste fino con ORPO (Odds-Ratio Preference Optimization), una técnica que combina el ajuste supervisado y la optimización de preferencias en una sola etapa sin necesidad de un modelo de recompensa separado. El entrenamiento se realizó con `ORPOTrainer` de TRL y Unsloth, usando pares de preferencia de respuestas con estilo humano.

El resultado es un modelo conversacional que adopta un registro informal (contracciones, emojis, primera persona) y que mantiene la plantilla de chat de Qwen3, incluyendo las etiquetas think para el modo de razonamiento. La cuantización GGUF distribuida corresponde a Q5_K_M (verificada por `general.file_type` = 17 en la cabecera GGUF), aunque el archivo fue renombrado desde un nombre `q4km` erróneo.

## Capacidades

- Generación de texto conversacional con tono humano: contracciones, emojis y primera persona.
- Razonamiento paso a paso mediante etiquetas think (modo thinking de Qwen3).
- Generación de código (ejemplo documentado: función `reverse_linked_list()` en Python con docstring y ejemplos).
- Resolución de problemas matemáticos verbales con explicación del razonamiento.
- Explicaciones didácticas adaptadas a audiencias concretas (por ejemplo, explicar una GPU a un niño de 10 años).
- Resumen de textos.
- Capacidades multilingües limitadas a inglés y chino según los metadatos del modelo.
- Compatibilidad con la plantilla de chat de Qwen3 y con endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Asistentes conversacionales locales: el tono humano del ajuste ORPO lo hace adecuado para chatbots de atención al cliente o compañeros virtuales que deben sonar naturales, ejecutables en un portátil con GPU de consumo gracias al GGUF Q5_K_M de 2,69 GiB.
- Generación de código en prototipos: puede producir funciones con docstrings y ejemplos, útil en entornos de desarrollo local o pipelines de CI/CD ligeros donde no se quiere depender de APIs externas.
- Explicaciones educativas: su capacidad para adaptar el registro (por ejemplo, explicar conceptos técnicos a niños) lo hace útil en plataformas de tutoría o documentación divulgativa.
- Resolución de problemas matemáticos verbales: adecuado para asistentes de estudio que explican el razonamiento paso a paso con las etiquetas think.
- Resumen de documentos: con 40.960 tokens de contexto puede resumir artículos o informes largos en una o varias frases, como se muestra en la model card con un pasaje sobre la Voyager 1.
- Despliegue en entornos con recursos limitados: al caber en una Tesla T4 (ejemplos medidos en la model card) y en GPUs de consumo, sirve para demos, pruebas de concepto y aplicaciones offline.
- Experimentación con ajuste de estilo: como base para investigaciones sobre preferencias de estilo conversacional, al estar disponible la receta ORPO + TRL + Unsloth.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card incluye mediciones de latencia de ejemplos concretos en una Tesla T4 con decodificación greedy (`do_sample=False`, `max_new_tokens=300`): 241 tokens en 14,4 s, 300 tokens en 18,0 s, 278 tokens en 16,7 s. No se reportan puntuaciones en MMLU, HumanEval, GSM8K ni otros benchmarks estandarizados.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q5_K_M ocupa 2,69 GiB en disco; en memoria se requiere aproximadamente esa cantidad más el overhead de contexto (varios cientos de MB adicionales según la longitud de contexto configurada). En fp16 (safetensors del modelo base) serían necesarios aproximadamente 8 GB de VRAM.
- GPU recomendadas: Tesla T4 (mediciones documentadas en la model card), RTX 4090, A100, H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, con la cuantización Q5_K_M cabe en GPUs con 4-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090); en fp16 requiere al menos 8 GB.
- Opciones de despliegue: llama.cpp (formato nativo del repositorio), Ollama, vLLM y TGI (para el modelo base en safetensors), transformers con `pipeline` o `AutoModelForCausalLM`.
- Latencia y throughput estimados: en Tesla T4 con decodificación greedy se observaron entre 16 y 18 segundos para 278-300 tokens generados (aproximadamente 15-17 tokens por segundo). No hay datos de throughput en batching.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-humanlike-GGUF | 4.022 M | 40.960 | Apache 2.0 | GGUF | Ajuste ORPO para tono humano |
| Qwen/Qwen3-4B | 4.022 M | 40.960 | Apache 2.0 | safetensors | Modelo base sin ajuste de estilo |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

La única comparación directa disponible es con el modelo base Qwen/Qwen3-4B, del que hereda arquitectura, tamaño, contexto y licencia; la diferencia es el ajuste ORPO que modifica el estilo de las respuestas hacia un registro más humano. No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al ser un ajuste de estilo sobre Qwen3-4B, hereda los sesgos del modelo base.
- Riesgo de alucinación: no se reportan evaluaciones de factualidad; como modelo de 4B parámetros, el riesgo de alucinación es relevante en tareas factuales.
- Limitaciones de contexto o idioma: los idiomas soportados según los metadatos son inglés y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveats para producción: el nombre del archivo GGUF original (`q4km`) era erróneo y fue renombrado a `model_q5km.gguf`; los enlaces directos antiguos devuelven 404. El ajuste ORPO prioriza el estilo conversacional sobre la precisión técnica, por lo que puede no ser adecuado para tareas que requieran respuestas formales o verificadas. No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de esas capacidades. El repositorio tiene pocas descargas (665) y likes (1), por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/Qwen3-4B-humanlike-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio del ajuste (referenciado en la model card): wesjos/Qwen3-4B-humanlike
