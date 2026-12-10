# OneScience-Group/CombFold

## Resumen

CombFold es un pipeline de código abierto desarrollado por el laboratorio dina-lab3D para predecir la estructura tridimensional de complejos proteicos de gran tamano. A diferencia de un modelo neuronal entrenado de forma convencional, CombFold es un sistema de ensamblaje combinatorio que orquesta predicciones de AlphaFold-Multimer sobre subcomplejos y combina los resultados mediante un algoritmo de optimizacion en C++ para reconstruir la estructura completa del complejo.

El modelo resuelve un problema practico de la biologia estructural: AlphaFold-Multimer funciona bien con pares de cadenas, pero su coste crece de forma cuadratica (o peor) cuando se intenta predecir directamente complejos con decenas de subunidades. CombFold descompone el problema en predicciones de subcomplejos mas pequenos y luego resuelve un problema combinatorio de transformaciones relativas entre subunidades. La publicacion original reporta soporte para complejos de al menos 18.000 aminoacidos y hasta 32 subunidades.

El paquete publicado en Hugging Face (4,2 GB) incluye los pesos oficiales de AlphaFold-Multimer para inferencia offline con ColabFold, el ensamblador combinatorio en C++17, scripts de preparacion de FASTA y un punto de entrada unificado de inferencia. Esta licenciado bajo Apache 2.0 y esta orientado a entornos de computacion cientifica, incluyendo aceleradores DCU a traves del entorno OneScience.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline combinatorio sobre AlphaFold-Multimer (Evoformer + estructura de difusion/trunk de AlphaFold2); ensamblador C++17 |
| Parametros totales | No disponible (CombFold no es una red neuronal entrenable; los pesos corresponden a AlphaFold-Multimer) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del numero de residuos totales del complejo; soporta complejos de al menos 18.000 aminoacidos) |
| Tipos de cuantizacion | No disponible (AlphaFold-Multimer se ejecuta en precision nativa; no se documentan cuantizaciones) |
| Idiomas soportados | en (etiqueta de la model card; el modelo opera sobre secuencias de aminoacidos, no texto natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | Parametros de AlphaFold-Multimer en el directorio `weight/` (formato nativo de ColabFold); estructuras de salida en PDB |

## Arquitectura y entrenamiento

CombFold no es una red neuronal entrenable: es un pipeline de cuatro etapas. La primera define las subunidades segun dominios proteicos y composicion de cadenas y genera un fichero `subunits.json`. La segunda genera ficheros FASTA para todas las parejas de subunidades y predice los subcomplejos correspondientes con AlphaFold-Multimer. La tercera, opcional, predice subcomplejos candidatos de mas de dos subunidades. La cuarta extrae las transformaciones relativas entre subunidades a partir de las estructuras PDB predichas y ejecuta un algoritmo de optimizacion combinatoria en C++17 para ensamblar el complejo completo.

La inferencia neuronal la realiza AlphaFold-Multimer preentrenado, con pesos oficiales incluidos en el paquete para permitir inferencia offline mediante ColabFold. CombFold aporta la capa de descomposicion y ensamblaje, ademas de la herramienta `AF2trans` para extraer transformaciones estructurales. El ensamblador combinatorio corre unicamente en CPU, mientras que la prediccion de subcomplejos con AlphaFold-Multimer requiere acelerador. El consumo de memoria escala con el numero total de residuos, la profundidad del MSA, el numero de modelos y el numero de reciclados. La publicacion de referencia es "Assembly of protein complexes by combining AlphaFold and combinatorial optimization" (Nature Methods, 2024).

## Capacidades

- Prediccion de estructura de complejos proteicos grandes combinando predicciones de subcomplejos de AlphaFold-Multimer.
- Prediccion de homomeros: ensambla complejos con multiples copias de la misma subunidad segun la estequiometria especificada.
- Prediccion de heteromeros: integra predicciones de distintas parejas o grupos de subunidades para construir la estructura completa.
- Ensamblaje a partir de resultados existentes de AlphaFold-Multimer, sin necesidad de reejecutar la prediccion neuronal.
- Ensamblaje guiado por crosslinking: incorpora opcionalmente restricciones de entrecruzamiento para constrenir las estructuras candidatas.
- Descomposicion automatica en subunidades a partir de dominios proteicos y composicion de cadenas.
- Generacion de ficheros FASTA para combinaciones por parejas o de mayor orden.
- Soporte de ejecucion en aceleradores DCU mediante el entorno OneScience (`onescience[bio-dcu]`).

## Casos de uso

- Prediccion de complejos proteicos de gran tamano en biologia estructural: a partir de las secuencias de las cadenas, CombFold descompone el complejo, predice subcomplejos con AlphaFold-Multimer y ensambla la estructura final, permitiendo abordar complejos que no caben en una prediccion directa.
- Analisis de homomeros con estequiometria conocida: para complejos con varias copias de la misma subunidad, el pipeline ensambla las copias segun la estequiometria indicada, util en el estudio de canales ionicos o capsides virales.
- Modelado de heteromeros multiproteicos: integra predicciones de distintas parejas de subunidades para reconstruir interacciones entre proteinas diferentes, aplicable a estudios de senalizacion celular.
- Reanalisis de resultados previos de AlphaFold-Multimer: si un laboratorio ya dispone de estructuras PDB de subcomplejos predichas, puede ensamblarlas directamente sin repetir la inferencia neuronal, ahorrando GPU.
- Refinamiento con datos experimentales de crosslinking: el ensamblaje guiado por restricciones de entrecruzamiento permite incorporar informacion de espectrometria de masas para validar o corregir la estructura propuesta.
- Integracion en pipelines de descubrimiento de farmacos: la estructura de complejos grandes es relevante para identificar interfaces proteina-proteina diana; CombFold puede generar modelos iniciales para docking y cribado virtual.
- Docencia e investigacion reproducible: el paquete incluye pesos y scripts para ejecucion offline, lo que facilita reproducir resultados en entornos sin acceso a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La etapa de ensamblaje combinatorio en C++ requiere unicamente CPU.
- La prediccion de subcomplejos con AlphaFold-Multimer requiere acelerador (GPU o DCU).
- La memoria necesaria escala con el numero total de residuos, la profundidad del MSA, el numero de modelos y el numero de reciclados; los complejos largos y la inferencia multimodelo incrementan el consumo.
- El entorno OneScience proporciona una base para DCU (`onescience[bio-dcu]`); para GPU se asume el soporte estandar de ColabFold, aunque la model card no detalla modelos concretos de GPU.
- Opciones de despliegue: ejecucion local con ColabFold y los pesos incluidos, o el entorno online OneCode para AI4S.
- Requisitos de compilacion del ensamblador: compilador C++17 (g++ en Linux), GNU Make (validado 4.2.1), cabeceras de Boost (con `boost/algorithm/string.hpp`) y la libreria `libboost_program_options`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / escala | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CombFold | Pipeline combinatorio sobre AlphaFold-Multimer | No disponible (pesos AF-Multimer) | Complejos de al menos 18.000 aminoacidos y hasta 32 subunidades | Apache 2.0 | Hugging Face, codigo C++ y scripts |
| AlphaFold-Multimer | Red neuronal de prediccion de estructura | No disponible en la informacion | Pares de cadenas; escala limitada en complejos grandes | No disponible en la informacion | Pesos incluidos en este paquete |
| ColabFold | Entorno de inferencia de AlphaFold | No disponible en la informacion | Prediccion de estructuras y complejos | No disponible en la informacion | Usado como motor de inferencia por CombFold |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- CombFold no es un modelo entrenable: su calidad depende de las predicciones de AlphaFold-Multimer sobre los subcomplejos; errores en las parejas se propagan al ensamblaje final.
- El coste computacional crece con el numero de parejas de subunidades, ya que se predice un subcomplejo por cada combinacion relevante.
- La prediccion de subcomplejos de mas de dos subunidades es opcional y aumenta el coste y el consumo de memoria.
- El ensamblaje combinatorio puede tener multiples soluciones candidatas; la seleccion depende del algoritmo de optimizacion y de las restricciones disponibles.
- La model card esta etiquetada para ingles y opera sobre secuencias de aminoacidos; no es un modelo de texto general.
- Riesgo de alucinacion estructural inherente a AlphaFold-Multimer en regiones desordenadas o con poca cobertura de MSA.
- La licencia Apache 2.0 permite uso comercial, pero los pesos de AlphaFold-Multimer incluidos pueden estar sujetos a sus propias condiciones; conviene verificar la licencia upstream antes de un uso comercial.
- La compilacion del ensamblador requiere Boost compilado para la plataforma concreta; no se deben copiar binarios entre sistemas operativos o arquitecturas distintas.
- El Makefile upstream esta configurado para macOS Homebrew; en Linux puede requerir variables de entorno (`COMBFOLD_BOOST_INCLUDE`, `COMBFOLD_BOOST_LIB`) si Boost no esta en las rutas por defecto.
- PyTorch no es una dependencia directa del pipeline actual de ColabFold ni de CombFold.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/CombFold
- Paper: https://www.nature.com/articles/s41592-024-02174-0
- Entorno OneCode para AI4S: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
