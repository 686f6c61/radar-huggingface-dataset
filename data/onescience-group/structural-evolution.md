# OneScience-Group/structural-evolution

## Resumen

Structural Evolution es un flujo de trabajo de recomendación de mutaciones para proteinas y anticuerpos desarrollado por OneScience-Group. No se trata de un modelo de lenguaje generativo al uso, sino de una herramienta que envuelve el modelo de lenguaje de proteinas condicionado por estructura ESM-IF1 para puntuar y priorizar sustituciones de aminoacidos en una cadena proteica diana a partir de su estructura tridimensional en formato PDB o CIF.

El flujo toma como entrada una estructura de proteina o complejo proteico, extrae la secuencia de tipo salvaje de la cadena diana, genera todos los candidatos de mutacion puntual (barrido mutacional profundo o *deep mutational scanning*) y calcula la log-verosimilitud de cada candidato bajo una condicion de esqueleto de cadena unica o multicadena. Las mutaciones se ordenan de mayor a menor puntuacion, lo que permite seleccionar sustituciones de alta probabilidad sin necesidad de datos experimentales etiquetados.

Su relevancia radica en que aplica un enfoque no supervisado a la optimizacion de secuencias de proteinas y anticuerpos, un problema historicamente dependiente de campanas experimentales costosas. El trabajo esta respaldado por el articulo publicado en *Science* (DOI 10.1126/science.adk8946) y el paquete se distribuye con licencia MIT, lo que facilita su integracion en entornos academicos e industriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje de proteinas condicionado por estructura (ESM-IF1, transformer con codificador de estructura) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del numero de residuos de la estructura de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (documentacion y soporte) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`esm_if1_20220410.pt`), estructuras de entrada PDB/CIF |

## Arquitectura y entrenamiento

Structural Evolution no entrena un modelo propio: utiliza ESM-IF1, un modelo de lenguaje de proteinas condicionado por estructura que predice la distribucion de secuencias dada una estructura de esqueleto tridimensional (tarea de *inverse folding*). El flujo envuelve este modelo en un pipeline de Python que, a partir de un PDB/CIF, aísla la cadena diana, construye la libreria de candidatos de mutacion puntual y evalua la log-verosimilitud de cada secuencia candidata en el contexto del esqueleto completo, opcionalmente con las cadenas vecinas del complejo (modo multicadena).

El entrenamiento subyacente de ESM-IF1 corresponde al descrito en el articulo de *Science*, basado en estructuras del PDB y en un objetivo de modelado de lenguaje condicionado por estructura. El repositorio no incluye detalles adicionales sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles en la informacion proporcionada. La innovacion practica del paquete es el uso de puntuaciones de verosimilitud estructura-condicionadas como criterio de seleccion no supervisado, sin necesidad de descargar datasets de entrenamiento adicionales para la inferencia estandar.

## Capacidades

- Recomendacion de mutaciones puntuales en proteinas a partir de estructura 3D, seleccionando sustituciones de aminoacidos de alta probabilidad.
- Optimizacion de secuencias de anticuerpos, con recomendaciones separadas para cadenas pesada y ligera.
- Evaluacion de mutaciones de una cadena diana en el contexto de un esqueleto multicadena, util para complejos proteicos.
- Cribado de candidatos de barrido mutacional profundo, puntuando todas las mutaciones puntuales y devolviendo las de mayor puntuacion.
- Control del numero de mutaciones recomendadas (`--n`, por defecto 10) y de la repeticion por posicion (`maxrep = 1` por defecto).
- Soporte de una libreria de secuencias externa en formato FASTA (`--seqpath`) y de limites de region (`--upperbound`, `--offset`) para restringir el espacio de busqueda.
- Exportacion de puntuaciones a CSV (`--outpath`) para su posterior analisis.
- Ejecucion en CPU (`--nogpu`) o en GPU/DCU, con aceleracion en hardware acelerado.
- Capacidades multilingues limitadas a la documentacion en ingles y chino; el modelo no procesa lenguaje natural como un LLM general.

## Casos de uso

- Optimizacion de anticuerpos terapeuticos: dado el PDB de un complejo anticuerpo-antigeno, como el ejemplo oficial LYCoV-1404 con el RBD de SARS-CoV-2, el flujo recomienda mutaciones en la cadena pesada condicionadas por la estructura del complejo, lo que ayuda a explorar variantes de afinidad sin cribado experimental inicial.
- Estabilizacion de proteinas: a partir de la estructura cristalografica de una enzima, se puntuan todas las sustituciones puntuales y se seleccionan las de mayor verosimilitud estructural, candidatas a mejorar el plegamiento o la estabilidad termica.
- Priorizacion de librerias de mutagénesis: cuando se dispone de una libreria FASTA de candidatos, el flujo la puntua directamente (`--seqpath`) y ordena las variantes, reduciendo el numero de clones a validar en el laboratorio.
- Ingenieria de interfaces proteina-proteina: el modo multicadena permite evaluar mutaciones en una cadena considerando el esqueleto de las cadenas vecinas, adecuado para optimizar sitios de union en complejos.
- Humanizacion o rediseno de regiones variables de anticuerpos: con los parametros `--upperbound` y `--offset` se restringe la recomendacion a regiones concretas (por ejemplo, CDR), lo que permite focalizar el rediseno en los bucles de union.
- Analisis de variantes en genomica estructural: dado un modelo estructural de una variante proteica, el flujo puede puntuar sustituciones alternativas y priorizar las que mantienen la coherencia estructural, como apoyo a la interpretacion de variantes de significado incierto.
- Docencia y prototipado en bioinformatica estructural: el paquete incluye un ejemplo ejecutable (`7mmo_abc_fvar.pdb`) y una interfaz de linea de comandos sencilla, lo que facilita su uso en cursos y pruebas de concepto de diseno computacional de proteinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia posible en CPU y en GPU/DCU; se recomienda GPU/DCU para acelerar la puntuacion de secuencias candidatas.
- El consumo de memoria de GPU/DCU y de memoria host crece con el tamano del complejo proteico y con el numero de candidatos de mutacion evaluados.
- No se especifican modelos de GPU concretos (A100, H100, RTX 4090, etc.) ni VRAM minima en la informacion proporcionada.
- El checkpoint de ESM-IF1 (`esm_if1_20220410.pt`) debe descargarse de Zenodo y colocarse en `~/.cache/torch/hub/checkpoints/`.
- Opciones de despliegue: ejecucion directa mediante `scripts/recommend.py`; el paquete se instala con `pip install onescience[bio]` en un entorno Python 3.11 (Conda).
- No se dispone de datos de latencia ni de throughput estimados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Structural Evolution (ESM-IF1) | Inverse folding condicionado por estructura | no disponible | no disponible | MIT | Hugging Face y Zenodo |
| ProteinMPNN | Inverse folding | no disponible | no disponible | MIT | Codigo abierto |
| ESM-2 | Modelo de lenguaje de proteinas (secuencia) | hasta 15B (variante mayor) | no disponible | MIT | Hugging Face |

La comparativa se limita a caracteristicas generales, ya que no se dispone de datos de rendimiento comparables en la informacion proporcionada. ProteinMPNN y ESM-2 se citan como alternativas de la misma categoria (diseno y modelado de proteinas), pero sus metricas no se han verificado en este contexto.

## Limitaciones y advertencias

- El flujo solo evalua mutaciones puntuales; no propone inserciones, deleciones ni mutaciones multiples combinadas de forma nativa.
- La calidad de las recomendaciones depende criticamente de la calidad de la estructura de entrada (PDB/CIF); estructuras experimentales de baja resolucion o modelos predichos pueden introducir sesgos.
- El modelo subyacente ESM-IF1 puede presentar sesgos derivados de la distribucion del PDB, con sobrerrepresentacion de ciertas familias proteicas y organismos modelo.
- Riesgo de que las puntuaciones de verosimilitud no correlacionen con efectos funcionales reales (afinidad, estabilidad, expresion); se requiere validacion experimental.
- No se han publicado datos de benchmarks en la informacion disponible, por lo que no es posible cuantificar su rendimiento frente a alternativas.
- La documentacion solo esta en ingles y chino; no hay soporte oficial en castellano.
- La licencia MIT permite uso comercial, pero el articulo asociado y las estructuras de entrada pueden tener sus propias restricciones que deben revisarse.
- El checkpoint de ESM-IF1 se descarga de forma externa desde Zenodo; la ruta esta fijada en el codigo (`~/.cache/torch/hub/checkpoints/esm_if1_20220410.pt`) y debe ajustarse manualmente si se almacena en otra ubicacion.
- La ejecucion en CPU es significativamente mas lenta, lo que limita su uso interactivo en equipos sin acelerador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/structural-evolution
- Articulo en Science: https://doi.org/10.1126/science.adk8946
- Pesos de ESM-IF1 en Zenodo: https://zenodo.org/records/12631662
- Entorno OneCode (prueba en linea): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
