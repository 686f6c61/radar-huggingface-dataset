# sar6kz/inkling2-single-visit-5a52655125

## Resumen

Inkling2-single-visit-5a52655125 es un paquete de "readouts" (sondas interpretativas) entrenados sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario sar6kz en Hugging Face. No es un modelo generativo en si mismo, sino un conjunto de parametros independientes (mapas lineales de bajo rango, mapas lineales estructurados y un readout de regresion ridge) disenados para extraer informacion interpretable de las activaciones internas del modelo base en una unica visita y una unica posicion de token. El paquete se enmarca en la fase 2 del NDIF Looped Lens Challenge y esta asociado al participante syedraza.

El repositorio contiene exclusivamente los parametros ajustados y los metadatos del decodificador; no incluye el checkpoint del modelo base ni preguntas puntuadas del reto. Su relevancia radica en que ejemplifica un enfoque de interpretabilidad mecanica aplicada: en lugar de entrenar un modelo nuevo, se ajustan sondas sobre activaciones recogidas via NDIF (National Deep Inference Fabric) para leer propiedades latentes como digitos decimales, numeros enteros, etiquetas de calendario, relaciones factuales, variantes ortograficas y cobertura de objetos en imagenes.

La arquitectura subyacente es la del modelo base Inkling-2-Mini, cuyos detalles tecnicos no se especifican en la informacion disponible. El paquete se distribuye bajo licencia MIT y su tamano de repositorio es de 0.0 GB, lo que sugiere que los artefactos son ligeros (tensores de bajo rango y tablas de lookup).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el paquete contiene sondas lineales de bajo rango y mapas lineales estructurados sobre activaciones de Inkling-2-Mini) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | No disponible (el repo tiene 0.0 GB; se distribuyen parametros ajustados y metadatos del decodificador) |

## Arquitectura y entrenamiento

El paquete combina tres familias de componentes. En primer lugar, ediciones residuales de bajo rango (rank-64 por visita) entrenadas con perdida de entropia cruzada sobre variantes ortograficas objetivo, mas una perdida adicional cuando la respuesta final supera en exceso a la intermedia; el conjunto de entrenamiento textual incluye relaciones factuales, palabras retenidas, ortografia y preguntas multi-salto. En segundo lugar, mapas lineales estructurados sobre activaciones normalizadas que puntuan digitos decimales, numeros enteros frecuentes y etiquetas de calendario, junto con un clasificador separado para calculos de dos pasos al inicio del texto de respuesta y tensores de lookup con IDs del tokenizador para cadenas decimales. En tercer lugar, un readout ridge que estima el area ocupada por clases de color, tono y semantica en cada parche de imagen a partir del embedding del token de imagen actual.

El ajuste utiliza 9.162 ejemplos publicos de entrenamiento con 1.495 cadenas objetivo normalizadas distintas (de los cuales 1.840 ejemplos aportan una respuesta final alternativa como negativo explicito), 11.115 ejemplos adicionales de plantillas para los mapas estructurados y 1.032 activaciones positivas mas 408 de control para el clasificador de calculos de dos pasos. Las activaciones provienen de la coleccion CHARLIE de garipovroma (filtrando items marcados MIT y excluyendo WorkspaceBench) y de recoleccion propia via NDIF. Las etiquetas proceden de Restart families y Public bridges BRAVO, con creditos a RELATIONS, CounterFact, Hopping Too Late, EntityQuestions, Wikidata, mledoze/countries (ODbL 1.0) y GeoNames (CC BY 4.0). Los datos de vision provienen de COCO 2017 con etiquetas de segmentacion panoptica: 780 fotos CC BY 2.0 recortadas al centro y redimensionadas a 320 pixeles por lado, con etiquetas agrupadas en regiones de 40 pixeles y ajuste sobre representaciones de la torre de vision congelada. El ajuste no utiliza pesos de sondas de otros equipos.

## Capacidades

- Lectura de digitos decimales, numeros enteros frecuentes y etiquetas de calendario mediante mapas lineales estructurados sobre activaciones normalizadas.
- Distincion de calculos de dos pasos al inicio del texto de respuesta mediante un clasificador dedicado.
- Canonicalizacion de variantes de mayusculas y espacios en tokens, con mapas de lookup a IDs del tokenizador para cadenas decimales.
- Edicion residual de bajo rango para orientar respuestas hacia variantes ortograficas o relaciones factuales objetivo.
- Estimacion de cobertura de objetos, tono y color por parche en imagenes, con dos categorias de objeto, dos tonos, una etiqueta de luminosidad y cinco categorias adicionales.
- Operacion en una unica visita y una unica posicion de token, sin cache de predicciones entre preguntas ni entre visitas.
- No soporta tool calling, agentes, razonamiento multi-paso generativo ni capacidades multilingues propias: es un conjunto de sondas, no un modelo de chat.

## Casos de uso

- Auditoria de interpretabilidad en investigacion: usar los readouts para inspeccionar que informacion factual o numerica esta codificada en activaciones concretas de Inkling-2-Mini en una posicion y visita determinadas, como paso previo a estudios de circuitos o edicion de conocimiento.
- Evaluacion de tecnicas de localizacion de conocimiento: comparar las predicciones de los mapas lineales con ediciones residuales de bajo rango para medir hasta que punto una relacion factual es recuperable en una unica visita.
- Deteccion de calculos aritmeticos de dos pasos: integrar el clasificador en un pipeline de analisis de respuestas para marcar automaticamente cuando el modelo esta iniciando un calculo compuesto, util en estudios de fiabilidad aritmetica.
- Analisis de variantes ortograficas y normalizacion: emplear la canonicalizacion de tokens y los tensores de lookup para depurar diferencias de tokenizacion en tareas de spelling o de cadenas decimales.
- Investigacion de vision en modelos multimodales: usar el readout ridge para estimar la cobertura de categorias y colores en regiones de 40 pixeles sobre la torre de vision congelada, como herramienta de analisis de representaciones visuales (no como benchmark de COCO).
- Reproduccion de experimentos del NDIF Looped Lens Challenge: cargar el paquete junto con Inkling-2-Mini y la funcion de lens asociada para reproducir las lecturas de una visita por token y validar resultados de la fase 2.
- Desarrollo de nuevas sondas por transferencia: reutilizar los mapas estructurados y el esquema de ediciones residuales como plantilla para entrenar readouts sobre otros modelos o dominios con el mismo formato de activaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la precision textual varia con la formulacion y la cobertura del vocabulario de entrenamiento, que la precision visual en el token nombrado puede diferir del reconocimiento de un objeto completo o de un contrafactual no observado, y que el split de COCO es personalizado para desarrollo de lens y no reporta un resultado de benchmark COCO.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete de readouts es ligero (repo de 0.0 GB), pero requiere cargar Inkling-2-Mini y ejecutar la funcion de lens asociada, cuyos requisitos no se especifican.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles para el paquete; la model card menciona el uso de NDIF para recoleccion de activaciones, pero no detalla motores de inferencia como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling2-single-visit-5a52655125 | Paquete de sondas interpretativas sobre Inkling-2-Mini | No disponible | No disponible | MIT | Hugging Face (repo publico) |
| Inkling-2-Mini (thinkingmachines) | Modelo base | No disponible | No disponible | No disponible | Hugging Face |
| CHARLIE activations (garipovroma) | Dataset de activaciones publicas | No aplica | No aplica | Por fuente (MIT en items seleccionados) | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento, parametros o contexto frente a alternativas equivalentes de interpretabilidad; la informacion proporcionada no incluye benchmarks ni especificaciones del modelo base.

## Limitaciones y advertencias

- Generalizacion limitada a conceptos poco frecuentes en el conjunto de entrenamiento textual.
- La precision textual depende de la formulacion de la pregunta y de la cobertura del vocabulario de entrenamiento; no hay garantia de acierto fuera de ese dominio.
- La precision visual en el token nombrado puede diferir del reconocimiento de un objeto completo, de una palabra dentro de una imagen o de un contrafactual no observado.
- La cobertura de objetos depende del vocabulario de categorias y de la calidad de la imagen.
- El lector no conoce las opciones de test ni que mide cada dataset oculto, lo que limita la interpretacion de sus salidas en contextos no vistos.
- Los recuentos de muestras se solapan entre componentes; no deben sumarse como tamanos independientes de dataset.
- El repositorio no incluye el checkpoint del modelo base ni preguntas puntuadas del reto; su uso requiere descargar Inkling-2-Mini y la funcion de lens asociada.
- Los datasets de entrada, imagenes, modelo base y anotaciones conservan sus terminos originales (MIT, ODbL 1.0, CC BY 4.0, CC BY 2.0, terminos de COCO), por lo que el uso comercial del paquete MIT no exime de cumplir esas licencias aguas arriba.
- No es un modelo de proposito general: no debe emplearse para generacion de texto, atencion al cliente, codigo en produccion ni tareas de agente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sar6kz/inkling2-single-visit-5a52655125
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset CHARLIE activations: https://huggingface.co/datasets/garipovroma/inkling2-mini-activations-charlie/tree/86a74bb019393b599e67a9c1073593d0447a0eee
- Licencia del dataset CHARLIE: https://huggingface.co/datasets/garipovroma/inkling2-mini-activations-charlie/blob/86a74bb019393b599e67a9c1073593d0447a0eee/LICENSE.md
- Dataset Restart families: https://huggingface.co/datasets/garipovroma/inkling2-mini-restart-families
- Dataset Public bridges BRAVO: https://huggingface.co/datasets/garipovroma/inkling2-mini-public-bridges-bravo/tree/65671f92475e151bb503385b10bd7249c44d8ddd
- Terminos adicionales de Public bridges BRAVO: https://huggingface.co/datasets/garipovroma/inkling2-mini-public-bridges-bravo/blob/65671f92475e151bb503385b10bd7249c44d8ddd/LICENSE.md
- NDIF: https://ndif.us
- COCO 2017: https://cocodataset.org/#download
- Terminos de COCO: https://cocodataset.org/#termsofuse
- mledoze/countries (ODbL 1.0): https://github.com/mledoze/countries
- GeoNames (CC BY 4.0): https://www.geonames.org/
- Ledger de fuentes de entrenamiento (referenciado en la model card): TRAINING_SOURCES.tsv (ruta relativa dentro del repositorio)
