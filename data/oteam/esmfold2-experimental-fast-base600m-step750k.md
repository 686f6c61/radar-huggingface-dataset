# oteam/esmfold2-experimental-fast-base600m-step750k

## Resumen

ESMFold2 es un modelo de prediccion de estructura de proteinas a nivel atomico desarrollado por Biohub (antiguo Chan Zuckerberg Biohub), en este caso redistribuido por el equipo OFoldX bajo una implementacion no oficial. El modelo combina un codificador de lenguaje de proteinas congelado (ESMC-6B) con un tronco de plegamiento recurrente y una cabeza de difusion que genera coordenadas atomicas, acompanado de cabezas de distograma y confianza que puntuan la prediccion. Esta variante concreta, `esmfold2-experimental-fast`, es el checkpoint experimental de la version rapida (24 bloques, sin MSA) empleado para la optimizacion de secuencias de binders proteicos mediante gradientes.

El modelo resuelve el problema de la prediccion de estructura proteica y el diseno de binders, un area de gran interes en biologia computacional y descubrimiento de farmacos. Frente a la version completa de 48 bloques con condicionamiento por MSA, esta variante prioriza velocidad y permite la inversion diferenciable para el diseno de secuencias. Su relevancia actual radica en que expone el pipeline completo de plegamiento y diseno en la libreria `ofoldx`, facilitando su uso en flujos de trabajo de investigacion.

La arquitectura es un modelo hibrido: un transformer de lenguaje de proteinas (ESMC-6B, congelado) alimenta un tronco de plegamiento recurrente que realiza 4 pasadas, y una cabeza de difusion con 14 pasos de muestreo genera las coordenadas. El checkpoint cuenta con 746 millones de parametros reportados en safetensors (el conteo de la model card, 6.531 millones, incluye el codificador ESMC-6B congelado). No se especifica una longitud de contexto en tokens de texto al tratarse de un modelo biologico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ESMC-6B congelado + tronco de plegamiento recurrente + cabeza de difusion |
| Parametros totales | 746.268.557 (safetensors); 6.531 M incluyendo ESMC-6B congelado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia proteica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ESMFold2 emplea un codificador de lenguaje de proteinas ESMC-6B congelado que suministra representaciones de secuencia a un tronco de plegamiento recurrente. Este tronco realiza 4 pasadas (trunk passes) con tamanos de single 384, pair 256, atom 128 y token 768. Una cabeza de difusion genera las coordenadas atomicas mediante 14 pasos de muestreo, mientras que las cabezas de distograma y confianza puntuan la prediccion. Esta variante "fast" usa 24 bloques de plegamiento y no acepta evidencia de MSA, a diferencia de la version completa de 48 bloques.

El entrenamiento se realizo sobre datos del Protein Data Bank (PDB) y AlphaFold DB (AFDB), con un corte temporal de septiembre de 2021 para ESMFold2 y ESMFold2-Fast. El proceso combina objetivos de difusion, distograma y confianza, y se divide en tres etapas con tamanos de contexto crecientes; la etapa final congela las capas principales de plegamiento y entrena las cabezas de difusion y confianza. ESMC se preentreno por separado. Las variantes experimentales exponen inversion diferenciable para el diseno de secuencias de binders.

## Capacidades

- Prediccion de estructura proteica a nivel atomico (all-atom) a partir de secuencia o estructura de entrada.
- Generacion de coordenadas atomicas mediante muestreo por difusion (14 pasos).
- Puntuacion de confianza de la prediccion mediante cabezas dedicadas.
- Diseno de binders proteicos mediante optimizacion de secuencias con gradientes (variante experimental).
- Deteccion automatica de disenos de anticuerpos y puntuacion de CDR (requiere ANARCI y HMMER `hmmscan`).
- Aceptacion directa de secuencias proteicas ademas de estructuras en formato CIF.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues al no ser un modelo linguistico.

## Casos de uso

- Prediccion de estructura de proteinas individuales: el pipeline `fold` toma una secuencia o estructura CIF y devuelve estructuras predichas con sus valores de confianza, util para caracterizar proteinas sin estructura experimental resuelta.
- Diseno de binders terapeuticos: la variante experimental optimiza secuencias de binder mediante gradientes y clasifica candidatos con predicciones de plegamiento, adecuada para descubrimiento de anticuerpos y moleculas de union.
- Cribado de variantes de secuencia: dado el bajo coste de la version fast (24 bloques, sin MSA), permite evaluar rapidamente el impacto estructural de mutaciones en lotes.
- Analisis de anticuerpos: la deteccion automatica y la puntuacion de CDR permiten evaluar disenos de regiones determinantes de complementariedad en flujos de ingenieria de anticuerpos.
- Generacion de estructuras de partida para docking o simulacion: las coordenadas atomicas predichas sirven como entrada para estudios posteriores de dinamica molecular o acoplamiento.
- Investigacion en plegamiento proteico: el modelo permite reproducir y comparar predicciones con estructuras experimentales del PDB para validar metodologias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 3.0 GB y el checkpoint reporta 746 M parametros en safetensors, aunque el pipeline descarga ademas el codificador ESMC-6B congelado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el codificador ESMC-6B congelado anadido incrementa notablemente los requisitos.
- Opciones de despliegue: libreria `ofoldx` (pip install ofoldx) con pipelines `fold` y `design`; no se documentan otros backends como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | MSA | Bloques de plegamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esmfold2-experimental-fast (este) | 746 M (safetensors) / 6.531 M con ESMC | no | 24 | AGPL-3.0 | Hugging Face (oteam) |
| esmfold2-fast | 6.533 M con ESMC | no | 24 | AGPL-3.0 | Hugging Face (oteam) |
| esmfold2 | 6.579 M con ESMC | si | 48 | AGPL-3.0 | Hugging Face (oteam) |
| esmfold2-experimental | 6.577 M con ESMC | si | 48 | AGPL-3.0 | Hugging Face (oteam) |

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que se trata de una implementacion no oficial del paper de Biohub y que el equipo original no redacto esta ficha.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden condicionar el uso comercial y la distribucion de obras derivadas; conviene revisar su compatibilidad con el producto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion estructural: las predicciones son probabilisticas y pueden producir coordenadas poco realistas en regiones de baja confianza; deben validarse con las cabezas de confianza.
- Limitaciones de contexto: la variante fast no acepta evidencia de MSA, lo que puede reducir la precision frente a la version completa en secuencias dificiles.
- Dependencias externas: el diseno de anticuerpos requiere ANARCI y el ejecutable `hmmscan` de HMMER en el PATH.
- Corte de datos de entrenamiento en septiembre de 2021: estructuras posteriores no estan representadas.
- Uso en produccion: al ser un checkpoint experimental, su estabilidad y soporte no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/esmfold2-experimental-fast-base600m-step750k
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante fast: https://huggingface.co/oteam/esmfold2-fast
- Variante experimental: https://huggingface.co/oteam/esmfold2-experimental
- Codigo OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Paper: https://biohub.ai/papers/esm_protein.pdf
- Repositorio oficial: https://github.com/Biohub/esm
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Checkpoint ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
