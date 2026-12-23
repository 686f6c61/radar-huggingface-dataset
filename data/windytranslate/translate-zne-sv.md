# WindyTranslate/translate-zne-sv

## Resumen

`WindyTranslate/translate-zne-sv` es un modelo de traducción automática neuronal del par zande (código ISO `zne`) a sueco (`sv`), publicado por Windstorm Labs dentro de su catálogo abierto de modelos. Se trata de un fine-tune de `Helsinki-NLP/opus-mt-zne-sv`, el modelo Marian de OPUS-MT entrenado por el grupo de investigación de la Universidad de Helsinki, que a su vez deriva de la familia Opus-MT de traducción multilingüe.

La modificación consiste en un ajuste LoRA entrenado sobre datos de corpus paralelo y fusionado posteriormente en los pesos base mediante el método interno `windy-hallmark`. Según la model card, se modificaron 36 de los 254 tensores del modelo, con un delta máximo absoluto de 6,446e-05, verificado tensor a tensor frente al original el 26 de julio de 2026. El modelo tiene 71.418.810 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 0,3 GB.

Su relevancia es limitada y muy específica: cubre un par lingüístico de bajos recursos (zande, lengua ubanguiana hablada en Sudán del Sur, República Centroafricana y República Democrática del Congo) hacia sueco, un caso de uso poco frecuente en la oferta de modelos abiertos. El modelo no ha sido evaluado con benchmarks de calidad, por lo que su utilidad práctica debe validarse antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), seq2seq |
| Parametros totales | 71.418.810 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No incluidos en el repositorio; la model card menciona builds externos en CTranslate2 INT8 |
| Idiomas soportados | Zande (`zne`) como origen, sueco (`sv`) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática neuronal, heredada directamente de `Helsinki-NLP/opus-mt-zne-sv`. No incorpora innovaciones arquitectónicas propias: la única diferencia respecto al modelo original es el ajuste LoRA fusionado en los pesos.

El proceso de fine-tuning empleó el método `windy-hallmark` sobre datos de corpus paralelo, aunque la model card no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La verificación de cambios se realizó a nivel de tensor, no de fichero, porque los contenedores safetensors y `.bin` producen hashes distintos aunque los tensores sean idénticos. La model card advierte explícitamente de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado.

## Capacidades

- Traducción de texto de zande a sueco en una única dirección.
- Generación de texto seq2seq mediante `AutoModelForSeq2SeqLM` de transformers.
- Procesamiento por lotes con padding mediante el tokenizador incluido.
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible` en el Hub).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento con etiquetas think.
- Capacidad multilingüe limitada estrictamente al par `zne`-`sv`.

## Casos de uso

- Traducción de documentación humanitaria: organizaciones que operan en Sudán del Sur o la República Centroafricana pueden traducir materiales de campo del zande al sueco para informes internos o publicaciones de donantes, aprovechando que el modelo cubre un par lingüístico con escasa cobertura comercial.
- Localización de contenido para comunidades diaspóricas: traducción de textos comunitarios, avisos administrativos o material educativo del zande al sueco para residentes zande en Suecia.
- Procesamiento de corpus de investigación lingüística: investigadores en lenguas ubanguianas pueden usar el modelo para generar traducciones preliminares de corpus zande y compararlas con traducciones humanas de referencia.
- Preprocesado en pipelines de datos: integración en un pipeline de transformers para traducir lotes de documentos zande a sueco antes de aplicar análisis posteriores (clasificación, búsqueda semántica), gracias a la carga directa con `AutoModelForSeq2SeqLM`.
- Traducción asistida en entornos sin conexión: al ocupar 0,3 GB en safetensors y tener 71 millones de parámetros, el modelo puede desplegarse en máquinas modestas o entornos aislados donde no hay acceso a APIs comerciales de traducción.
- Prototipado de servicios de traducción para pares de bajos recursos: sirve como punto de partida para equipos que quieran evaluar la viabilidad de un servicio de traducción zande-sueco antes de invertir en un modelo entrenado desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo "not yet scored": no se ha ejecutado ninguna evaluación de calidad, y la verificación de diferencias respecto al original es una afirmación sobre procedencia, no sobre calidad de traducción.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB para los pesos (71,4 millones de parámetros), más el overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU con 1 GB o más.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia aceptable para un modelo de este tamaño. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer sin problemas, incluidas GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (método documentado en la model card), CTranslate2 en INT8 (mencionado como build externo no incluido en el repositorio), y servidores de inferencia compatibles con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-zne-sv | 71,4 M | No disponible | Sin evaluar | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-zne-sv | No disponible | No disponible | No disponible en la información | Apache 2.0 | Hugging Face |
| Otros modelos Opus-MT para pares de bajos recursos | Variable (típicamente 70-80 M) | No disponible | No disponible en la información | Apache 2.0 | Hugging Face |

La comparativa más directa es con el modelo base `Helsinki-NLP/opus-mt-zne-sv`, del que este fine-tune deriva. No se dispone de datos de rendimiento de ninguno de los dos en la información proporcionada, por lo que no es posible establecer qué versión traduce mejor.

## Limitaciones y advertencias

- Dirección única: solo traduce de zande a sueco; no soporta la dirección inversa.
- Sin evaluación de calidad: no se ha ejecutado ningún benchmark, por lo que no hay evidencia de que el fine-tuning mejore la traducción respecto al modelo base.
- Riesgo de alucinación y errores de traducción: al ser un modelo Marian de 71 millones de parámetros entrenado para un par de bajos recursos, es probable que produzca traducciones inexactas o incoherentes en textos fuera del dominio del corpus de entrenamiento; no hay datos para cuantificarlo.
- Sesgos: no se documentan sesgos conocidos, pero el corpus paralelo de OPUS puede introducir sesgos de dominio (textos religiosos, políticos o administrativos) que se reflejen en las traducciones.
- Limitaciones de contexto: la longitud máxima de contexto no está documentada; los modelos Marian de esta familia suelen tener límites de unas pocas decenas o centenares de tokens, lo que restringe la traducción de documentos largos sin segmentación previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; la model card incluye el aviso de atribución exigido a Helsinki-NLP como autor original.
- Caveat para producción: la model card advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning, y de que la verificación de pesos solo acredita procedencia. No se recomienda su uso en producción sin una evaluación previa con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-zne-sv
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zne-sv
- Ficha del catálogo de Windstorm Labs: https://windytranslate.com/models/translate-zne-sv
- Aplicación web Windy Traveler: https://windytraveler.com
