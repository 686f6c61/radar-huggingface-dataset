# oteam/esmfold2-experimental-fast-base300m-step1500k

## Resumen

ESMFold2 es un modelo de prediccion de estructura de proteinas a nivel atomico desarrollado por Biohub (Chan Zuckerberg Initiative) y reimplementado de forma no oficial por el equipo OFoldX bajo el identificador `oteam/esmfold2-experimental-fast-base300m-step1500k`. Combina un codificador de lenguaje de proteinas congelado (ESMC-6B) con un tronco de plegamiento recurrente de 24 bloques y una cabeza de difusion que genera coordenadas atomicas, ademas de cabezas de distograma y confianza para puntuar la prediccion. La variante "experimental-fast" anade inversion diferenciable para el diseno de secuencias de binders proteicos mediante gradientes.

El modelo resuelve el problema de predecir la estructura tridimensional completa de una proteina a partir de su secuencia (y opcionalmente evidencia de MSA), y en su variante experimental permite optimizar secuencias de binders que se plieguen de forma complementaria a una diana. Es relevante porque expone una arquitectura de plegamiento con generacion difusiva de coordenadas y un flujo de diseno de binders diferenciable, algo poco comun en modelos abiertos de esta categoria.

Los metadatos del Hub indican 504.189.575 parametros en el fichero de pesos y un tamano de repositorio de 2,0 GB, con licencia AGPL-3.0. No es un modelo de lenguaje general: su pipeline es `other` y esta especializado exclusivamente en biologia estructural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de plegamiento recurrente condicionado por ESMC con cabeza de difusion para coordenadas atomicas; 24 bloques de plegamiento, sin MSA |
| Parametros totales | 504.189.575 (metadatos del Hub); la model card indica 6.531,003 M para la variante Experimental Fast incluyendo el codificador ESMC-6B congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de biologia estructural, no de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Otros hiperparametros declarados en la model card para la variante Experimental Fast: Single Size 384, Pair Size 256, Atom Size 128, Token Size 768, Trunk Passes 4, Sampling Steps 14, ESMC 6B, MSA no.

## Arquitectura y entrenamiento

ESMFold2 utiliza un codificador de lenguaje de proteinas congelado (ESMC-6B, checkpoint `multimolecule/esmc-6b`) que aporta representaciones de secuencia a un tronco de plegamiento recurrente. Sobre ese tronco, una cabeza de difusion genera las coordenadas atomicas y cabezas auxiliares de distograma y confianza puntuan la prediccion. La variante "fast" emplea 24 bloques de plegamiento y no acepta condicionamiento por MSA, mientras que la variante completa usa 48 bloques y MSA opcional. Las variantes experimentales exponen inversion diferenciable para el diseno de secuencias de binders.

El entrenamiento se realiza con objetivos de difusion, distograma y confianza para prediccion de estructura a nivel atomico, en tres etapas con contexto creciente; la etapa final congela las capas principales de plegamiento y entrena las cabezas de difusion y confianza. Biohub reporta entrenamiento sobre datos del Protein Data Bank (PDB) y AlphaFold DB (AFDB) con fecha de corte en septiembre de 2021 para ESMFold2 y ESMFold2-Fast. ESMC se preentreno por separado. No se dispone de datos sobre numero de tokens, composicion exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Prediccion de estructura de proteinas a nivel atomico a partir de secuencia (y MSA en las variantes que lo soportan).
- Generacion de coordenadas atomicas mediante muestreo difusivo (14 pasos de muestreo, 4 pasos de tronco).
- Salida de valores de confianza asociados a cada estructura predicha.
- Puntuacion mediante cabeza de distograma.
- Diseno de secuencias de binders proteicos mediante optimizacion por gradientes (variante experimental).
- Deteccion automatica de disenos de anticuerpos y puntuacion de CDR mediante ANARCI, requiriendo el ejecutable `hmmscan` de HMMER en el `PATH`.
- No soporta generacion de texto, codigo, matematicas, vision ni tool calling: es un modelo especifico de biologia estructural.

## Casos de uso

- Prediccion de estructura de proteinas en pipelines de investigacion: el modelo genera estructuras atomicas con valores de confianza a partir de una secuencia o fichero CIF, util para anotar proteinas sin estructura experimental resuelta.
- Cribado estructural de variantes: al aceptar secuencias directamente, permite evaluar rapidamente el impacto de mutaciones comparando las estructuras predichas y sus puntuaciones de confianza.
- Diseno de binders proteicos: la variante experimental optimiza secuencias de binder mediante gradientes y clasifica candidatos con predicciones de plegamiento, un flujo aplicable a diseno de proteinas de union a dianas terapeuticas.
- Diseno de anticuerpos: la deteccion automatica de anticuerpos y la puntuacion de CDR con ANARCI permiten integrar el modelo en flujos de ingenieria de anticuerpos.
- Analisis de complejos y superficies de union: la prediccion a nivel atomico con distograma facilita estudiar contactos y geometria de interfaces.
- Generacion de conjuntos de estructuras candidatas: el muestreo difusivo con semilla configurable devuelve estructuras en orden de muestreo, util para analisis de incertidumbre conformacional.
- Integracion en plataformas de biologia computacional: la libreria `ofoldx` expone pipelines `fold` y `design` invocables desde Python, lo que permite orquestar predicciones y disenos por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 2,0 GB en disco y los pesos declarados son 504.189.575 parametros; a 16 bits serian aproximadamente 1 GB de pesos, pero el codificador ESMC-6B congelado se descarga aparte y anade requisitos no cuantificados aqui.
- GPU recomendadas: no disponible. Por el tamano del codificador ESMC-6B (6B parametros) se requiere una GPU con memoria suficiente para cargarlo, pero no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: la unica via documentada es la libreria `ofoldx` (`pip install ofoldx`), con pipelines `ofoldx.pipeline("fold", ...)` y `ofoldx.pipeline("design", ...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / MSA | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2 Experimental Fast (este) | 504 M en pesos; 6.531 M con ESMC-6B | Sin MSA | Plegamiento atomico + diseno de binders | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 Fast | 6.533,862 M con ESMC-6B | Sin MSA | Plegamiento atomico | AGPL-3.0 (segun variante del repo) | Hugging Face (oteam) |
| ESMFold2 | 6.579,881 M con ESMC-6B | Con MSA | Plegamiento atomico | AGPL-3.0 (segun variante del repo) | Hugging Face (oteam) |
| ESMFold2 Experimental | 6.577,468 M con ESMC-6B | Con MSA | Plegamiento atomico + diseno de binders | AGPL-3.0 (segun variante del repo) | Hugging Face (oteam) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros predictores de estructura en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte explicitamente de que el equipo de Biohub no escribio esta ficha y de que se trata de una implementacion no oficial de ESMFold2; el repositorio oficial es Biohub/esm.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte, lo que puede condicionar el uso comercial y la distribucion de software derivado; revisar antes de integrar en productos propietarios.
- Fecha de corte de datos: el entrenamiento usa PDB y AFDB con corte en septiembre de 2021, por lo que estructuras y secuencias posteriores no estan cubiertas.
- Sin MSA en la variante fast: la ausencia de condicionamiento por MSA puede reducir la precision en proteinas con senal evolutiva relevante, aunque no se aportan datos cuantitativos.
- Dependencias externas: el flujo de diseno de anticuerpos requiere ANARCI y el ejecutable `hmmscan` de HMMER en el `PATH`; el pipeline de diseno exige el repositorio experimental completo incluso con los criticos de escalado desactivados.
- Riesgo de alucinacion estructural: como todo predictor, puede generar estructuras plausibles pero incorrectas; la model card recomienda usar los valores de confianza asociados, pero no se documentan umbrales ni calibracion.
- Sesgos conocidos: no disponible.
- Restricciones de contexto o idioma: no aplica (modelo de biologia estructural); no se documentan limites de longitud de secuencia.
- Caveat de produccion: el modelo se distribuye como variante "experimental" y "step1500k", lo que sugiere un checkpoint intermedio de entrenamiento; no hay garantia de estabilidad ni de calidad final.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/esmfold2-experimental-fast-base300m-step1500k
- Codigo OFoldX (modelo esmfold2): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Paper: https://biohub.ai/papers/esm_protein.pdf
- Repositorio oficial Biohub/esm: https://github.com/Biohub/esm
- Checkpoint ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante fast: https://huggingface.co/oteam/esmfold2-fast
- Variante experimental: https://huggingface.co/oteam/esmfold2-experimental
