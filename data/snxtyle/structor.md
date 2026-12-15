# snxtyle/structor

## Resumen

Structor es un adaptador LoRA de investigación publicado por el usuario `snxtyle` sobre el modelo base `krutrim-ai-labs/Chitrapathak-2`, un modelo multimodal de imagen a texto orientado a OCR y documentos en idiomas índicos. El adaptador está especializado en la extracción de estructura documental, en particular geometría de tablas (anidamiento, spans y topología), emitiendo HTML completo como salida. Se distribuye únicamente como pesos de adaptador PEFT, no fusionados con el modelo base.

El modelo se enmarca en una línea de trabajo interna denominada "Source-Anchored Structural Overfit V3 — Phase4 epoch-1", derivada de un SFT previo de HTML completo (identificador 05132 / Phase3). Su propósito declarado es el sobreajuste estructural controlado para tareas de reconstrucción de tablas y documentos, no un modelo de propósito general. El autor lo etiqueta explícitamente como investigación/experimental y no reclama su promoción a producción.

Por su naturaleza de adaptador LoRA sobre un modelo de visión-lenguaje, Structor no es un modelo autónomo: requiere cargar el base `Chitrapathak-2` en precisión bfloat16 y aplicar el adaptador mediante PEFT. El repositorio ocupa aproximadamente 0,2 GB, coherente con un adaptador LoRA y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base multimodal `krutrim-ai-labs/Chitrapathak-2` (arquitectura del base no disponible en la informacion) |
| Parametros totales | No disponible (solo se conoce el tamano del repo: ~0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de carga usa `torch_dtype="bfloat16"` en el base) |
| Idiomas soportados | No disponible (etiquetas del repo mencionan `indic`, sin lista concreta) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador LoRA PEFT, no fusionado) |

## Arquitectura y entrenamiento

Structor es un adaptador LoRA entrenado sobre `krutrim-ai-labs/Chitrapathak-2`, un modelo de la familia Chitrapathak orientado a OCR y comprensión de documentos en idiomas índicos. El adaptador no modifica la arquitectura del base: se aplica sobre sus capas mediante PEFT y se carga con `PeftModel.from_pretrained`. El pipeline declarado es `image-text-to-text`, es decir, entrada de imagen y texto y salida de texto.

El entrenamiento se describe como "Source-Anchored Structural Overfit V3 — Phase4 epoch-1 full-HTML adapter", con linaje desde "Final HTML SFT 05132 / Phase3". El foco declarado es la geometría documental y la estructura de tablas: anidamiento, spans y topología. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El autor indica que el adaptador supera una "Smoke24 structural gate" centrada en esqueleto, colocación anidada y asignación de celdas, y recomienda compararlo con `snxtyle/decoran` y con el SFT HTML final 05132 antes de cualquier promoción.

## Capacidades

- Generación de HTML estructurado a partir de imágenes de documentos, con foco en tablas.
- Reconstrucción de geometría de tablas: anidamiento de tablas, celdas con spans y topología de la estructura.
- OCR y comprensión de documentos en idiomas índicos (según las etiquetas del repositorio; lista concreta de idiomas no disponible).
- Procesamiento multimodal imagen-texto a texto (`image-text-to-text`).
- Asignación de celdas y colocación de elementos anidados, según la "Smoke24 structural gate" mencionada por el autor.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión general ni audio.

## Casos de uso

- Digitalización de tablas en documentos escaneados: el adaptador convierte imágenes de tablas en HTML con estructura anidada y spans, adecuado para pipelines de extracción documental que necesitan preservar la topología original.
- Reconstrucción de formularios y documentos administrativos en idiomas índicos: al estar entrenado sobre un base orientado a OCR índico, puede emplearse para extraer la estructura de documentos regionales antes de un postprocesado.
- Evaluación de investigación en extracción estructural: su condición experimental y el linaje declarado lo hacen útil como punto de comparación frente a `snxtyle/decoran` y al SFT HTML 05132 en paneles compartidos.
- Generación de HTML para conversión documental a web: la salida en HTML completo permite alimentar directamente visores o pipelines de renderizado.
- Análisis de calidad de OCR estructural: la "Smoke24 structural gate" sugiere su uso como banco de pruebas para validar esqueleto, anidamiento y asignación de celdas en documentos de prueba.
- Prototipado de extracción de tablas complejas: para equipos que ya despliegan `Chitrapathak-2` y quieren añadir capacidad estructural sin reentrenar el base, el adaptador se carga con PEFT y mantiene el resto de capacidades del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo menciona que el adaptador supera una "Smoke24 structural gate" (esqueleto, colocación anidada y asignación de celdas), sin cifras numéricas ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base `Chitrapathak-2` cargado en bfloat16, no del adaptador (~0,2 GB).
- GPU recomendadas: no disponible; el ejemplo de carga usa `torch_dtype="bfloat16"`, lo que sugiere GPU con soporte bfloat16 (Ampere o superior).
- Cabe en GPU de consumo: no disponible; depende del tamaño del base, que no se especifica.
- Opciones de despliegue: carga mediante `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`) y `peft` (`PeftModel`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| snxtyle/structor | Adaptador LoRA sobre Chitrapathak-2 | No disponible (repo ~0,2 GB) | No disponible | other | Experimental |
| snxtyle/decoran | Adaptador LoRA (mencionado por el autor como referencia) | No disponible | No disponible | No disponible | No disponible |
| Final HTML SFT 05132 | Checkpoint SFT HTML (linaje del autor) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar parámetros, contexto, rendimiento ni licencia frente a alternativas externas de la misma categoría; el propio autor propone comparar contra `snxtyle/decoran` y el SFT HTML 05132 en paneles compartidos, pero no se publican resultados.

## Limitaciones y advertencias

- Modelo experimental de investigación: el autor declara explícitamente que no es una promoción a producción.
- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el base `Chitrapathak-2` y aplicar PEFT; no funciona de forma aislada.
- Licencia "other": no se especifican los términos exactos de uso comercial; es necesario consultar la licencia del repositorio y la del modelo base antes de cualquier uso en producción.
- Riesgo de sobreajuste estructural: el propio nombre ("Structural Overfit V3") indica que el entrenamiento está orientado a sobreajustar la estructura; puede degradar en documentos fuera de la distribución de entrenamiento.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado; en tareas de reconstrucción de tablas, la generación de HTML puede producir celdas o spans inexistentes si la imagen es ambigua.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni la lista exacta de idiomas índicos soportados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia externa de validación.

## Enlaces

- Hugging Face: https://huggingface.co/snxtyle/structor
- Modelo base: https://huggingface.co/krutrim-ai-labs/Chitrapathak-2
- Adaptador de referencia mencionado por el autor: `snxtyle/decoran` (sin URL directa en la información disponible)
