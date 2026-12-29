# t-suun/gemma-4-12B-it-abliterated

## Resumen

Gemma-4-12B-it Abliterated es una version de rechazo reducido (abliterated) del modelo google/gemma-4-12B-it, publicada por el usuario t-suun. El proceso de "abliteration" elimina o atenua las direcciones de activacion asociadas a la negativa a responder, de modo que el modelo deja de rechazar peticiones por palabras clave sin reentrenar los pesos desde cero. En la model card se reporta una reduccion de rechazos del 99/100 al 11/100 sobre la muestra `mlabonne/harmful_behaviors` (`test[:100]`).

El autor presenta el checkpoint como el resultado de la prueba 45 de 100 de una busqueda con Optuna, seleccionada por ser el "codo" de Pareto entre reduccion de rechazos y divergencia KL (0.0734). Se afirma que las puntuaciones de IFEval y GSM8K se mantienen sin cambios (delta de 0.0 puntos), lo que sugiere que la intervencion preserva las capacidades de instrucciones y matematicas del modelo base.

Es relevante ahora porque los modelos abliterated se usan en investigacion de red-teaming, evaluacion de seguridad y despliegues donde se necesita menos friccion en respuestas a solicitudes sensibles pero legitimas. La licencia declarada es Apache-2.0 y los pesos se distribuyen en BF16 con safetensors, compatibles con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la configuracion interna en la informacion disponible) |
| Parametros totales | 12B (segun el identificador del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repositorio; no se listan otras cuantizaciones publicadas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it y se modifica mediante una tecnica de abliteration implementada con la libreria Heretic-LLM, que el autor etiqueta como "ARA". El metodo busca direcciones de rechazo en las activaciones y las suprime, ajustando los pesos para reducir la tasa de negativas sin un ciclo completo de fine-tuning supervisado. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en esta variante.

La seleccion de hiperparametros se realizo con Optuna, evaluando 100 pruebas y quedandose con la Trial 45 por su equilibrio entre reduccion de rechazos y divergencia KL. La metrica de rechazos se midio con `heretic.scorers.keyword_rate.KeywordRate` sobre `mlabonne/harmful_behaviors`, y la KL se calculo sobre `mlabonne/harmless_alpaca`. No se aportan detalles sobre la arquitectura interna de Gemma 4, como atencion lineal o decodificacion especulativa, en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles con instrucciones, heredada del modelo base Gemma-4-12B-it.
- Razonamiento y resolucion de problemas matematicos: la model card indica que GSM8K no se degrada (delta 0.0 puntos).
- Seguimiento de instrucciones: IFEval se mantiene sin cambios (delta 0.0 puntos).
- Menor tasa de rechazos por palabras clave: 11/100 frente a 99/100 del base en la muestra evaluada.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con transformers.
- No se mencionan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve para probar defensas y medir como responde un sistema cuando se reduce la tasa de rechazo, gracias a la metrica comparativa 99/100 frente a 11/100 documentada.
- Investigacion sobre alineacion y abliteration: permite reproducir y comparar metodos de supresion de direcciones de rechazo usando las mismas metricas (keyword rate y KL) reportadas por el autor.
- Generacion de contenido creativo sin friccion: escritura de ficcion o guiones con tematicas sensibles donde el modelo base rechazaria la peticion por palabras clave, manteniendo IFEval estable.
- Evaluacion de robustez de filtros: integracion en pipelines de moderacion para estudiar falsos positivos y falsos negativos frente a un modelo sin censura.
- Desarrollo de asistentes internos con requisitos de compliance propios: al poder desplegarse localmente en BF16, el equipo aplica su propia capa de moderacion en lugar de depender de la del modelo.
- Analisis de sesgo y comportamiento: comparacion directa entre el modelo base y la variante abliterated para cuantificar cambios en distribucion de respuestas (KL 0.0734).

## Benchmarks y rendimiento

| Metrica | Base google/gemma-4-12B-it | Variante abliterated (Trial 45) | Delta |
|---|---|---|---|
| Tasa de rechazo (keyword rate, n=100) | 99/100 | 11/100 | −88 puntos (−88.9% relativo) |
| KL divergence (harmless_alpaca, test[:100]) | 0 (referencia) | 0.0734 | no aplica |
| IFEval | no disponible | no disponible | 0.0 puntos |
| GSM8K | no disponible | no disponible | 0.0 puntos |

No se han publicado resultados absolutos de MMLU, HumanEval u otros benchmarks en la informacion disponible; solo se reportan deltas de IFEval y GSM8K y las metricas de rechazo y KL descritas.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 24 GB solo para los pesos de 12B, mas memoria para KV cache y activaciones; en la practica se recomienda 32 GB o mas para inferencia comoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para BF16 sin cuantizar.
- GPU de consumo: una RTX 4090 (24 GB) puede ajustar los pesos en BF16 pero con poco margen para contexto largo; en consumer se recomienda cuantizacion (no se publican GGUF en el repositorio).
- Opciones de despliegue: transformers (libreria declarada), servidores compatibles con endpoints; no se listan archivos GGUF, por lo que llama.cpp u Ollama requeririan conversion propia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (n=100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| t-suun/gemma-4-12B-it-abliterated | 12B | no disponible | 11/100 | Apache-2.0 | Hugging Face |
| google/gemma-4-12B-it (base) | 12B | no disponible | 99/100 | Apache-2.0 (segun este repo) | Hugging Face |
| Otras variantes abliterated de Gemma | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otras variantes abliterated ni de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor la marca como "Research release" y recomienda anadir moderacion independiente antes de cualquier despliegue con usuarios finales.
- La reduccion de rechazos implica mayor probabilidad de generar contenido sensible o danino; el modelo no incorpora salvaguardas equivalentes a las del base.
- La evaluacion se limita a 100 muestras de `mlabonne/harmful_behaviors`, una muestra pequena que puede no representar el comportamiento general.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion y sesgos heredados del modelo base; no se documentan evaluaciones especificas en la informacion disponible.
- Aunque la licencia declarada es Apache-2.0, conviene revisar los terminos originales de google/gemma-4-12B-it antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria ni historial de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t-suun/gemma-4-12B-it-abliterated
- Repositorio de pesos: https://huggingface.co/t-suun/gemma-4-12B-it-abliterated/tree/main
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
