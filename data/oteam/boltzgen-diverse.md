# oteam/boltzgen-diverse

## Resumen

BoltzGen es un modelo de difusión atomística para el diseño de binders biomoleculares (proteínas y péptidos) mediante generación conjunta de secuencia y estructura, con rediseño opcional de secuencia y evaluación por refolding. La implementación publicada en este repositorio, `oteam/boltzgen-diverse`, es una reproducción no oficial a cargo del equipo OFoldX del trabajo descrito en el preprint "BoltzGen: Toward Universal Binder Design" (Stark et al., bioRxiv, noviembre de 2025).

El modelo combina un trunk de 64 bloques Pairformer más 4 bloques MSA con un denoiser EDM de 24 bloques que genera de forma simultánea la secuencia y las coordenadas atómicas. La variante "diverse" prioriza la diversidad estructural de los candidatos generados, frente a la variante hermana `boltzgen-adherence`, orientada a la adherencia a las restricciones del objetivo.

Con 482,2 millones de parámetros y un tamaño de repositorio de 3,9 GB en formato safetensors, es relevante para grupos de diseño computacional de fármacos y proteínas que necesitan un pipeline de binder design reproducible, con soporte para múltiples protocolos (proteína, péptido, nanobody, anticuerpo, molécula pequeña) y evaluación integrada mediante inversa folding y ranking de candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion all-atom con trunk Pairformer (64 bloques Pairformer + 4 bloques MSA) y denoiser EDM de 24 bloques token |
| Parametros totales | 482.213.000 (482,213 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BoltzGen es un modelo de difusión atomística de biomoléculas guiado por restricciones. Un Pairformer reciclado combina características de átomos, tokens, MSA, plantillas, contactos, sitio de unión y estructura secundaria; sobre esa representación, un denoiser EDM genera simultáneamente secuencia y coordenadas atómicas. El modelo se entrena con un objetivo de difusión EDM para el generador de estructura all-atom, y de forma separada se entrena un modelo de inversa folding condicionado a estructura (BoltzIF y Alternativa SolubleMPNN) que permite rediseñar la secuencia sobre el backbone generado.

Según la model card, la representación tiene tamaño 384/128, con 64 bloques Pairformer, 4 bloques MSA y 24 bloques token en el denoiser. Las estimaciones de coste computacional son de 3.481 GFLOPs y 1.736 GMACs por forward en la entrada sintética pequeña del ejemplo de API. La composición detallada del dataset de entrenamiento no está completamente disponible en la información proporcionada; la model card solo indica que se usa una mezcla de datos construida a partir de Boltz- (texto truncado en la fuente). No se detallan procesos de RLHF ni DPO, lo cual es esperable en un modelo de estructuras biológicas.

## Capacidades

- Generación conjunta de secuencia y estructura de binders de proteínas y péptidos.
- Protocolos específicos: `protein-anything`, `peptide-anything`, `protein-small_molecule`, `nanobody-anything`, `antibody-anything` y `protein-redesign`.
- Rediseño de secuencia sobre backbone generado mediante inversa folding (SolubleMPNN por defecto, BoltzIF para `protein-small_molecule`).
- Evaluación integrada de candidatos con ranking y selección por diversidad.
- Soporte de restricciones de contexto fijo: ácidos nucleicos (RNA y DNA) pueden fijarse como contexto, aunque no generarse como segmentos.
- Generación de candidatos con control de semilla (`seed`) y número de candidatos (`num_candidates`).
- Modo de generación sin inversa folding (`inverse_fold_model=None`) para retener secuencia y coordenadas generadas.

## Casos de uso

- Diseño de binders proteicos contra un objetivo: usando el protocolo `protein-anything` y un fichero CIF del objetivo, se generan 20 candidatos y se selecciona el mejor según el ranking interno de la pipeline.
- Diseño de péptidos terapéuticos: el protocolo `peptide-anything` permite generar péptidos con restricciones de longitud y evaluar su potencial de unión frente a una diana.
- Ingeniería de nanobodies y anticuerpos: los protocolos `nanobody-anything` y `antibody-anything` generan candidatos con la topología esperada para este tipo de moléculas.
- Rediseño de interfaz en proteínas existentes: el protocolo `protein-redesign` permite fijar una estructura y rediseñar la secuencia de la región de interfaz sin necessidade de partir de cero.
- Diseño de binders frente a moléculas pequeñas: `protein-small_molecule` emplea BoltzIF como modelo de inversa folding por defecto, adaptado a interfaces ligando-proteína.
- Generación de bibliotecas diversas para cribado experimental: la variante "diverse" prioriza la diversidad estructural de los candidatos, útil para preparar librerías que cubran múltiples modos de unión.
- Flujos parciales sin evaluación: mediante `design_backbones()` e `inverse_fold()` se pueden integrar pasos intermedios en workflows propios de diseño computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card proporciona datos de coste computacional (3.481 GFLOPs y 1.736 GMACs por forward en entrada sintética pequeña) y número de parámetros, pero no resultados comparativos de métricas como éxito de diseño, RMSD, pLDDT o afinidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 482,2 M de parámetros en precisión completa se requieren aproximadamente 2 GB solo para pesos, mas memoria para activaciones y para el modelo de inversa folding y el refolding evaluador.
- GPU recomendadas: no disponibles en la documentación proporcionada. Dado el coste de 3.481 GFLOPs por forward en entrada sintética, se espera que quepa en GPU de consumo con suficiente VRAM (RTX 4090 o superior) para entradas pequeñas, pero no hay datos confirmados.
- Cabe en GPU de consumo: no disponible de forma confirmada.
- Opciones de despliegue: la librería `ofoldx` (pip install ofoldx) es el único mecanismo documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| boltzgen-diverse (este modelo) | 482,213 M | No disponible | No disponible | AGPL-3.0 | Hugging Face, OFoldX |
| boltzgen-adherence | 482,213 M (misma arquitectura) | No disponible | No disponible | AGPL-3.0 | Hugging Face, OFoldX |
| boltzgen-structure-small | 136,886 M | No disponible | No disponible | No disponible | Hugging Face, OFoldX |
| boltzgen-inversefolding (BoltzIF) | 3,069 M | No disponible | No disponible | No disponible | Hugging Face, OFoldX |

La variante `boltzgen-adherence` comparte arquitectura y parámetros con este modelo y se orienta a la adherencia a restricciones. Las variantes pequeñas (structure-small y BoltzIF) son modelos complementarios del mismo ecosistema OFoldX/BoltzGen, no alternativas directas de la misma tarea. No se dispone de comparativas frente a otros modelos de binder design externos (por ejemplo, RFdiffusion o ProteinMPNN) en la información proporcionada.

## Limitaciones y advertencias

- Se trata de una implementación no oficial: el equipo original de BoltzGen no escribió esta model card y no respalda esta variante.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas distribuidas o expuestas por red; conviene revisar implicaciones antes de uso comercial.
- RNA y DNA solo pueden fijarse como contexto; no pueden generarse como segmentos.
- Cuando la inversa folding modifica la identidad de un residuo, las nuevas coordenadas de cadena lateral no están disponibles hasta una posterior predicción de estructura.
- En rediseño de cadena única, las puntuaciones de interfaz no describen una interfaz real.
- El cribado utiliza únicamente los átomos presentes en cada estructura, lo que puede limitar la evaluación en estructuras incompletas.
- No se han publicado resultados de benchmarks comparativos en la información disponible, por lo que el rendimiento frente a alternativas no está verificado aquí.
- La composición exacta del dataset de entrenamiento no está completamente documentada en la información proporcionada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/oteam/boltzgen-diverse
- Variante adherence: https://huggingface.co/oteam/boltzgen-adherence
- Variante estructura pequeña: https://huggingface.co/oteam/boltzgen-structure-small
- Variante inversa folding (BoltzIF): https://huggingface.co/oteam/boltzgen-inversefolding
- Código OFoldX (ofoldx.models.boltzgen): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/boltzgen
- Repositorio oficial de BoltzGen: https://github.com/HannesStark/boltzgen
- Paper: https://doi.org/10.1101/2025.11.20.689494
- Librería OFoldX: https://ofoldx.valtech.ai/
