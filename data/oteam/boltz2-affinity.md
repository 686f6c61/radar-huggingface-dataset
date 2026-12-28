# oteam/boltz2-affinity

## Resumen

Boltz-2 Affinity es un modelo preentrenado de predicción de estructura biomolecular y de afinidad de unión proteína-ligando, publicado por el usuario oteam en Hugging Face como implementación no oficial de Boltz-2. El modelo original fue desarrollado por Saro Passaro, Gabriele Corso, Jeremy Wohlwend, Mateo Reveiz, Stephan Thaler y colaboradores del MIT, con la técnica descrita en el preprint "Boltz-2: Towards Accurate and Efficient Binding Affinity Prediction" (bioRxiv, junio de 2025). Esta variante concreta, `oteam/boltz2-affinity`, implementa el flujo de trabajo de dos etapas: primero predice y ordena estructuras de complejos y después remuestrea y puntúa la estructura seleccionada con cabezas de afinidad.

La arquitectura es de tipo Pairformer con codificadores de plantilla y MSA, atención a átomos y difusión de coordenadas EDM para la predicción de estructura todo-átomo, a la que se añaden cabezas de afinidad por pares. El modelo de puntuación de afinidad tiene 515,088 millones de parámetros, 64 bloques Pairformer, 8 bloques de confianza y 8+4 bloques de afinidad, y está orientado exclusivamente a tareas de biología computacional y descubrimiento de fármacos.

Es relevante porque la afinidad de unión es una métrica central en el cribado virtual y el diseño de fármacos, y Boltz-2 propone un enfoque integrado que combina predicción estructural y puntuación de afinidad en un único flujo. El modelo se distribuye bajo licencia AGPL-3.0 y depende de la librería `ofoldx`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pairformer con atención a átomos, codificadores de plantilla y MSA, y difusión de coordenadas EDM; cabeza de afinidad por pares |
| Parámetros totales | 515,088 M (versión de afinidad); 506,762 M (versión de estructura) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de biología computacional; no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (también distribución del repo: 4.1 GB) |

## Arquitectura y entrenamiento

Boltz-2 combina atención a átomos, codificadores de plantilla y MSA, un tronco Pairformer reciclado, 8 bloques de confianza y 8+4 bloques de afinidad. La estructura de la variante de afinidad cuenta con 64 bloques Pairformer, 0 bloques de plantilla, 8 bloques de confianza y 8+4 bloques de afinidad, con Single Size 384, Pair Size 128 y 6 Trunk Passes. La predicción de estructura todo-átomo se apoya en difusión de coordenadas EDM.

El entrenamiento se realizó en tres fases para estructura, estimación de confianza y predicción de afinidad. Los datos de estructura incluyen estructuras del PDB publicadas antes del 1 de junio de 2023, parseadas como Biological Assembly 1, con filtros de estilo AlphaFold 3, y conjuntos de dinámica molecular de MISATO (11,235 sistemas), ATLAS (1,284 proteínas) y mdCATH (5,270 sistemas). Además, se usan unos 5 millones de monómeros del AlphaFold Database con lDDT global ≥0,5 y predicciones de Boltz-1 para RNA, protein-DNA, RNA-ligando, protein-ligando, TCR-pMHC y MHC-péptido. El muestreo refuerza interfaces de anticuerpo, TCR y similares a SARS-CoV-2 Mpro. Para afinidad se usan medidas continuas (Ki, Kd, IC50, AC50, EC50 y XC50) de ChEMBL, BindingDB y PubChem, junto con etiquetas binarias de PubChem HTS, fragmentos de CeMM y MI (contenido de la model card truncado en ese punto).

## Capacidades

- Predicción de estructura todo-átomo de complejos biomoleculares (proteínas, RNA, DNA).
- Predicción de afinidad de unión proteína-ligando mediante flujo de dos etapas: selección de la estructura de mayor confianza, remuestreo y puntuación.
- Estimación de confianza estructural (bloques de confianza).
- Soporte de restricciones físicas: potenciales físicos y guía Feynman-Kac durante el muestreo (`use_potentials=True`).
- Acepta registros `Boltz2Contact`, `Boltz2Pocket` y `Boltz2Template` como entradas de contactos, bolsillos y plantillas.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, tool calling, agentes ni multilingüismo.

## Casos de uso

- Cribado virtual de fármacos: el pipeline `score` selecciona la estructura de mayor confianza de un complejo proteína-ligando y la puntúa con el modelo de afinidad, lo que permite ordenar candidatos por afinidad estimada.
- Priorización de hits en descubrimiento temprano: a partir de medidas de afinidad continuas (Ki, Kd, IC50) usadas en el entrenamiento, el modelo puede integrarse en flujos de priorización de compuestos.
- Predicción de complejos proteína-ligando en pipelines de diseño estructural: con el pipeline `fold` (variante `oteam/boltz2`) y el posterior scoring de afinidad se obtiene estructura y estimación de unión en un solo flujo.
- Estudios de interacción RNA-ligando y protein-DNA: los datos de entrenamiento cubren estas modalidades, por lo que el modelo puede emplearse en la caracterización de contactos de ácidos nucleicos.
- Modelado con guía física: con `use_potentials=True` pueden imponerse restricciones físicas para refinar muestreos en escenarios donde la geometría experimental es limitada.
- Análisis de interfaces de anticuerpo y TCR: el muestreo refuerza estas interfaces, útil en ingeniería de anticuerpos y estudios de reconocimiento inmune.
- Integración en suites de diseño computacional: la API de `ofoldx` permite incorporar el modelo como componente en flujos de modelado de estructuras y predicción de afinidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 4.1 GB, lo que da una referencia del peso aproximado de los pesos (parámetros del orden de 500 millones en el modelo de afinidad).
- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabeza en GPU de consumo: no disponible.
- Opciones de despliegue: la única vía documentada es `pip install ofoldx` con el pipeline `score`/`fold`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables documentados en la información proporcionada. No obstante, la propia model card señala dos variantes del mismo proyecto que pueden servir de referencia:

| Modelo | Parámetros (M) | Bloques | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/boltz2 (estructura) | 506,762 | 64 Pairformer, 2 template, 8 confidence | AGPL-3.0 | Hugging Face |
| oteam/boltz2-affinity | 515,088 | 64 Pairformer, 0 template, 8 confidence, 8+4 affinity | AGPL-3.0 | Hugging Face |

La comparación con otros modelos de predicción de estructura o afinidad (p. ej. AlphaFold 3 u otros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una implementación no oficial; la model card fue escrita por el equipo OFoldX y no por los autores originales de Boltz-2.
- Licencia AGPL-3.0: impone obligaciones copyleft que pueden ser restrictivas para uso comercial cerrado; conviene revisar el cumplimiento antes de integrarlo en producción.
- Riesgo de alucinación estructural y de afinidad: como modelo predictivo, las estimaciones pueden no corresponderse con medidas experimentales; la información no documenta tasas de error.
- Cobertura de entrenamiento limitada a datos publicados antes del 1 de junio de 2023 en el caso de estructuras, con el sesgo que ello implica.
- No se dispone de información sobre sesgos, límites de contexto o restricciones de idioma porque el modelo no es un modelo de lenguaje.
- La model card está truncada en la sección de afinidad (datos de MI), por lo que la descripción completa de los datos de entrenamiento no está disponible.
- El modelo depende de la librería `ofoldx`; no se documentan alternativas de despliegue.
- No se han publicado benchmarks en la información disponible; la evaluación de rendimiento debe hacerse por cuenta del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/boltz2-affinity
- Variante de estructura: https://huggingface.co/oteam/boltz2
- Paper: https://doi.org/10.1101/2025.06.14.659707
- Repositorio oficial: https://github.com/jwohlwend/boltz
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/boltz2
- Librería ofoldx: https://ofoldx.valtech.ai/
