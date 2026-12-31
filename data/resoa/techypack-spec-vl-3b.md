# resoa/techypack-spec-vl-3b

## Resumen
`resoa/techypack-spec-vl-3b` es un modelo de vision-lenguaje (VLM) especializado en conversion directa de fotos de prendas a un JSON estricto y validado por esquema denominado `GarmentSpecIR` v1.0, compatible con GarmentCode. Lo desarrolla el usuario `resoa` como un fine-tuning LoRA (r=16) sobre `Qwen/Qwen2.5-VL-3B-Instruct`, entrenado con 1.000 fotografias reales de prendas del conjunto Fashionpedia `train2020`. Su proposito es automatizar la generacion de "tech packs" y especificaciones tecnicas de confeccion a partir de una unica imagen de la prenda, con rechazo disciplinado a inventar vistas traseras no observadas.

El modelo pertenece a la fase "Stage C2" de un pipeline mayor, pensado para combinarse con otros modelos del mismo autor (`resoa/techypack-spec-fusion-1.5b` y `resoa/garment-landmarks-nano`) que abordan la fusion multi-foto front+back. Es relevante porque el control de calidad de prendas (apparel QC) y la generacion de documentacion tecnica suelen requerir amplias reglas de negocio y esquemas estrictos, y este modelo reduce el salto entre la imagen cruda y el JSON estructurado sin necesidad de un VLM de mayor tamano.

La arquitectura base es un transformer multimodal con vision, con aproximadamente 3B parametros en el modelo base; el adaptador LoRA ocupa 0.2 GB en el repositorio. El modelo esta publicado con licencia Apache-2.0 y solo admite entrada de una vista por imagen, hasta 336 px.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base: Qwen2.5-VL-3B-Instruct) con adaptador LoRA (r=16) |
| Parametros totales | Aproximadamente 3B (heredados del modelo base; el adaptador LoRA no altera el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (la model card no declara idiomas; el modelo base Qwen2.5-VL soporta chino e ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen2.5-VL-3B-Instruct`, un transformer multimodal con codificador de vision y decodificador de lenguaje. Sobre esa base se aplica un fine-tuning LoRA con rango r=16, entrenado con 1.000 fotografias reales de prendas del subset `train2020` de Fashionpedia. El objetivo de entrenamiento es emitir un objeto JSON `GarmentSpecIR` v1.0 valido frente a esquema, con campos de tipo de prenda, atributos de construccion y lista de materiales (BOM trims). No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset, ni si se aplico RLHF, DPO o preferencias humanas.

La innovacion tecnica declarada es la disciplina de rechazo ("honest refusal"): cuando la vista trasera no puede observarse, el modelo marca `back_view.inferred_default = true` en lugar de alucinar detalles no presentes. El propio autor advierte que el modelo se entrena con recortes de una sola vista (maximo 336 px) y que la fusion front+back se delega a modelos complementarios del mismo autor.

## Capacidades
- Generacion de texto estructurado en JSON a partir de una imagen de prenda, validado frente al esquema `GarmentSpecIR` v1.0.
- Clasificacion de tipo de prenda en 13 clases (precisión reportada de 76,67% en el conjunto de validacion).
- Extraccion de atributos de construccion (costuras, cordones, cuellos, etc.), con F1 de 0,5520.
- Extraccion de lista de materiales y adornos (BOM trims), con F1 de 0,6295.
- Marcado honesto de vistas traseras no observadas (`back_view.inferred_default = true`).
- Salida compatible con GarmentCode (generacion de patrones a partir de la especificacion).
- No se reportan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues en la informacion disponible.
- No se reporta modo de pensamiento (etiquetas think) ni soporte de audio.

## Casos de uso
- **Generacion automatica de tech packs**: introduciendo una foto de una prenda se obtiene un JSON `GarmentSpecIR` que un sistema de gestion de producto (PLM) puede consumir directamente para crear la ficha tecnica, reduciendo trabajo manual.
- **Control de calidad (apparel QC) en recepcion de mercancia**: validar si la prenda recibida cumple la especificacion esperada comparando la foto contra el JSON de referencia; el F1 de BOM trims (0,6295) es un indicador razonable para tamices iniciales.
- **Catalogacion masiva de ecommerce**: clasificar 13 tipos de prenda y extraer atributos de construccion de forma automatica para miles de imagenes de catalogo antes de su publicacion.
- **Generacion de patrones con GarmentCode**: alimentar el pipeline de GarmentCode con el JSON generado por el modelo para producir patrones parametrizados a partir de una foto de prenda.
- **Fusion multi-foto front+back**: usar este modelo junto con `resoa/techypack-spec-fusion-1.5b` y `resoa/garment-landmarks-nano` para combinar vistas frontales y traseras en una unica especificacion coherente.
- **Preprocesado de pipelines de inspeccion visual industrial**: extraer una representacion estandarizada de la prenda que alimente un segundo modelo especializado (defectos, mediciones, etc.) sin necesidad de conocer el dominio a fondo en el sistema consumidor.
- **Validacion de coherencia de documentacion de proveedores**: comprobar que un JSON de especificacion reclamado por un proveedor coincide con lo que muestra una foto del producto recibido, usando el esquema `GarmentSpecIR` como contrato.

## Benchmarks y rendimiento
Evaluacion comparativa sobre 60 fotos de prendas del conjunto `val2020` de Fashionpedia, estrictamente disjuntas a nivel de imagen:

| Metrica | Qwen2.5-VL-3B-Instruct zero-shot | resoa/techypack-spec-vl-3b (LoRA) | Delta |
|---|---:|---:|---:|
| Esquema `GarmentSpecIR` estricto valido | 86,67% | 100,00% | +13,33% |
| Precision en tipo de prenda (13 clases) | 13,33% | 76,67% | +63,34% |
| Flag `back_view.inferred_default` honesto | 86,67% | 100,00% | +13,33% |
| F1 de atributos de construccion | 0,0000 | 0,5520 | +0,5520 |
| F1 de BOM trims | 0,3389 | 0,6295 | +0,2906 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 7-8 GB en fp16/bf16 para el modelo base de 3B (estimacion razonable segun el tamano del modelo; no confirmada en la informacion disponible). En cuantizacion de 8 bits, aproximadamente 3,5-4 GB; en 4 bits, aproximadamente 2-2,5 GB (estimaciones orientativas no verificadas en la model card).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (por ejemplo RTX 3070 Ti, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, A10, L4); para cuantizacion 4 bits puede caber en GPU de 4-6 GB.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 (con cuantizacion en varios casos).
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (cuando existan pesos GGUF, no disponibles en el repositorio), transformers con `peft` para cargar el adaptador LoRA sobre el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resoa/techypack-spec-vl-3b | Aprox. 3B (base Qwen2.5-VL-3B) + LoRA r=16 | No disponible | Esquema valido 100%, tipo de prenda 76,67%, BOM F1 0,6295 | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-VL-3B-Instruct (sin fine-tuning) | Aprox. 3B | No disponible | Esquema valido 86,67%, tipo de prenda 13,33%, BOM F1 0,3389 | Apache-2.0 | Hugging Face |
| resoa/techypack-spec-fusion-1.5b (modelo complementario del mismo autor) | Aprox. 1,5B | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Modelos VLM genericos de ~3B (otras familias, p. ej. PaliGemma, LLaVA) | Aprox. 3B | Variable | No disponible (no comparables directamente a la tarea de extraccion de `GarmentSpecIR`) | Variable | Variable |

La comparativa directa mas solida es frente al modelo base sin fine-tuning: el LoRA mejora todos los indicadores reportados, con un salto particularmente grande en precision de tipo de prenda (+63,34 puntos) y en F1 de atributos de construccion (de 0 a 0,5520).

## Limitaciones y advertencias
- **Solo vista unica**: el modelo se entreno con recortes de una sola vista de prenda (maximo 336 px). Para fusionar vistas frontales y traseras hay que combinarlo con `resoa/techypack-spec-fusion-1.5b` y `resoa/garment-landmarks-nano`.
- **Riesgo de alucinacion en atributos invisibles**: el peso interno del tejido (GSM) y las construcciones de forro ocultas no pueden observarse desde una foto exterior; el autor recomienda confirmarlos con un disenador tecnico. El flag `back_view.inferred_default` cubre solo la vista trasera, no otros atributos internos.
- **Rendimiento aun modesto**: F1 de 0,5520 en atributos de construccion y 76,67% en tipo de prenda indican que la salida es util como punto de partida pero no sustituye revision humana en produccion.
- **Idiomas no declarados**: no hay informacion sobre idiomas soportados; se asume herencia del modelo base (ingles y chino en la practica), no confirmado en la model card.
- **Resolucion limitada**: recortes de hasta 336 px; detalles finos de costura o acabado pueden perderse.
- **Cero descargas y cero likes** en el momento de la consulta: no hay evidencia publica de uso en produccion.
- **Licencia Apache-2.0**: permite uso comercial con atribucion y sin restricciones copyleft, pero el autor no ofrece garantia sobre la idoneidad del modelo para aplicaciones de seguridad o conformidad normativa.
- **Integracion con GarmentCode**: la salida JSON es compatible con el esquema `GarmentSpecIR` v1.0, pero no se documenta la version exacta de GarmentCode soportada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/resoa/techypack-spec-vl-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Modelo complementario de fusion: https://huggingface.co/resoa/techypack-spec-fusion-1.5b
- Modelo complementario de landmarks: https://huggingface.co/resoa/garment-landmarks-nano
- Dataset Fashionpedia (referenciado en la model card, no enlazado explicitamente): no disponible en la informacion proporcionada.
