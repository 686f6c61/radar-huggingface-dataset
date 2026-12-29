# oteam/alphafold2-multimer

## Resumen

AlphaFold 2 Multimer es una implementación no oficial del modelo de predicción de estructura de complejos proteicos de DeepMind, publicada por el equipo OFoldX bajo el identificador `oteam/alphafold2-multimer`. El modelo predice coordenadas atómicas, marcos de cadena principal, ángulos de cadena lateral y estimaciones de confianza (pLDDT) para complejos formados por varias cadenas proteicas, partiendo de secuencias de aminoácidos, alineamientos múltiples (MSA) y, opcionalmente, plantillas estructurales. La variante Multimer amplía el modelo original con MSAs emparejados y características relativas entre cadenas.

Con 93,31 millones de parámetros y un formato de pesos en safetensors dentro de un repositorio de 0,4 GB, esta implementación sigue la arquitectura original: 48 bloques de Evoformer, 4 bloques extra de MSA, 8 bloques de módulo estructural y hasta 21 pasadas de tronco con parada temprana cuando la estructura converge. Es relevante para desarrolladores e investigadores que necesitan reproducir o integrar predicción de complejos proteicos en flujos bioinformáticos sin depender del repositorio oficial, siempre teniendo en cuenta que se trata de una implementación de terceros y que la licencia AGPL-3.0 impone obligaciones fuertes sobre el código derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evoformer (48 bloques) + 4 bloques extra de MSA + modulo estructural con invariant point attention (8 bloques) |
| Parametros totales | 93.310.091 (~93,31 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; depende del tamano del MSA y de las cadenas de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Biblioteca | ofoldx |
| Pipeline | other |
| Tamano del repositorio | 0,4 GB |
| Dimensiones MSA / Pair / Single | 256 / 128 / 384 |
| Pasadas de tronco | hasta 21 (con parada temprana por convergencia) |
| Descargas / likes | 31 / 0 |

## Arquitectura y entrenamiento

La arquitectura reproduce la AlphaFold 2 descrita en Jumper et al. (2021): un tronco Evoformer de 48 bloques que actualiza conjuntamente las representaciones de MSA y de pares de residuos, cuatro bloques adicionales de MSA en la variante Multimer y un módulo estructural de 8 bloques basado en invariant point attention que produce marcos de cadena principal, ángulos de cadena lateral, coordenadas atómicas y puntuaciones de confianza. En la variante Multimer se añaden MSAs emparejados entre cadenas y características relativas entre cadenas, junto con hasta 21 pasadas de tronco (frente a 4 en las variantes monómero) que pueden detenerse antes si la estructura predicha converge.

Los detalles concretos del entrenamiento (número de tokens o estructuras de entrenamiento, composición del conjunto de datos, uso de RLHF o DPO) no se documentan en la información disponible para esta implementación. La model card menciona una pérdida de entrenamiento con MSA enmascarada (`AlphaFold2MaskedMsaLoss`), pero no cuantifica el procedimiento completo. Los enlaces a los artículos de referencia tratan el entrenamiento del modelo original de DeepMind, no necesariamente el de esta implementación de OFoldX.

## Capacidades

- Predicción de estructura de complejos proteicos multicadena a partir de secuencias y MSAs emparejados.
- Estimación de confianza pLDDT por residuo y, según la variante de la familia, PAE y pTM (esta descripción corresponde a Multimer; PAE y pTM se asocian explícitamente a `alphafold2-ptm`).
- Predicción de ángulos de cadena lateral y coordenadas atómicas además de la cadena principal.
- Uso opcional de plantillas estructurales como entrada adicional.
- Parada temprana por convergencia estructural durante las pasadas de tronco.
- Variante de evaluación con conjetura inicial (`AlphaFold2InitialGuessModel`), orientada a diseño de binders.
- No tiene capacidades de generación de texto, razonamiento lingüístico, código, matemáticas generales, visión, audio, tool calling ni conversación.

## Casos de uso

- Predicción de interfaces proteína-proteína: dado un par de secuencias y realizar el MSA emparejado, el modelo devuelve coordenadas del complejo y puntuaciones de confianza para filtrar candidatos en cribados de interacción.
- Diseño de binders de novo: usando la variante de conjetura inicial y las métricas de confianza, se evalúa si una secuencia candidata adopta la conformación de unión buscada antes de pasar a validación experimental.
- Anotación funcional en pipelines genómicos: integrar la predicción de complejos en un flujo de anotación para asignar potenciales interacciones a proteínas sin estructura experimental.
- Validación in silico de mutaciones: comparar estructuras predichas de variantes puntuales en un complejo para priorizar mutaciones que estabilicen o rompan la interfaz.
- Priorización en drug discovery de proteínas: generar modelos estructurales de dianas multímero para seleccionar las más aptas para cribado computacional o docking.
- Análisis estructural a escala: procesar lotes de complejos con parada temprana para ahorrar cómputo en candidatos que convergen rápido.
- Docencia y análisis metodológico: reproducir la arquitectura con fines de estudio de técnicas Evoformer e invariant point attention en bioinformática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente reporta estimaciones de FLOPs y MACs para el ejemplo sintético pequeño: 1,654 G FLOPs y 0,823 G MACs para la variante Monomer pTM. Para la variante Multimer no figuran FLOPs ni MACs en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con ~93,3 M de parámetros y pesos en safetensors (repositorio de 0,4 GB), el peso crudo de los parámetros es pequeño, pero el coste dominante suele ser el MSA, las representaciones de pares y las múltiples pasadas de tronco (hasta 21), no el número de parámetros.
- GPU recomendadas: no disponible. La model card no especifica requisitos mínimos ni recomendados.
- Cabe en GPU de consumo: no disponible en la información proporcionada; la determinación depende del tamaño del complejo y del MSA.
- Opciones de despliegue: el modelo usa la biblioteca `ofoldx`, con `AlphaFold2MultimerModel`, `AlphaFold2MultimerProcessor` y `AlphaFold2MultimerPipeline`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El modelo admite parada temprana cuando la estructura converge, lo que puede reducir el número de pasadas de tronco (hasta 21).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/alphafold2-multimer | 93,31 M | MSA + plantillas opcionales; hasta 21 pasadas de tronco | Complejos proteicos multicadena | AGPL-3.0 | Hugging Face (31 descargas) |
| oteam/alphafold2 | 93,315 M | MSA + plantillas opcionales; 4 pasadas | Monómeros con pLDDT | AGPL-3.0 (según familia) | Hugging Face |
| oteam/alphafold2-ptm | 93,323 M | MSA + plantillas opcionales; 4 pasadas | Monómeros con PAE y pTM | AGPL-3.0 (según familia) | Hugging Face |
| google-deepmind/alphafold | no disponible | MSA + plantillas | Monómeros y complejos | Repositorio oficial descrito en la model card | GitHub |

No se dispone en la información proporcionada de comparativas frente a otras implementaciones de predicción de estructura proteica distintas de la familia de este repositorio.

## Limitaciones y advertencias

- Implementación no oficial: la model card declara explícitamente que el equipo original de AlphaFold 2 no escribió esta tarjeta ni avala necesariamente este modelo; la implementación oficial está en `google-deepmind/alphafold`.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte, por lo que el uso comercial o la integración en servicios requiere revisar el cumplimiento de los términos de la licencia.
- Riesgo de alucinación estructural: como todo predictor de estructura, puede producir conformaciones plausibles pero incorrectas; la confianza pLDDT no debe interpretarse como validación experimental.
- Limitación intrínseca de contexto: el modelo no es un modelo de lenguaje; no soporta texto, así que el tamaño de entrada se limita al número de residuos del complejo y del MSA, cuyo máximo no se especifica.
- Sin datos sobre sesgos, idiomas ni datos de entrenamiento: la model card no documenta composición del dataset ni evaluación de sesgos.
- Rendimiento condicionado por pasadas de tronco: hasta 21 pasadas con parada temprana; una convergencia más lenta implica mayor coste computacional y no se documentan tiempos.
- No consta evaluación comparativa independiente de esta implementación frente a la oficial.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/alphafold2-multimer
- Variante monómero: https://huggingface.co/oteam/alphafold2
- Variante monómero con PAE y pTM: https://huggingface.co/oteam/alphafold2-ptm
- Código: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/alphafold2
- Repositorio oficial AlphaFold 2: https://github.com/google-deepmind/alphafold
- Paper AlphaFold 2: https://doi.org/10.1038/s41586-021-03819-2
- Paper AlphaFold-Multimer: https://doi.org/10.1101/2021.10.04.463034
- Paper de conjetura inicial: https://doi.org/10.1038/s41467-023-38328-5
