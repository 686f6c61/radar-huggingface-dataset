# oteam/bioemu2

## Resumen

BioEmu2 es un modelo de difusion EDM (*equivariant diffusion model*) sobre coordenadas cartesianas de atomos completos, disenado para la prediccion de estructuras biomoleculares, el muestreo de ensamblados de equilibrio y la propagacion temporal de conformaciones. Lo desarrolla el equipo de BioEmu2 en Microsoft Research (autoria en el articulo arXiv:2611.27924), mientras que esta publicacion en el Hub es una implementacion no oficial distribuida por el equipo OFoldX.

El modelo aborda un problema practico de la biologia estructural computacional: la prediccion de una unica estructura estatica no captura la plasticidad conformacional que determina la funcion de proteinas y acidos nucleicos. BioEmu2 genera conjuntos de conformaciones con pesos termodinamicos aproximados y puede propagar dinamicamente una conformacion inicial a traves de un intervalo de tiempo lag, emulando trayectorias de dinamica molecular a una fraccion del coste.

Su relevancia actual radica en que cubre proteinas, ARN, ADN, ligandos y componentes ramificados con un unico modelo de 511,85 millones de parametros, y una sola funcion de perdida EDM compartida para prediccion estructural, muestreo de equilibrio y propagacion temporal. La publicacion es una *preview* con 0 descargas y peso de repositorio de 2,0 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion EDM todo-atomo sobre coordenadas cartesianas; tronco MSA (4 bloques) + PairMixer (48 bloques), codificador de atencion atomica, cabeza distograma (64 bins) y modulo de difusion dual atomo/token (16 bloques) |
| Parametros totales | 511.850.067 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estructural, no de texto) |
| Tipos de cuantizacion | No disponible (distribucion en safetensors; sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No aplica (modelo de biologia estructural, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repositorio de 2,0 GB, libreria ofoldx) |

especificaciones internas de la arquitectura:

| Token width | Pair width | Bloques MSA | Bloques PairMixer | Atom width | Diffusion width | Bloques de difusion | Bins de distograma | FLOPs (G) | MACs (G) |
|---|---|---|---|---|---|---|---|---|---|
| 384 | 256 | 4 | 48 | 128 | 768 | 16 | 64 | 14,064 | 7,019 |

Los FLOPs y MACs son estimaciones de un unico forward para la arquitectura por defecto sobre la entrada sintetica pequena del ejemplo de API, medidas con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils`.

## Arquitectura y entrenamiento

BioEmu2 es un modelo de score de difusion EDM condicional sobre coordenadas cartesianas de todos los atomos. El tronco combina 4 bloques de procesamiento de MSA con 48 bloques de PairMixer; a continuacion, un codificador de atencion atomica y una cabeza de distograma de 64 bins alimentan un modulo de estructura de 16 bloques con doble flujo atomo/token. Una unica perdida EDM de eliminacion de ruido (`EDM denoising loss`) entrena de forma conjunta las tres tareas, condicionando sobre banderas de metodo, contactos opcionales y, cuando procede, estructura inicial y tiempo lag opcionales. En inferencia se emplea difusion inversa EDM con `step_scale=1.5` para prediccion estructural y `step_scale=1.0` para muestreo de equilibrio.

El entrenamiento se realizo sobre estructuras experimentales del PDB (preprocesado Boltz-1, 189.745 sistemas de entrenamiento), trayectorias de dinamica molecular generadas por Microsoft (`MSR_cath2`, `MSR_cath3`, `MSR_cath_dimers`, `MSR_heterodimers`, `MSR_pdbbind2020`, `MSR_pdbbind2020_apo_free` y `MSR_megasim_merge`), estructuras predichas por IA de la AlphaFold Protein Structure Database (monomeros, multiconformacion de homodimeros y de heterodimeros) y estructuras Teddymer. La model card no documenta fases de RLHF ni DPO, ni el numero total de tokens o frames de trayectoria empleados.

## Capacidades

- Prediccion de estructura todo-atomo (proteinas, ARN, ADN, ligandos y componentes ramificados) en modo `structure` con `step_scale=1.5`.
- Muestreo de ensamblados conformacionales de equilibrio en modo `equilibrium` con `step_scale=1.0`, devolviendo conjuntos de estructuras decodificadas en orden de generacion.
- Propagacion con retardo temporal (*time-lagged propagation*) condicionada por una conformacion inicial y un tiempo lag.
- Condicionamiento opcional por MSA y por mapa de contactos (`msa`, `contacts`).
- Generacion de distogramas como salida intermedia mediante la cabeza de 64 bins.
- Soporte de muestreo reproducible mediante semilla (`seed`).
- Integracion con la libreria `ofoldx` a traves de `ofoldx.pipeline("fold", model="oteam/bioemu2")` y el objeto de resultado `BioEmu2FoldResult`.
- No dispone de generacion de texto, tool calling, capacidades de agentes ni funciones multimodales linguisticas: es un modelo numerico de estructura molecular.

## Casos de uso

- Descubrimiento de farmacos basado en estructura: generar ensamblados de equilibrio de una diana proteica para identificar bolsillos cripticos y conformaciones abiertas/cerradas antes de hacer docking virtual, aprovechando el modo `equilibrium` en lugar de una unica conformacion rigida.
- Prediccion de complejos proteina-ligando: modelar conjuntamente la cadena proteica y el ligando en coordenadas cartesianas todo-atomo con un unico modelo, cubriendo tambien `MSR_pdbbind2020` en el entrenamiento, lo que resulta util para priorizar compuestos.
- Estudio de plasticidad en complejos dimericos: muestrear multiconformaciones de homodimeros y heterodimeros para analizar interfaces alternativas, un caso directamente representado en los datos de entrenamiento (AlphaFold DB y trayectorias `MSR_cath_dimers`/`MSR_heterodimers`).
- Emulacion de dinamica molecular: usar la propagacion lag condicionada en una conformacion inicial para aproximar trayectorias a coste muy inferior a una simulacion atomistica, filtrando rapidamente transiciones conformacionales de interes antes de lanzar MD completa.
- Modelado de acidos nucleicos y componentes ramificados: obtener ensamblados conformacionales de ARN o ADN con un mismo checkpoint, evitando mantener pipelines separados por tipo de biomolecula.
- Priorizacion en cribado estructural masivo: `step_scale=1.5` en modo `structure` y costes de 7,019 GMACs / 14,064 GFLOPs por forward permiten puntuar cientos o miles de sistemas candidatos en paralelo, con `num_samples` y `seed` controlados.
- Integracion en pipelines de biologia estructural reproducibles: el condicionamiento por MSA y por contactos permite reutilizar informacion evolutiva y restricciones experimentales (por ejemplo, contactos de resonancia magnetica nuclear o reticulacion) para sesgar el muestreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye estimaciones de coste computacional por forward (14,064 GFLOPs y 7,019 GMACs para la arquitectura por defecto sobre una entrada sintetica pequena); no figuran metricas de precision estructural (RMSD, TM-score, lDDT) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicitada. Con 511,85 millones de parametros en safetensors y un repositorio de 2,0 GB, la carga en precision de la distribucion requiere del orden de 2 GB solo para pesos, mas activaciones y buffers del proceso de difusion inversa (16 bloques de difusion con anchura 768 y coordenadas de todos los atomos).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, cabria esperar ejecucion comoda en GPU de clase profesional y en GPU de consumo con al menos 8 GB de VRAM, pero el dato no esta publicado.
- Cabe en GPU de consumo: no confirmado por la documentacion; el peso de 2,0 GB sugiere que si, pero no se indica la GPU concreta ni la VRAM pico medida.
- Opciones de despliegue: la unica ruta documentada es la libreria `ofoldx` (`pip install ofoldx`) mediante `ofoldx.pipeline("fold", model="oteam/bioemu2")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo estructural.
- Latencia y throughput estimados: no disponible. Como referencia de coste, 14,064 GFLOPs por forward en la arquitectura por defecto, sin datos de tiempo medido.

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible. La model card no incluye comparaciones con BioEmu (version original), AlphaFold 2/3, Boltz-1 ni otros modelos de ensamblados conformacionales, y no se dispone de metricas de este checkpoint frente a ellos. Unico dato de referencia cualitativo: el entrenamiento menciona preprocesado Boltz-1 para las estructuras del PDB y estructuras de la AlphaFold Protein Structure Database como datos de entrenamiento, no como comparacion de rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/bioemu2 | 511.850.067 | No aplica | No disponible | AGPL-3.0 | Hugging Face (implementacion no oficial, preview) |
| BioEmu2 oficial (microsoft/bioemu2) | No disponible | No aplica | No disponible | No disponible | Repositorio GitHub oficial |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo de BioEmu2 no escribio esta ficha y que los artefactos distribuidos son parte del proyecto OFoldX. Para resultados publicables conviene contrastar con el repositorio oficial `microsoft/bioemu2`.
- Estado de publicacion: la ficha corresponde a un *preview checkpoint* con 0 descargas y 0 likes en el momento de la consulta, lo que implica un riesgo alto de cambios de API, pesos o comportamiento.
- Licencia AGPL-3.0: es licencia copyleft fuerte; el uso en productos o servicios en red puede obligar a liberar el codigo fuente derivado. Requiere revision legal antes de cualquier despliegue comercial.
- Riesgo de artefactos estructurales: al ser un modelo generativo de difusion sobre coordenadas, puede producir conformaciones estericamente tensionadas o ensembles con pesos termodinamicos sesgados; no se documenta ninguna validacion energetica en la informacion disponible.
- Dependencia de datos: el modelo se apoyo en trayectorias MD generadas por Microsoft y en estructuras predichas por IA, por lo que hereda sesgos de composicion y cobertura del PDB y de esos conjuntos sinteticos (por ejemplo, sobrerrepresentacion de proteinas solubles bien estudiadas).
- Longitud y tamano de sistema: no se documentan limites de numero de residuos, atomos ni de longitud de la cadena MSA; con anchuras de token 384 y par 256 y atencion sobre atomos, sistema grandes pueden agotar memoria.
- Sin cuantizaciones publicadas: no hay versiones GGUF ni pesos reducidos, lo que limita el despliegue en entornos con poca memoria.
- Idiomas: no aplica, pero no existe soporte de texto, dialogo, tool calling ni agentes; no debe emplearse fuera de tareas de modelado biomolecular.
- Requiere la libreria `ofoldx` para cargar los pesos; no es un checkpoint estandar de transformers.
- Ausencia de benchmarks: no hay metricas publicadas que permitan verificar la calidad de los ensamblados ni compararla con BioEmu original, AlphaFold o Boltz.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/bioemu2
- Articulo: https://arxiv.org/abs/2611.27924 (DOI: 10.48550/arXiv.2611.27924)
- Codigo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/bioemu2
- Repositorio oficial de BioEmu2: https://github.com/microsoft/bioemu2
- Proyecto OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Incidencias y contacto: https://github.com/OTeam-AI4S/OFoldX/issues
