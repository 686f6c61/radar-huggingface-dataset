# sourceslicer/scalar_lm_v3

## Resumen

SCALAR 3.0 identifier tagger es un modelo de etiquetado de secuencias (token classification) especializado en asignar etiquetas de parte de la oracion (part-of-speech) a cada palabra de un identificador en codigo fuente. Por ejemplo, transforma `getUserToken` en la secuencia de etiquetas `V NM N`. Lo desarrolla el grupo SCANL (Christian Newman y colaboradores) y se publica como modelo de referencia (release model) de la version 3.0 de la herramienta SCALAR, presentada en el track de demostraciones de ICPC 2025.

El modelo parte de DistilBERT uncased (66,4 millones de parametros) y anade una capa CRF personalizada que decodifica sobre las palabras del identificador, incorporando tokens de caracteristica para el contexto del identificador (FUNCTION, PARAMETER, ATTRIBUTE, etc.) y su tipo declarado. Resuelve un problema acotado pero recurrente en ingenieria de software: la segmentacion y el etiquetado morfologico de identificadores para tareas de analisis de codigo, documentacion automatica y estudios empiricos.

Es relevante ahora porque ofrece una precision del 90,45% en codigo real (evaluacion de 4.261 identificadores con validacion cruzada de 5 pliegues y holdout, media de 3 semillas) y porque publica confianza por token calibrada mediante temperatura e isotonic regression, lo que permite filtrar predicciones poco fiables en produccion. Su licencia GPL-3.0 y su integracion exclusiva a traves de la herramienta SCALAR condicionan su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT uncased + capa CRF personalizada con tokens de caracteristica |
| Parametros totales | 66.370.690 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia en float32 segun la model card) |
| Idiomas soportados | ingles (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Modelo base | distilbert-base-uncased |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura combina un encoder DistilBERT (variante destilada de BERT con 6 capas y 66 millones de parametros) con una capa CRF de decodificacion sobre las palabras del identificador. La entrada no es el identificador aislado: el modelo recibe tokens de caracteristica que codifican el contexto del identificador (FUNCTION, PARAMETER, ATTRIBUTE, etc.) y su tipo declarado, de modo que la etiqueta asignada depende tanto de la morfologia del identificador como de su rol en el codigo.

El conjunto de etiquetas es cerrado: N, NPL, NM, V, VM, P, DT, CJ, D y PRE. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset; solo indica que la calibracion de confianza se ajusto sobre predicciones out-of-fold de 3.408 identificadores reales. La innovacion tecnica destacable es la calibracion de la probabilidad marginal del CRF: se aplica una temperatura de 1,5 y un mapa isotonico ajustado sobre predicciones out-of-fold, sin alterar la etiqueta final, solo la confianza reportada. Tanto el ajuste como la inferencia se ejecutan en float32.

## Capacidades

- Etiquetado de parte de la oracion por palabra de identificadores de codigo fuente (`getUserToken` → `V NM N`).
- Manejo de un conjunto cerrado de 10 etiquetas: N, NPL, NM, V, VM, P, DT, CJ, D, PRE.
- Incorporacion de contexto del identificador (FUNCTION, PARAMETER, ATTRIBUTE, etc.) y del tipo declarado como caracteristicas de entrada.
- Confianza por token calibrada, con mapa isotonico y temperatura documentados en `config.json`.
- Soporte de decodificacion CRF con restricciones de transicion entre etiquetas.
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso: es un modelo discriminativo de etiquetado, no generativo.
- Solo ingles; no hay capacidades multilingues declaradas.

## Casos de uso

- Segmentacion de identificadores en herramientas de analisis estatico: el modelo etiqueta cada palabra de un identificador (`getUserToken` → `V NM N`), lo que permite dividir nombres compuestos y alimentar analisis posteriores de calidad de codigo.
- Documentacion automatica de APIs: a partir de la etiqueta de cada palabra se puede inferir la funcion de un metodo (verbo, nombre, adjetivo) y generar descripciones breves en pipelines de documentacion.
- Estudios empiricos de ingenieria de software: el etiquetado morfologico de identificadores a gran escala sirve para investigar convenciones de nomenclatura en proyectos open source; la calibracion permite filtrar casos de baja confianza antes del analisis estadistico.
- Normalizacion de nombres en refactorizaciones: el modelo identifica la estructura gramatical del nombre actual y facilita proponer renombrados coherentes con las convenciones del proyecto.
- Filtrado de predicciones en produccion: la confianza calibrada por token (94,5% de acierto en el rango 0,9-0,95 y 98,7% en 0,95-0,99 sobre el holdout real) permite umbralizar y derivar casos dudosos a revision manual.
- Integracion en el pipeline de SCALAR: mediante `scalar-tagger serve --stdio` y el contrato JSON por lotes documentado en el README de SCALAR, se puede incorporar el etiquetado a herramientas de IDE o CI con un comando fijo que carga el repositorio en un commit concreto.
- Analisis de repositorios C/C++/Java/C#: la evaluacion manual sobre 375 identificadores de 15 proyectos no vistos reporta 97,3% de acierto en C/C++/Java y 100% en C#, lo que respalda su uso en auditorias de bases de codigo de esos lenguajes.

## Benchmarks y rendimiento

| Evaluacion | Precision de identificador |
|---|---|
| Codigo real (4.261 identificadores, out-of-fold de 5 pliegues + holdout, media de 3 semillas) | 90,45% (±0,29) |
| Identificadores reales en el holdout de este checkpoint (853) | 92,4% |
| 375 identificadores aleatorios de 15 proyectos open source no vistos, revision manual | 97,3% (C/C++/Java), 100% (C#) |

Calibracion sobre el holdout real: los tokens con confianza `p` entre 0,9 y 0,95 aciertan el 94,5% de las veces; entre 0,95 y 0,99, el 98,7%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo que es esperable dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 66,4 millones de parametros en float32 el peso de los pesos ronda los 265 MB, por lo que la huella es muy reducida.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o una GPU integrada de gama media pueden ejecutar el modelo.
- Cabe en GPU consumer: si, con amplio margen, incluidas GPUs con 4 GB o menos.
- Opciones de despliegue: la model card indica que la capa CRF es personalizada y que el modelo debe cargarse a traves de SCALAR (`pip install "scalar-tagger @ git+https://github.com/SCANL/scanl_tagger.git@v3.0.0-rc.3"` y `scalar-tagger serve --stdio`), no mediante `AutoModel`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SCALAR 3.0 identifier tagger | 66,4 M | no disponible | Etiquetado POS de identificadores de codigo | GPL-3.0 | Hugging Face + repo SCANL |
| DistilBERT base uncased | 66,4 M | 512 tokens (tipico de BERT) | Clasificacion/etiquetado generico en ingles | Apache-2.0 | Hugging Face |
| Modelos NER genericos basados en BERT | variable | 512 tokens (tipico) | Reconocimiento de entidades en texto natural | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con alternativas especificas de etiquetado de identificadores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y un conjunto cerrado de 10 etiquetas; no cubre otros idiomas ni esquemas POS mas amplios.
- Requiere cargarse a traves de SCALAR por la capa CRF personalizada; `AutoModel` de transformers no es una via valida de uso.
- La licencia GPL-3.0 impone obligaciones de copyleft: integrarlo en productos propietarios puede exigir liberar el codigo derivado; revisar antes de uso comercial.
- La model card no documenta sesgos conocidos ni riesgos de alucinacion; al ser un modelo discriminativo, el riesgo principal es la etiquetacion incorrecta, mitigable con la confianza calibrada.
- La calibracion se ajusto sobre 3.408 identificadores reales; su validez fuera de las distribuciones de codigo evaluadas (C/C++/Java/C#) no esta garantizada.
- El modelo fue creado y actualizado en noviembre de 2026 segun los metadatos de Hugging Face; verificar la vigencia del commit fijado en SCALAR antes de desplegar.
- El repositorio tiene 72 descargas y 0 likes, lo que indica una adopcion muy limitada y poca validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sourceslicer/scalar_lm_v3
- Repositorio SCALAR: https://github.com/SCANL/scanl_tagger
- Version fijada de SCALAR: https://github.com/SCANL/scanl_tagger/tree/v3.0.0-rc.3
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
- Cita: Newman, Scholten, Testa et al., "SCALAR: A Part-of-speech Tagger for Identifiers", ICPC Tool Demonstrations Track, 2025.
