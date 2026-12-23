# WindyTranslate/translate-zne-es

## Resumen

translate-zne-es es un modelo de traduccion automatica neuronal del par zne a es (zande a espanol), publicado por WindyTranslate (Windstorm Labs) como parte de su catalogo abierto de modelos. Se trata de un fine-tune mediante LoRA del modelo Helsinki-NLP/opus-mt-zne-es de la familia OPUS-MT de la Universidad de Helsinki, con los pesos de la LoRA fusionados en los pesos base. El resultado es un modelo seq2seq de arquitectura Marian, con 71.698.908 parametros, distribuido en formato safetensors y cargable directamente con transformers.

El modelo resuelve una tarea muy especifica: traduccion unidireccional de zande (lengua ubanguiana hablada en Republica Centroafricana, Republica Democratica del Congo y Sudan del Sur) a espanol. Su relevancia es limitada pero clara para nichos de traduccion de lenguas de bajos recursos, donde las opciones comerciales son practicamente inexistentes. El autor advierte explicitamente que el modelo no ha sido evaluado con benchmarks de calidad y que las modificaciones de pesos son de magnitud muy pequena (delta maximo absoluto de 6,638e-05 en 36 de 254 tensores).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 71.698.908 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio (la model card menciona builds CTranslate2 INT8 en otros repositorios) |
| Idiomas soportados | zne (origen) a es (destino), unica direccion |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Marian de OPUS-MT: un transformer encoder-decoder con atencion estandar, disenado especificamente para traduccion automatica. El modelo base Helsinki-NLP/opus-mt-zne-es fue entrenado por el grupo Language Technology de la Universidad de Helsinki sobre corpus paralelos de OPUS. WindyTranslate aplico un fine-tune LoRA sobre datos de corpus paralelo, con el metodo denominado "windy-hallmark", y fusiono los adaptadores en los pesos base.

Segun la model card, se modificaron 36 de 254 tensores, con un delta maximo absoluto de peso de 6,638e-05, verificado tensor a tensor contra el original el 26 de julio de 2026. No se detalla el numero de tokens de entrenamiento, la composicion del corpus paralelo utilizado ni si hubo etapas de RLHF o DPO (en traduccion no es habitual). Tampoco se especifica la configuracion de la LoRA (rango, alpha, modulos objetivo).

## Capacidades

- Traduccion de texto unidireccional de zne a es.
- Generacion de texto seq2seq mediante el pipeline de traduccion de transformers.
- Compatible con la API de endpoints de Hugging Face (tag endpoints_compatible).
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento ni de capacidades de agente.
- No tiene capacidades multimodales (ni vision ni audio).
- No se documenta soporte multilingue adicional: el modelo esta restringido al par zne-es.

## Casos de uso

- Traduccion de documentacion humanitaria y administrativa: el modelo puede traducir textos de intervencion en zonas donde se habla zande, aprovechando que el modelo base OPUS-MT fue entrenado con corpus paralelos de dominios como salud, gobierno y ayuda humanitaria.
- Localizacion de contenido web o aplicaciones para comunidades zande: integrable en un pipeline de traduccion por lotes mediante transformers, con la ventaja de que el modelo pesa unos 0,3 GB y se puede desplegar en CPU.
- Traduccion de materiales educativos: permite generar versiones en espanol de textos escolares o guias de formacion, aunque la ausencia de evaluacion de calidad exige revision humana.
- Preservacion y difusion de textos en zande: util para investigadores que necesiten una primera traduccion aproximada de corpus en esta lengua de bajos recursos hacia una lengua mayoritaria.
- Pretraduccion asistida para traductores humanos: el modelo puede generar un borrador que un traductor profesional revise, reduciendo el tiempo de trabajo en un par linguistico sin herramientas comerciales.
- Integracion en aplicaciones de mensajeria o atencion ciudadana en regiones de habla zande: con despliegue en CPU y latencia baja, puede servir como capa de traduccion en tiempo real para comunicaciones basicas, siempre con supervision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "Not yet scored. No quality benchmark has been run on this model yet." La verificacion de diferencias de pesos respecto al original es una declaracion de procedencia, no de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB de pesos, mas overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: alrededor de 0,15 GB de pesos.
- GPU recomendadas: cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer sin problemas, incluidas GPUs integradas con suficiente RAM del sistema.
- Opciones de despliegue: transformers con AutoModelForSeq2SeqLM (documentado en la model card), servidores de inferencia compatibles con transformers (TGI), y CTranslate2 INT8 si se dispone de un build externo (la model card menciona que otros builds, incluido CTranslate2 INT8, no estan en este repositorio).
- Latencia y throughput estimados: no disponibles. Por el tamano (71,7 M de parametros) y la arquitectura Marian, es esperable una latencia baja en CPU y muy baja en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-zne-es | 71,7 M | no disponible | sin evaluar | apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-zne-es | ~71,7 M (modelo base) | no disponible | no disponible en esta ficha | apache-2.0 | Hugging Face |
| Otros OPUS-MT del par zne | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes. La diferencia documentada entre translate-zne-es y su modelo base es la modificacion de 36 tensores con un delta maximo de 6,638e-05; no hay evidencia publicada de que esa modificacion mejore la calidad de traduccion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al derivar de OPUS-MT, hereda los sesgos de los corpus paralelos de OPUS, que suelen estar dominados por textos biblicos, administrativos y de ayuda humanitaria.
- Riesgo de alucinacion: en traduccion automatica seq2seq el riesgo se manifiesta como omisiones, repeticiones o traducciones inventadas en segmentos con vocabulario fuera de dominio; no hay evaluacion que lo cuantifique.
- Limitaciones de contexto o idioma: una unica direccion zne a es; no se documenta la longitud maxima de contexto. El zande es una lengua de bajos recursos, por lo que la cobertura lexica y gramatical del modelo base es limitada.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion; la model card incluye el aviso de atribucion requerido a Helsinki-NLP/opus-mt-zne-es.
- Caveats para produccion: el modelo no ha sido evaluado con ningun benchmark de calidad; la model card advierte que la calidad no es monotona con el tamano del modelo ni con la cantidad de fine-tuning. Para uso en produccion se recomienda revision humana y evaluacion propia con un conjunto de prueba representativo.
- El repositorio solo contiene un build de transformers en safetensors; no incluye builds CTranslate2 INT8 ni otros formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-zne-es
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zne-es
- Catalogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-zne-es
- Aplicacion web Windy Traveler: https://windytraveler.com
