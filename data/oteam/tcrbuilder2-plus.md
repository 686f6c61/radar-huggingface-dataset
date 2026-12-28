# oteam/tcrbuilder2-plus

## Resumen

TCRBuilder2+ es un modelo de predicción de estructura de receptores de células T (TCR) a nivel de todos los átomos, desarrollado por el grupo de Charlotte M. Deane en la Universidad de Oxford (oxpig/ImmuneBuilder) y empaquetado para la librería `ofoldx` por el equipo OFoldX (oteam). Forma parte de la familia ImmuneBuilder, que incluye ABodyBuilder2 para anticuerpos, NanoBodyBuilder2 para nanobodies y TCRBuilder2 para TCR. TCRBuilder2+ es una variante con pesos actualizados para las cadenas beta (`B`) y alfa (`A`), entrenada sobre un conjunto ampliado de estructuras de STCRDab e Immunocore.

El modelo predice la estructura tridimensional completa (todos los átomos, no solo la traza Cα) a partir únicamente de la secuencia de aminoácidos, sin plantillas ni alineamientos múltiples de secuencias. Cada variante es un ensamble de cuatro módulos independientes de atención por puntos invariante (invariant-point-attention, IPA) estilo AlphaFold-Multimer, con 8 bloques IPA y 12 cabezas de atención. La predicción se prioriza por error de ensamble creciente, lo que permite estimar la incertidumbre estructural sin necesidad de MSA.

Es relevante ahora porque el repositorio es muy reciente (creado en diciembre de 2026) y porque la predicción de estructuras de TCR es una tarea muy específica y con pocos modelos públicos: la mayoría de los predictores de estructura proteica generalistas no rinden bien en la región hipervariable de los receptores inmunitarios, que es donde ImmuneBuilder está especializado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensamble de 4 módulos de atención por puntos invariante (IPA), estilo AlphaFold-Multimer, 8 bloques IPA, 12 cabezas de atención |
| Parámetros totales | 68.814.968 (≈68,8 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud de secuencia de cadena TCR; no se especifica límite) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de secuencia de aminoácidos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería ofoldx) |

Datos adicionales de la tabla del autor:

| Dato | Valor |
|---|---|
| Cadenas | Beta (B) y alfa (A) |
| Tamaños de embedding de los miembros | 256, 256, 128, 128 |
| FLOPs (G) | 0,249 |
| MACs (G) | 0,124 |
| Tamaño del repo | 0,6 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Cada variante de ImmuneBuilder entrena cuatro módulos estructurales independientes de atención por puntos invariante (IPA), con 8 bloques de actualización IPA y 12 cabezas de atención. Cada módulo predice 14 slots de átomos por residuo. Las trazas Cα de los miembros del ensamble se alinean para estimar la discrepancia por residuo, y las predicciones se ordenan por error de ensamble creciente. El refinamiento opcional con OpenMM y PDBFixer está desactivado por defecto (`refinement.enabled=False`). El entrenamiento utiliza pérdidas de FAPE con clamp (truncamiento), infracciones estructurales y torsiones, optimizadas con RAdam con batch size 64.

TCRBuilder2 se entrenó con 704 dominios variables de TCR de STCRDab (20 de mayo de 2022); TCRBuilder2+ amplió ese conjunto con 204 estructuras de TCR de Immunocore hasta alcanzar 881 estructuras de TCR alfa/beta para el entrenamiento. No se informa del número de tokens ni de la composición detallada del dataset más allá de esas cifras, ni de uso de RLHF o DPO. El modelo no requiere plantillas ni alineamientos múltiples de secuencias (MSA), lo que reduce drásticamente el coste de inferencia frente a AlphaFold.

## Capacidades

- Predicción de estructura tridimensional a nivel de todos los átomos de receptores de células T a partir de secuencia de aminoácidos.
- Predicción conjunta de cadenas alfa (`A`) y beta (`B`) de un TCR.
- Estimación de incertidumbre por residuo mediante el error de ensamble entre los cuatro miembros, y ordenación de predicciones por ese error.
- Inferencia sin plantillas ni MSA, por lo que funciona en segundos/minutos en lugar de requerir búsquedas de homólogos.
- Refinamiento estructural opcional con OpenMM y PDBFixer (desactivado por defecto).
- Entrada en formato FASTA con registros `>B` y `>A`.
- No dispone de capacidades de lenguaje natural, tool calling, agentes, visión, audio ni razonamiento multi-turno; es un modelo específico de biología estructural.
- Multilingüismo: no aplica.

## Casos de uso

- **Diseño in silico de librerías de TCR terapéuticos**: dado un panel de secuencias de cadenas alfa y beta de candidatos, predecir sus estructuras en lote para filtrar conformaciones implausibles antes de ensayos funcionales. La ausencia de MSA hace viable procesar cientos de variantes.
- **Análisis comparativo de diversidad estructural alfa/beta**: reproducir a escala los estudios de Quast sobre la diversidad estructural comparable entre cadenas alfa y beta, generando modelos para miles de TCR de un repertorio.
- **Estudio de la interfaz TCR-peptido-MHC**: predecir la conformación de las regiones determinantes de complementariedad (CDR) para caracterizar los bucles de unión y priorizar mutaciones de afinidad.
- **Análisis de repertorios de TCR en inmunología de tumores**: modelar los TCR dominantes observados en secuenciación de repertorio para correlacionar clonotipos con conformaciones estructurales.
- **Validación rápida en pipelines de bioinformática**: integrar la salida de predicción con la métrica de error de ensamble para descartar modelos con alta incertidumbre en regiones CDR antes de pasar a refinamiento con dinámica molecular.
- **Investigación académica de métodos de predicción**: comparar la variante TCRBuilder2+ (pesos actualizados, con estructuras Immunocore) frente a TCRBuilder2 original en conjuntos de test propios, evaluando el efecto del ampliado de entrenamiento.
- **Preparación de estructuras para docking molecular**: usar el modelo como generador de conformaciones de TCR para pipelines de docking contra péptido-MHC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de RMSD, TM-score ni comparativas cuantitativas frente a otros predictores.

## Requisitos de hardware

- **VRAM estimada**: el modelo tiene 68,8 millones de parámetros, entre 0,25 y 0,3 GB en fp16/bf16 (0,6 GB de tamaño de repo). La inferencia en fp32 requiere menos de 1 GB. A esto hay que sumar la memoria de activaciones, que dependen de la longitud de las cadenas; no se indica cifra oficial.
- **GPU recomendadas**: cualquier GPU de consumo reciente (RTX 3060/4060 en adelante) es suficiente; el tamaño del modelo no justifica A100/H100 salvo para procesado masivo en lote.
- **Cabe en GPU de consumo**: sí, con amplio margen, dado el tamaño de parámetros (≈69 M).
- **Opciones de despliegue**: la librería oficial de este repositorio es `ofoldx` (instalable vía `pip install ofoldx`) con `ofoldx.pipeline("fold", model=...)`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un predictor estructural.
- **Latencia y throughput**: no disponible. El coste de cómputo por forward es de 0,249 GFLOPs / 0,124 GMACs para una entrada sintética pequeña, según los métodos `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils`; sirve como referencia orientativa, no como medida en producción.

## Comparativa con modelos similares

| Modelo | Cadenas | Parámetros (M) | Ensemble | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TCRBuilder2+ (este) | B, A | 68,815 | 4 miembros | 881 estructuras alfa/beta | AGPL-3.0 | HF oteam/tcrbuilder2-plus |
| TCRBuilder2 | B, A | 68,815 | 4 miembros | 704 dominios variables | AGPL-3.0 | HF oteam/tcrbuilder2 |
| ABodyBuilder2 | H, L | 87,974 | 4 miembros | 7.084 estructuras de anticuerpo | AGPL-3.0 | HF oteam/abodybuilder2 |
| NanoBodyBuilder2 | H | 87,974 | 4 miembros | 1.935 estructuras de nanobody | AGPL-3.0 | HF oteam/nanobodybuilder2 |

TCRBuilder2+ difiere de TCRBuilder2 fundamentalmente en los pesos (tamaños de embedding de miembros 256, 256, 128, 128 frente a 128, 128, 256, 256) y en el conjunto de entrenamiento ampliado con estructuras de Immunocore. No hay comparativa cuantitativa de rendimiento disponible en la información proporcionada; tampoco se comparan frente a predictores generalistas de proteínas como AlphaFold3 o Boltz.

## Limitaciones y advertencias

- Es una implementación no oficial de ImmuneBuilder, empaquetada por el equipo OFoldX para la librería `ofoldx`. El repositorio oficial es `oxpig/ImmuneBuilder`; los autores originales no escribieron esta model card.
- **Licencia AGPL-3.0**: es una licencia copyleft fuerte. Su uso en servicios en red o en productos cerrados requiere prestar atención a las obligaciones de liberación de código; consultar antes de usar en producción comercial.
- El refinamiento con OpenMM/PDBFixer está desactivado por defecto; los modelos predichos no incluyen minimización energética a menos que se active explícitamente.
- Las métricas de calidad estructural (RMSD en CDR, TM-score, error tipográfico en regiones de bucle) no están publicadas en la información disponible; solo se ofrece el error de ensamble como proxy de incertidumbre.
- El modelo está entrenado específicamente en dominios variables de TCR alfa/beta; no se documenta su comportamiento en cadenas gamma/delta ni en otras clases de receptores inmunitarios.
- La model card está incompleta: la sección de entrenamiento se corta a mitad de frase ("batch size 64,") sin detallar el resto de hiperparámetros ni las pruebas de validación.
- No se dispone de información sobre sesgos, límites de longitud de secuencia, ni idiomas (no aplica).
- Descargas y likes son 0 en el momento de la ficha; es un repositorio sin tracción pública documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oteam/tcrbuilder2-plus
- Variantes relacionadas: https://huggingface.co/oteam/tcrbuilder2 · https://huggingface.co/oteam/abodybuilder2 · https://huggingface.co/oteam/nanobodybuilder2
- Código de la implementación: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/immunebuilder
- Repositorio oficial de ImmuneBuilder: https://github.com/oxpig/ImmuneBuilder
- Paper ImmuneBuilder: https://doi.org/10.1038/s42003-023-04927-7
- Paper TCRBuilder2 / diversidad estructural TCR: https://doi.org/10.1038/s42003-025-07708-6
- Librería ofoldx: https://ofoldx.valtech.ai/
