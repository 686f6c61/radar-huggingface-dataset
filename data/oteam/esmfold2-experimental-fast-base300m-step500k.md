# oteam/esmfold2-experimental-fast-base300m-step500k

## Resumen

ESMFold2 es un modelo de prediccion de estructura de proteinas "all-atom" desarrollado originalmente por el equipo de Biohub (Chan Zuckerberg Initiative), descrito en el articulo "Language Modeling Materializes a World Model of Protein Biology". El checkpoint aqui documentado, `oteam/esmfold2-experimental-fast-base300m-step500k`, es una implementacion no oficial publicada por el equipo OFoldX, que reempaqueta el modelo para su uso con la libreria `ofoldx`. La arquitectura combina un codificador de lenguaje de proteinas congelado (ESMC-6B) que alimenta un tronco de plegamiento recurrente, una cabeza de difusion que genera coordenadas atomicas y cabezas auxiliares de distograma y confianza.

La variante "experimental fast" emplea 24 bloques de plegamiento (frente a los 48 del modelo completo) y prescinde de la condicion por MSA, trabajando solo con secuencia simple. Esta pensada para la optimizacion de secuencias de binders mediante gradientes, un flujo de diseno inverso en el que se optimizan secuencias para que plieguen de forma complementaria a una diana. El checkpoint corresponde al paso 500k de entrenamiento y, segun los safetensors publicados, contiene 504.189.575 parametros, aunque la model card indica que los recuentos oficiales de la familia incluyen el codificador ESMC-6B congelado (unos 6.500 millones en total).

Es relevante para investigadores en biologia computacional y diseno de proteinas que quieran experimentar con plegamiento y diseno de binders en un entorno Python abierto, aunque se trata de un checkpoint experimental, no validado de forma independiente y con licencia AGPL-3.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de plegamiento recurrente all-atom condicionado por ESMC, con cabeza de difusion para generacion de coordenadas |
| Parametros totales | 504.189.575 (safetensors del checkpoint); la model card reporta 6.531,003 M para la variante Experimental Fast incluyendo el codificador ESMC-6B congelado |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la model card no especifica limite de residuos; el entrenamiento usa contextos crecientes por etapas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de proteinas, no de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Bloques de plegamiento | 24 |
| MSA | no (secuencia simple) |
| Codificador | ESMC-6B congelado (multimolecule/esmc-6b) |
| Single size / Pair size / Atom size / Token size | 384 / 256 / 128 / 768 |
| Trunk passes | 4 |
| Sampling steps | 14 |
| Libreria | ofoldx |
| Tamano del repo | 2,0 GB |

## Arquitectura y entrenamiento

ESMFold2 usa un codificador de lenguaje de proteinas congelado, ESMC-6B, para producir representaciones de secuencia que alimentan un tronco de plegamiento recurrente. Sobre ese tronco, una cabeza de difusion genera las coordenadas atomicas de todos los atomos, mientras que una cabeza de distograma y una cabeza de confianza puntuan la prediccion. La variante "fast" reduce el tronco a 24 bloques y elimina la condicion por MSA, de modo que predice estructura a partir de una unica secuencia. Las variantes experimentales anaden inversion diferenciable para el diseno de secuencias de binders.

Segun la model card, el entrenamiento se realizo sobre datos del Protein Data Bank (PDB) y AlphaFold DB (AFDB), con fecha de corte en septiembre de 2021 para ESMFold2 y ESMFold2-Fast. El procedimiento combina objetivos de difusion, distograma y confianza, y se organiza en tres etapas con contexto creciente; en la etapa final se congelan las capas principales de plegamiento y se entrenan las cabezas de difusion y confianza. ESMC se preentreno por separado y su corpus de secuencias se documenta en su propia model card. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion pormenorizada del dataset.

## Capacidades

- Prediccion de estructura de proteinas all-atom: genera coordenadas de todos los atomos a partir de una secuencia o de una estructura de entrada.
- Plegamiento de secuencia simple: la variante fast no requiere MSA, lo que simplifica el pipeline de inferencia.
- Generacion por difusion con multiples muestras: devuelve estructuras en orden de muestreo junto con sus valores de confianza.
- Puntuacion de confianza y distograma: las cabezas auxiliares permiten evaluar la calidad de cada prediccion.
- Diseno de binders mediante gradientes: las variantes experimentales permiten optimizar secuencias de binder y clasificar candidatos con predicciones de plegamiento.
- Deteccion automatica de anticuerpos y puntuacion de CDR mediante ANARCI y HMMER (`hmmscan`), salvo que se especifique `is_antibody`.
- Acepta tanto estructuras en formato CIF como secuencias de proteinas directamente.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues de lenguaje natural: es un modelo especializado en proteinas.

## Casos de uso

- Prediccion de estructura de proteinas de una sola secuencia: usar `ofoldx.pipeline("fold", model="oteam/esmfold2")` sobre una secuencia o un CIF para obtener estructura y confianza, util cuando no se dispone de MSA.
- Diseno de binders de proteinas: emplear `ofoldx.pipeline("design", ...)` con el modelo experimental para optimizar secuencias de binder mediante gradientes y clasificar candidatos por prediccion de plegamiento.
- Diseno de anticuerpos: el pipeline detecta anticuerpos automaticamente y puntua CDR con ANARCI y HMMER, lo que permite filtrar candidatos en flujos de descubrimiento de anticuerpos.
- Filtrado y priorizacion en pipelines de biologia estructural: generar varias muestras por secuencia y ordenarlas por confianza para seleccionar las mejores conformaciones antes de validacion experimental.
- Investigacion en plegamiento sin MSA: estudiar el rendimiento de modelos de secuencia simple frente a variantes condicionadas por MSA en conjuntos de proteinas de interes.
- Prototipado academico de diseno inverso: experimentar con inversion diferenciable y optimizacion de secuencias en entornos de investigacion, dado que es un checkpoint experimental.
- Generacion de estructuras de partida para docking o simulacion: producir modelos all-atom iniciales que sirvan como entrada a herramientas posteriores de acoplamiento o dinamica molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo pesa 2,0 GB en safetensors, pero la inferencia requiere ademas el codificador ESMC-6B congelado (descargado via cache de Hugging Face), lo que eleva considerablemente el uso de memoria.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del codificador de 6B se espera necesitar GPU de datacenter (A100, H100) o GPUs de consumo con suficiente VRAM, aunque no hay cifras confirmadas.
- Cabe en GPU de consumo: no confirmado; el checkpoint de 504 M por si solo es manejable, pero el codificador de 6B condiciona el requisito total.
- Opciones de despliegue: libreria `ofoldx` (instalable con `pip install ofoldx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | MSA | Bloques | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/esmfold2-experimental-fast-base300m-step500k | 504 M (checkpoint); ~6.531 M con ESMC-6B | no | 24 | AGPL-3.0 | Hugging Face (oteam) |
| oteam/esmfold2-fast | ~6.534 M con ESMC-6B | no | 24 | no disponible en la informacion | Hugging Face (oteam) |
| oteam/esmfold2 | ~6.580 M con ESMC-6B | si | 48 | no disponible en la informacion | Hugging Face (oteam) |
| oteam/esmfold2-experimental | ~6.577 M con ESMC-6B | si | 48 | no disponible en la informacion | Hugging Face (oteam) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros autores.

## Limitaciones y advertencias

- Checkpoint experimental (paso 500k): no es una version validada ni final; los resultados pueden ser inestables.
- Implementacion no oficial: la model card la escribe el equipo OFoldX, no los autores originales de ESMFold2, por lo que puede divergir del modelo de referencia.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden limitar o condicionar el uso comercial y la integracion en productos propietarios.
- Dependencia del codificador ESMC-6B congelado: el checkpoint por si solo no basta para la inferencia; se descarga aparte y su revision exacta queda registrada en la configuracion.
- Sin MSA en la variante fast: la precision puede ser inferior a la de variantes condicionadas por MSA en proteinas dificiles.
- Fecha de corte de entrenamiento en septiembre de 2021: no incorpora estructuras posteriores del PDB.
- Riesgo de alucinacion estructural: como todo modelo generativo, puede producir conformaciones plausibles pero incorrectas; es imprescindible usar las puntuaciones de confianza y validar experimentalmente.
- Requiere dependencias externas para anticuerpos: ANARCI y el ejecutable `hmmscan` de HMMER deben estar en el `PATH`.
- No disponible informacion sobre sesgos, limitaciones de longitud de secuencia ni rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/esmfold2-experimental-fast-base300m-step500k
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante fast: https://huggingface.co/oteam/esmfold2-fast
- Variante experimental: https://huggingface.co/oteam/esmfold2-experimental
- Codificador ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
- Codigo OFoldX (esmfold2): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Documentacion de la libreria ofoldx: https://ofoldx.valtech.ai/
- Paper: https://biohub.ai/papers/esm_protein.pdf
- Repositorio oficial de Biohub: https://github.com/Biohub/esm
