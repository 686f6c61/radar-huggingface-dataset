# oteam/alphafold2-ptm-model-2

## Resumen

AlphaFold 2 es un modelo de prediccion de estructura de proteinas desarrollado originalmente por DeepMind (John Jumper et al., 2021) que predice la estructura tridimensional de una proteina a partir de su secuencia de aminoacidos, alineamientos multiples de secuencias (MSA) y plantillas estructurales opcionales. Esta ficha corresponde a `oteam/alphafold2-ptm-model-2`, una implementacion no oficial publicada por el equipo OFoldX bajo la libreria `ofoldx`, que reproduce la variante monomerica con cabecera de confianza pTM y PAE.

El modelo emplea una arquitectura de dos etapas: un tronco Evoformer de 48 bloques que actualiza conjuntamente las representaciones de MSA y de pares de residuos, seguido de un modulo estructural de atencion invariante a puntos (invariant point attention) que predice marcos de cadena principal, angulos de cadena lateral, coordenadas atomicas y valores de confianza. Con 93,3 millones de parametros y 4 pasadas de tronco (recycling passes), es relevante porque permite ejecutar localmente una reproduccion funcional de AlphaFold 2 en formato safetensors mediante la libreria OFoldX, sin depender del repositorio oficial de DeepMind.

La variante `ptm` anade prediccion de pTM (predicted TM-score) y PAE (predicted aligned error) respecto a la variante monomerica base, lo que facilita la evaluacion de la calidad global y relativa de la estructura predicha. El repositorio ocupa 0,4 GB y esta distribuido bajo licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + modulo estructural de atencion invariante a puntos (8 bloques), con 4 bloques extra-MSA |
| Parametros totales | 93.323.467 (93,323 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; el limite practico depende del tamano del MSA y de la longitud de la proteina) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura AlphaFold 2 descrita en el articulo original de Nature (2021). El tronco Evoformer procesa simultaneamente una representacion de MSA de tamano 256 y una representacion de pares de residuos de tamano 128, con representacion single de tamano 384. Tras el tronco, el modulo estructural de 8 bloques con atencion invariante a puntos genera las coordenadas atomicas y los marcos de cadena principal. La variante `ptm` ejecuta 4 pasadas de tronco (incluida la pasada inicial) y produce, ademas de la estructura, predicciones de pTM y PAE.

Segun la model card, el entrenamiento se realiza con objetivos estructurales y de MSA enmascarado (masked-MSA). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO, que en un modelo de prediccion estructural no resultan aplicables en el sentido habitual. La model card indica que esta es una implementacion no oficial y que el equipo de DeepMind no la ha redactado ni validado.

## Capacidades

- Prediccion de estructura tridimensional de proteinas monomericas a partir de secuencia, MSA y plantillas estructurales opcionales.
- Prediccion de confianza por residuo (pLDDT) y, en esta variante, confianza global (pTM) y error alineado predicho (PAE).
- Generacion de marcos de cadena principal, angulos de cadena lateral y coordenadas atomicas.
- Soporte de plantillas estructurales cuando el checkpoint incluye modulo de plantillas.
- Capacidad de relajacion con Amber/OpenMM y PDBFixer para monomeros lineales (requiere dependencias externas).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prediccion de estructuras de proteinas en pipelines de biologia estructural: el modelo toma una secuencia y su MSA y devuelve coordenadas atomicas con pLDDT y pTM, util para priorizar dianas en estudios de cribado estructural.
- Evaluacion de calidad de modelos de plegado: la cabecera pTM y PAE permite comparar la confianza global y el error relativo entre residuos, lo que sirve para filtrar predicciones antes de experimentos de laboratorio.
- Analisis de variantes y mutaciones: al predecir estructura para secuencias mutantes y comparar con la estructura de referencia, se pueden estimar cambios conformacionales o perdida de confianza local en la region mutada.
- Integracion en flujos de diseno de proteinas: la variante `initial-guess` del ecosistema OFoldX permite evaluar complejos diana-binder usando coordenadas existentes como conjetura inicial, relevante en diseno de binders de novo.
- Docencia e investigacion reproducible: al ser una implementacion en safetensors y libreria `ofoldx`, facilita la ejecucion local y la inspeccion del modelo en entornos academicos sin depender del repositorio oficial.
- Validacion de alineamientos MSA: como el modelo depende de la calidad del MSA, puede usarse para comparar el impacto de distintas estrategias de generacion de MSA en la confianza de la estructura predicha.
- Relajacion estructural: combinado con OpenMM y PDBFixer, permite refinar la mejor prediccion de un ensemble y obtener geometrias mas realistas para analisis posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 93,3 M de parametros, los pesos en precision de 32 bits ocupan aproximadamente 0,37 GB, y el consumo real depende del tamano del MSA y de la longitud de la proteina, que dominan el uso de memoria.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo, es plausible ejecutar en GPU consumer, pero la memoria del MSA y de las representaciones intermedias puede exigir GPUs con mayor VRAM en proteinas largas.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el repositorio ocupa 0,4 GB, lo que sugiere que los pesos caben en cualquier GPU moderna, aunque el pico de memoria durante la inferencia no esta documentado.
- Opciones de despliegue: libreria `ofoldx` (instalable con `pip install ofoldx`), con pipeline `ofoldx.pipeline("fold", model=...)`. La model card muestra ejecucion en plataforma CPU (`platform="CPU"`) para el ensemble CASP14. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Confianza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/alphafold2-ptm-model-2 (esta ficha) | 93,323 M | no aplica | pLDDT, pTM, PAE | AGPL-3.0 | Hugging Face, libreria ofoldx |
| oteam/alphafold2 | 93,315 M | no aplica | pLDDT | AGPL-3.0 | Hugging Face, libreria ofoldx |
| oteam/alphafold2-multimer | 93,310 M | no aplica | pLDDT, pTM, PAE (complejos) | AGPL-3.0 | Hugging Face, libreria ofoldx |
| AlphaFold 2 oficial (google-deepmind/alphafold) | no disponible en la informacion | no aplica | pLDDT, pTM, PAE | licencia oficial de DeepMind | GitHub google-deepmind/alphafold |

La comparativa se limita a variantes del mismo ecosistema porque la informacion proporcionada no incluye datos de otros predictores estructurales (por ejemplo, ESMFold o RoseTTAFold) ni sus especificaciones.

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte explicitamente de que el equipo de DeepMind no ha redactado ni validado esta version; la fidelidad respecto al modelo original no esta garantizada en la informacion disponible.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo derivado y puede condicionar el uso comercial o la distribucion de servicios basados en el modelo; conviene revisar el cumplimiento antes de integrarlo en productos.
- Dependencia de MSA y plantillas: la calidad de la prediccion depende criticamente de la profundidad y calidad del alineamiento multiple de secuencias y de las plantillas estructurales disponibles.
- Sin datos de benchmarks: no se han publicado resultados de MMLU, HumanEval, GSM8K ni metricas equivalentes de plegado (GDT-TS, lDDT) en la informacion disponible, por lo que no se puede verificar su rendimiento frente al AlphaFold 2 oficial.
- Riesgo de sobreconfianza: los valores de pLDDT, pTM y PAE son estimaciones del propio modelo y no sustituyen la validacion experimental; regiones desordenadas o de baja confianza deben interpretarse con cautela.
- Limitaciones de alcance: esta variante es monomerica; la prediccion de complejos requiere la variante `alphafold2-multimer`.
- Restricciones de relajacion: la relajacion Amber requiere monomeros lineales estandar, OpenMM y PDBFixer, y no aplica a estructuras con ligandos o modificaciones no soportadas.
- Idiomas y contexto: no aplica; el modelo no procesa texto ni tiene ventana de contexto linguistica.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, aunque el sesgo del dataset de entrenamiento (PDB) hacia proteinas bien caracterizadas estructuralmente es una limitacion conocida del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/alphafold2-ptm-model-2
- Variante monomerica: https://huggingface.co/oteam/alphafold2
- Variante con pTM y PAE: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Codigo OFoldX (AlphaFold 2): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Repositorio oficial de AlphaFold 2: https://github.com/google-deepmind/alphafold
- Paper original: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper de diseno de binders de novo (initial guess): https://doi.org/10.1038/s41467-023-38328-5
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
