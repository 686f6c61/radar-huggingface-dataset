# oteam/boltz2

## Resumen
Boltz-2 es un modelo de prediccion de estructura biomolecular all-atom y de afinidad de union proteina-ligando. La implementacion publicada bajo el identificador `oteam/boltz2` es una version no oficial desarrollada por el equipo OFoldX a partir del trabajo original de Passaro, Corso, Wohlwend, Reveiz, Thaler y colaboradores (MIT), descrito en el preprint "Boltz-2: Towards Accurate and Efficient Binding Affinity Prediction" (bioRxiv, junio de 2025). El repositorio oficial es `jwohlwend/boltz`.

El modelo combina un trunk Pairformer con atencion atomica, codificadores de plantillas y MSA, y difusion de coordenadas en espacio EDM para generar estructuras all-atom de proteinas, ARN, ADN y complejos con ligando. Un segundo modulo (variante `oteam/boltz2-affinity`) anade cabezas de afinidad por pares y aplica un flujo de dos etapas: primero predice y ordena estructuras, despues remuestrea y puntua el complejo seleccionado.

Es relevante porque unifica en un solo pipeline la prediccion de estructura y la estimacion de afinidad de union, dos tareas historicamente separadas en el diseno de farmacos. Con 506,762 millones de parametros en la variante de estructura y un unico forward de 3.512 GFLOPs sobre la entrada sintetica de referencia, el modelo esta pensado para ejecutarse en GPU de centro de datos, no en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con atencion atomica, codificadores de plantillas y MSA, y difusion de coordenadas EDM |
| Parametros totales | 506.762.496 (variante de estructura); 515.088.000 aprox. (variante de afinidad) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Tamano del repositorio | 2,0 GB |
| Bloques Pairformer / Plantilla / Confianza / Afinidad | 64 / 2 / 8 / ninguno (estructura); 64 / 0 / 8 / 8+4 (afinidad) |
| Single size / Pair size | 384 / 128 |
| Trunk passes | 4 (estructura); 6 (afinidad) |
| FLOPs y MACs (forward unico, entrada sintetica) | 3.512 GFLOPs y 1.751 GMACs (estructura) |

## Arquitectura y entrenamiento
La arquitectura se organiza en torno a un trunk Pairformer de 64 bloques con representaciones de pares de tamano 128 y representaciones simples de tamano 384. La atencion atomica y los codificadores de plantillas y MSA alimentan el trunk, que tras 4 pasadas (recycling) condiciona un modulo de difusion EDM que genera coordenadas all-atom. Ocho bloques de confianza producen las metricas de fiabilidad de la prediccion. La variante de afinidad anade 8+4 bloques de afinidad y 6 pasadas de trunk.

El entrenamiento se divide en tres fases: estructura, estimacion de confianza y afinidad de union. Para estructura se usan estructuras PDB publicadas antes del 1 de junio de 2023, parseadas como Biological Assembly 1, con modelos NMR tratados como conformeros separados, hasta 10 conformeros de ligando CCD y filtros al estilo AlphaFold 3; se incluyen factores B, plantillas y MSA. Se anaden conjuntos de dinamica molecular de MISATO (11.235 sistemas), ATLAS (1.284 proteinas) y mdCATH (5.270 sistemas), junto con datos de destilacion: unos 5 millones de monomeros de AlphaFold Database con lDDT global >= 0,5 y predicciones de Boltz-1 para ARN, complejos proteina-ADN, ARN-ligando, proteina-ligando, TCR-pMHC y MHC-peptido. El muestreo sobrepondera interfaces de anticuerpos y TCR, y las que se parecen a la interfaz de la Mpro de SARS-CoV-2.

Para afinidad se combinan mediciones continuas (Ki, Kd, IC50, AC50, EC50 y XC50) de ChEMBL, BindingDB y ensayos pequenos de PubChem con etiquetas binarias de PubChem HTS, fragmentos de CeMM y datos adicionales que la model card no detalla en el fragmento disponible. El modelo soporta ademas guiado por potenciales fisicos y Feynman-Kac durante el muestreo, activable con `use_potentials=True`.

## Capacidades
- Prediccion de estructura all-atom de proteinas, ARN, ADN y complejos multimoleculares.
- Prediccion de afinidad de union proteina-ligando en flujo de dos etapas (pliegue + remuestreo y puntuacion).
- Estimacion de confianza por prediccion (bloques de confianza integrados).
- Uso de plantillas estructurales, MSA, contactos y bolsillos como entradas del pipeline (`templates`, `contacts`, `pockets`).
- Guiado por potenciales fisicos y Feynman-Kac durante el muestreo.
- Acceso a representaciones internas mediante `Boltz2Representations`.
- Generacion de multiples muestras ordenadas por confianza para analisis de ensemble.

## Casos de uso
- Cribado virtual de farmacos: puntuar un lote de complejos proteina-ligando con la variante de afinidad para priorizar candidatos antes de ensayos experimentales, aprovechando la combinacion de puntuacion de estructura y afinidad en un solo pipeline.
- Diseno de anticuerpos: el muestreo sobrepondera interfaces de anticuerpos y TCR en el entrenamiento, lo que lo hace adecuado para modelar complejos antigeno-anticuerpo y complejos TCR-pMHC.
- Prediccion de complejos proteina-ADN y ARN-ligando: los datos de destilacion de Boltz-1 cubren explicitamente estas combinaciones, utiles en biologia estructural de acidos nucleicos.
- Modelado de resistencias virales: el entrenamiento sobrepondera interfaces similares a la Mpro de SARS-CoV-2, relevante para estudiar uniones a esa diana.
- Caracterizacion de conformeros: el tratamiento de modelos NMR como conformeros separados y los conjuntos de dinamica molecular (MISATO, ATLAS, mdCATH) permiten estudiar variabilidad conformacional y no solo una estructura unica.
- Integracion en pipelines de descubrimiento: la API de `ofoldx` (lectura de `.cif`, ejecucion de pipeline con semilla, salida con estructuras y confianzas) facilita automatizar generacion de estructuras y puntuaciones dentro de flujos internos.
- Analisis de bolsillos de union: los argumentos `contacts` y `pockets` permiten imponer restricciones para estudiar sitios de union concretos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni metricas equivalentes de biologia estructural (por ejemplo RMSD, lDDT o correlacion de afinidad). Los unicos datos numericos de rendimiento son los costes computacionales declarados: 3.512 GFLOPs y 1.751 GMACs por forward unico de la variante de estructura sobre la entrada sintetica de la API de ejemplo, medidos con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils`.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Con 506,8 millones de parametros en formato safetensors y un repo de 2,0 GB, la inferencia en precision de 16 bits requiere del orden de 1-2 GB solo para pesos, mas activaciones y batching, que no se cuantifican en la informacion disponible.
- GPU recomendadas: no disponible. El modelo no incluye guia de GPU; por tamano es candidato a GPU de centro de datos (A100, H100) o a GPU profesional de gama alta.
- GPU de consumo: no se especifica compatibilidad. El modelo depende de la libreria `ofoldx` y no se documentan backends de cuantizacion, por lo que no se puede confirmar ejecucion en RTX 4090 u otras tarjetas de consumo con los datos disponibles.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). El unico camino de ejecucion indicado es la libreria `ofoldx` (`pip install ofoldx`) con `ofoldx.pipeline("fold", model="oteam/boltz2")` o `ofoldx.pipeline("score", model="oteam/boltz2-affinity")`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la informacion disponible. Los dos modelos a los que se hace referencia directa en la model card son:

| Modelo | Relacion con Boltz-2 | Datos disponibles |
|---|---|---|
| AlphaFold 3 | Inspira los filtros de datos de entrenamiento y se cita como referencia metodologica | No disponible en la fuente |
| Boltz-1 | Fuente de datos de destilacion para ARN, ADN, ligando y complejos TCR/MHC | No disponible en la fuente |

## Limitaciones y advertencias
- Implementacion no oficial: la model card indica explicitamente que se trata de una implementacion UNOFFICIAL de Boltz-2 escrita por el equipo OFoldX, no por los autores originales; conviene validar resultados frente al repositorio oficial `jwohlwend/boltz`.
- Licencia AGPL-3.0: es copyleft fuerte; el uso en servicios en red puede obligar a liberar el codigo bajo la misma licencia. Revisar implicaciones antes de uso comercial o despliegue como servicio.
- Riesgo de alucinacion estructural: aunque en este dominio el riesgo se traduce en predicciones plausibles pero incorrectas, la model card no documenta metricas de error (RMSD, lDDT, correlacion de afinidad) con las que acotar la fiabilidad.
- Cortes temporales en entrenamiento: el cribado de PDB se limita a estructuras anteriores al 1 de junio de 2023, lo que puede infravalorar dianas o familias descubiertas despues.
- Cobertura sesgada: el muestreo sobrepondera interfaces de anticuerpos, TCR y similares a la Mpro de SARS-CoV-2, lo que puede sesgar la calidad segun el tipo de complejo.
- Especificacion incompleta: la model card disponible esta truncada en la seccion de datos de afinidad, y no se documentan opciones de cuantizacion, backend ni requisitos de VRAM, lo que complica la planificacion de produccion.
- Dependencia de una libreria concreta: la ejecucion pasa exclusivamente por `ofoldx`, sin integracion declarada con otros ecosistemas de inferencia.

## Enlaces
- Hugging Face (modelo de estructura): https://huggingface.co/oteam/boltz2
- Hugging Face (variante de afinidad): https://huggingface.co/oteam/boltz2-affinity
- Codigo de la implementacion OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/boltz2
- Repositorio oficial de Boltz-2: https://github.com/jwohlwend/boltz
- Paper (bioRxiv): https://doi.org/10.1101/2025.06.14.659707
- Libreria ofoldx: https://ofoldx.valtech.ai/
