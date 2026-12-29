# oteam/esmfold2-experimental

## Resumen

ESMFold2 es un modelo de prediccion de estructura de proteinas atomo-completa desarrollado originalmente por el equipo de Biohub (autores del paper "Language Modeling Materializes a World Model of Protein Biology"). Esta ficha concreta, `oteam/esmfold2-experimental`, es una implementacion no oficial publicada por el equipo OFoldX que empaqueta el modelo de folding experimental junto con criticos de escalado para un flujo de trabajo compuesto de diseno de binders proteicos mediante optimizacion basada en gradientes.

El modelo combina un encoder de lenguaje de proteinas ESMC-6B congelado de 6B parametros con un tronco de folding recurrente de 48 bloques, una cabeza de difusion que genera coordenadas atomicas y cabezas de distograma y confianza que puntuan la prediccion. Acepta evidencia MSA de proteinas y expone inversion diferenciable para el diseno de secuencias de binder. El total de parametros asciende a aproximadamente 6577,5 millones, incluyendo el encoder ESMC congelado.

Es relevante ahora porque representa una implementacion abierta (AGPL-3.0) de un modelo de prediccion estructural y diseno de binders de ultima generacion, con un tamano de repositorio de 192,7 GB que refleja los multiples checkpoints y criticos incluidos. La libreria de inferencia asociada es `ofoldx`, distribuible via pip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de folding recurrente atomo-completo condicionado por ESMC con generacion de coordenadas por difusion |
| Parametros totales | 6577,468 M (incluye el encoder ESMC-6B congelado) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (depende del maximo de residuos admitido por el tronco de folding) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de biologia estructural); no disponible como dato linguistico |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales del checkpoint experimental:

| Parametro | Valor |
|---|---|
| Bloques de folding | 48 |
| Condicionamiento MSA | Si |
| Encoder ESMC | 6B (congelado) |
| Single Size | 384 |
| Pair Size | 256 |
| Atom Size | 128 |
| Token Size | 768 |
| Trunk Passes | 4 |
| Sampling Steps | 14 |
| Libreria | ofoldx |
| Tamano del repositorio | 192,7 GB |

## Arquitectura y entrenamiento

ESMFold2 utiliza un encoder de lenguaje de proteinas ESMC congelado de 6B parametros que proporciona representaciones de secuencia a un tronco de folding recurrente de 48 bloques. Sobre ese tronco, una cabeza de difusion genera las coordenadas atomicas, mientras que cabezas de distograma y de confianza puntuan la prediccion resultante. Los checkpoints admitidos aceptan evidencia MSA de proteinas, y las variantes experimentales exponen inversion diferenciable para el diseno de secuencias de binder. El modelo realiza 4 pasadas de tronco y 14 pasos de muestreo por defecto.

El entrenamiento se realiza en tres etapas progresivas con el tallo ESMC-6B congelado, generacion de coordenadas atomicas basada en difusion y una cabeza de confianza supervisada. La model card original esta truncada en el apartado de Training Details, por lo que no se dispone de datos completos sobre numero de tokens, composicion del dataset ni uso de RLHF/DPO. El modelo esta inspirado en el paper "Language Modeling Materializes a World Model of Protein Biology" de Biohub; esta implementacion concreta es no oficial y fue elaborada por el equipo OFoldX.

## Capacidades

- Prediccion de estructura de proteinas atomo-completa (coordenadas de todos los atomos).
- Generacion de coordenadas atomicas mediante muestreo por difusion con `seed` configurable.
- Puntuacion de confianza de las predicciones mediante cabezas de distograma y confianza.
- Condicionamiento opcional por evidencia MSA de proteinas.
- Inversion diferenciable para diseno de secuencias de binder.
- Flujo de trabajo compuesto de diseno de binders (`pipeline("design")`) con optimizacion basada en gradientes y ranking de candidatos mediante predicciones de folding.
- Deteccion de anticuerpos y puntuacion de CDRs mediante ANARCI (requiere el ejecutable `hmmscan` de HMMER en el `PATH`).
- Acepta tanto estructuras en formato CIF como secuencias de proteinas directamente.
- Sin capacidades linguisticas, de vision, audio ni tool calling (no aplica a este dominio).

## Casos de uso

- Prediccion de estructura para proteinas sin estructura experimental conocida: el pipeline `fold` genera coordenadas atomicas y valores de confianza que permiten priorizar candidatos antes de estudios costosos de cristalografia o criomicroscopia.
- Diseno de binders proteicos: el pipeline `design` optimiza secuencias de binder con gradientes y ranquea candidatos usando predicciones de folding, util para generar moleculas de union a una diana de interes.
- Ingenieria de anticuerpos: la deteccion de anticuerpos y puntuacion de CDRs via ANARCI permite filtrar y evaluar disenos de regiones determinantes de complementariedad.
- Filtrado de candidatos en pipelines de protein design: el modelo actua como critico de escalado para descartar disenos con baja confianza antes de sintesis.
- Analisis estructural comparativo con evidencia MSA: al soportar condicionamiento por MSA, permite incorporar informacion evolutiva de homologos para refinar predicciones.
- Investigacion en biologia computacional: la inversion diferenciable habilita estudios sobre gradientes de estructura respecto a secuencia, util en laboratorios de diseno de proteinas.
- Generacion de estructuras de referencia para benchmarking interno: los criticos incluidos en `oteam/esmfold2-experimental-fast-base300m` y `base600m` en distintos pasos permiten evaluar progresion del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo proporciona estimaciones de coste computacional (FLOPs y MACs) para el modelo ESMFold2 completo (6579,881 M parametros, 51,208 G FLOPs y 25,591 G MACs en un forward sobre una entrada sintetica pequena medido con `multimolecule.utils`). Para la variante experimental estos valores no se proporcionan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; el repositorio ocupa 192,7 GB e incluye multiples checkpoints y criticos. Los pesos en safetensors requieren cargar el modelo completo, lo que con toda probabilidad exige GPUs profesionales (no confirmado en la informacion).
- GPUs recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; por el tamano del modelo (6,58 B parametros mas el encoder ESMC-6B congelado) es muy improbable que quepa en GPUs consumer de gama alta en precision completa, aunque no se han publicado medidas.
- Opciones de despliegue: la unica via documentada es el pipeline `ofoldx` (`pip install ofoldx`), con llamadas `ofoldx.pipeline("fold", model=...)` y `ofoldx.pipeline("design", model=...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisitos adicionales: el flujo de deteccion de anticuerpos requiere ANARCI y el ejecutable `hmmscan` de HMMER en el `PATH`.

## Comparativa con modelos similares

| Modelo | Parametros | Condicionamiento MSA | Licencia | Notas |
|---|---|---|---|---|
| oteam/esmfold2-experimental | 6577,468 M | Si (48 bloques) | AGPL-3.0 | Implementacion no oficial, flujo composite de binder design |
| oteam/esmfold2 | 6579,881 M | Si (48 bloques) | AGPL-3.0 | Implementacion no oficial completa |
| oteam/esmfold2-fast | 6533,862 M | No (24 bloques) | AGPL-3.0 | Variante rapida single-sequence |
| oteam/esmfold2-experimental-fast | 6531,003 M | No (24 bloques) | AGPL-3.0 | Usado para optimizacion de secuencia de binder |

La comparativa con modelos externos (por ejemplo, AlphaFold u otras variantes de ESMFold) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte explicitamente de que no fue escrita por el equipo que entreno ESMFold2, sino por OFoldX, por lo que puede haber divergencias respecto a la version oficial en Biohub/esm.
- Licencia AGPL-3.0: requiere cumplimiento de las obligaciones copyleft para uso en red o distribucion, lo que puede condicionar su uso comercial en productos propietarios.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de predicciones de estructura con baja confianza; se recomienda revisar los valores de confianza proporcionados por el modelo.
- Limitaciones de contexto o longitud de secuencia: no se especifica el maximo de residuos admitido ni el comportamiento con proteinas muy largas.
- Restricciones de uso comercial: derivadas de la licencia AGPL-3.0; no se indican restricciones adicionales de Biohub.
- El flujo de diseno de binders depende de dependencias externas fragiles (ANARCI, `hmmscan` de HMMER) que pueden fallar si no estan instaladas.
- La model card original esta truncada, por lo que la informacion de entrenamiento no es completa.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/esmfold2-experimental
- Variante completa: https://huggingface.co/oteam/esmfold2
- Variante rapida: https://huggingface.co/oteam/esmfold2-fast
- Variante experimental rapida: https://huggingface.co/oteam/esmfold2-experimental-fast
- Criticos de escalado: https://huggingface.co/oteam/esmfold2-experimental-fast-base300m-step250k (y siguientes: step500k, step750k, step1000k, step1500k; tambien variante base600m con los mismos pasos)
- Codigo: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Paper original: https://biohub.ai/papers/esm_protein.pdf
- Repositorio oficial ESMFold2: https://github.com/Biohub/esm
- Libreria ofoldx: https://ofoldx.valtech.ai/
- Checkpoint ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
