# oteam/alphafold2-initial-guess

## Resumen

`oteam/alphafold2-initial-guess` es una implementación no oficial de AlphaFold 2 publicada por el equipo OFoldX (OTeam-AI4S), orientada a la predicción de estructuras de proteínas y complejos proteína-ligando cuando se dispone de coordenadas iniciales del complejo (initial guess). El modelo reproduce la arquitectura original de DeepMind: un tronco Evoformer que actualiza de forma conjunta las representaciones de MSA y de pares de residuos, seguido de un módulo estructural con attention de puntos invariantes que predice marcos de cadena principal, ángulos de cadena lateral y coordenadas atómicas.

La variante "initial guess" está pensada para evaluación de complejos target-binder con asignación de secuencia: las coordenadas del complejo aportadas por el usuario se utilizan en la primera pasada de reciclado, lo que permite refinar y puntuar diseños de binders o complejos ya modelados. El checkpoint contiene 93.323.467 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 0,4 GB.

Es relevante porque facilita flujos de diseño computacional de proteínas (binder design, evaluación de complejos) sin depender del repositorio oficial de DeepMind, aunque con la advertencia de que se trata de una reimplementación de terceros y no del modelo publicado por sus autores originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + 4 bloques extra-MSA + módulo estructural de 8 bloques con invariant point attention |
| Parámetros totales | 93.323.467 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada basada en MSA y coordenadas) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de AlphaFold 2 descrita por Jumper et al. (2021). El tronco Evoformer consta de 48 bloques que actualizan simultáneamente las representaciones de alineamiento múltiple de secuencias (MSA) y de pares de residuos, con 4 bloques adicionales de MSA extra. El módulo estructural emplea 8 bloques con attention de puntos invariantes para predecir marcos de cadena principal, ángulos de cadena lateral, coordenadas atómicas y valores de confianza. Las dimensiones internas son MSA Size 256, Pair Size 128 y Single Size 384, con 4 pasadas de tronco (incluida la pasada inicial) en las variantes monómero. La variante multimer admite hasta 21 pasadas con parada temprana cuando la estructura converge.

El entrenamiento se realiza con objetivos estructurales y de MSA enmascarado. En esta variante concreta, las coordenadas del complejo aportadas por el usuario se inyectan como initial guess durante la primera pasada de reciclado, de modo que el modelo refina la estructura en lugar de predecirla desde cero. El modelo está condicionado por MSA y plantillas estructurales opcionales; el argumento `templates` requiere un checkpoint con módulo de plantillas.

## Capacidades

- Predicción de estructura de proteínas a partir de secuencias de aminoácidos, alineamientos múltiples de secuencias (MSA) y plantillas estructurales opcionales.
- Refinamiento de complejos target-binder cuando se proporcionan coordenadas iniciales del complejo con asignación de secuencia.
- Predicción de marcos de cadena principal, ángulos de cadena lateral y coordenadas atómicas.
- Estimación de confianza mediante pLDDT, PAE y pTM según la variante del checkpoint.
- Soporte de complejos multiproteicos en la variante multimer (no en este checkpoint concreto, orientado a initial guess).
- Integración con la librería `ofoldx` mediante pipeline `fold`.
- No dispone de capacidades de generación de texto, código, visión, tool calling ni agentes.

## Casos de uso

- Evaluación de diseños de binders: dado un complejo target-binder con coordenadas iniciales, el modelo refina la estructura y devuelve puntuaciones de confianza que permiten priorizar candidatos en campañas de binder design.
- Diseño computacional de proteínas de novo: se usa como etapa de validación estructural de secuencias generadas por modelos generativos, aprovechando las coordenadas iniciales para acelerar la convergencia.
- Priorización en cribados de complejos: en pipelines con cientos de candidatos, el modelo puntúa cada complejo con pLDDT y PAE, permitiendo descartar los de baja confianza antes de validaciones experimentales.
- Análisis de interfaces proteína-proteína: la variante initial guess permite estudiar cómo cambia la predicción al partir de una conformación propuesta, útil para comparar hipótesis de unión.
- Integración en flujos de diseño de fármacos peptídicos: modelado de complejos péptido-target con coordenadas iniciales para estimar la calidad de la interfaz.
- Investigación metodológica en predicción estructural: al ser una implementación abierta en `ofoldx`, sirve para experimentar con variantes, reciclados y funciones de confianza sin depender del repositorio oficial.
- Reproducción de experimentos de AlphaFold-Multimer en entornos controlados: permite comparar el efecto del initial guess frente a la predicción desde cero en el mismo framework.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El checkpoint tiene 93,3 M de parámetros, pero el consumo real depende del tamaño del MSA, la longitud de la proteína y el número de reciclados.
- GPU recomendadas: no disponible. El pipeline de `ofoldx` admite ejecución en CPU (`platform="CPU"`), lo que sugiere que puede ejecutarse sin GPU, aunque con mayor latencia.
- Cabe en GPU consumer: previsiblemente sí para proteínas de tamaño moderado, pero no hay datos confirmados en la información disponible.
- Opciones de despliegue: librería `ofoldx` (instalable con `pip install ofoldx`), pipeline `fold`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/alphafold2-initial-guess | 93,3 M | no aplica | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/alphafold2 | 93,315 M | no aplica | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/alphafold2-ptm | 93,323 M | no aplica | AGPL-3.0 | Hugging Face (ofoldx) |
| oteam/alphafold2-multimer | 93,310 M | no aplica | AGPL-3.0 | Hugging Face (ofoldx) |

Las tres variantes hermanas comparten arquitectura y número de parámetros; se diferencian en las salidas de confianza (pLDDT, PAE, pTM) y en el soporte de cadenas múltiples. No se dispone de datos comparativos de rendimiento frente a AlphaFold 3 u otros predictores en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: el equipo de DeepMind no ha escrito esta model card ni respalda el checkpoint; la fidelidad respecto al modelo original no está verificada en la información disponible.
- Licencia AGPL-3.0: impone obligaciones de copyleft en uso comercial y distribución; debe revisarse antes de integrarlo en productos propietarios.
- Requiere coordenadas iniciales del complejo con asignación de secuencia y una instancia de binder nombrada; no es un predictor generalista desde secuencia.
- Dependencia de la librería `ofoldx` y de su pipeline específico; no es compatible directamente con frameworks estándar de inferencia de LLM.
- La relajación con Amber requiere OpenMM y PDBFixer, y solo es aplicable a monómeros proteicos lineales estándar.
- No se han publicado métricas de precisión ni benchmarks en la información disponible, por lo que no se puede garantizar su rendimiento frente a AlphaFold 2 oficial.
- Riesgo de alucinación estructural: como todo predictor, puede generar conformaciones plausibles pero incorrectas, especialmente en regiones desordenadas o complejos con poca información de MSA.
- No dispone de soporte multilingüe ni de capacidades de texto; los campos de idioma y contexto no aplican.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-initial-guess
- Variante monómero: https://huggingface.co/oteam/alphafold2
- Variante pTM: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Librería ofoldx: https://ofoldx.valtech.ai/
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper binder design: https://doi.org/10.1038/s41467-023-38328-5
- Repositorio oficial: https://github.com/google-deepmind/alphafold
- OpenMM: https://docs.openmm.org/latest/userguide/application/01_getting_started.html
- PDBFixer: https://github.com/openmm/pdbfixer
