# oteam/tcrbuilder2

## Resumen

TCRBuilder2 es un modelo de predicción de estructura de receptores de células T (TCR) a nivel de átomo completo, desarrollado originalmente por el grupo de Charlotte M. Deane (Universidad de Oxford) y redistribuido en Hugging Face por OFoldX como implementación no oficial dentro de la familia ImmuneBuilder. Predice las estructuras de las cadenas beta (B) y alfa (A) de un TCR a partir únicamente de su secuencia de aminoácidos, sin necesidad de plantillas ni alineamientos múltiples de secuencias.

El modelo es un ensemble de cuatro módulos independientes de atención de puntos invariantes (invariant-point-attention) de estilo AlphaFold-Multimer, cada uno con 8 bloques de actualización IPA y 12 cabezas de atención, que predicen 14 posiciones atómicas por residuo. Con 68,8 millones de parámetros totales y un coste de 0,249 GFLOPs por forward pass, está pensado para ser ligero y ejecutable en GPU de consumo.

Su relevancia actual radica en que cubre un nicho específico (estructura de TCR) con requisitos computacionales mínimos frente a AlphaFold-Multimer, y en que la variante TCRBuilder2+ amplía los datos de entrenamiento con 204 estructuras de Immunocore, mejorando la cobertura de secuencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 4 modulos invariant-point-attention (estilo AlphaFold-Multimer), 8 bloques IPA, 12 cabezas de atencion, 14 slots atomicos por residuo |
| Parametros totales | 68.814.968 (68,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de prediccion estructural, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos safetensors en punto flotante) |
| Idiomas soportados | No aplica (entrada: secuencia de aminoacidos en formato FASTA) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TCRBuilder2 sigue la arquitectura de ImmuneBuilder: un ensemble de cuatro módulos independientes de atención de puntos invariantes con 8 bloques de actualización IPA y 12 cabezas de atención, cada uno entrenado por separado con tamaños de embedding de miembro 128, 128, 256 y 256. Cada módulo predice 14 posiciones atómicas por residuo. Las trazas Cα de los miembros del ensemble se alinean para estimar la discrepancia por residuo, y las predicciones se ordenan por error de ensemble creciente, lo que proporciona una estimación de incertidumbre por residuo. El refinamiento opcional con OpenMM y PDBFixer está desactivado por defecto (`refinement.enabled=False`).

El entrenamiento utiliza cuatro módulos de estructura independientes de estilo AlphaFold-Multimer con pérdidas de FAPE restringido, violaciones estructurales y torsiones, optimizados con RAdam y tamaño de lote 64. TCRBuilder2 se entrenó con 704 dominios variables de TCR de STCRDab (20 de mayo de 2022); TCRBuilder2+ amplió el conjunto con 204 estructuras de TCR de Immunocore hasta 881 estructuras TCR alfa/beta. No se dispone de información sobre el número total de tokens ni sobre el uso de RLHF o DPO, que no aplican a este tipo de modelo estructural.

## Capacidades

- Predicción de estructura al-atom de cadenas beta (B) y alfa (A) de receptores de células T a partir de secuencia.
- Predicción sin plantillas ni alineamientos múltiples de secuencias (single-sequence).
- Estimación de incertidumbre mediante error de ensemble y error por residuo.
- Ensemble de 4 miembros con ranking por error creciente.
- Refinamiento estructural opcional con OpenMM y PDBFixer (desactivado por defecto).
- Entrada en formato FASTA con registros `>B` y `>A`.
- No soporta tool calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Análisis de repertorios de TCR en inmunología computacional: dado un conjunto de secuencias de TCR, el modelo predice las estructuras alfa/beta en segundos por cadena, permitiendo caracterizar la diversidad estructural de un repertorio sin depender de AlphaFold-Multimer.
- Ingeniería de receptores de células T para inmunoterapia: evaluación rápida de mutaciones en CDR3 y regiones marco, usando el error de ensemble como filtro de calidad estructural antes de validación experimental.
- Priorización de candidatos en pipelines de diseño de TCR: el bajo coste (0,249 GFLOPs por forward) permite cribar cientos de variantes en GPU de consumo antes de pasar a métodos más costosos.
- Estudio de diversidad estructural entre cadenas alfa y beta: comparación de modelos predichos para analizar diferencias conformacionales asociadas a la complejidad genética de los loci TCR.
- Integración en flujos de trabajo de biología estructural: generación de modelos iniciales para docking TCR-pMHC o para interpretación de mapas de densidad de baja resolución.
- Docencia y prototipado en bioinformática: ejecución local con `ofoldx` en una GPU de consumo para experimentar con predicción estructural de inmunorreceptores sin infraestructura de clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,6 GB y el modelo tiene 68,8 M de parámetros; cabe holgadamente en GPU de consumo de 8 GB o incluso en CPU para inferencias puntuales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); también ejecutable en A100/H100 sin aprovechamiento completo del hardware.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 8 GB o más.
- Opciones de despliegue: librería `ofoldx` (pipeline `fold`), con refinamiento opcional vía OpenMM y PDBFixer.
- Latencia y throughput: no disponibles; el coste por forward es de 0,249 GFLOPs y 0,124 GMACs, lo que sugiere inferencia muy rápida por cadena.

## Comparativa con modelos similares

| Modelo | Parametros | Cadenas | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TCRBuilder2 | 68,8 M | B, A | 704 dominios STCRDab | AGPL-3.0 | Hugging Face (oteam/tcrbuilder2) |
| TCRBuilder2+ | 68,8 M | B, A | 881 estructuras (STCRDab + Immunocore) | AGPL-3.0 | Hugging Face (oteam/tcrbuilder2-plus) |
| ABodyBuilder2 | 88,0 M | H, L | 7.084 estructuras SAbDab | AGPL-3.0 | Hugging Face (oteam/abodybuilder2) |
| NanoBodyBuilder2 | 88,0 M | H | 1.935 estructuras SAbDab | AGPL-3.0 | Hugging Face (oteam/nanobodybuilder2) |

TCRBuilder2+ es la alternativa directa dentro de la misma familia, con más datos de entrenamiento y embedding de miembro en orden distinto (256, 256, 128, 128). AlphaFold-Multimer no se incluye en la comparativa por no disponer de datos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original de ImmuneBuilder no escribió esta ficha ni esta implementación; el repositorio oficial es `oxpig/ImmuneBuilder`.
- Licencia AGPL-3.0: impone obligaciones de copyleft en caso de distribución o uso en red; revisar compatibilidad antes de uso comercial propietario.
- Entrenado con solo 704 (o 881 en la variante +) estructuras de TCR, un conjunto de datos pequeño que puede limitar la generalización a secuencias atípicas o CDR3 muy largos.
- Riesgo de alucinación estructural en regiones flexibles o sin cobertura en el conjunto de entrenamiento; el error de ensemble debe interpretarse como estimación, no como garantía.
- El refinamiento con OpenMM y PDBFixer está desactivado por defecto; activarlo cambia el coste computacional y los resultados.
- No es un modelo de lenguaje: no soporta instrucciones en lenguaje natural, tool calling ni diálogo.
- No se han publicado benchmarks en la información disponible, por lo que no se puede comparar su precisión con métodos como AlphaFold-Multimer sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/tcrbuilder2
- Variante TCRBuilder2+: https://huggingface.co/oteam/tcrbuilder2-plus
- Variante ABodyBuilder2: https://huggingface.co/oteam/abodybuilder2
- Variante NanoBodyBuilder2: https://huggingface.co/oteam/nanobodybuilder2
- Repositorio oficial ImmuneBuilder: https://github.com/oxpig/ImmuneBuilder
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/immunebuilder
- Librería ofoldx: https://ofoldx.valtech.ai/
- Paper ImmuneBuilder: https://doi.org/10.1038/s42003-023-04927-7
- Paper TCRBuilder2: https://doi.org/10.1038/s42003-025-07708-6
