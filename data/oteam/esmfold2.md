# oteam/esmfold2

## Resumen

ESMFold2 es un modelo de prediccion de estructura de proteinas a nivel atomico desarrollado por el equipo de Biohub (Chan Zuckerberg Initiative), con una implementacion no oficial publicada por el equipo OFoldX bajo el identificador `oteam/esmfold2`. El modelo combina un codificador de lenguaje de proteinas congelado (ESMC-6B) con un tronco de plegamiento recurrente y una cabeza de difusion que genera coordenadas atomicas, acompanado de cabezas de distograma y confianza para puntuar la prediccion. Resuelve el problema del plegamiento de proteinas y el diseno de binders mediante gradientes.

La relevancia actual del modelo radica en su enfoque hibrido: utiliza representaciones de un modelo de lenguaje de proteinas a gran escala como entrada, lo que materializa un "modelo del mundo" de la biologia de proteinas segun el paper asociado. La variante completa dispone de 48 bloques de plegamiento y acepta evidencia de MSA (alineamiento multiple de secuencias), mientras que la variante Fast reduce a 24 bloques y opera con secuencia unica.

El checkpoint publicado en este repositorio contiene 234.713.111 parametros segun los metadatos de safetensors, aunque la model card especifica 6.579 millones de parametros para la variante completa incluyendo el codificador ESMC-6B congelado, que se descarga por separado desde el checkpoint de MultiMolecule. El repositorio ocupa 0,9 GB y la libreria de inferencia es `ofoldx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de plegamiento recurrente condicionado por ESMC con generacion de coordenadas por difusion |
| Parametros totales | 234.713.111 (checkpoint publicado); 6.579 millones incluyendo el codificador ESMC-6B congelado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa contextos crecientes en tres etapas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de proteinas, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria de inferencia | ofoldx |
| Bloques de plegamiento | 48 (variante completa) / 24 (variante Fast) |
| Codificador | ESMC-6B congelado (MultiMolecule) |
| Pasos de muestreo | 14 |
| Pasadas de tronco | 4 |
| Tamano de token / par / atomo | 768 / 256 / 128 |
| Condicionamiento MSA | si (variante completa) / no (variante Fast) |

## Arquitectura y entrenamiento

ESMFold2 emplea un codificador de lenguaje de proteinas congelado (ESMC-6B) que suministra representaciones de secuencia a un tronco de plegamiento recurrente de 48 bloques. Una cabeza de difusion genera las coordenadas atomicas, mientras que cabezas de distograma y de confianza puntuan la prediccion. La variante Fast reduce el tronco a 24 bloques y elimina el condicionamiento por MSA, operando solo con secuencia unica. Las variantes experimentales exponen inversion diferenciable para el diseno de secuencias de binders.

El entrenamiento se realizo sobre datos del Protein Data Bank (PDB) y AlphaFold DB (AFDB), con fecha de corte en septiembre de 2021 para ESMFold2 y ESMFold2-Fast. El procedimiento combina objetivos de difusion, distograma y confianza, y se desarrolla en tres etapas con tamano de contexto creciente; en la etapa final se congelan las capas principales de plegamiento y se entrenan las cabezas de difusion y confianza. ESMC fue preentrenado por separado sobre su propio corpus de secuencias.

## Capacidades

- Prediccion de estructura de proteinas a nivel atomico completo (all-atom).
- Condicionamiento opcional por evidencia de MSA en la variante completa.
- Generacion de multiples muestras de estructura con valores de confianza asociados.
- Puntuacion mediante cabezas de distograma y confianza.
- Diseno de secuencias de binders mediante optimizacion basada en gradientes (variantes experimentales).
- Deteccion automatica de disenos de anticuerpos y puntuacion de CDR mediante ANARCI y HMMER (`hmmscan`).
- Acepta tanto estructuras de entrada en formato CIF como secuencias de proteinas directas.
- No soporta tool calling, agentes, vision ni capacidades multilingues de lenguaje natural.

## Casos de uso

- Prediccion de estructura de proteinas de novo: dado un archivo CIF o una secuencia, el pipeline `fold` devuelve estructuras predichas con sus valores de confianza, util para caracterizar proteinas sin estructura experimental resuelta.
- Anotacion estructural a gran escala: procesar lotes de secuencias del proteoma para generar modelos atomicos y priorizar candidatos en estudios de biologia estructural.
- Diseno de binders terapeuticos: el pipeline `design` de las variantes experimentales optimiza secuencias de union mediante gradientes y las clasifica con predicciones de plegamiento.
- Ingenieria de anticuerpos: la deteccion automatica de disenos de anticuerpos y la puntuacion de CDR permiten evaluar regiones determinantes de complementariedad en candidatos generados.
- Validacion cruzada de estructuras experimentales: comparar la prediccion del modelo con estructuras de PDB o crio-EM para detectar regiones de baja confianza o posibles errores de modelado.
- Filtrado en pipelines de descubrimiento de farmacos: usar las puntuaciones de confianza y distograma como criterio para descartar disenos poco plausibles antes de simulaciones de dinamica molecular.
- Investigacion en plegamiento con evidencia MSA: la variante completa permite estudiar el impacto del alineamiento multiple en la calidad de la prediccion frente a la variante de secuencia unica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint publicado ocupa 0,9 GB, pero el codificador ESMC-6B congelado se descarga aparte y eleva considerablemente los requisitos.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del codificador de 6B se presume necesaria una GPU de datacenter (A100, H100) para la variante completa.
- Cabe en GPU de consumo: no confirmado; la variante Fast podria ser viable en GPUs con suficiente VRAM, pero no se aportan datos.
- Opciones de despliegue: libreria `ofoldx` (pip install ofoldx); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MSA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2 (oteam) | 234,7 M (checkpoint) / 6.579 M con ESMC-6B | no disponible | si (variante completa) | AGPL-3.0 | Hugging Face |
| ESMFold2 Fast (oteam) | 6.533 M con ESMC-6B | no disponible | no | AGPL-3.0 | Hugging Face |
| ESMFold2 Experimental Fast (oteam) | 6.531 M con ESMC-6B | no disponible | no | AGPL-3.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada para establecer una comparativa de rendimiento con AlphaFold u otros predictores.

## Limitaciones y advertencias

- Implementacion no oficial: la model card indica explicitamente que el equipo de Biohub no escribio esta model card y que la implementacion corre a cargo de OFoldX; puede divergir del modelo original.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y puede ser incompatible con despliegues comerciales cerrados; revisar antes de produccion.
- Fecha de corte de entrenamiento en septiembre de 2021: proteinas o variantes descritas con posterioridad pueden no estar bien representadas.
- Dependencia de ESMC-6B: el codificador se descarga por separado y su revision exacta queda registrada en la configuracion; cambios en ese checkpoint pueden afectar a la reproducibilidad.
- El diseno de binders requiere el repositorio experimental completo, incluso con las criticas de escalado desactivadas.
- La deteccion de anticuerpos y la puntuacion de CDR dependen de ANARCI y de `hmmscan` de HMMER en el PATH, lo que anade dependencias externas.
- Riesgo de alucinacion estructural: las predicciones de baja confianza deben validarse experimentalmente; el modelo no sustituye a la determinacion estructural.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni tareas multilingues.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, pero la cobertura del PDB y AFDB condiciona el rendimiento segun familia proteica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/esmfold2
- Variante Fast: https://huggingface.co/oteam/esmfold2-fast
- Variante experimental Fast: https://huggingface.co/oteam/esmfold2-experimental-fast
- Codificador ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
- Codigo de inferencia: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Paper: https://biohub.ai/papers/esm_protein.pdf
- Repositorio oficial: https://github.com/Biohub/esm
- Documentacion de ofoldx: https://ofoldx.valtech.ai/
