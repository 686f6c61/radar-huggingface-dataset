# nokkela-ai/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF es una coleccion de cuantizaciones GGUF no uniformes del modelo multimodal Muse-Glimmer-1.5-30B, publicada por nokkela-ai. El modelo base es un transformer causal denso de 29,6B parametros (52 capas) con un codificador de percepcion de unos 1,8B parametros para entrada de imagen y video, y una ventana de contexto superior a 1M de tokens. La cuantizacion se ha generado con dos tecnicas desarrolladas en el DASLab del Institute of Science and Technology Austria: GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization).

El repositorio ofrece cuatro builds (IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S) que asignan un tipo de cuantizacion distinto a cada una de las 313 matrices de proyeccion del modelo de lenguaje, segun su sensibilidad, bajo una restriccion de tamano total. El resultado son ficheros GGUF estandar, desplegables en llama.cpp, con un rango de 2,50 a 3,24 bits por peso y un tamano de 10,99 a 13,44 GB, lo que permite ejecutar un modelo de casi 30B en GPU de consumo.

Su relevancia radica en que la cuantizacion no uniforme a 2-3 bits cierra buena parte de la brecha entre cuantizacion escalar y vectorial, manteniendo el formato escalar estandar de GGUF. Segun la model card, IQ3_XXS alcanza el 99,7% de la media de tareas del modelo base (93,66 frente a 93,93) e IQ3_S el 98,8%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso multimodal (lenguaje + codificador de percepcion) |
| Parametros totales | 29,6B en el modelo base; 27.854.794.240 segun metadatos del Hub; 26,51B pesos del LM contabilizados en el calculo de bpw |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Superior a 1M de tokens |
| Tipos de cuantizacion | IQ2_XS (2,50 bpw), IQ2_S (2,75 bpw), IQ3_XXS (3,00 bpw), IQ3_S (3,24 bpw); embedding en BF16; proyector de vision en BF16 o Q8_0; draft de decodificacion especulativa en Q4_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Detalles adicionales de arquitectura del modelo base: 52 capas que repiten un patron de tres capas de sliding-window (ventana 2048, RoPE) seguidas de una capa de atencion global sin codificacion posicional; atencion con compuerta (gated attention) con 32 cabezas de query y 2 de key-value; red feed-forward SwiGLU de anchura 19.968. El codificador de percepcion tiene unos 1,8B parametros.

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con atencion hibrida: combina capas de atencion de ventana deslizante de 2048 tokens con RoPE y capas de atencion global sin codificacion posicional, en un patron de tres a una. Cada capa usa gated attention con 32 cabezas de query y 2 de key-value, y un bloque feed-forward SwiGLU de anchura 19.968. El codificador de percepcion, de aproximadamente 1,8B parametros, procesa imagen y video. La ventana de contexto supera 1M de tokens.

La cuantizacion se realiza en dos fases. GSQ es un metodo de cuantizacion escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion Gumbel-Softmax, cerrando la mayor parte de la brecha entre cuantizacion escalar y vectorial a 2-3 bits. RCO asigna uno de K tipos de cuantizacion a cada una de las N matrices bajo una restriccion de tamano total, reformulando la restriccion de presupuesto como una variedad riemanniana suave en espacio logit, lo que permite optimizar con gradientes directamente sobre la perdida de tarea y cumplir el presupuesto de forma exacta. El modelo base incluye un draft DFlash-2 para decodificacion especulativa, distribuido como fichero GGUF separado en Q4_K.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, tag conversational).
- Procesamiento de imagen y video mediante el codificador de percepcion y el proyector de vision (mmproj).
- Razonamiento avanzado: la model card reporta evaluaciones en AIME25, GPQA-Diamond y LiveCodeBench v6.
- Generacion de codigo: evaluado en LiveCodeBench v6.
- Matematicas y resolucion de problemas: evaluado en AIME25.
- Razonamiento cientifico de nivel experto: evaluado en GPQA-Diamond.
- Contexto largo de mas de 1M de tokens para documentos extensos y conversaciones prolongadas.
- Decodificacion especulativa mediante el draft DFlash-2 incluido, que acelera la generacion.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: gracias a la ventana de mas de 1M de tokens y al codificador de vision, el modelo puede procesar informes, contratos o expedientes completos con figuras y tablas en una sola pasada, sin fragmentar el contexto.
- Asistente de atencion al cliente multimodal: puede gestionar conversaciones multi-turno con capturas de pantalla o fotos enviadas por el usuario, manteniendo el historial completo en contexto.
- Generacion y revision de codigo en pipelines de desarrollo: evaluado en LiveCodeBench v6, puede integrarse en flujos de revision de codigo o generacion de tests; el formato GGUF permite ejecutarlo en infraestructura propia con llama.cpp.
- Resolucion de problemas matematicos y cientificos: su rendimiento en AIME25 y GPQA-Diamond lo hace adecuado para asistencia en tareas de razonamiento cuantitativo, con la ventaja de desplegarse en una sola GPU de consumo.
- Procesamiento de video para extraccion de informacion: el codificador de percepcion admite entrada de video, util para resumen de grabaciones, transcripcion de contenido visual o control de calidad en lineas de produccion.
- Despliegue en entornos con restricciones de VRAM: las builds IQ2_XS e IQ2_S ocupan 8,30 y 9,12 GB en GPU, lo que permite servir un modelo de casi 30B en tarjetas de 12-16 GB con el embedding en memoria de sistema.
- Aceleracion de inferencia en produccion: el draft DFlash-2 en Q4_K (1,65 GB) permite decodificacion especulativa en llama.cpp, reduciendo la latencia en generaciones largas.
- Investigacion sobre cuantizacion: el repositorio sirve como referencia reproducible de GSQ y RCO, con codigo publico en GitHub, para estudiar el impacto de la asignacion no uniforme de precision por tensor.

## Benchmarks y rendimiento

La model card incluye evaluaciones del modelo base frente a las cuantizaciones GSQ-RCO en AIME25, GPQA-Diamond y LiveCodeBench v6, con la media de tareas siguiente:

| Build | bpw | Media de tareas | Porcentaje respecto al base |
|---|---|---|---|
| Base (BF16) | n/a | 93,93 | 100% |
| IQ3_XXS | 3,00 | 93,66 | 99,7% |
| IQ3_S | 3,24 | No disponible | 98,8% |

La model card indica que la diferencia entre IQ3_XXS e IQ3_S es ruido estadistico: una respuesta de AIME25 vale 0,21 puntos sobre 16 muestras, y las desviaciones estandar por muestra son de 1,3 a 2,9 puntos en AIME25 y de 0,5 a 1,5 puntos en GPQA-Diamond. No se han publicado en la informacion disponible los resultados desglosados por benchmark de las builds IQ2_XS e IQ2_S.

## Requisitos de hardware

- VRAM en GPU (con `-ngl 99`, sin contar el embedding, que llama.cpp mantiene en memoria de sistema):
  - IQ2_XS: 8,30 GB
  - IQ2_S: 9,12 GB
  - IQ3_XXS: 9,94 GB
  - IQ3_S: 10,75 GB
- Embedding: 2,69 GB en memoria de sistema (BF16 en todas las builds).
- Proyector de vision: 3,85 GB en BF16 o 2,06 GB en Q8_0, adicional si se usa entrada de imagen o video.
- Draft de decodificacion especulativa: 1,65 GB adicionales en Q4_K.
- Tamano total de fichero: de 10,99 GB (IQ2_XS) a 13,44 GB (IQ3_S).
- GPU de consumo: todas las builds caben en tarjetas de 12 GB para texto (IQ2_XS e IQ2_S con margen; IQ3_XXS e IQ3_S en el limite), y en 16 GB o superiores con holgura; con vision hay que sumar el proyector.
- GPU de datacenter: A100, H100 y similares no son necesarias para el modelo cuantizado; el modelo base en BF16 requiere aproximadamente 60 GB de VRAM.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con soporte de `-ngl` y multimodalidad via mmproj), y cualquier runtime compatible con GGUF; el tag endpoints_compatible indica compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base Muse-Glimmer-1.5-30B en BF16 (93,93 de media de tareas) es la alternativa de maxima calidad, con un coste de VRAM de aproximadamente 60 GB frente a los 8,30-10,75 GB de las builds cuantizadas. No se han proporcionado datos de otros modelos de la misma categoria para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Las builds IQ2_XS e IQ2_S (2,50 y 2,75 bpw) no tienen resultados de benchmarks publicados en la informacion disponible; el impacto de la cuantizacion a esos niveles no esta cuantificado en la model card.
- La cuantizacion no uniforme asigna precision variable por tensor: algunos tensores pueden quedar en precisiones muy bajas, con riesgo de degradacion en tareas no evaluadas.
- El embedding se mantiene en BF16 y ocupa 2,69 GB en memoria de sistema; en entornos con RAM limitada esto debe tenerse en cuenta.
- El proyector de vision y el draft de decodificacion especulativa son ficheros adicionales: el uso multimodal y la decodificacion especulativa incrementan el consumo de memoria respecto a las cifras de la tabla.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base (meta-models/Muse-Glimmer-1.5-30B) mantiene la misma licencia y que no existen restricciones adicionales en su model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 22 de diciembre de 2026: es una publicacion muy reciente sin validacion comunitaria.
- No se dispone de informacion sobre soporte de tool calling ni de agentes, relevante si se planea usar el modelo en pipelines automatizados.
- La ventana de contexto superior a 1M de tokens no esta acompanada de datos de rendimiento en tareas de contexto largo; el coste de atencion crece con la longitud.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokkela-ai/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- DASLab (IST Austria): https://github.com/IST-DASLab
