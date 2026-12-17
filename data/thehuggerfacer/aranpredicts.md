# TheHuggerFacer/AranPredicts

## Resumen

AranPredicts es un modelo de tipo multiple-choice publicado por el usuario TheHuggerFacer en Hugging Face, orientado a tareas financieras: identificacion de eventos corporativos, clasificacion de la postura de politica monetaria de bancos centrales y analisis de sentimiento hacia entidades nombradas en titulares financieros. Recibe un pasaje y entre 2 y 16 opciones, y devuelve la opcion seleccionada, su indice y una puntuacion por candidato (no calibrada).

El modelo se distribuye en formato safetensors con codigo personalizado (`trust_remote_code=True`) y requiere `transformers==5.5.4`. Los metadatos del Hub indican 7.981.939.473 parametros, lo que lo situa en la categoria de modelos de aproximadamente 8B, con un tamano de repositorio de 32,1 GB y una descarga de aproximadamente 16,1 GB. Su relevancia practica radica en que el autor publica una evaluacion detallada sobre SEntFiN (14.318 pares titular-entidad) que incluye control de sensibilidad al orden de las opciones, un aspecto habitualmente omitido en este tipo de modelos.

La ficha se elabora a partir de la informacion disponible en el Hub y en la model card; no se dispone de paper, blog tecnico ni repositorio de codigo independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de transformers con codigo personalizado; no se detalla si es transformer denso, MoE u otra) |
| Parametros totales | 7.981.939.473 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se mencionan GGUF, AWQ, GPTQ ni similares) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | multiple-choice |
| Libreria | transformers (version recomendada 5.5.4) |
| Tamano del repositorio | 32,1 GB (descarga aproximada de 16,1 GB) |
| Requiere codigo remoto | si (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: la model card no especifica si se trata de un transformer denso, un modelo con mezcla de expertos, una arquitectura hibrida o un modelo derivado de otro checkpoint. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras fases de ajuste. El unico dato estructural relevante es que el modelo expone una interfaz de multiple-choice mediante un metodo `predict` propio implementado en `modeling_aranpredicts.py`, que acepta un parametro `steps` (por defecto 5, con opcion de `steps=1` para inferencia mas rapida), un parametro `seed` y un parametro `readout` con valores `candidate` (por defecto) y `mean`.

La model card indica que la version publicada corresponde a "regular inference only", y que existen resultados etiquetados como "Private architecture" que son solo para comparacion y no se pueden reproducir con la descarga. Esto sugiere que el autor mantiene una variante no publica con un esquema de inferencia distinto, pero no se aportan detalles tecnicos sobre en que consiste. La evaluacion sobre SEntFiN se realizo con cinco arranques y guia 7 (five starts and guidance 7), lo que apunta a un procedimiento de muestreo o busqueda iterativa en lugar de una simple pasada forward, aunque no se documenta el mecanismo exacto.

## Capacidades

- Clasificacion multiple-choice sobre texto financiero con entre 2 y 16 opciones por consulta.
- Identificacion del evento anunciado por una empresa a partir de un pasaje.
- Clasificacion de la postura de politica monetaria de comunicados de bancos centrales (por ejemplo, hawkish, neutral, dovish).
- Analisis de sentimiento hacia una entidad nombrada en titulares financieros, con la posibilidad de especificar la entidad de interes en la pregunta cuando aparecen varias.
- Devolucion de la opcion elegida, su indice base cero y una puntuacion por cada opcion en el orden suministrado; las puntuaciones no estan calibradas.
- Control de sensibilidad al orden: la evaluacion publicada mide el cambio de eleccion al reordenar las opciones.
- Inferencia configurable en coste: `steps=1` para prediccion rapida y `steps=5` (por defecto) para mayor calidad.
- No se documentan capacidades de generacion libre de texto, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion de sentimiento hacia entidades en titulares financieros: el modelo recibe el titular y una pregunta que nombra la entidad objetivo, junto con opciones positivo/neutral/negativo, y devuelve la etiqueta y su puntuacion. Es adecuado porque la evaluacion publicada sobre SEntFiN cubre exactamente este escenario con 14.318 pares titular-entidad.
- Monitorizacion de comunicados de bancos centrales: se introduce el parrafo del comunicado y opciones de postura (hawkish, neutral, dovish) para obtener una clasificacion automatica y trazable con indice y puntuaciones por opcion.
- Deteccion de eventos corporativos en noticias: a partir de un pasaje que describe un anuncio, el modelo selecciona entre opciones de tipo de evento (resultados, fusion, ampliacion de capital, cambio de consejero, etc.), util en pipelines de extraccion de eventos para bases de datos financieras.
- Enrutamiento y triaje de noticias en un agregador: clasificar cada noticia en categorias mutuamente excluyentes antes de asignarla a un analista o a un flujo de procesamiento posterior, aprovechando que el modelo admite hasta 16 opciones.
- Control de calidad de etiquetado humano: usar las puntuaciones por opcion como senal para detectar discrepancias entre la etiqueta anotada por un analista y la prediccion del modelo, y priorizar revisiones manuales en los casos de menor margen entre opciones.
- Evaluacion comparativa de modelos en tareas financieras: el protocolo publicado (orden fijo frente a orden aleatorio, con recuento de cambios de eleccion) sirve como plantilla reproducible para medir la robustez de otros clasificadores multiple-choice en el mismo dominio.
- Analisis de pares con entidades contrastadas: en titulares con dos entidades y etiquetas distintas, el modelo puede consultarse por separado para cada entidad, si bien la evaluacion muestra un rendimiento limitado en este caso (41,35% de acierto en ambos en el orden fijo).

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a la evaluacion sobre SEntFiN (14.318 pares titular-entidad unicos extraidos de 10.679 titulares, con duplicados colapsados y etiquetas conflictivas excluidas). La comparacion se realizo frente a Arbiter-8B v0.5, reutilizando sus predicciones guardadas.

| Modelo | Precision orden fijo | Precision orden aleatorio | Cambios de eleccion |
|---|---:|---:|---:|
| AranPredicts, 5 pasos (por defecto) | 11.796 (82,39%) | 11.753 (82,09%) | 383 (2,67%) |
| AranPredicts, 1 paso | 11.796 (82,39%) | 11.763 (82,16%) | 381 (2,66%) |
| AranPredicts, 5 pasos, lectura `mean` | 11.790 (82,34%) | 11.753 (82,09%) | 388 (2,71%) |
| AranPredicts, 1 paso, lectura `mean` | 11.797 (82,39%) | 11.775 (82,24%) | 393 (2,74%) |
| Arbiter-8B v0.5 | 10.947 (76,46%) | 11.238 (78,49%) | 878 (6,13%) |

Desglose por subgrupo (orden fijo y orden aleatorio):

| Grupo | N | AranPredicts fijo | Arbiter fijo | AranPredicts aleatorio | Arbiter aleatorio |
|---|---:|---:|---:|---:|---:|
| Una entidad | 7.843 | 85,31% | 80,01% | 85,21% | 81,82% |
| Varias entidades, misma etiqueta | 3.659 | 84,42% | 77,78% | 84,26% | 80,32% |
| Varias entidades, etiquetas distintas | 2.816 | 71,59% | 64,84% | 70,56% | 66,83% |
| Recall positivo | 5.054 | 86,96% | 93,93% | 86,70% | 91,51% |
| Recall neutral | 5.466 | 76,31% | 50,37% | 75,38% | 57,74% |
| Recall negativo | 3.798 | 85,04% | 90,76% | 85,60% | 91,02% |
| Ambas entidades correctas en pares contrastados | 948 | 41,35% | 25,63% | 40,40% | 29,54% |
| Misma prediccion en pares contrastados (menor es mejor) | 948 | 50,21% | 65,72% | 50,00% | 60,44% |

Resultados de la variante "Private architecture" (solo comparacion, no reproducible con la descarga):

| Lectura | Precision orden fijo | Precision orden aleatorio | Cambios de eleccion |
|---|---:|---:|---:|
| `candidate` | 11.789 (82,34%) | 11.756 (82,11%) | 412 (2,88%) |
| `mean` | 11.782 (82,29%) | 11.756 (82,11%) | 421 (2,94%) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 7.981.939.473 parametros, en bf16 los pesos ocupan aproximadamente 16 GB, lo que coincide con la descarga indicada de 16,1 GB; a esa cifra hay que sumar memoria para activaciones, tokenizador y el proceso de inferencia, por lo que se necesita holgura adicional.
- GPU recomendadas: no se especifican. Por tamano de pesos en bf16, encajan GPU de 24 GB o mas (por ejemplo, RTX 4090, A6000) con margen limitado, y GPU de 40-80 GB (A100, H100) para mayor comodidad y lotes mayores.
- Cabe en GPU de consumo: previsiblemente si en tarjetas de 24 GB en bf16 con cuidado en el uso de memoria, aunque el autor no lo confirma; no se documentan cuantizaciones que reduzcan el requisito.
- Opciones de despliegue: la model card solo documenta el uso con `transformers==5.5.4` y `AutoModelForMultipleChoice` con `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF o cuantizados limita estas alternativas.
- Latencia y throughput: no disponibles. La model card indica que `steps=1` produce una prediccion mas rapida que el valor por defecto de 5 pasos.
- Nota operativa: el codigo de inferencia es personalizado; la model card recomienda revisar `modeling_aranpredicts.py` antes de habilitar codigo remoto y fijar `revision` en ambos loaders a un mismo commit revisado para despliegues reproducibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SEntFiN orden fijo | SEntFiN orden aleatorio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AranPredicts | 7.981.939.473 | no disponible | 82,39% | 82,09% | no disponible | Hugging Face, safetensors, codigo remoto |
| Arbiter-8B v0.5 | no disponible en la informacion (la denominacion indica 8B) | no disponible | 76,46% | 78,49% | no disponible | Hugging Face (ternary/Arbiter-8B) |
| Otros modelos de clasificacion financiera multiple-choice | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion publicada es frente a Arbiter-8B v0.5, con resultados de SEntFiN. AranPredicts obtiene ventaja en precision global y en recall neutral, mientras que Arbiter-8B v0.5 obtiene mayor recall en positivo y negativo en ambos ordenes. No se dispone de comparaciones con modelos de la misma categoria fuera de ese par.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; la model card no incluye seccion de sesgos ni de usos prohibidos.
- Riesgo de alucinacion: el modelo es de seleccion entre opciones, no de generacion libre, por lo que el riesgo se traslada a elegir una opcion incorrecta con una puntuacion alta. Las puntuaciones son explicitamente no calibradas, asi que no deben interpretarse como probabilidades.
- Sensibilidad al orden: se observan 383 cambios de eleccion (2,67%) al reordenar las opciones, con una perdida neta de 43 respuestas correctas en el orden aleatorio. La evaluacion usa un unico orden alternativo por item, por lo que no cubre todas las permutaciones ni explica la causa.
- Limitacion en titulares con varias entidades y etiquetas distintas: la precision baja a 71,59% en orden fijo y el acierto simultaneo en pares contrastados es del 41,35%, con un 50,21% de predicciones identicas para ambas entidades.
- Recall neutral relativamente bajo (76,31% en orden fijo) frente a positivo (86,96%) y negativo (85,04%).
- Idioma: solo ingles. No hay soporte multilingue documentado.
- Licencia: no disponible en el Hub ni en la model card, por lo que no puede asumirse permiso de uso comercial sin consultar al autor.
- Dependencia de codigo remoto: requiere `trust_remote_code=True` y una version concreta de transformers (5.5.4); el codigo debe auditarse antes de ejecutarlo en produccion.
- Reproducibilidad: la evaluacion emplea sorteos aleatorios por item, de modo que una semilla fija en el ejemplo de inicio rapido puede dar resultados distintos; los resultados de la variante "Private architecture" no son reproducibles con la descarga.
- Ambito: el modelo esta disenado para clasificacion multiple-choice financiera; no se documentan capacidades generales de generacion, codigo o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/TheHuggerFacer/AranPredicts
- Codigo de inferencia: https://huggingface.co/TheHuggerFacer/AranPredicts/blob/main/modeling_aranpredicts.py
- Resultados agregados de evaluacion: https://huggingface.co/TheHuggerFacer/AranPredicts/blob/main/evaluation.json
- Dataset SEntFiN: https://github.com/pyRis/SEntFiN
- Modelo de comparacion Arbiter-8B v0.5: https://huggingface.co/ternary/Arbiter-8B
- Definiciones de preguntas usadas en la evaluacion: https://huggingface.co/ternary/Arbiter-8B/blob/e94b090b699d76c2d7b5bf414d44a8026fdd910d/questions.py
