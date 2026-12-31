# oteam/alphafold2-model-5

## Resumen

`oteam/alphafold2-model-5` es una implementación no oficial de AlphaFold 2 publicada por el equipo OFoldX (OTeam-AI4S), orientada a la predicción de estructura de proteínas a partir de secuencias de aminoácidos, alineamientos múltiples (MSA) y plantillas estructurales opcionales. El modelo reproduce la arquitectura descrita en el artículo original de DeepMind (Jumper et al., *Nature* 2021), pero distribuida como pesos `safetensors` bajo la librería `ofoldx`, lo que facilita su carga e integración en pipelines de Python sin depender del repositorio oficial `google-deepmind/alphafold`.

La variante publicada en este repositorio corresponde al modelo monomérico `model_1` con 92.966.603 parámetros (aproximadamente 93,3 M según la tabla de especificaciones de la model card) y un tamaño de repositorio de 0,4 GB. La arquitectura combina un tronco Evoformer de 48 bloques con 4 bloques extra-MSA y un módulo estructural de 8 bloques con *invariant point attention*, con dimensiones de MSA de 256, pares de 128 y representación *single* de 384.

Su relevancia actual radica en que permite ejecutar inferencia de AlphaFold 2 en entornos de investigación y desarrollo con una API homogénea (`AlphaFold2Model`, `AlphaFold2Processor`, `AlphaFold2Pipeline`), incluyendo variantes para complejos multiméricos y para evaluación con *initial guess*, todo bajo licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + 4 bloques extra-MSA + módulo estructural de 8 bloques con invariant point attention |
| Parametros totales | 92.966.603 (metadatos del Hub); 93,315 M según la tabla de la model card para la variante monómero |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de predicción estructural, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura AlphaFold 2: un tronco Evoformer que actualiza conjuntamente las representaciones de MSA (tamaño 256) y de pares de residuos (tamaño 128) mediante 48 bloques, seguido de 4 bloques extra-MSA y un módulo estructural de 8 bloques basado en *invariant point attention* que predice marcos de cadena principal, ángulos de cadena lateral, coordenadas atómicas y puntuaciones de confianza. La representación *single* tiene dimensión 384 y el tronco realiza 4 pasadas (incluida la pasada inicial), según la tabla de especificaciones de la model card. Para la variante monómero con pTM se reportan 1,654 GFLOPs y 0,823 GMACs en una pasada hacia delante sobre la entrada sintética pequeña usada en el ejemplo de la API, medidos con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils`.

La model card menciona que el entrenamiento con MSA enmascarado utiliza la pérdida `AlphaFold2MaskedMsaLoss`, pero no detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables en este dominio). Tampoco se especifican datos concretos sobre el corpus de entrenamiento (PDB y bases de MSA) más allá de la referencia al artículo original. Las variantes descritas en la model card son `oteam/alphafold2` (monómero con pLDDT), `oteam/alphafold2-ptm` (monómero con PAE y pTM) y `oteam/alphafold2-multimer` (complejos multicadena), y la tabla de especificaciones cubre `model_1`, `model_1_ptm` y `model_1_multimer_v3`.

## Capacidades

- Predicción de estructura de proteínas monoméricas a partir de secuencia de aminoácidos y MSA.
- Predicción de estructura de complejos proteicos multicadena mediante la variante multimer, con MSA emparejados y características relativas entre cadenas.
- Uso opcional de plantillas estructurales como entrada adicional.
- Estimación de confianza mediante pLDDT y, en la variante pTM, también PAE y pTM.
- Evaluación con *initial guess* para diseño de binders de novo (variante `AlphaFold2InitialGuess`).
- Soporte de parada temprana en la variante multimer cuando la estructura predicha converge.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües: es un modelo específico de biología estructural.

## Casos de uso

- Predicción de estructura de proteínas monoméricas en investigación académica: el modelo recibe una secuencia y un MSA y devuelve coordenadas atómicas con pLDDT, integrándose en pipelines de análisis estructural mediante `AlphaFold2Pipeline`.
- Modelado de complejos proteína-proteína: la variante multimer permite predecir la interfaz de interacción entre cadenas usando MSA emparejados, útil en estudios de señalización y diseño de anticuerpos.
- Diseño de binders de novo: la variante `AlphaFold2InitialGuess` evalúa estructuras candidatas generadas por métodos de diseño, aportando una señal de plegamiento independiente antes de la validación experimental.
- Cribado estructural a gran escala: con 93 M de parámetros y un repositorio de 0,4 GB, el modelo puede desplegarse en clústeres con GPU para predecir miles de secuencias en lotes, por ejemplo en anotación funcional de genomas.
- Validación de modelos predictivos: usar las puntuaciones pLDDT, PAE y pTM como referencia para comparar contra otros predictores (ESMFold, RoseTTAFold) en benchmarks internos.
- Integración en plataformas de biología computacional: la API de `ofoldx` (`AlphaFold2Model`, `AlphaFold2Processor`, `AlphaFold2Pipeline`) permite encapsular la inferencia en servicios internos o notebooks de investigación sin depender del repositorio oficial de DeepMind.
- Análisis de variantes y mutaciones: predecir estructuras de mutantes puntuales y comparar métricas de confianza frente a la secuencia wild-type para priorizar experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de coste computacional (1,654 GFLOPs y 0,823 GMACs para la variante monómero con pTM en una entrada sintética pequeña), no métricas de precisión estructural como GDT-TS, lDDT o RMSD.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 93 M de parámetros en precisión completa (FP32) el peso ocupa aproximadamente 0,37 GB, y el consumo real vendrá dominado por las activaciones del Evoformer (MSA de 256 × longitud de secuencia), que no se detalla.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, cabría en GPUs de consumo como RTX 3090 o RTX 4090, pero la memoria de activaciones para secuencias largas puede requerir A100 o H100.
- Cabe en GPU de consumo: previsiblemente sí para secuencias cortas y medias, aunque no hay datos confirmados en la model card.
- Opciones de despliegue: librería `ofoldx` (con `AlphaFold2Model`, `AlphaFold2Processor`, `AlphaFold2Pipeline` y sus variantes multimer e initial guess); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / MSA | Licencia | Disponibilidad |
|---|---|---|---|---|
| oteam/alphafold2-model-5 | 92,97 M | MSA 256, pares 128, single 384 | AGPL-3.0 | Hugging Face (repo `oteam/alphafold2-model-5`) |
| oteam/alphafold2 | 93,315 M | MSA 256, pares 128, single 384 | no disponible en la información | Hugging Face (variante monómero con pLDDT) |
| oteam/alphafold2-ptm | 93,323 M | MSA 256, pares 128, single 384 | no disponible en la información | Hugging Face (monómero con PAE y pTM) |
| oteam/alphafold2-multimer | 93,310 M | MSA 256, pares 128, single 384, 21 pasadas de tronco | no disponible en la información | Hugging Face (complejos) |
| AlphaFold 2 oficial (DeepMind) | ~93 M por modelo | MSA y pares, arquitectura equivalente | licencia del repositorio oficial (no detallada aquí) | github.com/google-deepmind/alphafold |

No se dispone de comparativas con ESMFold, RoseTTAFold ni AlphaFold 3 en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo de DeepMind no escribió esta model card y que la implementación es de OFoldX; los resultados pueden diferir del AlphaFold 2 oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y servicios en red; es necesario revisar su compatibilidad antes de uso comercial o integración en productos propietarios.
- Riesgo de alucinación estructural: como todo predictor, puede generar plegamientos plausibles pero incorrectos en regiones de baja confianza (pLDDT bajo); se recomienda validar con métricas de confianza y, cuando sea posible, experimentalmente.
- Dependencia de MSA y plantillas: la calidad de la predicción depende de la profundidad del MSA y de la disponibilidad de plantillas; secuencias huérfanas o con pocos homólogos pueden degradar el resultado.
- Longitud de secuencia: no se especifica el límite máximo soportado; las representaciones MSA de 256 × L y pares de 128 × L × L crecen cuadráticamente con la longitud, lo que limita secuencias largas en memoria.
- Idiomas y sesgos: no aplica sesgo lingüístico, pero sí posibles sesgos del PDB (sobrerrepresentación de proteínas bien estudiadas).
- Sin datos de benchmarks: no hay métricas publicadas en la información disponible que permitan verificar la precisión frente al AlphaFold 2 oficial.
- Uso en producción: la librería `ofoldx` y el modelo tienen 26 descargas y 0 likes en el Hub, lo que sugiere poca validación comunitaria; conviene auditar el código antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-model-5
- Variante monómero: https://huggingface.co/oteam/alphafold2
- Variante monómero con pTM: https://huggingface.co/oteam/alphafold2-ptm
- Variante multimer: https://huggingface.co/oteam/alphafold2-multimer
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Repositorio oficial de AlphaFold 2: https://github.com/google-deepmind/alphafold
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper initial guess (diseño de binders): https://doi.org/10.1038/s41467-023-38328-5
