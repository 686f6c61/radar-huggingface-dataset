# oteam/esmfold2-experimental-fast-base300m-step250k

## Resumen

ESMFold2 es un modelo de prediccion de estructura de proteinas de todos los atomos desarrollado originalmente por el equipo de Biohub (Chan Zuckerberg Initiative), con Salvatore Candido y Alexander Rives entre los autores principales. Esta ficha concreta, `oteam/esmfold2-experimental-fast-base300m-step250k`, es una implementacion no oficial publicada por el equipo OFoldX, entrenada como variante experimental "fast" orientada a la optimizacion de secuencias de binders proteicos mediante gradientes. El modelo combina un codificador de lenguaje de proteinas congelado (ESMC-6B) con un tronco de plegamiento recurrente de 24 bloques y una cabeza de difusion que genera coordenadas atomicas.

La arquitectura sigue el paradigma de los modelos de plegamiento modernos: representaciones de secuencia proporcionadas por ESMC, un trunk recurrente que refina representaciones de pares y simples, y una cabeza de difusion que muestrea coordenadas 3D. A diferencia de la variante completa, esta version "fast" no acepta evidencia de MSA (alineamiento multiple de secuencias), lo que la hace mas rapida pero potencialmente menos precisa en secuencias sin homologos cercanos.

El interes de este checkpoint reside en su caracter experimental: expone inversion diferenciable para el diseno de secuencias de binders, lo que permite optimizar secuencias mediante gradientes y clasificar candidatos con las propias predicciones de plegamiento. El repositorio pesa 2,0 GB y contiene 504.189.575 parametros segun los pesos en safetensors, aunque la model card declara 6.531 millones de parametros incluyendo el encoder ESMC-6B congelado, que se descarga por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de plegamiento de proteinas condicionado por ESMC con trunk recurrente y cabeza de difusion para coordenadas atomicas |
| Parametros totales | 504.189.575 (pesos del repositorio, safetensors); 6.531 M incluyendo el encoder ESMC-6B congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud de secuencia proteica; no se especifica limite) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de proteinas, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ESMFold2 emplea un encoder de lenguaje de proteinas congelado, ESMC-6B (checkpoint MultiMolecule ESMC-6B), que proporciona representaciones de secuencia a un trunk de plegamiento recurrente. En esta variante "fast" el trunk consta de 24 bloques de plegamiento, con tamanos de single 384, pair 256, atom 128 y token 768, cuatro pasadas de trunk y 14 pasos de muestreo en la cabeza de difusion. La cabeza de difusion genera coordenadas atomicas, mientras que las cabezas de distograma y de confianza puntuan la prediccion. Esta variante no acepta evidencia de MSA.

El entrenamiento se realizo sobre datos del Protein Data Bank (PDB) y AlphaFold DB (AFDB), con fecha de corte en septiembre de 2021 para ESMFold2 y ESMFold2-Fast. El procedimiento combina objetivos de difusion, distograma y confianza, en tres etapas con contexto creciente; la etapa final congela las capas principales de plegamiento y entrena las cabezas de difusion y confianza. ESMC se preentreno por separado. La variante experimental anade inversion diferenciable para la optimizacion de secuencias de binders.

## Capacidades

- Prediccion de estructura de proteinas de todos los atomos a partir de secuencia o estructura de entrada.
- Generacion de coordenadas atomicas mediante muestreo por difusion (14 pasos) con multiples muestras ordenadas.
- Puntuacion de confianza de las predicciones mediante cabezas de distograma y confianza.
- Diseno de binders proteicos: optimizacion de secuencias mediante gradientes e inversion diferenciable.
- Clasificacion y ranking de candidatos de binder usando las predicciones de plegamiento como critica.
- Deteccion automatica de disenos de anticuerpos y puntuacion de CDR mediante ANARCI (requiere `hmmscan` de HMMER en el PATH).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo especializado en biologia estructural.

## Casos de uso

- Prediccion de estructura de proteinas en pipelines de biologia estructural: dado un fichero CIF o una secuencia, el pipeline `fold` devuelve estructuras predichas con valores de confianza, util para priorizar candidatos antes de cristalografia o crio-EM.
- Diseno computacional de binders: el pipeline `design` optimiza secuencias de binder con gradientes y las clasifica con predicciones de plegamiento, adecuado para campanas de descubrimiento de anticuerpos o peptidos de union.
- Ingenieria de anticuerpos: la deteccion automatica de anticuerpos y la puntuacion de CDR con ANARCI permiten evaluar disenos de regiones determinantes de complementariedad de forma programatica.
- Filtrado previo en cribados masivos: la variante fast, al prescindir de MSA, reduce el coste computacional y sirve para descartar rapidamente secuencias poco prometedoras antes de pasar a la variante completa con MSA.
- Analisis de variantes y mutaciones: comparar estructuras predichas de una proteina wild-type frente a mutantes para estimar el impacto estructural de cambios de secuencia.
- Generacion de datos sinteticos para entrenamiento: las estructuras y confianzas generadas pueden alimentar modelos posteriores o servir como referencia en estudios de plegamiento.
- Investigacion en diseno proteico: la inversion diferenciable permite estudiar la relacion secuencia-estructura y experimentar con objetivos de optimizacion personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2,0 GB en safetensors y requiere ademas descargar el encoder ESMC-6B congelado, lo que incrementa notablemente el consumo de memoria.
- GPU recomendadas: no especificadas por el autor; por el tamano del encoder ESMC-6B (6B parametros congelados) se recomienda GPU de datacenter con memoria amplia (A100, H100) para ejecucion comoda.
- Cabe en GPU consumer: no confirmado; la combinacion de pesos del repositorio mas ESMC-6B hace poco probable su ajuste en GPUs consumer de gama media.
- Opciones de despliegue: libreria `ofoldx` (pip install ofoldx); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | MSA | Bloques de plegamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2 Experimental Fast (esta ficha) | 504 M en repo; 6.531 M con ESMC-6B | No | 24 | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 Fast | 6.533,862 M con ESMC-6B | No | 24 | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 (completo) | 6.579,881 M con ESMC-6B | Si | 48 | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 Experimental | 6.577,468 M con ESMC-6B | Si | 48 | AGPL-3.0 | Hugging Face (oteam) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento predictivo frente a AlphaFold2, AlphaFold3 u otros modelos de plegamiento.

## Limitaciones y advertencias

- Implementacion no oficial: la model card la declara explicitamente como no escrita por el equipo de Biohub; puede divergir del modelo original.
- Modelo experimental: orientado a optimizacion de binders; no debe asumirse estabilidad ni precision equivalentes a la variante completa.
- Sin MSA: al no aceptar evidencia de alineamiento multiple, la precision puede degradarse en proteinas con pocos homologos conocidos.
- Corte de datos en septiembre de 2021: no incorpora estructuras ni secuencias posteriores a esa fecha.
- Dependencia de ANARCI y HMMER (`hmmscan` en PATH) para deteccion de anticuerpos y puntuacion de CDR.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribucion de servicios derivados; revisar antes de integrar en produccion.
- Riesgo de predicciones estructurales erroneas en regiones desordenadas o de baja confianza; conviene filtrar por los valores de confianza devueltos.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni agentes.
- Descargas muy bajas (12) y sin likes: ecosistema de validacion limitado, lo que reduce la evidencia empirica disponible sobre su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/esmfold2-experimental-fast-base300m-step250k
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante fast: https://huggingface.co/oteam/esmfold2-fast
- Variante experimental: https://huggingface.co/oteam/esmfold2-experimental
- Codigo: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Paper: https://biohub.ai/papers/esm_protein.pdf
- Repositorio original: https://github.com/Biohub/esm
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Checkpoint ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
