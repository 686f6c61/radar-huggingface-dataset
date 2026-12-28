# oteam/rosettafoldna

## Resumen

RoseTTAFold2NA es un modelo de predicción de estructura tridimensional de complejos de proteína, ARN y ADN a partir de secuencia, desarrollado originalmente por Minkyung Baek, Ryan McHugh, Ivan Anishchenko, Hanlun Jiang, David Baker y Frank DiMaio (Laboratorio de Diseño de Proteínas, Universidad de Washington). La versión publicada en `oteam/rosettafoldna` es una implementación no oficial distribuida por el proyecto OFoldX, que empaqueta el checkpoint original `RF2NA_apr23.pt` para su uso con la librería `ofoldx`.

El modelo resuelve un problema específico y relevante en biología estructural: predecir la conformación atómica de complejos mixtos proteína-ácido nucleico, un régimen que AlphaFold2 y AlphaFold3 abordan con distinta disponibilidad y licencia. RoseTTAFold2NA combina tres pistas de información (MSA latente, MSA extra y pares) con bloques transformer SE(3) iterativos y refinamiento geométrico diferenciable de todos los átomos.

Con 67.993.485 parámetros y un repositorio de 0,3 GB en formato safetensors, el modelo está orientado a investigación computacional en biología estructural, no a inferencia de texto ni a tareas de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RoseTTAFold2NA de tres pistas con actualizaciones iterativas de backbone SE(3) y refinamiento atomístico completo |
| Parámetros totales | 67.993.485 (67,993 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de estructura molecular, no de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | safetensors |

Especificaciones internas de la arquitectura según la model card:

| Componente | Valor |
|---|---|
| Bloques extra | 4 |
| Bloques principales | 32 |
| Bloques de refinamiento | 4 |
| Ancho de MSA latente | 256 |
| Ancho de MSA extra | 64 |
| Ancho de pares | 128 |
| Ancho de estado | 64 |
| Slots de plantilla | 4 |
| Slots de átomo | 36 |
| Grados de libertad de torsión | 20 |
| Bins de distancia | 37 |
| FLOPs (estimación forward) | 0,632 G |
| MACs (estimación forward) | 0,314 G |

## Arquitectura y entrenamiento

RoseTTAFold2NA emplea una arquitectura de tres pistas heredada de RoseTTAFold2: una pista de MSA latente (ancho 256), una pista de MSA extra (ancho 64) y una pista de pares de residuos (ancho 128). El modelo incrusta características de MSA agrupadas y recicla las predicciones en múltiples pasadas, mezcla características de plantillas alineadas y actualiza los marcos del backbone mediante 32 bloques transformer SE(3) iterativos, seguidos de 4 bloques extra y 4 bloques de refinamiento. El refinamiento atomístico completo se realiza con características de gradiente diferenciables de enlace y Lennard-Jones, lo que permite optimizar la geometría de todos los átomos de los complejos.

El entrenamiento reutilizó los conjuntos de datos de proteínas de RoseTTAFold2 y añadió estructuras de ácidos nucleicos del PDB publicadas antes del 30 de abril de 2020 con resolución inferior a 4,5 Å. Esto supuso 7.396 cadenas de ARN y 23.583 complejos proteína-ácido nucleico, agrupados con un valor E de HHblits de 1e-3 para proteínas y un 80 % de identidad de secuencia para ARN. El modelo se entrenó en 64 GPU combinando pérdidas de recuperación de aminoácidos enmascarados, distograma/orientación de seis dimensiones, FAPE, torsión y pLDDT, con el optimizador Adam durante aproximadamente 100.000 pasos con crop 256, seguidos de 30.000 pasos de ajuste fino con crop 384 y términos de Lennard-Jones, puentes de hidrógeno, geometría y error de pares.

## Capacidades

- Predicción de estructura tridimensional de complejos proteína-ARN, proteína-ADN y proteína-ARN-ADN.
- Predicción de estructuras individuales de proteínas, ARN y ADN a partir de secuencia.
- Uso opcional de alineamientos múltiples de secuencia (MSA) para mejorar la predicción.
- Uso opcional de plantillas de proteína alineadas.
- Salida con puntuaciones de confianza (mean_plddt) y estructura atómica.
- Refinamiento geometría de todos los átomos mediante potenciales diferenciables.
- Acepta secuencias definidas como polímeros con tipo de monómero (PROTEIN, RNA).

## Casos de uso

- Predicción de interfaces proteína-ARN para estudios de regulación postranscripcional: el modelo genera la estructura del complejo a partir de la secuencia del factor de unión y del ARN diana, útil para priorizar mutaciones en sitios de contacto.
- Modelado de complejos ribonucleoproteicos (RNP) en investigación de splicing: permite obtener un modelo inicial de la arquitectura del complejo que después puede refinarse por criomicroscopía electrónica.
- Predicción de sitios de unión ADN-proteína en factores de transcripción: útil para analizar cómo variantes identificadas en genomas afectan al reconocimiento del surco mayor o menor.
- Diseño racional de mutaciones en enzimas que actúan sobre ácidos nucleicos (polimerasas, nucleasas, helicasas): la estructura del complejo predicha informa qué residuos mutar y su orientación relativa.
- Priorización de candidatos en cribados in silico de interacciones proteína-Ácido nucleico: tras un cribado de secuencias, el modelo filtra candidatos con interfaz plausible antes de validación experimental.
- Análisis de complejos ADN-proteína en CRISPR y otros sistemas de edición génica: modelado de ribonucleoproteínas guiadas para evaluar la compatibilidad de la nucleasa con variantes de guía.
- Estructura de aptámeros de ARN en presencia de su proteína diana: para diseñar o caracterizar aptámeros que reconocen proteínas específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial; con 67.993 M parámetros y pesos en safetensors de ~0,3 GB, el modelo cabe en GPUs de consumo con al menos 4 GB de VRAM en precisión original, y significativamente menos con cuantización si estuviera soportada.
- GPU recomendadas: no disponibles en la información proporcionada. El entrenamiento original se realizó en 64 GPU, lo que sugiere que la inferencia fue diseñada para GPU de rango investigador, pero la model card no especifica el hardware mínimo de inferencia.
- Cabe en GPU de consumo: sí, por tamaño (0,3 GB de pesos). No se ha confirmado en la model card qué modelos concretos (RTX 4090, RTX 3090, etc.) han probado.
- Opciones de despliegue: la única vía documentada es la librería `ofoldx` (instalable con `pip install ofoldx`), a través del pipeline `ofoldx.pipeline("fold", model="oteam/rosettafoldna")`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que son marcos para modelos de lenguaje y no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card aporta FLOPs (0,632 G) y MACs (0,314 G) para una estimación forward con entrada sintética pequeña, pero no tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoseTTAFold2NA (este) | 67,993 M | No aplica (estructura molecular) | No publicado en la información | AGPL-3.0-or-later | Hugging Face (implementación no oficial OFoldX) + repo oficial uw-ipd |
| AlphaFold3 (referencia) | No disponible en esta ficha | No aplica | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |
| RoseTTAFold2 (proteína) | No disponible en esta ficha | No aplica | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |

No se dispone en la información proporcionada de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Implementación no oficial: el modelo ha sido empaquetado por OFoldX, no por el equipo original de RoseTTAFold2NA. El equipo original no escribió esta model card.
- Licencia AGPL-3.0-or-later: impone obligaciones copyleft fuertes; cualquier uso en un servicio en red puede requerir la publicación del código fuente modificado. Verificar compatibilidad antes de uso comercial o en productos propietarios.
- Sin datos de benchmarks en la información disponible: no se puede verificar rendimiento frente a alternativas sin recurrir al paper original.
- Sin datos de sesgos conocidos en la model card.
- Riesgo de alucinación estructural: como cualquier predictor basado en aprendizaje profundo, puede producir modelos plausibles pero incorrectos, especialmente en interfaces poco representadas en el PDB de entrenamiento.
- Fecha de corte de datos de entrenamiento: estructuras del PDB anteriores al 30 de abril de 2020. Los complejos y variantes descubiertos posteriormente no están representados.
- Resolución máxima considerada en entrenamiento: 4,5 Å para los complejos de ácidos nucleicos.
- Idiomas y contexto: no aplica; no es un modelo lingüístico, por lo que no tiene ventana de contexto en el sentido habitual.
- Dependencia obligatoria de la librería `ofoldx`: el uso fuera de este framework no está documentado en la model card.
- Sin garantía de soporte: las preguntas deben dirigirse a los issues de OFoldX o a los autores del paper, no al repositorio de Hugging Face.
- Tamaño del repo (0,3 GB) coherente con 68 M parámetros, pero no se documenta precisión numérica ni formato específico de los tensores más allá de "safetensors".

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/oteam/rosettafoldna)
- [Paper en Nature Methods](https://www.nature.com/articles/s41592-023-02086-5)
- [Repositorio oficial RoseTTAFold2NA (uw-ipd)](https://github.com/uw-ipd/RoseTTAFold2NA)
- [Código OFoldX del modelo](https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/rosettafoldna)
- [Repositorio OFoldX](https://github.com/OTeam-AI4S/OFoldX)
- [Sitio de OFoldX](https://ofoldx.valtech.ai/)
- [Issues de OFoldX](https://github.com/OTeam-AI4S/OFoldX/issues)
- [Licencia](https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md)
- [FAQ de licencia](https://github.com/OTeam-AI4S/OFoldX/blob/main/license-faq.md)
