# oteam/alphafold2-multimer-model-5

## Resumen

`oteam/alphafold2-multimer-model-5` es una implementación no oficial de AlphaFold 2 en su variante Multimer (equivalente a `model_1_multimer_v3`), publicada por el equipo OFoldX bajo el identificador `oteam`. El modelo predice la estructura tridimensional de complejos proteicos multicadena a partir de secuencias de aminoácidos, alineamientos múltiples (MSA) emparejados y plantillas estructurales opcionales. No es un modelo de lenguaje: es un predictor estructural con ~93,31 millones de parámetros y pesos en formato safetensors, empaquetado para la librería `ofoldx`.

Su relevancia radica en que reproduce la arquitectura Evoformer + módulo estructural de atención invariante a puntos descrita por DeepMind en 2021, pero en una implementación independiente y con licencia AGPL-3.0, lo que permite inspeccionar, modificar y redistribuir el código y los pesos bajo esas condiciones. La variante Multimer añade MSAs emparejados y características relativas entre cadenas para modelar interfaces proteína-proteína, un caso de uso crítico en biología estructural y diseño de fármacos.

El repositorio ocupa 0,4 GB y tiene un uso muy reducido en el Hub (28 descargas, 0 likes), lo que sugiere que se trata de un artefacto de investigación o de un pipeline interno del proyecto OFoldX más que de un modelo ampliamente validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AlphaFold 2 Multimer: tronco Evoformer (48 bloques Evoformer + 4 bloques extra-MSA) y módulo estructural de atención invariante a puntos (8 bloques) |
| Parametros totales | 93.310.091 (~93,31 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; la entrada es MSA + secuencia + plantillas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible (modelo de biología estructural, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Dimensiones internas declaradas en la model card: MSA Size 256, Pair Size 128, Single Size 384, 21 pasos de tronco (trunk passes) incluyendo el paso inicial, con parada temprana posible cuando la estructura predicha converge.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura AlphaFold 2 descrita en Jumper et al. (2021). El tronco Evoformer actualiza conjuntamente las representaciones de MSA y de pares de residuos mediante 48 bloques Evoformer más 4 bloques extra-MSA; a continuación, el módulo estructural de atención invariante a puntos (invariant point attention) predice marcos de cadena principal (backbone frames), ángulos de cadena lateral, coordenadas atómicas y puntuaciones de confianza (pLDDT, PAE y pTM según la variante). La variante Multimer extiende el modelo con MSAs emparejados y características relativas entre cadenas para predecir complejos proteicos.

La model card indica que existe un proceso de entrenamiento con pérdida `AlphaFold2MaskedMsaLoss` (entrenamiento con MSA enmascarado), pero no detalla el número de tokens, la composición del dataset, ni si se aplicaron etapas de ajuste fino con RLHF/DPO (en este dominio no aplica el paradigma RLHF). Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal. El modelo se distribuye como artefacto de inferencia; los detalles de entrenamiento remiten a la sección "Training Details" de la model card, que no está incluida en la información proporcionada.

## Capacidades

- Predicción de estructura 3D de complejos proteicos multicadena a partir de secuencias de aminoácidos.
- Uso de alineamientos múltiples (MSA) emparejados entre cadenas para modelar interfaces proteína-proteína.
- Condicionamiento opcional por plantillas estructurales.
- Predicción de marcos de backbone, ángulos de cadena lateral y coordenadas atómicas.
- Estimación de confianza estructural (pLDDT; PAE y pTM en la variante `alphafold2-ptm`).
- Parada temprana cuando la estructura predicha converge, reduciendo el coste de cómputo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo "thinking", visión ni audio.

## Casos de uso

- Predicción de estructuras de complejos proteicos: dado un conjunto de cadenas y sus MSAs emparejados, el modelo genera coordenadas atómicas y confianza por residuo, útil para caracterizar interfaces de unión en estudios de biología estructural.
- Análisis de interacciones proteína-proteína en descubrimiento de fármacos: la variante Multimer permite modelar el complejo diana-ligando proteico y priorizar candidatos antes de validación experimental.
- Diseño de binders de novo: la model card enlaza el trabajo de diseño de binders con deep learning (paper de 2023) y la variante `AlphaFold2InitialGuess`, que evalúa estructuras iniciales propuestas por métodos generativos.
- Anotación funcional de genomas: predecir la estructura de proteínas de función desconocida para inferir su rol biológico a partir de la forma.
- Validación de modelos predictivos alternativos: al ser una implementación independiente con licencia AGPL-3.0, sirve como referencia reproducible para comparar con la implementación oficial de DeepMind o con AlphaFold 3.
- Integración en pipelines de investigación reproducibles: el empaquetado en la librería `ofoldx` con clases `AlphaFold2MultimerModel`, `AlphaFold2MultimerProcessor` y `AlphaFold2MultimerPipeline` facilita su incorporación en flujos de trabajo automatizados de biología computacional.
- Evaluación de mutaciones y variantes: comparar estructuras predichas de una proteína wild-type frente a variantes para estimar el impacto estructural de mutaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente estimaciones de coste computacional (FLOPs y MACs) para la variante Monomer pTM: 1.654 GFLOPs y 0,823 GMACs en una entrada sintética pequeña, medidas con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils`. Para la variante Multimer no se proporcionan FLOPs ni MACs. No hay datos de precisión (TM-score, lDDT, RMSD) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con ~93,31 M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 0,37 GB, pero el consumo real depende del tamaño del MSA, la longitud de las cadenas y el número de pasos del tronco (hasta 21 en Multimer), que dominan la memoria.
- GPU recomendadas: no disponible. Por el perfil de AlphaFold 2, se espera que requiera GPUs con suficiente memoria para MSAs grandes (A100, H100 o similares), pero la model card no lo especifica.
- Compatibilidad con GPU de consumo: no disponible. El tamaño del repositorio (0,4 GB) sugiere que los pesos caben en cualquier GPU moderna, pero la memoria de activaciones durante la inferencia con MSAs grandes es el factor limitante.
- Opciones de despliegue: la librería `ofoldx` (clases `AlphaFold2MultimerModel`, `AlphaFold2MultimerProcessor`, `AlphaFold2MultimerPipeline`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La model card indica que Multimer puede detener el tronco antes de los 21 pasos si la estructura converge, lo que reduce el coste, pero no cuantifica tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `oteam/alphafold2-multimer-model-5` | 93,31 M | MSA + secuencia + plantillas | No disponible | AGPL-3.0 | Hugging Face (ofoldx) |
| `oteam/alphafold2` (Monomer) | 93,315 M | MSA + secuencia | No disponible | AGPL-3.0 | Hugging Face (ofoldx) |
| `oteam/alphafold2-ptm` (Monomer pTM) | 93,323 M | MSA + secuencia | No disponible (1.654 GFLOPs, 0,823 GMACs en entrada sintética) | AGPL-3.0 | Hugging Face (ofoldx) |
| AlphaFold 2 oficial (`google-deepmind/alphafold`) | ~93 M (model_1_multimer_v3) | MSA + secuencia + plantillas | Publicado en Nature 2021 y en el paper de Multimer (2021) | Licencia propia de DeepMind (no AGPL) | GitHub oficial de DeepMind |

La comparativa se limita a las variantes del propio proyecto OFoldX y a la implementación oficial de DeepMind, ya que no se dispone de datos de benchmarks de esta implementación concreta. La diferencia principal frente a la versión oficial es la licencia (AGPL-3.0 frente a la licencia de DeepMind) y el empaquetado (librería `ofoldx` frente al repositorio de DeepMind).

## Limitaciones y advertencias

- Implementación no oficial: la model card advierte explícitamente de que el equipo de AlphaFold 2 no escribió esta model card ni validó esta implementación; el proyecto OFoldX asume la responsabilidad.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en productos o servicios en red puede requerir la publicación del código fuente derivado. Es una restricción relevante para uso comercial.
- Sin benchmarks publicados: no hay evidencia en la información disponible de que esta implementación reproduzca la precisión de la versión oficial; debe validarse antes de usarla en producción científica.
- Riesgo de alucinación estructural: como todo predictor de estructuras, puede generar conformaciones plausibles pero incorrectas, especialmente en regiones intrínsecamente desordenadas o con poca cobertura de MSA; la confianza (pLDDT, PAE) debe interpretarse con cautela.
- Dependencia de MSAs de calidad: el rendimiento depende críticamente de la profundidad y calidad de los alineamientos múltiples y de las plantillas disponibles; secuencias huérfanas o con pocos homólogos degradan la predicción.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje; no debe emplearse para tareas de generación de texto, código o razonamiento.
- Uso muy limitado en el Hub (28 descargas, 0 likes): escasa validación comunitaria y soporte.
- La información sobre cuantización, hardware y latencia no está disponible, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/alphafold2-multimer-model-5
- Variante Monomer: https://huggingface.co/oteam/alphafold2
- Variante Monomer pTM: https://huggingface.co/oteam/alphafold2-ptm
- Variante Multimer: https://huggingface.co/oteam/alphafold2-multimer
- Código OFoldX (AlphaFold 2): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Repositorio oficial de AlphaFold 2: https://github.com/google-deepmind/alphafold
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper de diseño de binders (initial guess): https://doi.org/10.1038/s41467-023-38328-5
