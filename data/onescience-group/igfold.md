# OneScience-Group/IgFold

## Resumen

IgFold es un modelo de prediccion de estructura tridimensional de anticuerpos desarrollado originalmente por el Gray Lab (Universidad Johns Hopkins) y redistribuido en este repositorio por OneScience-Group como parte de su catalogo de herramientas de biosciencia. El modelo toma secuencias de aminoacidos de cadenas pesadas y ligeras de anticuerpos y predice directamente la estructura 3D, sin necesidad de alineamiento multiple de secuencias ni de busqueda en bases de datos homologas, lo que lo hace notablemente rapido en comparacion con metodos basados en MSAs como AlphaFold.

El modelo combina un codificador de lenguaje de proteinas especifico de anticuerpos (AntiBERTy) con capas de graph Transformer, integracion de caracteristicas de plantillas estructurales y un modulo de estructura basado en invariant point attention. Soporta anticuerpos de cadena pesada/ligera emparejadas, anticuerpos de cadena unica y nanobodies, y devuelve valores de RMSD predichos a nivel de residuo junto con representaciones intermedias en multiples niveles.

Este repositorio es relevante para el ecosistema open source porque empaqueta los pesos oficiales de IgFold y AntiBERTy en formato instalable (wheels) junto con scripts de inferencia listos para ejecutar, facilitando su uso en entornos GPU y DCU (aceleradores domesticos) sin depender de infraestructura de busqueda de secuencias. El tamano del repositorio es de aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AntiBERTy (codificador transformer de proteinas) + graph Transformer layers + invariant point attention structure module |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud de la secuencia de anticuerpo; no se especifica limite) |
| Tipos de cuantizacion | no disponible (inferencia en PyTorch con pesos originales) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo opera sobre secuencias de aminoacidos, no texto natural) |
| Licencia | other (licencia original de IgFold/AntiBERTy; consultar terminos del Gray Lab) |
| Formato de pesos | wheels de Python con pesos preentrenados (`.whl`), assets oficiales de AntiBERTy e IgFold |

## Arquitectura y entrenamiento

IgFold emplea un diseno en dos etapas. En primer lugar, AntiBERTy, un modelo de lenguaje de proteinas entrenado sobre un corpus masivo de secuencias de anticuerpos naturales, extrae representaciones contextuales de la secuencia. Sobre estas representaciones, una pila de capas de graph Transformer refina las relaciones entre residuos, integrando opcionalmente caracteristicas de plantillas estructurales conocidas. Finalmente, un modulo de estructura basado en invariant point attention predice las coordenadas atomicas (N, CA, C, CB) de cada residuo.

Segun la model card, el modelo fue entrenado mediante aprendizaje profundo sobre un conjunto masivo de anticuerpos naturales, lo que le permite generalizar a secuencias sin homologos estructurales conocidos. La innovacion principal es la eliminacion de la dependencia de MSAs y busquedas en bases de datos, lo que reduce drasticamente el tiempo de prediccion. El modelo tambien expone representaciones intermedias de AntiBERTy, del graph Transformer y del modulo de estructura, utiles para tareas downstream. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos de estructura).

## Capacidades

- Prediccion de estructura 3D de anticuerpos emparejados (cadenas pesada y ligera) a partir de secuencias de aminoacidos.
- Prediccion de estructura de anticuerpos de cadena unica y nanobodies a partir de una sola secuencia.
- Salida de valores de RMSD predichos por residuo para los atomos N, CA, C y CB, escritos en la columna B-factor del PDB de salida.
- Extraccion de representaciones intermedias en tres niveles: AntiBERTy, graph Transformer y modulo de estructura.
- Soporte de plantillas estructurales para guiar la prediccion.
- Refinamiento estructural opcional mediante PyRosetta o OpenMM.
- Conversion de estructuras predichas a numeracion Chothia (requiere AbNumber).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de LLMs; es un modelo especializado de biologia estructural.
- Capacidades multilingues no aplicables (opera sobre secuencias de proteinas).

## Casos de uso

- Prediccion de estructura de anticuerpos terapeuticos: dado un par de secuencias de cadena pesada y ligera de un candidato terapeutico, generar su estructura PDB para analisis de paratopo y epítopo antes de sintesis experimental.
- Diseno y analisis de nanobodies: predecir la estructura de nanobodies a partir de una unica secuencia de cadena pesada, util en el desarrollo de reactivos de diagnostico y terapias de bajo peso molecular.
- Analisis de error de prediccion: usar los valores de RMSD por residuo (columna B-factor) para identificar regiones de la estructura con baja confianza, guiando experimentos de validacion como cristalografia o criomicroscopia.
- Ingenieria de proteinas y humanizacion: extraer embeddings de AntiBERTy y del graph Transformer para entrenar clasificadores downstream de estabilidad, afinidad o inmunogenicidad.
- Refinamiento estructural en pipelines de modelado: combinar la prediccion rapida de IgFold con refinamiento por PyRosetta u OpenMM para obtener modelos de mayor calidad energetica en estudios de docking molecular.
- Cribado masivo de repertorios de anticuerpos: procesar grandes librerias de secuencias (por ejemplo, de campanas de secuenciacion de repertorios) para priorizar candidatos por plausibilidad estructural antes de costosos ensayos de laboratorio.
- Docencia e investigacion en bioinformatica estructural: usar el paquete autocontenido (wheels offline) para reproducir resultados del paper en entornos sin acceso a bases de datos externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper original (Nature Communications, 2023) para las metricas de precision, pero no se incluyen cifras en el repositorio.

## Requisitos de hardware

- El modelo puede ejecutarse en CPU o en cualquier dispositivo acelerador soportado por PyTorch.
- Se recomienda GPU u otro acelerador compatible para la prediccion de estructura; la CPU es viable pero mas lenta.
- El refinamiento con PyRosetta se ejecuta principalmente en CPU y su tiempo depende de la longitud de la secuencia y del rendimiento del procesador.
- VRAM estimada: no disponible en la informacion proporcionada (el repositorio ocupa 0,1 GB, lo que sugiere requisitos modestos, pero no se confirma).
- GPU recomendadas: no disponible; cualquier GPU compatible con PyTorch deberia funcionar.
- Cabe en GPU de consumo: probablemente si, dado el tamano reducido del paquete, aunque no se confirma explicitamente.
- Opciones de despliegue: scripts de inferencia incluidos (`scripts/inference.py`), instalacion via pip con extras `onescience[bio-gpu]` o `onescience[bio-dcu]`, wheels offline de IgFold 0.4.0 y AntiBERTy 0.1.3.
- Latencia y throughput: no disponible; la model card destaca la rapidez frente a metodos basados en MSA pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IgFold | no disponible | longitud de secuencia | AntiBERTy + graph Transformer + IPA, sin MSA | other | Hugging Face (OneScience-Group) |
| AlphaFold2 | no disponible | longitud de secuencia | Evoformer + MSA, proteinas generales | no disponible | Codigo abierto (DeepMind) |
| RoseTTAFold | no disponible | longitud de secuencia | Red de tres pistas, proteinas generales | no disponible | Codigo abierto (Baker Lab) |
| ABodyBuilder2 | no disponible | longitud de secuencia | Modelo especifico de anticuerpos | no disponible | Servicio web (OPIG) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en anticuerpos y nanobodies; no es un modelo de lenguaje general ni acepta texto natural.
- La licencia es "other"; es imprescindible revisar los terminos originales de IgFold y AntiBERTy del Gray Lab antes de cualquier uso comercial.
- Los valores de RMSD predichos son estimaciones del propio modelo y no sustituyen la validacion experimental.
- La calidad de la prediccion puede degradarse en regiones hipervariables (CDR) con alta variabilidad, aunque no se detalla en la informacion disponible.
- El refinamiento con PyRosetta requiere una licencia academica separada de PyRosetta.
- La conversion a numeracion Chothia depende de AbNumber, una dependencia externa opcional.
- Riesgo de sesgo derivado del corpus de entrenamiento de AntiBERTy (repertorios de anticuerpos naturales), que puede infrarepresentar secuencias sinteticas o de diseno.
- No se documentan limitaciones de contexto o idioma mas alla de la etiqueta "en" del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OneScience-Group/IgFold
- Paper original: https://www.nature.com/articles/s41467-023-38063-x
- Instrucciones de PyRosetta: https://www.pyrosetta.org/downloads
