# oteam/alphafold2-model-3

## Resumen

AlphaFold 2 es un modelo de prediccion de estructura de proteinas desarrollado originalmente por DeepMind (John Jumper et al.) y publicado en *Nature* en 2021. Esta ficha corresponde a una implementacion **no oficial** mantenida por el equipo OFoldX (usuario `oteam` en Hugging Face), distribuida bajo la libreria `ofoldx` y con licencia AGPL-3.0. El modelo predice la estructura tridimensional de proteinas a partir de su secuencia de aminoacidos, un alineamiento multiple de secuencias (MSA) y, opcionalmente, plantillas estructurales.

La arquitectura combina un tronco Evoformer de 48 bloques que actualiza de forma conjunta las representaciones de MSA y de pares de residuos, seguido de un modulo estructural de atencion a puntos invariantes (invariant-point-attention) de 8 bloques que produce marcos de esqueleto, angulos de cadena lateral, coordenadas atomicas y valores de confianza (pLDDT, PAE, pTM). El checkpoint alojado en este repositorio concreto contiene 92.966.603 parametros (aproximadamente 93 M), coherente con la variante monomerica descrita en la model card.

Su relevancia actual reside en que permite ejecutar prediccion de estructura proteica de alta precision dentro del ecosistema `ofoldx`, con variantes para monomeros, complejos multimericos, ensembles CASP14 y evaluacion con estimacion inicial (initial guess) para diseno de binders. No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino que opera sobre datos biologicos estructurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de estructura proteica con tronco Evoformer (48 bloques) y modulo estructural de atencion a puntos invariantes (8 bloques); 4 bloques extra-MSA |
| Parametros totales | 92.966.603 (segun safetensors); la model card indica 93,315 M para la variante monomerica |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre MSA de tamano 256 y representacion de pares de tamano 128) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Tamano del repositorio | 0,4 GB |
| Pipeline | other |
| Etiquetas | Biology, Protein, Structure Prediction |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura descrita en el paper original de AlphaFold 2. El tronco Evoformer procesa simultaneamente dos representaciones: la del alineamiento multiple de secuencias (MSA, tamano 256) y la de pares de residuos (pair, tamano 128), con una representacion single de tamano 384. A traves de 48 bloques Evoformer y 4 bloques extra-MSA, el modelo refina ambas representaciones de forma iterativa. Posteriormente, el modulo estructural de 8 bloques aplica atencion a puntos invariantes para predecir marcos de esqueleto, angulos de cadena lateral, coordenadas atomicas y valores de confianza. La variante multimerica extiende el modelo con MSAs emparejados y caracteristicas relativas de cadena para complejos proteicos, y puede detenerse antes si la estructura predicha converge.

El entrenamiento emplea objetivos estructurales y de MSA enmascarada (masked-MSA), segun indica la model card. La informacion proporcionada no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este dominio). El numero de pasadas del tronco (trunk passes) es de 4 para las variantes monomericas y de 21 para la multimerica, incluyendo la pasada inicial. La model card menciona una implementacion no oficial escrita por el equipo OFoldX, no por el equipo original de DeepMind.

## Capacidades

- Prediccion de estructura tridimensional de proteinas monomericas a partir de secuencia, MSA y plantillas opcionales.
- Prediccion de complejos proteicos multimericos mediante MSAs emparejados y caracteristicas relativas de cadena (variante multimer).
- Estimacion de confianza por residuo (pLDDT) y, en la variante pTM, metricas PAE y pTM.
- Generacion de ensembles de cinco modelos (CASP14) para ranking de predicciones y relajacion opcional con Amber/OpenMM.
- Evaluacion con estimacion inicial (initial guess) para complejos target-binder, usando coordenadas existentes en la primera pasada de reciclado.
- Soporte de plantillas estructurales (templates) en checkpoints que incluyen modulo de plantillas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en lenguaje natural ni capacidades multilingues; no es un modelo conversacional.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prediccion de estructura de proteinas monomericas en investigacion academica: el pipeline `fold` con `model="oteam/alphafold2"` permite obtener estructuras con pLDDT a partir de un fichero CIF de entrada, util para caracterizar proteinas sin estructura experimental resuelta.
- Modelado de complejos proteicos: la variante multimerica permite predecir la estructura de complejos multi-cadena, relevante en estudios de interacciones proteina-proteina y ensamblajes biologicos.
- Ranking de predicciones con ensemble CASP14: el pipeline con `model="oteam/alphafold2-casp14"` genera cinco modelos y los ordena por pLDDT medio, lo que mejora la seleccion de la mejor estructura candidata en flujos de validacion.
- Diseno de binders terapeuticos: la variante `initial-guess` evalua complejos target-binder usando coordenadas existentes como estimacion inicial, adecuada para iterar disenos de proteinas de union con Deep Learning.
- Relajacion estructural para refinamiento: la integracion con Amber y OpenMM (via PDBFixer) permite relajar la mejor estructura predicha, util antes de simulaciones de dinamica molecular o docking.
- Analisis de confianza estructural: los valores de pLDDT, PAE y pTM permiten filtrar regiones de baja confianza y priorizar experimentos de validacion (cristalografia, cryo-EM).
- Integracion en pipelines bioinformaticos automatizados: al ser una libreria Python (`ofoldx`), puede incorporarse en flujos de analisis estructural por lotes sobre CPU o GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El checkpoint ocupa 0,4 GB en disco (safetensors), pero el consumo en memoria durante la inferencia depende del tamano de la proteina, la profundidad del MSA y el numero de reciclados.
- GPU recomendadas: no disponible. La model card menciona ejecucion en `platform="CPU"` para el ensemble CASP14, lo que indica soporte de CPU, aunque sin datos de latencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: libreria `ofoldx` (instalable via `pip install ofoldx`); el pipeline `fold` acepta parametros como `num_samples`, `models_to_relax`, `platform` y `seed`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / MSA | Licencia | Disponibilidad |
|---|---|---|---|---|
| AlphaFold 2 (esta ficha, OFoldX) | ~93 M | MSA 256, pair 128 | AGPL-3.0 | Hugging Face (`oteam/alphafold2-model-3`) |
| AlphaFold 2 oficial (DeepMind) | no disponible en la informacion | no disponible | no disponible en la informacion | Repositorio `google-deepmind/alphafold` |
| AlphaFold-Multimer (variante OFoldX) | ~93,310 M | MSA 256, pair 128, 21 trunk passes | AGPL-3.0 | Hugging Face (`oteam/alphafold2-multimer`) |

No se dispone de datos de benchmarks ni de especificaciones de otros modelos comparables (por ejemplo, ESMFold o RoseTTAFold) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio ecosistema OFoldX y a la referencia del repositorio oficial.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo de DeepMind no escribio esta model card ni esta implementacion; la fidelidad respecto al modelo original no esta garantizada por el autor original.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes; el uso comercial en productos distribuidos o en servicios en red requiere revision legal y, en su caso, liberacion del codigo derivado.
- Dependencia de la libreria `ofoldx`: el modelo no es utilizable sin esta libreria y su pipeline especifico.
- Requiere MSA y, opcionalmente, plantillas: la calidad de la prediccion depende de la disponibilidad y calidad del alineamiento multiple de secuencias; no es un modelo de secuencia unica pura.
- Ambito limitado a proteinas: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Riesgo de predicciones de baja confianza en regiones desordenadas o sin homologia en las bases de datos; deben filtrarse mediante pLDDT y PAE.
- La relajacion con Amber requiere OpenMM y PDBFixer y solo es aplicable a monomeros proteicos lineales estandar.
- No se han publicado datos de sesgos, benchmarks ni evaluaciones independientes en la informacion disponible.
- El repositorio tiene un numero muy bajo de descargas (14) y ningun like, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/alphafold2-model-3
- Variante monomerica: https://huggingface.co/oteam/alphafold2
- Variante con pTM y PAE: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimerica: https://huggingface.co/oteam/alphafold2-multimer
- Codigo de la implementacion: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Paper original: https://doi.org/10.1038/s41586-021-03819-2
- Paper de AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper de initial guess para diseno de binders: https://doi.org/10.1038/s41467-023-38328-5
- Repositorio oficial de DeepMind: https://github.com/google-deepmind/alphafold
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
