# oteam/boltz1

## Resumen

Boltz-1 es un modelo de prediccion de estructura tridimensional de complejos biomoleculares (proteinas, ARN y ADN) a nivel atomico. La version alojada en `oteam/boltz1` es una implementacion no oficial del trabajo original "Boltz-1: Democratizing Biomolecular Interaction Modeling" de Wohlwend, Corso, Passaro y colaboradores (MIT), publicada por el equipo de OFoldX. El modelo combina un modulo de alineamiento multiple de secuencias (MSA), un tronco Pairformer con reciclado y difusion de coordenadas EDM para generar estructuras completas con todos los atomos.

Con 592 millones de parametros, Boltz-1 se posiciona como una alternativa abierta a AlphaFold3 en la prediccion de interacciones biomoleculares, incluyendo proteinas con ligandos, acidos nucleicos y complejos multiméricos. Su relevancia radica en que democratiza el acceso a este tipo de modelado mediante pesos descargables y codigo abierto, algo que otros sistemas comparables no ofrecen.

La ficha se refiere exclusivamente a los artefactos distribuidos por OFoldX en este repositorio, que dependen de la libreria `ofoldx` para su ejecucion. No se trata de los pesos oficiales del proyecto original, aunque el modelo subyacente reproduce la arquitectura descrita en el paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con modulo MSA, tronco reciclado y difusion de coordenadas EDM |
| Parametros totales | 592.243.859 (592,221 M segun model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre secuencias y estructuras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | safetensors |

Especificaciones internas adicionales segun la model card: 48 bloques Pairformer, 4 bloques MSA, 24 bloques denoiser, 48 bloques de confianza, dimension single de 384, dimension pair de 128, 4 pasadas de tronco y 200 pasos de muestreo.

## Arquitectura y entrenamiento

Boltz-1 es un predictor de estructura biomolecular de tipo Pairformer. El modulo MSA procesa alineamientos multiples para extraer informacion evolutiva, mientras que el tronco Pairformer refina iterativamente las representaciones de tokens y pares a lo largo de cuatro pasadas de reciclado. Sobre esa representacion, un denoiser basado en difusion de coordenadas EDM genera las posiciones atomicas mediante 200 pasos de muestreo. Un tronco de confianza independiente predice metricas de calidad como pLDDT, PAE, PDE, pTM, ipTM y puntuaciones de ranking.

El entrenamiento utiliza estructuras del PDB publicadas antes del 30 de septiembre de 2021 y aproximadamente 270.000 estructuras del conjunto de autodestilacion de OpenFold. La fase de estructura emplea una mezcla equitativa de datos PDB y de destilacion durante 53.000 pasos, seguida de 15.000 pasos adicionales solo con PDB y recortes mayores. Los objetivos combinan denoising de coordenadas EDM, distograma, confianza y ranking. El modelo de confianza se entrena por separado inicializandose desde los pesos del tronco ya entrenado. La variante Boltz-1x admite guiado fisico mediante potenciales y Feynman-Kac durante el muestreo.

## Capacidades

- Prediccion de estructura tridimensional a nivel atomico de complejos de proteinas, ARN y ADN.
- Modelado de interacciones biomoleculares, incluyendo proteinas con ligandos y complejos multiméricos.
- Prediccion de metricas de confianza por residuo y por par: pLDDT, PAE, PDE, pTM, ipTM y puntuaciones de ranking.
- Acondicionamiento por bolsillo (pocket conditioning) para restringir la prediccion a una region concreta de la estructura.
- Guiado fisico en tiempo de muestreo (Boltz-1x) mediante potenciales y Feynman-Kac.
- Generacion de multiples muestras ordenadas por confianza a partir de una semilla.
- Extraccion de representaciones internas mediante `Boltz1Representations` para uso en tareas posteriores.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es un modelo especializado en estructura biomolecular.

## Casos de uso

- Prediccion de estructura de proteinas individuales: se introduce la secuencia en formato CIF y el pipeline `fold` devuelve la estructura con valores de pLDDT y PAE para evaluar la fiabilidad por region.
- Modelado de complejos proteina-ligando: util para cribado estructural en descubrimiento de farmacos, ya que el modelo genera poses atomicas del ligando dentro del bolsillo y reporta ipTM como metrica de calidad de la interfaz.
- Prediccion de estructuras de ARN y ADN: permite abordar acidos nucleicos que otros predictores basados solo en proteinas no cubren, con la misma tuberia de inferencia.
- Acondicionamiento por bolsillo en estudios de union: al aceptar un registro `Boltz1Pocket`, se puede restringir la prediccion a una region conocida para analizar como se acomoda un ligando o una mutacion.
- Reclasificacion de candidatos en pipelines de biologia estructural: generar multiples muestras con distintas semillas y ordenarlas por confianza permite priorizar hipotesis antes de validacion experimental.
- Guiado fisico con Boltz-1x: activando `use_potentials=True` se incorporan restricciones fisicas durante el muestreo, util para refinar estructuras con informacion experimental previa (por ejemplo, contactos de cross-linking).
- Extraccion de representaciones para modelos downstream: las representaciones internas del tronco pueden alimentar clasificadores o modelos de anotacion funcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 592 M de parametros en safetensors (repo de 2,4 GB) el peso en memoria es moderado, pero el coste real depende del tamano del complejo de entrada, del numero de pasos de muestreo (200) y del reciclado del tronco (4 pasadas).
- GPU recomendadas: no disponible. Por el perfil del modelo y el coste de muestreo con difusion, se espera que requiera GPU con memoria suficiente para complejos grandes; no se confirma en la documentacion.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: la unica via documentada es la libreria `ofoldx` (`pip install ofoldx`) mediante `ofoldx.pipeline("fold", model="oteam/boltz1")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|
| Boltz-1 (OFoldX) | 592 M | Proteinas, ARN, ADN, ligandos | AGPL-3.0-or-later | Pesos en HF, codigo en GitHub |
| AlphaFold3 | no disponible | Proteinas, acidos nucleicos, ligandos, iones | Codigo abierto con restricciones de uso | Pesos no liberados publicamente |
| Boltz-1 oficial (jwohlwend/boltz) | mismo modelo base | Proteinas, ARN, ADN, ligandos | MIT (repositorio original) | Codigo y pesos en GitHub |
| OpenFold | no disponible | Proteinas | Permisiva (ver repositorio) | Pesos y codigo publicos |

La comparacion con AlphaFold3 y OpenFold no puede completarse con datos de rendimiento porque no se han proporcionado resultados de benchmarks en la informacion disponible.

## Limitaciones y advertencias

- Implementacion no oficial: los pesos y el codigo son de OFoldX, no del equipo original de Boltz-1; pueden existir diferencias respecto al modelo de referencia.
- Dependencia total de la libreria `ofoldx`; no hay soporte documentado para otras herramientas de inferencia.
- Licencia AGPL-3.0-or-later: impone obligaciones de copyleft fuerte, incluida la publicacion del codigo modificado si se ofrece como servicio en red. Conviene revisar la License FAQ antes de uso comercial.
- No se han publicado benchmarks en la informacion disponible, por lo que no es posible verificar el rendimiento frente a AlphaFold3 u otros predictores.
- El entrenamiento usa PDB anterior a septiembre de 2021 y datos de autodestilacion de OpenFold; puede presentar sesgo hacia familias proteicas sobrerrepresentadas en el PDB.
- Riesgo de estructuras incorrectas en regiones desordenadas o sin homologia en el MSA; las metricas de confianza (pLDDT, PAE, ipTM) deben usarse para filtrar predicciones.
- No es un modelo linguistico: no admite instrucciones en lenguaje natural, tool calling ni agentes; la entrada debe ser una estructura en CIF.
- Coste computacional de muestreo elevado (200 pasos de difusion y 4 pasadas de tronco), que puede limitar su uso interactivo en complejos grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/boltz1
- Paper original: https://doi.org/10.1101/2024.11.19.624167
- Repositorio oficial de Boltz-1: https://github.com/jwohlwend/boltz
- Documentacion de entrenamiento oficial: https://github.com/jwohlwend/boltz/blob/main/docs/training.md
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/boltz1
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Documentacion OFoldX: https://ofoldx.valtech.ai/
- Referencia `Boltz1Pocket`: https://ofoldx.valtech.ai/models/boltz1/#ofoldx.models.boltz1.Boltz1Pocket
- Referencia `Boltz1Representations`: https://ofoldx.valtech.ai/models/boltz1/#ofoldx.models.boltz1.Boltz1Representations
- Licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- FAQ de licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license-faq.md
- PDB: https://www.rcsb.org/
