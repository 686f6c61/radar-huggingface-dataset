# oteam/alphafold2-ptm-model-4

## Resumen

AlphaFold 2 (variante Monomer pTM) es un modelo de predicción de estructura de proteínas a partir de secuencias de aminoácidos, alineamientos múltiples de secuencia (MSA) y plantillas estructurales opcionales. Esta ficha corresponde a la implementación no oficial publicada por el equipo OFoldX en el repositorio `oteam/alphafold2-ptm-model-4`, que reproduce la arquitectura descrita en el artículo original de DeepMind (Jumper et al., *Nature*, 2021) y añade las cabezas de confianza PAE (Predicted Aligned Error) y pTM (predicted Template Modeling score) propias de `model_1_ptm`.

El modelo combina un tronco Evoformer de 48 bloques (más 4 bloques extra-MSA) que actualiza conjuntamente las representaciones de MSA y de pares de residuos, con un módulo estructural de atención de puntos invariante que predice marcos de cadena principal, ángulos de cadena lateral, coordenadas atómicas y métricas de confianza. Cuenta con aproximadamente 93,3 millones de parámetros y un tamaño de repositorio de 0,4 GB en formato safetensors.

Su relevancia radica en que ofrece una implementación abierta y reutilizable dentro de la librería `ofoldx`, orientada a biología estructural computacional, evaluación de plegado de novo y análisis de confianza por residuo y por pares de residuos mediante PAE y pTM, sin depender del repositorio oficial de DeepMind.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + 4 bloques extra-MSA + módulo estructural de atención de puntos invariante (8 bloques); 4 pasadas de tronco |
| Parametros totales | 93,323 M (93.974.859 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (tamaño MSA 256, representación de pares 128, representación single 384) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biológico; sin idiomas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el diseño de AlphaFold 2: un tronco Evoformer de 48 bloques que actualiza de forma conjunta la representación del MSA (tamaño 256) y la representación por pares de residuos (tamaño 128), más 4 bloques extra-MSA, seguido de un módulo estructural de 8 bloques basado en atención de puntos invariante y 4 pasadas del tronco. Las dimensiones de las representaciones son MSA 256, pares 128 y single 384. Según la tabla de especificación de la model card, la variante Monomer pTM ocupa 93,323 M de parámetros y requiere aproximadamente 1,654 GFLOPs y 0,823 GMACs en una pasada directa medida con `multimolecule.utils` sobre una entrada sintética pequeña.

El entrenamiento utiliza MSA enmascarado (Masked-MSA) según la función de pérdida `AlphaFold2MaskedMsaLoss`. La model card no detalla el número de tokens, la composición del conjunto de datos, ni si se aplicó RLHF o DPO, por lo que esos datos no están disponibles. La predictibilidad incluye cabezas de confianza pLDDT, PAE y pTM; las variantes Multimer añaden MSA emparejadas y características relativas a cadenas para complejos proteicos.

## Capacidades

- Predicción de estructura de proteínas monoméricas a partir de secuencia de aminoácidos y MSA.
- Predicción de coordenadas atómicas, marcos de cadena principal y ángulos de cadena lateral.
- Estimación de confianza por residuo (pLDDT) y por pares de residuos (PAE) y pTM para evaluar la calidad de la predicción.
- Soporte de plantillas estructurales opcionales como entrada.
- Variante Multimer disponible para predicción de complejos multiproteicos (MSA emparejadas y características entre cadenas).
- Variante Initial-Guess para evaluación de diseños de binders de novo.
- Procesamiento de tensores crudos mediante `AlphaFold2Input`, `AlphaFold2Output` y procesadores/pipelines asociados en `ofoldx`.
- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento, código, matemáticas ni capacidades multilingües.

## Casos de uso

- Predicción de estructura de proteínas monoméricas: dado un alineamiento MSA de una secuencia objetivo, el modelo genera coordenadas atómicas y confianza pLDDT por residuo, útil para cribado inicial de candidatos en pipelines de biología estructural.
- Evaluación de calidad de plegado: el uso de PAE y pTM permite detectar regiones de baja confianza o dominios mal plegados antes de pasar a validación experimental.
- Procesamiento por lotes de genomas o proteomas: con 0,4 GB de pesos en safetensors y 93 M de parámetros, el modelo puede ejecutarse en pipelines automatizados para predicción masiva de estructuras.
- Análisis de interacciones proteína-proteína mediante la variante Multimer, que añade MSA emparejadas y características entre cadenas para predecir complejos.
- Diseño de binders de novo: la variante Initial-Guess permite evaluar estructuras candidatas generadas por herramientas de diseño.
- Docencia e investigación en plegado de proteínas: al ser una implementación no oficial y abierta en `ofoldx`, sirve para reproducir y estudiar la arquitectura Evoformer y el módulo de atención de puntos.
- Integración en flujos de trabajo con plantillas estructurales: la entrada opcional de plantillas permite incorporar información estructural previa cuando está disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 93,3 M de parámetros y pesos de 0,4 GB en safetensors, el peso en memoria en FP32 ronda ~0,4 GB, pero la VRAM real de inferencia depende del tamaño del MSA, la longitud de la secuencia y el modo de ejecución (no confirmado).
- GPU recomendadas: no disponible. El modelo está pensado para inferencia acelerada por GPU, pero la model card no especifica modelos concretos.
- Si cabe en GPU de consumo: no disponible. Dado el tamaño de parámetros (93 M) es plausible en GPU de consumo modernas, pero no se confirma en la información proporcionada.
- Opciones de despliegue: la librería `ofoldx` proporciona `AlphaFold2Model`, `AlphaFold2Processor` y `AlphaFold2Pipeline`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo biológico).
- Latencia y throughput: no disponible. La model card solo reporta 1,654 GFLOPs y 0,823 GMACs en una pasada directa sobre entrada sintética pequeña.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / MSA | Confianza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/alphafold2-ptm-model-4 | 93,3 M | MSA 256, pares 128, single 384 | pLDDT, PAE, pTM | AGPL-3.0 | Hugging Face (OFoldX) |
| oteam/alphafold2 | No disponible (variante Monomer) | MSA 256, pares 128, single 384 | pLDDT | No disponible en la ficha | Hugging Face (OFoldX) |
| oteam/alphafold2-multimer | 93,310 M | MSA 256, pares 128, single 384; 21 pasadas de tronco | No detallado | No disponible en la ficha | Hugging Face (OFoldX) |
| google-deepmind/alphafold (oficial) | No disponible en la información | No disponible | pLDDT, PAE, pTM | No disponible en la información | GitHub oficial |

La comparativa se limita a las variantes de la misma familia OFoldX y al repositorio oficial de DeepMind; no se dispone de datos de benchmarks ni de modelos comparables externos en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original de AlphaFold 2 no escribió esta ficha y que el repositorio oficial es `google-deepmind/alphafold`. La exactitud puede diferir de la implementación oficial.
- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial y la distribución de obras derivadas deben cumplir sus obligaciones de liberación de código fuente. Conviene revisar el impacto en productos propietarios.
- Sin datos de entrenamiento detallados: no se especifican el número de tokens, la composición del dataset ni si se aplicó RLHF/DPO, lo que dificulta evaluar sesgos y cobertura.
- Riesgo de alucinación estructural: como todo predictor de plegado, puede generar estructuras plausibles pero incorrectas en regiones de baja confianza; es imprescindible consultar pLDDT, PAE y pTM.
- Limitaciones de contexto: no se dispone de longitud máxima de secuencia documentada; el MSA se limita a 256 y las representaciones a tamaños fijos (128/384), lo que puede restringir secuencias largas o MSA muy profundos.
- Idiomas: no aplica; no es un modelo lingüístico.
- Caveat de producción: la ficha no documenta cuantizaciones, latencias ni requisitos de VRAM, por lo que la planificación de despliegue en producción requiere validación empírica adicional.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-ptm-model-4
- Variante Monomer: https://huggingface.co/oteam/alphafold2
- Variante Monomer pTM: https://huggingface.co/oteam/alphafold2-ptm
- Variante Multimer: https://huggingface.co/oteam/alphafold2-multimer
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Repositorio oficial de AlphaFold 2: https://github.com/google-deepmind/alphafold
- Artículo AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Artículo AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Artículo de diseño de binders (initial guess): https://doi.org/10.1038/s41467-023-38328-5
