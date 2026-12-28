# oteam/abodybuilder2

## Resumen

ABodyBuilder2 es un modelo de prediccion de estructura atomica completa de anticuerpos (cadenas pesada `H` y ligera `L`) a partir de secuencias de aminoacidos, sin necesidad de plantillas ni alineamientos multiples de secuencias. Forma parte de la familia ImmuneBuilder, desarrollada originalmente por el grupo de Charlotte M. Deane (Universidad de Oxford) y publicada en *Communications Biology* en 2023; esta version en el Hub es una implementacion no oficial mantenida por OFoldX bajo la libreria `ofoldx`.

El modelo es un ensemble de cuatro modulos independientes de invariant-point-attention de estilo AlphaFold-Multimer, con 8 bloques de actualizacion IPA, 12 cabezas de atencion y 87,97 millones de parametros en total (aproximadamente 0,315 GFLOPs por forward pass). Cada residuo se representa con 14 slots atomicos, lo que permite generar modelos al-atom directamente desde la secuencia.

Su relevancia practica radica en que sustituye a metodos de modelado por homologia en un regimen de coste computacional muy bajo (inferencia en CPU o GPU consumer) y con precision competitiva en regiones determinantes como los bucles CDR, lo que lo hace utilizable en pipelines de diseno de anticuerpos a escala. La licencia AGPL-3.0 condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 4 modulos de invariant-point-attention (estilo AlphaFold-Multimer), 8 bloques IPA por modulo |
| Parametros totales | 87.973.624 (~87,97 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de prediccion estructural; no maneja contexto de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors en precision de entrenamiento) |
| Idiomas soportados | No disponible (entrada en forma de secuencia de aminoacidos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria `ofoldx`) |

Datos adicionales de la model card: 12 cabezas de atencion, 8 capas, tamanos de embedding por miembro del ensemble 128, 256, 256 y 256; FLOPs 0,315 G y MACs 0,157 G por forward pass. Tamano del repositorio: 0,7 GB.

## Arquitectura y entrenamiento

ABodyBuilder2 combina cuatro modulos de estructura independientes, todos con arquitectura de invariant-point-attention de tipo AlphaFold-Multimer (8 bloques de actualizacion IPA, 12 cabezas de atencion). Cada modulo predice 14 slots atomicos por residuo, lo que da lugar a una representacion al-atom. Las trazas Cα de los cuatro miembros se alinean entre si para estimar el desacuerdo por residuo, y las predicciones se ordenan por error de ensemble creciente; ese error de ensemble se expone como metrica de confianza. El refinado opcional con OpenMM y PDBFixer esta desactivado por defecto (`refinement.enabled=False`).

El entrenamiento usa perdidas de FAPE con clamping, de violacion estructural y de torsion, optimizadas con RAdam y batch size 64. Los datos de entrenamiento son 7.084 estructuras de anticuerpos de SAbDab (31 de julio de 2021), con 49 anticuerpos de validacion del Rosetta Antibody Benchmark y 34 estructuras de test. No se emplean plantillas ni MSA en inferencia. La model card no detalla si hubo etapas de RLHF o ajuste por preferencias (no aplicable en este dominio).

## Capacidades

- Prediccion de estructura tridimensional al-atom de anticuerpos a partir de secuencia (cadenas `H` y `L`), en formato FASTA con registros `>H` y `>L`.
- Modelado directo sin plantillas estructurales ni alineamientos multiples de secuencias.
- Estimacion de incertidumbre por residuo mediante alineamiento de trazas Cα del ensemble y ranking por error de ensemble.
- Prediccion de bucles CDR, regiones marco y la interfaz entre cadenas pesada y ligera.
- Variantes de la misma familia para nanobodies (NanoBodyBuilder2, una sola cadena `H`) y receptores de celulas T (TCRBuilder2 y TCRBuilder2+, cadenas `B` y `A`).
- Integracion con la libreria `ofoldx` mediante un pipeline de tipo `fold`.
- No dispone de generacion de texto, razonamiento simbolico, codigo, tool calling ni capacidades conversacionales: es un modelo exclusivamente estructural.

## Casos de uso

- **Diseño de librerias de anticuerpos**: dado un conjunto de millones de secuencias candidatas generadas por modelos generativos, ABodyBuilder2 puede predecir sus estructuras al-atom en CPU/GPU de forma masiva (0,315 GFLOPs por forward) para filtrar por calidad de CDR y exposicion de epitopo antes de pasar a validacion experimental.
- **Humanizacion de anticuerpos**: para cada mutacion de injerto de regiones marco, predecir la estructura del candidato y usar el error de ensemble por residuo para comprobar que el injerto no distorsiona el plegado ni la interfaz H-L.
- **Priorizacion en pipelines de screening**: integrar un paso de prediccion estructural entre el filtrado por secuencia y la expresion en laboratorio, ordenando candidatos por confianza estructural para reducir el numero de ensayos de unión.
- **Anotacion estructural de patrones de union**: analizar parches de paratopo en los CDR para clasificar repertorios y calcular similitud estructural entre anticuerpos candidatos de una campaña de descubrimiento.
- **Prediccion de nanobodies en formato de una sola cadena**: usando la variante NanoBodyBuilder2 del mismo pipeline, modelar VHH para desarrollo de terapias y herramientas de imagen donde no hay cadena ligera.
- **Modelado de receptores de celulas T para inmunoterapia**: con TCRBuilder2/TCRBuilder2+, obtener modelos estructurales de dominios variables alfa/beta para estudiar la diversidad estructural frente a la complejidad genetica descrita en el articulo original.
- **Analisis de mutaciones en produccion**: evaluar el efecto estructural de mutaciones en anticuerpos ya desarrollados (estabilidad de la interfaz VH-VL, esteric conflicts) en pipelines automatizados de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de resultados de RMSD, DockQ ni comparativas numericas frente a otros predictores; solo menciona la existencia de 49 anticuerpos de validacion del Rosetta Antibody Benchmark y 34 estructuras de test.

## Requisitos de hardware

- **VRAM estimada**: el conjunto de pesos pesa aproximadamente 0,7 GB; con overhead de activaciones para secuencias de longitud tipica de anticuerpo (200-450 residuos por cadena), la inferencia cabe ampliamente por debajo de 4 GB de memoria.
- **GPU recomendadas**: cualquier GPU consumer moderna (RTX 3060, RTX 4090) con pocos GB de VRAM; tambien GPUs de centro de datos (A100, H100) aunque estan sobredimensionadas para este tamano (87,97 M parametros, 0,315 GFLOPs por forward pass).
- **Ejecucion en CPU**: viable por el reducido coste de computo; ademas, los modulos usan atencion invariante en puntos, que no escala cuadraticamente con la longitud de la secuencia.
- **Opciones de despliegue**: pipeline `fold` de la libreria `ofoldx` (`pip install ofoldx`). No consta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos estructurales.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Plantillas/MSA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ABodyBuilder2 (este, OFoldX) | Ensamble IPA al-atom para anticuerpos | 87,97 M (4 miembros) | No / No | AGPL-3.0 | Hub `oteam/abodybuilder2`, codigo en OFoldX |
| ImmuneBuilder oficial (oxpig) | Misma arquitectura, referencia original | 87,97 M (ABodyBuilder2) | No / No | No disponible en la informacion | GitHub `oxpig/ImmuneBuilder` |
| AlphaFold-Multimer | Prediccion generica de complejos proteicos | Cientos de millones | No / Si | No disponible en la informacion | Disponible publicamente |
| NanoBodyBuilder2 / TCRBuilder2(+) | Variantes de la familia inmunitaria | 87,97 M / 68,82 M | No / No | AGPL-3.0 | Hub `oteam/*` |

No se dispone de datos cuantitativos comparativos (RMSD, DockQ) en la informacion proporcionada para establecer diferencias de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Es una implementacion **no oficial**: la model card indica explicitamente que el equipo de ImmuneBuilder no escribio la tarjeta y que el repositorio oficial es `oxpig/ImmuneBuilder`; su validacion y soporte dependen de OFoldX.
- **Licencia AGPL-3.0**: oblida a liberar el codigo fuente de las obras derivadas y de los servicios en red que la utilicen; riesgo legal importante para uso en productos propietarios, SaaS o pipelines comerciales cerrados.
- El modelo solo modela anticuerpos `H`/`L` (o cadenas especificas segun variante); no es un predictor general de proteinas ni de complejos anticuerpo-antigeno: predice la estructura del anticuerpo aislado sin antigeno.
- No utiliza plantillas ni MSA, lo que reduce coste pero puede empeorar la precision en regiones de secuencia atipica o en anticuerpos muy divergentes de los datos de SAbDab.
- Los conjuntos de entrenamiento son relativamente pequenos (7.084 estructuras de anticuerpos; 1.935 nanobodies; 704-881 TCR), con sesgo hacia estructuras depositadas en SAbDab/STCRDab y por tanto hacia familias bien representadas.
- El refinado con OpenMM/PDBFixer esta desactivado por defecto, por lo que puede haber conflictos estericos residuales si no se activa.
- Riesgo de sobreconfianza: el error de ensemble es una heuristica relativa, no una probabilidad calibrada de error estructural.
- No hay informacion sobre cuantizacion ni sobre precision numerica; la interoperabilidad depende exclusivamente de la libreria `ofoldx` (no hay pesos GGUF ni conversion a otros formatos documentada).

## Enlaces

- Hugging Face: https://huggingface.co/oteam/abodybuilder2
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/immunebuilder
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Repositorio oficial ImmuneBuilder: https://github.com/oxpig/ImmuneBuilder
- Paper ABodyBuilder2: https://doi.org/10.1038/s42003-023-04927-7
- Paper TCRBuilder2: https://doi.org/10.1038/s42003-025-07708-6
- Variantes en el Hub: https://huggingface.co/oteam/nanobodybuilder2 , https://huggingface.co/oteam/tcrbuilder2 , https://huggingface.co/oteam/tcrbuilder2-plus
