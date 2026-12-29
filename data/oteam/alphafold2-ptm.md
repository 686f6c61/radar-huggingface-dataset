# oteam/alphafold2-ptm

## Resumen

AlphaFold 2 (variante pTM) es una implementación no oficial del modelo de predicción de estructura de proteínas descrito por DeepMind en 2021, publicada por el equipo OFoldX en Hugging Face bajo el identificador `oteam/alphafold2-ptm`. El modelo predice la estructura tridimensional de una proteína a partir de su secuencia de aminoácidos, un alineamiento múltiple de secuencias (MSA) y plantillas estructurales opcionales. Incorpora, además del pLDDT, métricas de confianza PAE (predicted aligned error) y pTM (predicted TM-score).

La arquitectura combina un tronco Evoformer de 48 bloques que actualiza conjuntamente las representaciones de MSA y de pares de residuos, y un módulo estructural de atención invariante a puntos con 8 bloques que produce marcos de cadena principal, ángulos de cadenas laterales, coordenadas atómicas y valores de confianza. El modelo tiene 93.323.467 parámetros (unos 93,3 M) y los pesos ocupan 0,4 GB en formato safetensors, lo que lo hace viable en GPU de consumo.

Su relevancia actual radica en que permite reproducir localmente, con código abierto y sin depender de los servidores de DeepMind, un pipeline de predicción de estructuras ampliamente validado en biología estructural. La licencia AGPL-3.0 y su naturaleza de reimplementación no oficial son factores críticos a evaluar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques + 4 bloques extra-MSA) con módulo estructural de atención invariante a puntos (8 bloques) |
| Parametros totales | 93.323.467 (93,323 M) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (depende del tamaño de MSA y de la longitud de la secuencia; no se especifica un límite en la información) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No aplica (modelo biológico; no procesa lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Pipeline | other |
| Tamaño de MSA / Pair / Single | 256 / 128 / 384 |
| Pasadas del tronco (trunk passes) | 4 (incluye la pasada inicial) |
| FLOPs (estimación single-forward) | 1.654 G |
| MACs (estimación single-forward) | 0.823 G |
| Descargas / likes | 38 / 0 |

## Arquitectura y entrenamiento

El modelo sigue el diseño de AlphaFold 2: un tronco Evoformer de 48 bloques que refina de forma iterativa las representaciones de MSA (tamaño 256) y de pares de residuos (tamaño 128), seguido de 4 bloques extra-MSA, y un módulo estructural de 8 bloques basado en atención invariante a puntos que genera marcos de cadena principal, ángulos de cadenas laterales, coordenadas atómicas y confianza. La variante pTM añade la cabeza de predicción de pTM y PAE respecto a la variante monomérica básica. La entrada combina secuencia, MSA y plantillas opcionales; los tensores se gestionan mediante `AlphaFold2Input` y la salida mediante `AlphaFold2Output`.

La información proporcionada no detalla el conjunto de datos de entrenamiento, el número de tokens ni si se emplearon técnicas de RLHF o DPO (no aplicables en este dominio). La model card sí menciona que el entrenamiento con MSA enmascarado utiliza la pérdida `AlphaFold2MaskedMsaLoss`. Las estimaciones de FLOPs (1.654 G) y MACs (0.823 G) corresponden a una pasada única sobre una entrada sintética pequeña y se calcularon con `calculate_flops` y `calculate_macs` de `multimolecule.utils`.

## Capacidades

- Predicción de estructura 3D de proteínas monoméricas a partir de secuencia de aminoácidos, MSA y plantillas estructurales opcionales.
- Generación de métricas de confianza: pLDDT, PAE y pTM (esta última exclusiva de la variante pTM).
- Predicción de marcos de cadena principal, ángulos de cadenas laterales y coordenadas atómicas.
- Evaluación con initial guess mediante `AlphaFold2InitialGuessModel`, `AlphaFold2InitialGuessProcessor` y `AlphaFold2InitialGuessPipeline`.
- Soporte de complejos proteicos en la variante hermana `oteam/alphafold2-multimer` (MSA emparejados y características relativas entre cadenas), no en esta variante.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Predicción estructural en genómica funcional: dado un gen recién anotado, generar el MSA con herramientas estándar (por ejemplo, búsqueda en bases de secuencias) y ejecutar el modelo para obtener un modelo atómico con valores de pLDDT y PAE que permitan priorizar hipótesis funcionales.
- Validación de variantes missense: predecir la estructura de la proteína nativa y de la variante puntual y comparar PAE y pLDDT para detectar cambios de plegamiento o de interfaz asociados a patogenicidad.
- Diseño de proteínas y evaluación de candidatos: usar el modelo como filtro de plegabilidad sobre secuencias generadas por modelos generativos, descartando candidatos con pLDDT bajo o PAE elevado antes de sintetizarlos.
- Análisis de dominios y motivos: predecir estructuras de fragmentos o dominios aislados para estudiar su topología y compararla con estructuras experimentales del PDB.
- Docencia e investigación metodológica: reproducir el pipeline de AlphaFold 2 en local, con pesos abiertos, para experimentos de ablation, estudio de la sensibilidad al MSA o comparación de arquitecturas.
- Integración en pipelines bioinformáticos: los tensores de entrada y salida tipados (`AlphaFold2Input` / `AlphaFold2Output`) permiten encadenar la predicción con análisis posteriores como alineamiento estructural, cálculo de RMSD o docking aproximado.
- Evaluación con initial guess: emplear la variante de initial guess para tareas de diseño de binders o refinamiento estructural a partir de una estructura de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta métricas de coste computacional: 1.654 GFLOPs y 0.823 GMACs por pasada sobre una entrada sintética pequeña. No se aportan valores de TM-score, GDT-TS, RMSD ni comparaciones con CASP o con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos safetensors ocupan 0,4 GB en precisión FP32 (93,3 M de parámetros); en FP16/BF16 el peso cae a unos 0,19 GB. La memoria real depende mucho del tamaño del MSA y de la longitud de la secuencia, que no se especifican.
- GPU recomendadas: no se documentan requisitos oficiales. Por tamaño de pesos, cualquier GPU con 4 GB o más de VRAM debería poder cargar el modelo; para MSA grandes se recomienda al menos 8-16 GB.
- GPU de consumo: cabe en RTX 3060, RTX 4060, RTX 4070 y RTX 4090 y en GPU de datacenter como A100 o H100, siempre que el tamaño del MSA no desborde la memoria.
- Opciones de despliegue: la librería oficial del modelo es `ofoldx`, con `AlphaFold2Pipeline` como punto de entrada. No se mencionan soportes para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen de la longitud de la secuencia, del tamaño del MSA y de si se usan plantillas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / MSA | Metricas de confianza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaFold 2 (esta ficha, `oteam/alphafold2-ptm`) | 93,3 M | MSA 256 / Pair 128 / Single 384 | pLDDT, PAE, pTM | AGPL-3.0 | Hugging Face (ofoldx) |
| `oteam/alphafold2` | 93,315 M | MSA 256 / Pair 128 / Single 384 | pLDDT | AGPL-3.0 | Hugging Face |
| `oteam/alphafold2-multimer` | 93,310 M | MSA 256 / Pair 128 / Single 384, con MSA emparejados | No especificado en la información disponible | AGPL-3.0 | Hugging Face |
| AlphaFold 2 oficial (DeepMind) | No disponible en la información proporcionada | No disponible | pLDDT, PAE, pTM | Licencia de uso de AlphaFold (no AGPL) | Repositorio `google-deepmind/alphafold`, pesos oficiales |

La model card advierte explícitamente de que esta publicación es una implementación no oficial y que el equipo de DeepMind no ha escrito esta model card. No se aportan datos de rendimiento comparados entre variantes ni frente al AlphaFold 2 oficial, por lo que no es posible comparar calidad de predicción con cifras.

## Limitaciones y advertencias

- Implementación no oficial: el equipo de DeepMind no ha participado en esta model card ni en el código; los resultados pueden diferir de los del repositorio oficial.
- La variante de esta ficha es monomérica y predice pTM y PAE; para complejos hay que usar `oteam/alphafold2-multimer`, y para pLDDT sin PAE/pTM, `oteam/alphafold2`.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: si se integra en un servicio en red o se distribuye, puede exigir liberar el código derivado. Evaluar con asesoría legal antes de uso comercial.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita el despliegue en entornos que no soporten `ofoldx` y safetensors.
- No hay benchmarks publicados en la información; no se puede asumir un nivel de precisión equivalente al de AlphaFold 2 oficial.
- La memoria y el tiempo de inferencia crecen con la longitud de la secuencia y el tamaño del MSA; secuencias largas con MSA grandes pueden exceder la VRAM disponible.
- No se especifica el dataset de entrenamiento ni los límites de longitud de secuencia soportados, por lo que el comportamiento fuera de la distribución habitual no está documentado.
- El modelo no procesa lenguaje natural ni tiene capacidades generativas textuales; no debe evaluarse con benchmarks de LLM.

## Enlaces

- [Modelo en Hugging Face: oteam/alphafold2-ptm](https://huggingface.co/oteam/alphafold2-ptm)
- [Variante monomérica básica: oteam/alphafold2](https://huggingface.co/oteam/alphafold2)
- [Variante multimer: oteam/alphafold2-multimer](https://huggingface.co/oteam/alphafold2-multimer)
- [Codigo del modelo en OFoldX](https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2)
- [Paper original: Highly accurate protein structure prediction with AlphaFold](https://doi.org/10.1038/s41586-021-03819-2)
- [Paper de AlphaFold-Multimer](https://doi.org/10.1101/2021.10.04.463034)
- [Paper de initial guess: Improving de novo protein binder design with deep learning](https://doi.org/10.1038/s41467-023-38328-5)
- [Repositorio oficial de AlphaFold 2 (DeepMind)](https://github.com/google-deepmind/alphafold)
