# oteam/alphafold2-casp14

## Resumen

`oteam/alphafold2-casp14` es una implementación no oficial de AlphaFold 2 publicada por el equipo OFoldX (OTeam) en Hugging Face, orientada a la predicción de estructura de proteínas a partir de secuencias de aminoácidos, alineamientos múltiples (MSA) y plantillas estructurales opcionales. El modelo reproduce la arquitectura original de DeepMind: un tronco Evoformer que actualiza de forma conjunta las representaciones de MSA y de pares de residuos, seguido de un módulo estructural con invariant point attention que predice marcos de cadena principal, ángulos de cadena lateral, coordenadas atómicas y valores de confianza.

La variante `casp14` corresponde al conjunto (ensemble) de cinco modelos empleado en la evaluación CASP14, con relajación de Amber opcional sobre la mejor estructura. El repositorio ocupa 1,9 GB en formato safetensors y se distribuye bajo licencia AGPL-3.0. Es relevante para desarrolladores e investigadores que necesitan ejecutar predicción estructural de proteínas en Python mediante la librería `ofoldx`, sin depender del repositorio original de DeepMind, aunque con la advertencia de que no es un lanzamiento oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + módulo estructural con invariant point attention (8 bloques) |
| Parámetros totales | 93,3 M por modelo (variantes monómero, monómero pTM y multímero) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre MSA y pares de residuos) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura AlphaFold 2: un tronco Evoformer de 48 bloques con 4 bloques extra-MSA que procesa simultáneamente la representación del MSA (tamaño 256) y la de pares de residuos (tamaño 128), con representación single de tamaño 384. Sobre ese tronco se aplica un módulo estructural de 8 bloques con invariant point attention que emite marcos de cadena principal, ángulos de cadena lateral, coordenadas atómicas y estimaciones de confianza (pLDDT y, en la variante pTM, PAE y pTM). El número de pasadas del tronco (trunk passes) es de 4 en las variantes monómero y de 21 en la variante multímero, que puede detenerse antes si la estructura converge.

El entrenamiento utiliza objetivos estructurales y de MSA enmascarado. La variante multímero (AlphaFold-Multimer) incorpora MSAs emparejados y características relativas entre cadenas para predecir complejos proteicos. La variante `casp14` es el ensemble de cinco modelos usado en la evaluación CASP14, que permite clasificar predicciones por pLDDT medio y relajar la mejor estructura con Amber (requiere OpenMM y PDBFixer).

## Capacidades

- Predicción de estructura de proteínas monoméricas a partir de secuencia y MSA.
- Predicción de complejos proteicos multicadena (variante multímero).
- Estimación de confianza por residuo mediante pLDDT; PAE y pTM en la variante pTM.
- Uso de plantillas estructurales opcionales para condicionar la predicción.
- Ensemble de cinco modelos con clasificación por pLDDT medio y relajación de Amber opcional.
- Evaluación con coordenadas iniciales (initial guess) para complejos secuencia-asignados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo específico de biología estructural.

## Casos de uso

- Predicción de estructura de proteínas monoméricas en pipelines de investigación: cargar un archivo CIF con `read_structure` y ejecutar `ofoldx.pipeline("fold", model="oteam/alphafold2")` para obtener estructuras con pLDDT.
- Modelado de complejos proteicos: usar la variante multímero con MSAs emparejados para predecir interacciones entre cadenas en estudios de interacción proteína-proteína.
- Evaluación de diseño de binders: emplear la variante initial-guess con coordenadas existentes del complejo objetivo-binder para evaluar diseños de novo.
- Reproducción de resultados CASP14: ejecutar el ensemble de cinco modelos con `models_to_relax="best"` para clasificar predicciones por pLDDT medio y relajar la mejor estructura.
- Análisis de confianza estructural: usar pLDDT, PAE y pTM de la variante pTM para identificar regiones desordenadas o de baja confianza en candidatos terapéuticos.
- Integración en flujos bioinformáticos: incorporar la librería `ofoldx` en scripts Python de análisis estructural, con soporte de ejecución en CPU o GPU mediante el parámetro `platform`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,9 GB en safetensors, lo que da una cota inferior del espacio de pesos.
- GPU recomendadas: no disponible; el pipeline admite ejecución en CPU mediante `platform="CPU"`.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: librería `ofoldx` (instalable con `pip install ofoldx`); la relajación de Amber requiere OpenMM y PDBFixer.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `oteam/alphafold2-casp14` | 93,3 M por modelo (ensemble de 5) | No aplica | AGPL-3.0 | Hugging Face, librería `ofoldx` |
| AlphaFold 2 oficial (DeepMind) | 93,3 M por modelo | No aplica | Licencia de código abierto de DeepMind (no AGPL) | Repositorio `google-deepmind/alphafold` |
| `oteam/alphafold2` | 93,3 M | No aplica | AGPL-3.0 | Hugging Face |
| `oteam/alphafold2-multimer` | 93,3 M | No aplica | AGPL-3.0 | Hugging Face |

## Limitaciones y advertencias

- Implementación no oficial: el equipo de DeepMind no escribió esta model card ni validó el modelo; la referencia oficial es `google-deepmind/alphafold`.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribución de derivados; revisar antes de integrar en productos propietarios.
- Dependencia de la librería `ofoldx`: el modelo no es utilizable con frameworks estándar como transformers o vLLM.
- La relajación de Amber solo funciona con monómeros proteicos lineales estándar y requiere OpenMM y PDBFixer.
- El argumento `templates` requiere un checkpoint con módulo de plantillas.
- No se han publicado métricas de rendimiento ni datos de sesgo en la información disponible.
- Riesgo de alucinación estructural en regiones de baja confianza (pLDDT bajo), inherente a la predicción de estructuras.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-casp14
- Variante monómero: https://huggingface.co/oteam/alphafold2
- Variante pTM: https://huggingface.co/oteam/alphafold2-ptm
- Variante multímero: https://huggingface.co/oteam/alphafold2-multimer
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Librería ofoldx: https://ofoldx.valtech.ai/
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess: https://doi.org/10.1038/s41467-023-38328-5
- Repositorio oficial: https://github.com/google-deepmind/alphafold
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
