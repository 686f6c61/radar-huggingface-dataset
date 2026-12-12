# oteam/alphafold2-model-4

## Resumen

AlphaFold 2 es un modelo de predicción de estructura de proteínas desarrollado originalmente por DeepMind y publicado en *Nature* en 2021. Esta ficha corresponde a `oteam/alphafold2-model-4`, una implementación **no oficial** distribuida por el equipo OFoldX (OTeam-AI4S) bajo la librería `ofoldx`, que reproduce la arquitectura Evoformer más el módulo estructural de atención de puntos invariantes del artículo original. El modelo predice coordenadas atómicas, ángulos de cadena lateral y valores de confianza (pLDDT, PAE, pTM) a partir de una secuencia de aminoácidos, un alineamiento múltiple de secuencias (MSA) y, opcionalmente, plantillas estructurales.

El checkpoint contiene 92.966.603 parámetros (unos 93,3 M según la model card), lo que lo sitúa en el rango de los modelos monomer de la familia AlphaFold 2. La arquitectura no es un transformer generativo de texto: es un predictor condicionado por MSA y plantillas, con 48 bloques Evoformer, 4 bloques extra-MSA y 8 bloques estructurales, con tamaños de representación de 256 (MSA), 128 (pares) y 384 (singles). El repositorio ocupa 0,4 GB y los pesos están en formato safetensors.

Su relevancia actual radica en que permite ejecutar predicción de estructura proteica de alta precisión dentro del ecosistema `ofoldx`, con variantes para monómero, monómero con pTM/PAE, multímero e *initial guess*, y una licencia AGPL-3.0 que condiciona su uso en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de estructura proteica condicionado por MSA y plantillas: tronco Evoformer (48 bloques) + 4 bloques extra-MSA + módulo estructural de atención de puntos invariantes (8 bloques) |
| Parametros totales | 92.966.603 (≈93,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; la entrada es MSA + secuencia, con MSA de tamaño 256 y representación de pares de 128) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; entrada/salida en el dominio de secuencias de aminoácidos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura descrita en el artículo original de AlphaFold 2 (Jumper et al., 2021). El tronco Evoformer actualiza conjuntamente las representaciones de MSA y de pares de residuos mediante 48 bloques, seguido de 4 bloques extra-MSA. A continuación, el módulo estructural de atención de puntos invariantes predice marcos de esqueleto, ángulos de cadena lateral, coordenadas atómicas y valores de confianza. La variante multimer extiende el modelo con MSAs emparejados y características relativas entre cadenas para predecir complejos proteicos (Evans et al., 2021). El modelo consume 4 pasadas de tronco (recycling) en la variante monómero y hasta 21 en la multimer, que puede detenerse antes si la estructura converge.

El entrenamiento combina objetivos estructurales y de MSA enmascarada, según indica la model card. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se especifican innovaciones adicionales más allá de las propias del artículo original: recycling iterativo, atención de puntos invariantes y, en la variante *initial guess*, uso de coordenadas existentes del complejo en la primera pasada de recycling.

## Capacidades

- Predicción de estructura tridimensional de proteínas monoméricas a partir de secuencia y MSA.
- Predicción de complejos proteicos multicadena (variante multimer) con MSAs emparejados.
- Estimación de confianza por residuo mediante pLDDT.
- Estimación de confianza inter-dominio mediante PAE y pTM (variante `alphafold2-ptm`).
- Uso de plantillas estructurales opcionales cuando el checkpoint incluye módulo de plantillas.
- Modo *initial guess*: evaluación de complejos target-binder usando coordenadas existentes en la primera pasada de recycling.
- Ensemble CASP14 de cinco modelos para ranking de predicciones y relajación opcional con Amber/OpenMM.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso genérico ni capacidades multilingües: es un modelo de dominio científico, no un LLM.

## Casos de uso

- **Predicción de estructura de proteínas de novo**: dado un FASTA y un MSA generado con herramientas estándar (HHblits, Jackhmmer), el pipeline `ofoldx.pipeline("fold", model="oteam/alphafold2")` devuelve estructuras muestreadas con sus valores de pLDDT, útiles para priorizar dianas en descubrimiento de fármacos.
- **Análisis de complejos proteína-proteína**: la variante multimer permite predecir la interfaz de complejos multicadena con MSAs emparejados, adecuada para estudiar interacciones en vías de señalización o ensamblajes macromoleculares.
- **Diseño de binders y evaluación con initial guess**: el modo `alphafold2-initial-guess` permite evaluar complejos target-binder usando sus coordenadas existentes como punto de partida, integrándose en flujos de diseño computacional de proteínas (paper de Bennett et al., 2023).
- **Ranking de modelos en CASP**: el ensemble CASP14 de cinco modelos permite rankear predicciones por pLDDT medio y relajar la mejor estructura con Amber, replicando el flujo de evaluación usado en competiciones de predicción estructural.
- **Anotación funcional estructural**: para proteínas sin estructura experimental, el modelo proporciona un modelo 3D con métricas de confianza que permiten inferir dominios, plegamientos y posibles sitios funcionales antes de recurrir a cristalografía o criomicroscopía.
- **Cribado virtual estructural a escala**: al ser un modelo de ~93 M de parámetros y 0,4 GB de pesos, puede desplegarse en clústeres modestos para predecir estructuras de cientos de proteínas en pipelines automatizados, usando CPU o GPU según el tamaño de la secuencia.
- **Validación de modelos experimentales**: comparar estructuras predichas con estructuras resueltas experimentalmente para detectar regiones de baja confianza (pLDDT bajo) que sugieran desorden intrínseco o errores de modelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~93 M de parámetros y pesos en safetensors (0,4 GB), el consumo base de pesos es reducido, pero el tronco Evoformer y las representaciones MSA/pares dominan el uso de memoria y dependen de la longitud de la secuencia y del tamaño del MSA.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño del modelo, GPUs de gama media-alta (RTX 3090/4090, A100, H100) son candidatas razonables, pero no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente sí para secuencias cortas y MSAs moderados, aunque no se confirma en la documentación.
- Opciones de despliegue: librería `ofoldx` (pip install ofoldx), con pipeline `fold`; soporte de ejecución en CPU y GPU (`platform="CPU"` en el ejemplo de ensemble). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La variante multimer puede detenerse antes si converge, lo que reduce el coste computacional en casos favorables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Confianza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/alphafold2-model-4 (esta ficha) | ≈93,3 M | MSA + secuencia + plantillas opcionales | pLDDT (y PAE/pTM en variantes) | AGPL-3.0 | Hugging Face (oteam) |
| AlphaFold 2 oficial (google-deepmind/alphafold) | ≈93 M (model_1) | MSA + secuencia + plantillas | pLDDT, PAE, pTM | Licencia de código abierto de DeepMind (no AGPL) | GitHub oficial |
| AlphaFold-Multimer oficial | ≈93 M | MSAs emparejados + características entre cadenas | pLDDT, PAE, pTM | Licencia de DeepMind | GitHub oficial |
| ESMFold (Meta) | ≈690 M | Secuencia única (sin MSA) | pLDDT | MIT (código) / modelo con términos propios | Hugging Face / GitHub |

La comparativa se limita a alternativas de la misma categoría (predicción de estructura proteica). No se dispone de datos de rendimiento comparativo en la información proporcionada, por lo que no se incluyen métricas de precisión.

## Limitaciones y advertencias

- **Implementación no oficial**: la model card indica explícitamente que el equipo de DeepMind no escribió esta ficha ni este checkpoint; la reproducibilidad respecto al modelo original no está garantizada.
- **Licencia AGPL-3.0**: el uso comercial en productos derivados exige cumplir las obligaciones de copyleft de la AGPL, lo que puede ser incompatible con despliegues propietarios o SaaS cerrados.
- **Dependencia de MSA y plantillas**: la calidad de la predicción depende críticamente de la calidad y profundidad del MSA; secuencias huérfanas o con pocos homólogos pueden producir estructuras de baja confianza.
- **Riesgo de sobreconfianza**: pLDDT y pTM son estimaciones del propio modelo; regiones desordenadas o interfaces pueden recibir confidencias engañosas.
- **Sesgo hacia proteínas bien representadas en bases de datos**: al igual que el modelo original, el rendimiento puede degradarse en familias proteicas poco estudiadas.
- **Sin soporte de lenguaje natural ni multilingüe**: no es un LLM; no debe usarse para tareas de texto, código o razonamiento general.
- **Requisitos de relajación**: la relajación con Amber requiere OpenMM y PDBFixer, y solo aplica a monómeros lineales estándar.
- **Datos incompletos**: no se especifican cuantizaciones, idiomas ni benchmarks en la información disponible; cualquier uso en producción debería validarse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-model-4
- Variante monómero: https://huggingface.co/oteam/alphafold2
- Variante monómero con pTM/PAE: https://huggingface.co/oteam/alphafold2-ptm
- Variante multímero: https://huggingface.co/oteam/alphafold2-multimer
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Documentación de ofoldx: https://ofoldx.valtech.ai/
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess (binder design): https://doi.org/10.1038/s41467-023-38328-5
- Repositorio oficial de DeepMind: https://github.com/google-deepmind/alphafold
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
