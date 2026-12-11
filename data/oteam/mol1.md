# oteam/mol1

## Resumen

Mol-1 es un modelo de predicción de estructura biomolecular a nivel de todos los átomos (all-atom), capaz de predecir el plegamiento tridimensional de proteínas, ácidos nucleicos (ADN y ARN), moléculas pequeñas y sus complejos. El modelo original fue desarrollado por Molence Bio, mientras que la implementación y los pesos distribuidos en este repositorio corresponden al equipo OFoldX, que publica una versión no oficial del modelo bajo la librería `ofoldx`.

La arquitectura combina un tronco PairMixer y Pairformer condicionado por MSA con difusión de coordenadas EDM (Equivalent Diffusion Model) y cabezas de distograma y confianza. El checkpoint liberado cuenta con aproximadamente 577 millones de parámetros y un tamaño de repositorio de 2,3 GB, lo que lo sitúa en una categoría de tamaño moderado para modelos de plegamiento.

Su relevancia radica en que aborda la predicción estructural conjunta de múltiples tipos de biomoléculas en un único modelo, un problema históricamente fragmentado entre herramientas especializadas (AlphaFold para proteínas, RoseTTAFold NA para ácidos nucleicos, etc.). La disponibilidad de pesos abiertos bajo licencia AGPL-3.0 facilita la investigación y la integración en pipelines bioinformáticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PairMixer + Pairformer con difusión de coordenadas EDM y cabezas de distograma y confianza |
| Parametros totales | 576.970.113 (~577 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del tamaño del complejo y del MSA; el modelo usa 20 pasadas de tronco y 200 pasos de muestreo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Mol-1 emplea un tronco híbrido compuesto por 8 bloques PairMixer y 40 bloques Pairformer. Los primeros ocho bloques actualizan la representación de pares con anchura 448, mientras que los 40 restantes operan a anchura 320, con proyecciones aprendidas entre ambas anchuras. El modelo incorpora 4 etapas de MSA, 2 bloques de plantilla (template) y 4 bloques de confianza. La representación de un solo residuo (single) tiene tamaño 384. El tronco se ejecuta en 20 pasadas (recycling) y la generación de coordenadas se realiza mediante difusión EDM con 200 pasos de muestreo. El checkpoint liberado admite además plantillas estructurales alineadas.

El entrenamiento se realizó sobre estructuras determinadas experimentalmente del PDB publicadas antes del 30 de septiembre de 2021, junto con datos sintéticos curados, filtrando por calidad y cobertura molecular. Los objetivos de entrenamiento combinan denoising de coordenadas, distograma y confianza. Durante el entrenamiento se incrementó conjuntamente el tamaño del recorte estructural (crop) y se desplazó la distribución de iteraciones de recycling hacia trayectorias más profundas, lo que permite al modelo aprender de contextos estructurales mayores y de un refinamiento iterativo más intenso.

## Capacidades

- Predicción de estructura tridimensional all-atom de proteínas.
- Predicción de estructura de ácidos nucleicos (ADN y ARN).
- Predicción de estructura de moléculas pequeñas (ligandos).
- Predicción de complejos multiméricos que combinan proteínas, ácidos nucleicos y ligandos.
- Uso de información de MSA (alineamientos) para condicionar la predicción en proteínas y ARN.
- Uso de plantillas estructurales alineadas como evidencia adicional.
- Salida de valores de confianza por residuo/átomo junto con las estructuras predichas.
- Generación de múltiples muestras estructurales (el resultado contiene estructuras en orden de muestreo).
- Requiere que los átomos de entrada tengan elementos y cargas formales conocidos.

## Casos de uso

- Predicción de estructura de proteínas aisladas: dado un archivo CIF con la secuencia y los átomos, el pipeline `fold` genera la estructura 3D con valores de confianza, útil para anotación funcional cuando no existe estructura experimental.
- Modelado de complejos proteína-ligando: el modelo predice conjuntamente la conformación del receptor y del ligando, lo que apoya el cribado virtual y el diseño racional de fármacos.
- Predicción de estructuras de ARN: permite abordar dianas de ARN (riboswitches, aptámeros) que tradicionalmente carecían de buenas herramientas de plegamiento.
- Análisis de complejos multiproteicos: al predecir complejos con múltiples cadenas, sirve para estudiar interfaces proteína-proteína y priorizar experimentos de mutagénesis.
- Integración con pipelines de biología estructural: la API de `ofoldx` permite invocar el modelo programáticamente desde scripts de análisis masivo de secuencias.
- Refinamiento asistido por plantillas: usando `templates=` con estructuras homólogas, se puede mejorar la predicción en familias proteicas con homólogos resueltos experimentalmente.
- Docencia e investigación metodológica: al ser pesos abiertos, permite estudiar el comportamiento de la difusión EDM y del tronco Pairformer en problemas de plegamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas como GDT-TS, lDDT, RMSD ni comparaciones cuantitativas con otros predictores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~577 M de parámetros en precisión FP32 los pesos ocupan aproximadamente 2,3 GB; en FP16/BF16 unos 1,15 GB. A ello hay que sumar las activaciones del tronco (20 pasadas de recycling, 200 pasos de difusión) y las representaciones de pares de tamaño N×N, que dominan el consumo de memoria para complejos grandes.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo, GPUs de 24 GB o más (RTX 4090, A100, H100) son razonables para complejos de tamaño moderado, pero no hay confirmación oficial.
- Cabe en GPU de consumo: probablemente sí para complejos pequeños, aunque el coste cuadrático en el número de residuos y los 200 pasos de difusión pueden hacer inviable complejos grandes en GPUs de 8-16 GB.
- Opciones de despliegue: la única vía documentada es la librería `ofoldx` (instalable con `pip install ofoldx`) mediante el pipeline `fold`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mol-1 (este) | ~577 M | All-atom: proteínas, ADN, ARN, ligandos y complejos | AGPL-3.0 | Pesos en HF (implementación no oficial OFoldX) |
| AlphaFold 2 | ~93 M (Evoformer) | Proteínas (y complejos proteicos) | Código abierto con restricciones; pesos CC BY 4.0 | Pesos oficiales |
| AlphaFold 3 | No disponible | All-atom: proteínas, ácidos nucleicos, ligandos, iones | Solo uso no comercial (pesos bajo petición) | Servidor y pesos restringidos |

La comparación cuantitativa de rendimiento no está disponible en la información proporcionada. Mol-1 se posiciona como una alternativa de pesos abiertos con cobertura all-atom, frente a AlphaFold 3 (cerrado y de uso restringido) y AlphaFold 2 (solo proteínas).

## Limitaciones y advertencias

- Es una implementación no oficial: el equipo de Molence Bio no escribió esta model card ni validó necesariamente los pesos distribuidos por OFoldX.
- Licencia AGPL-3.0-or-later: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red puede requerir liberar el código fuente derivado. Revisar la FAQ de licencia del proyecto.
- Entrenado con estructuras del PDB anteriores al 30 de septiembre de 2021: puede tener menor rendimiento en dianas novedosas o en conformaciones no representadas en ese corte.
- Riesgo de alucinación estructural: como todo predictor, puede generar conformaciones plausibles pero incorrectas; es imprescindible revisar los valores de confianza.
- Requiere que los átomos de entrada tengan elementos y cargas formales conocidos; entradas mal preparadas producen resultados inválidos.
- No dispone de benchmarks publicados en la información disponible, por lo que su rendimiento relativo frente a AlphaFold 2/3 no está cuantificado.
- El coste computacional crece de forma cuadrática con el número de residuos (representaciones de pares) y se multiplica por 200 pasos de difusión y 20 pasadas de tronco.
- No se especifican sesgos ni limitaciones idiomáticas (no aplica), pero sí puede heredar sesgos del PDB en cuanto a cobertura de familias proteicas y organismos sobrerrepresentados.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/mol1
- Repositorio oficial de Mol-1 (Molence Bio): https://github.com/molence/Mol-1
- Informe técnico de Mol-1: https://github.com/molence/Mol-1/blob/main/assets/report.pdf
- Código del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/mol1
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Documentación de OFoldX: https://ofoldx.valtech.ai/
- Licencia AGPL-3.0 de OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- FAQ de licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license-faq.md
- Issues de OFoldX: https://github.com/OTeam-AI4S/OFoldX/issues
- PDB (origen de datos de entrenamiento): https://www.rcsb.org/
