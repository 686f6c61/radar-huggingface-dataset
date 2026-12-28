# oteam/rosettafold2

## Resumen

RoseTTAFold2 es un modelo de prediccion de estructura tridimensional de proteinas desarrollado originalmente por Minkyung Baek, Ivan Anishchenko, Ian R. Humphreys, Qian Cong, David Baker y Frank DiMaio (grupos de David Baker y Frank DiMaio, Universidad de Washington). Esta ficha corresponde a una implementacion no oficial publicada por el equipo OFoldX en el repositorio `oteam/rosettafold2`, con el checkpoint `RF2_jan24.pt` adaptado a la libreria `ofoldx`.

El modelo resuelve el problema del plegamiento de proteinas: a partir de una secuencia de aminoacidos, un MSA (alineamiento multiple de secuencias) y plantillas alineadas opcionales, predice la estructura 3D con precision atomica, junto con puntuaciones de confianza (pLDDT, PAE) y mapas de distancias y orientaciones. Su arquitectura es una red de tres pistas (MSA, pares y plantillas) con bloques SE(3) iterativos y cuatro pasadas de reciclado (*recycling*).

Es relevante porque ofrece un checkpoint abierto (72,99 millones de parametros) de un predictor de estructura de referencia, redistribuido en formato safetensors y consumible mediante una API de Python en una libreria dedicada, con licencia AGPL-3.0. No obstante, se trata de una implementacion no oficial y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Trafo de tres pistas (MSA, pares, plantillas) con bloques SE(3) iterativos y refinamiento atomico |
| Parametros totales | 72.990.000 (72,99 M) segun model card; 72.981.330 segun metadatos del Hub |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (opera sobre MSA y recortes de 256 y 384 residuos durante el entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica; entrada de secuencias de aminoacidos (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | safetensors (checkpoint original `RF2_jan24.pt` mencionado en la model card) |

Datos arquitectonicos adicionales de la model card: 4 bloques Extra-MSA, 36 bloques principales, 4 bloques de refinamiento, anchura MSA 256, anchura Extra-MSA 64, anchura de pares 128, anchura de plantillas 64, anchura de estado 64 y 4 pasadas de plegado. FLOPs estimados: 0,659 G; MACs: 0,326 G (estimacion de una sola pasada hacia delante sobre la entrada sintetica pequena del ejemplo de API, medida con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils`).

## Arquitectura y entrenamiento

RoseTTAFold2 es un transformador de tres pistas que incrusta pistas de MSA agrupado y MSA extra, recicla las predicciones a lo largo de varias pasadas, mezcla caracteristicas de plantillas alineadas, actualiza los marcos de la cadena principal mediante bloques SE(3) iterativos y refina la geometria de todos los atomos a partir de angulos torsionales predichos. Dispone de cabezas auxiliares que predicen distogramas, orientogramas, identidades de tokens enmascarados, error alineado (PAE), lDDT, residuos resueltos experimentalmente y probabilidad de union (*binder probability*).

El entrenamiento se realizo sobre estructuras del PDB publicadas antes del 30 de abril de 2020 (aproximadamente 280.000 estructuras en 20.000 clusters) junto con 3,6 millones de estructuras monomericas de destilacion de UniRef50 predichas por AlphaFold2 con alta confianza. La funcion de perdida combina distograma, recuperacion de aminoacidos enmascarados, FAPE de cadena principal y de todos los atomos, PAE, pLDDT, probabilidad de union, geometria de enlaces y colisiones de Lennard-Jones. El procedimiento se divide en dos fases: 100.000 pasos con recorte de 256 residuos y despues 50.000 pasos con recorte de 384 residuos, incorporando en la segunda los terminos de enlaces y colisiones.

## Capacidades

- Prediccion de estructura 3D de proteinas a partir de secuencia, MSA y plantillas alineadas opcionales.
- Prediccion de puntuaciones de confianza por residuo, incluido pLDDT medio y estructura resultante accesibles en el resultado de la API (`prediction.scores["mean_plddt"]`).
- Prediccion de error alineado (PAE) y distogramas.
- Prediccion de probabilidad de union (*binder probability*), orientada a evaluar complejos proteina-proteina.
- Prediccion de identidad de residuos enmascarados (tarea auxiliar de recuperacion de aminoacidos).
- Prediccion de residuos resueltos experimentalmente.
- Refinamiento de geometria de todos los atomos a partir de angulos torsionales.
- Soporte de MSAs externos mediante el parametro `msa=` y de plantillas mediante `templates=`.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni soporte de agentes: no es un modelo de lenguaje.

## Casos de uso

- Modelado de estructura de proteinas individuales: partiendo de la secuencia, el pipeline `fold` de `ofoldx` devuelve la estructura predicha y el pLDDT medio, util para cribar candidatos antes de experimentos de cristalografia o criomicroscopia.
- Prediccion de complejos y evaluacion de union: la cabeza de probabilidad de union y el PAE permiten priorizar interacciones proteina-proteina en estudios de union molecular.
- Anotacion de genomas o proteomas: uso por lotes sobre secuencias traducidas para obtener modelos estructurales que orienten la asignacion funcional de proteinas sin estructura conocida.
- Integracion de informacion evolutiva: al admitir MSA y plantillas alineadas, permite reutilizar alineamientos propios o bases de datos externas para mejorar la prediccion cuando la secuencia tiene homologos.
- Validacion de variantes y diseno: analizar como cambios puntuales de secuencia afectan a regiones con baja confianza (pLDDT o PAE altos) en proyectos de ingenieria de proteinas.
- Docencia e investigacion metodologica: al ser una implementacion abierta con pesos en safetensors y API de Python, sirve para reproducir el metodo, comparar arquitecturas y experimentar con ablationes de MSA o plantillas.
- Punto de partida en pipelines bioinformaticos: la salida estructurada (`prediction.structure`) se puede encadenar con herramientas de analisis estructural para metricas de calidad geometrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas (por ejemplo, CASP, TM-score, RMSD, lDDT en conjuntos de prueba) ni cifras de rendimiento frente a AlphaFold2 u otros predictores.

## Requisitos de hardware

- Parametros: 72,99 M, es decir, un modelo pequeno en terminos de peso (en fp32, unos 292 MB; en fp16, unos 146 MB, calculado a partir del numero de parametros, no publicado por el autor).
- El tamano total del repositorio en el Hub es de 0,3 GB.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 72,99 M de parametros es plausible que quepa en GPU de consumo, pero el autor no publica cifras de memoria ni depende de la longitud de la secuencia, el MSA y las plantillas.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Despliegue: la model card solo documenta el uso mediante la libreria `ofoldx` (`pip install ofoldx` y `ofoldx.pipeline("fold", model="oteam/rosettafold2")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; no aplican por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. Los unicos datos de computo publicados son FLOPs (0,659 G) y MACs (0,326 G) para una sola pasada hacia delante con la entrada sintetica pequena del ejemplo, medidos con utilidades de `multimolecule.utils`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / recorte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/rosettafold2 (esta ficha) | 72,99 M | Recorte de entrenamiento 384 residuos | Prediccion de estructura de proteinas | AGPL-3.0-or-later | Hugging Face, 0 descargas |
| RoseTTAFold2 oficial (uw-ipd) | No disponible en la informacion | No disponible en la informacion | Prediccion de estructura de proteinas | No disponible en la informacion | Repositorio GitHub oficial |
| AlphaFold2 | No disponible en la informacion | No disponible en la informacion | Prediccion de estructura de proteinas | No disponible en la informacion | Mencionado como origen de 3,6 M de estructuras de destilacion |
| Otros predictores de estructura | No disponible | No disponible | Prediccion de estructura de proteinas | No disponible | No disponible |

La unica comparacion documentada en la model card es con la implementacion oficial de RoseTTAFold2 en `uw-ipd/RoseTTAFold2`: esta ficha es una implementacion no oficial escrita por el equipo OFoldX, no por los autores originales.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo que publico RoseTTAFold2 no escribio esta model card; el checkpoint y la implementacion pertenecen al proyecto OFoldX.
- Los pesos originales se distribuyen como `RF2_jan24.pt`; el Hub los expone en safetensors segun los metadatos, pero la model card no detalla el proceso de conversion.
- Licencia AGPL-3.0-or-later: es una licencia copyleft fuerte; su uso en productos o servicios en red puede obligar a liberar el codigo fuente derivado. Conviene revisar la FAQ de licencia del proyecto antes de un uso comercial.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero las predicciones estructurales pueden tener baja fiabilidad en regiones sin homologos o con poca cobertura de MSA; el modelo expone pLDDT y PAE para detectarlo.
- Limitaciones de contexto: el entrenamiento uso recortes de 256 y 384 residuos; no se documenta la longitud maxima de secuencia soportada en inferencia.
- Dependencia de datos externos: el rendimiento depende de la calidad del MSA y de las plantillas alineadas que se pasen con `msa=` y `templates=`.
- Idiomas: no aplica; la entrada son secuencias de aminoacidos, no texto.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; el proyecto puede tener soporte o mantenimiento limitado.
- No hay datos publicados de benchmarks, latencia, throughput ni VRAM en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/rosettafold2
- Paper (bioRxiv): https://www.biorxiv.org/content/10.1101/2023.05.24.542179v1
- Repositorio oficial de RoseTTAFold2: https://github.com/uw-ipd/RoseTTAFold2
- Codigo de la implementacion en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rosettafold2
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Documentacion de la libreria ofoldx: https://ofoldx.valtech.ai/
- Issues de OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- Licencia AGPL-3.0 de OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- FAQ de licencia de OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/license-faq.md
