# WindyTranslate/translate-zai-es

## Resumen

`translate-zai-es` es un modelo de traducción automática neuronal del par lingüístico `zai` a `es`, publicado por WindyTranslate (Windstorm Labs) dentro de su catálogo abierto de modelos. Se trata de un fine-tune del modelo base `Helsinki-NLP/opus-mt-zai-es`, desarrollado originalmente por el grupo de investigación Language Technology de la Universidad de Helsinki, y distribuido bajo licencia Apache 2.0.

El modelo emplea la arquitectura Marian (transformer encoder-decoder para traducción automática) y se distribuye en formato safetensors, listo para cargarse con la librería `transformers` mediante `AutoModelForSeq2SeqLM`. Cuenta con 68.983.599 parámetros y un tamaño de repositorio de 0,3 GB.

Su relevancia es limitada pero concreta: cubre un par de idiomas poco representado (`zai`, típicamente asociado al zazaki o dimli, una lengua iraní) y ofrece una alternativa ligera y desplegable en hardware modesto. Conviene señalar que el autor indica explícitamente que el modelo no ha sido evaluado con benchmarks de calidad; la única verificación disponible es de procedencia de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 68.983.599 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; el autor menciona builds CTranslate2 INT8 externos no incluidos) |
| Idiomas soportados | `zai` (origen) y `es` (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder diseñado específicamente para traducción automática neuronal, con atención estándar y vocabulario específico del par lingüístico. El modelo base, `Helsinki-NLP/opus-mt-zai-es`, procede del proyecto OPUS de la Universidad de Helsinki y fue entrenado sobre corpus paralelos multilingües recopilados en el ecosistema OPUS.

El fine-tune aplicado por WindyTranslate utiliza un método denominado `windy-hallmark`: un ajuste LoRA entrenado sobre datos de corpus paralelo y posteriormente fusionado en los pesos base. Según la model card, se modificaron 36 de los 254 tensores del modelo, con un delta absoluto máximo de peso de 6,590e-05, verificado tensor a tensor contra el original el 26 de julio de 2026. No se detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos no están disponibles.

## Capacidades

- Traducción automática unidireccional de `zai` a `es`.
- Generación de texto secuencia a secuencia mediante `generate()` de `transformers`.
- Procesamiento por lotes (batching) con tokenizador incluido y padding.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (etiquetas think) ni de visión o audio.
- Capacidad multilingüe limitada al par `zai`-`es`; no se documentan otros idiomas.

## Casos de uso

- Traducción de documentación comunitaria: el modelo puede traducir textos en `zai` a español para proyectos de preservación lingüística, gracias a su tamaño reducido (69 M de parámetros) que permite ejecutarlo en CPU.
- Integración en pipelines de localización: al cargarse con `AutoModelForSeq2SeqLM`, puede insertarse en flujos de procesamiento por lotes que traduzcan ficheros de subtítulos o cadenas de interfaz de `zai` a `es`.
- Servicio de traducción de bajo coste: su huella de 0,3 GB y su arquitectura Marian lo hacen apto para despliegues en contenedores ligeros o entornos con recursos limitados.
- Prototipado de aplicaciones de traducción: sirve como punto de partida para desarrolladores que necesiten un modelo base funcional del par `zai`-`es` antes de evaluar alternativas más grandes.
- Traducción de contenido web o foros: puede procesar textos cortos de usuarios en `zai` hacia español en aplicaciones de moderación o accesibilidad.
- Investigación en lenguas de bajos recursos: el modelo puede utilizarse como referencia o línea base en estudios sobre traducción automática para lenguas iraníes poco representadas, siempre que se tenga en cuenta la ausencia de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo "no ha sido puntuado" y que no se ha ejecutado ningún benchmark de calidad; la verificación de pesos es una declaración de procedencia, no de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,28 GB solo para pesos (69 M de parámetros × 4 bytes), más overhead de activaciones; en la práctica, menos de 1 GB.
- VRAM estimada en FP16/BF16: aproximadamente 0,14 GB para pesos; cabe holgadamente en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier modelo, e incluso en CPU y dispositivos de borde.
- Opciones de despliegue: `transformers` (safetensors), y según el autor existen builds de CTranslate2 INT8 fuera de este repositorio; no se incluyen ficheros GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-zai-es | 68.983.599 | no disponible | `zai` → `es` | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-zai-es | no disponible | no disponible | `zai` → `es` | Apache 2.0 | Hugging Face |
| Otros modelos Marian de OPUS (p. ej. pares iraníes) | ~70-80 M típicamente | no disponible | pares específicos | Apache 2.0 / CC-BY | Hugging Face |

La alternativa más directa es el modelo base `Helsinki-NLP/opus-mt-zai-es`, del que este deriva mediante fine-tune LoRA fusionado. No se dispone de datos de rendimiento comparativo entre ambos. No se han identificado en la información proporcionada otros modelos comparables específicos del par `zai`-`es`.

## Limitaciones y advertencias

- Dirección única: solo traduce de `zai` a `es`; no soporta la dirección inversa.
- Sin evaluación de calidad: no se ha ejecutado ningún benchmark, por lo que no hay evidencia publicada de la calidad de traducción.
- Cambios de peso mínimos: el delta máximo de peso es de 6,590e-05 en 36 de 254 tensores, lo que sugiere un ajuste muy conservador; el efecto real sobre la calidad es desconocido.
- Sesgos: no disponibles; no se documenta análisis de sesgos.
- Riesgo de alucinación: inherente a los modelos de traducción neuronal, sin cuantificación disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; la model card incluye el aviso de atribución a Helsinki-NLP.
- Caveat de producción: el autor advierte que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning; no se recomienda su uso en producción sin evaluación previa propia.
- Longitud de contexto: no documentada; los modelos Marian suelen tener límites de secuencia relativamente cortos, pero este dato no está confirmado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-zai-es
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zai-es
- Catálogo del autor: https://windytranslate.com/models/translate-zai-es
- Aplicación web del autor: https://windytraveler.com
