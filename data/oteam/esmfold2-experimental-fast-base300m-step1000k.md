# oteam/esmfold2-experimental-fast-base300m-step1000k

## Resumen

ESMFold2 es una implementación no oficial, publicada por el equipo OFoldX (usuario `oteam`), del modelo de predicción de estructura de proteínas descrito en el artículo "Language Modeling Materializes a World Model of Protein Biology" de Salvatore Candido et al. (Biohub). El modelo combina un codificador de lenguaje de proteínas congelado (ESMC-6B) con un tronco de plegamiento recurrente y una cabeza de difusión que genera coordenadas atómicas, produciendo estructuras de proteínas all-atom a partir de secuencia (y, en variantes completas, de evidencia MSA).

El checkpoint aquí descrito es la variante "Experimental Fast" en su paso 1000k: 24 bloques de plegamiento, sin condicionamiento MSA, pensada para optimización de secuencias de binders mediante inversión diferenciable. El repositorio declara 504.189.575 parámetros reales en safetensors, aunque la model card del autor indica 6531.003 M (6,53B) contando el codificador ESMC-6B congelado, que se descarga aparte desde `multimolecule/esmc-6b`.

Es relevante porque traslada a un formato abierto (licencia AGPL-3.0, pesos safetensors, librería `ofoldx`) una arquitectura de plegamiento con cabeza de difusión y diseño de binders por gradientes, un nicho hasta ahora dominado por AlphaFold y RoseTTAFold. No obstante, es un modelo experimental con muy poca tracción (12 descargas, 0 likes) y sin benchmarks publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ESMC-conditioned recurrent all-atom folding model con cabeza de difusión para generación de coordenadas |
| Parámetros totales | 504.189.575 (safetensors del repo); 6531.003 M según la model card incluyendo el encoder ESMC-6B congelado |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (24 bloques de plegamiento, 4 trunk passes, 14 sampling steps) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ESMFold2 es un modelo híbrido: un codificador de lenguaje de proteínas congelado (ESMC-6B, checkpoint `multimolecule/esmc-6b`) aporta representaciones de secuencia a un tronco de plegamiento recurrente de 24 bloques (en esta variante Fast; 48 en la completa). Sobre ese tronco, una cabeza de difusión genera coordenadas atómicas, mientras que cabezas de distograma y de confianza puntúan la predicción. La variante "Experimental Fast" expone inversión diferenciable para el diseño de secuencias de binders, y las variantes experimentales completas admiten evidencia MSA.

El entrenamiento, según Biohub, usa datos del Protein Data Bank (PDB) y AlphaFold DB (AFDB) con corte en septiembre de 2021, y se organiza en tres etapas con contexto creciente; la etapa final congela las capas principales de plegamiento y entrena solo las cabezas de difusión y confianza. Los objetivos son difusión, distograma y confianza para predicción all-atom. ESMC se preentrenó por separado. No se detalla el número de tokens ni la composición exacta del dataset en la información disponible.

## Capacidades

- Predicción de estructura de proteínas all-atom a partir de secuencia (y de estructura de entrada en el pipeline `fold`).
- Generación de coordenadas atómicas mediante cabeza de difusión con 14 pasos de muestreo.
- Puntuación de confianza de las predicciones (cabezas de distograma y confianza).
- Diseño de secuencias de binders mediante optimización por gradientes (pipeline `design`), con ranking de candidatos por predicciones de plegamiento.
- Detección automática de anticuerpos y scoring de CDR mediante ANARCI y `hmmscan` (requiere HMMER en el PATH).
- Condicionamiento por MSA: no en esta variante Fast (sí en las variantes completas).
- Capacidades lingüísticas, tool calling, agentes o multilingüismo: no aplicables (modelo biológico).

## Casos de uso

- Predicción de estructura de proteínas de novo: dado un FASTA o un CIF de entrada, el pipeline `fold` devuelve estructuras predichas con sus valores de confianza, útil para cribar secuencias candidatas antes de validación experimental.
- Diseño de binders proteicos: el pipeline `design` optimiza secuencias de binder (por ejemplo, 80 residuos) mediante gradientes y las clasifica según predicciones de plegamiento, adecuado para campañas de diseño computacional de anticuerpos o péptidos de unión.
- Ingeniería de anticuerpos: la detección automática de anticuerpos y el scoring de CDR vía ANARCI permiten evaluar regiones determinantes de complementariedad en candidatos terapéuticos.
- Filtrado en pipelines de protein design: integrar el modelo como crítico de plegamiento para descartar secuencias mal plegadas antes de síntesis, aprovechando la cabeza de confianza.
- Análisis estructural comparativo: generar estructuras de referencia para variantes de una proteína y comparar distogramas y confianzas entre mutantes.
- Prototipado de investigación en plegamiento: al ser una implementación abierta en `ofoldx`, sirve para estudiar el comportamiento de troncos recurrentes con cabezas de difusión y experimentar con la inversión diferenciable.
- Docencia y formación: ejemplos reproducibles de predicción y diseño con pesos abiertos y licencia AGPL-3.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo ocupa 2,0 GB en safetensors, pero el encoder ESMC-6B congelado se descarga aparte y domina el coste de memoria.
- GPU recomendadas: no disponible. Por el tamaño del encoder (6B) se requiere previsiblemente una GPU de datacenter (A100, H100) para inferencia cómoda, pero no hay datos confirmados.
- ¿Cabe en GPU de consumo? No disponible; el encoder de 6B hace improbable su ejecución completa en GPUs de consumo sin cuantización, que no está documentada.
- Opciones de despliegue: librería `ofoldx` (pip install ofoldx); pipelines `fold` y `design`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / MSA | Licencia | Disponibilidad |
|---|---|---|---|---|
| ESMFold2 Experimental Fast (este) | 504 M en safetensors (6,53B con ESMC-6B) | Sin MSA, 24 bloques | AGPL-3.0 | Hugging Face, librería `ofoldx` |
| ESMFold2 (completo) | 6,58B (con ESMC-6B) | MSA opcional, 48 bloques | AGPL-3.0 | Hugging Face (`oteam/esmfold2`) |
| ESMFold2 Fast | 6,53B (con ESMC-6B) | Sin MSA, 24 bloques | AGPL-3.0 | Hugging Face (`oteam/esmfold2-fast`) |
| AlphaFold 2/3 | no disponible | MSA | no disponible | Código y pesos con restricciones |
| RoseTTAFold | no disponible | MSA | no disponible | Repositorio académico |

La comparación con AlphaFold y RoseTTAFold se ofrece solo como referencia de categoría; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card advierte explícitamente de que no fue escrita por el equipo de Biohub y de que puede diferir del modelo original.
- Modelo experimental con muy baja adopción (12 descargas, 0 likes) y sin benchmarks publicados; no hay evidencia de calidad frente a alternativas consolidadas.
- Corte de datos de entrenamiento en septiembre de 2021: no cubre estructuras posteriores del PDB.
- Esta variante Fast no admite condicionamiento MSA, lo que puede degradar la precisión en secuencias con homólogos informativos.
- Riesgo de alucinación estructural: las predicciones de difusión pueden generar geometrías plausibles pero incorrectas; deben validarse con las cabezas de confianza y, cuando sea posible, experimentalmente.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y su distribución en red; revisar compatibilidad antes de uso comercial o en servicios SaaS.
- Dependencias externas: el diseño de binders requiere HMMER (`hmmscan`) en el PATH y el encoder ESMC-6B descargado aparte.
- No disponible información sobre sesgos, limitaciones idiomáticas (no aplica) ni latencias en producción.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/esmfold2-experimental-fast-base300m-step1000k
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante Fast: https://huggingface.co/oteam/esmfold2-fast
- Variante experimental: https://huggingface.co/oteam/esmfold2-experimental
- Encoder ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
- Código (OFoldX): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Repositorio original (Biohub): https://github.com/Biohub/esm
- Paper: https://biohub.ai/papers/esm_protein.pdf
- Librería: https://ofoldx.valtech.ai/
