# oteam/esmfold2-experimental-fast-base600m-step500k

## Resumen

ESMFold2 Experimental Fast Base600M Step500k es un checkpoint intermedio de un modelo de prediccion de estructura de proteinas a nivel atomico, publicado por el equipo OFoldX (oteam) en Hugging Face. Se trata de una implementacion no oficial de ESMFold2, descrita en el articulo "Language Modeling Materializes a World Model of Protein Biology" de Candido, Hayes, Derry, Rao y Lin (Biohub), cuyo repositorio oficial es Biohub/esm. El prefijo "base600m" indica que este checkpoint concreto corresponde a una etapa de escalado con criticos de 600M de parametros y el sufijo "step500k" senala que se guardo tras 500.000 pasos de entrenamiento.

La arquitectura combina un codificador de lenguaje de proteinas congelado (ESMC-6B, alojado en multimolecule/esmc-6b) que alimenta un tronco de plegado recurrente de 24 bloques, una cabeza de difusion que genera coordenadas atomicas y cabezas auxiliares de distograma y confianza. La variante "Fast" prescinde de evidencia MSA (single-sequence), lo que reduce el coste computacional pero tambien la precision potencial frente a la variante completa de 48 bloques con MSA opcional. Los metadatos del Hub indican 171.293.800 parametros totales en los pesos del repositorio, aunque la model card indica que el recuento del modelo completo (6531,003 M) incluye el codificador ESMC-6B congelado.

Su relevancia actual es doble: por un lado forma parte del ecosistema de diseno de binderes proteicos basado en gradientes (la familia "experimental" expone inversion diferenciable para optimizar secuencias), y por otro permite evaluar el proceso de escalado de ESMFold2 sin acceso al checkpoint final. Es un modelo de uso altamente especializado, orientado a bioinformatica estructural e investigacion, con licencia AGPL-3.0 y distribuido en safetensors a traves de la libreria ofoldx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de plegado recurrente all-atom condicionado por ESMC, con cabeza de difusion para coordenadas atomicas y cabezas de distograma y confianza |
| Parametros totales | 171.293.800 segun metadatos del Hub (los pesos empaquetados); 6531,003 M segun la model card, que incluye el codificador ESMC-6B congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors en el repositorio) |
| Idiomas soportados | No disponible (modelo biologico, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Datos adicionales de la model card:

| Parametro | Valor |
|---|---|
| Variante | Experimental Fast (24 bloques de plegado, sin MSA) |
| Codificador ESMC | 6B congelado |
| Single Size | 384 |
| Pair Size | 256 |
| Atom Size | 128 |
| Token Size | 768 |
| Trunk Passes | 4 |
| Sampling Steps | 14 |
| Tarea (pipeline) | other (prediccion de estructura de proteinas) |
| Libreria | ofoldx |
| Tamano del repositorio | 6,7 GB |
| Descargas | 35 |
| Creado | 2026-12-11 |
| Actualizado | 2026-12-28 |

## Arquitectura y entrenamiento

ESMFold2 utiliza un codificador de lenguaje de proteinas (ESMC-6B) congelado para generar representaciones de secuencia, que se pasan a un tronco de plegado recurrente. Una cabeza de difusion produce las coordenadas atomicas en 14 pasos de muestreo, y dos cabezas adicionales (distograma y confianza) puntuan la prediccion. La variante "Fast" consta de 24 bloques de plegado y trabaja en modo single-sequence, sin evidencia MSA, a diferencia de la variante estandar de 48 bloques que si admite condicionamiento por MSA. Las dimensiones internas son identicas en ambas variantes: Single Size 384, Pair Size 256, Atom Size 128, Token Size 768, 4 pasadas de tronco y 14 pasos de muestreo.

Segun la model card, ESMFold2 se entrena en tres etapas progresivas con el tallo congelado ESMC-6B, generacion de coordenadas atomicas mediante difusion y una cabeza de confianza supervisada. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. Este checkpoint concreto (base600m, step500k) pertenece a la serie de "criticos de escalado" intermedios de la variante experimental-fast, que incluye tambien los pasos 250k, 750k, 1000k y 1500k, tanto con base300m como con base600m. Las variantes experimentales exponen inversion diferenciable para el diseno de secuencias de binderes proteicos, una innovacion orientada a la optimizacion por gradientes de secuencias candidatas.

## Capacidades

- Prediccion de estructura de proteinas a nivel atomico (all-atom) a partir de secuencia.
- Generacion de coordenadas atomicas mediante cabeza de difusion con 14 pasos de muestreo.
- Puntuacion de la prediccion mediante cabezas de distograma y confianza.
- Modo single-sequence (sin MSA), propia de la variante Fast.
- Optimizacion de secuencias de binderes proteicos mediante gradientes (variante experimental; este checkpoint actua como critico de escalado en ese flujo).
- Deteccion de anticuerpos y puntuacion de CDR mediante ANARCI (requiere `hmmscan` de HMMER en `PATH`).
- Acepta directa de secuencias de proteinas o estructuras en formato CIF como entrada.
- No es un modelo linguistico: no genera texto, no tiene tool calling ni soporte multilingue.

## Casos de uso

- Prediccion estructural de proteinas de secuencia unica: dado que la variante Fast omite MSA, es adecuada para plegar proteinas sin homologia detectada o cuando no se dispone de alineamientos, a un coste menor que la variante de 48 bloques.
- Cribado de diseno de binderes: el checkpoint sirve como critico de escalado dentro del flujo de optimizacion de secuencias de binderes por gradientes de la familia experimental-fast, junto con los demas checkpoints de la serie (pasos 250k a 1500k).
- Analisis comparativo de escalado: al ser un checkpoint intermedio (step500k), permite estudiar la evolucion de la calidad de plegado respecto a los checkpoints de 250k, 750k, 1000k y 1500k y respecto a la variante base300m.
- Priorizacion de candidatos en pipelines de diseno de proteinas: las salidas de distograma y confianza permiten filtrar y ordenar predicciones antes de validacion experimental (por ejemplo, cristalografia o criomicroscopia).
- Investigacion en modelado de anticuerpos: combinado con ANARCI y HMMER, puede usarse para detectar regiones CDR y puntuar estructuras de anticuerpos predichas.
- Generacion de conjuntos de estructuras candidatas: el pipeline devuelve estructuras en orden de muestreo con sus valores de confianza, util para explorar la diversidad conformacional mediante semillas distintas (por ejemplo, `seed=1016`).
- Docencia y prototipado en bioinformatica estructural: al requerir solo `pip install ofoldx` y un checkpoint de 6,7 GB, permite montar demos de plegado de proteinas en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye estimaciones de coste por pasada (para la variante completa: 51,208 GFLOPs y 25,591 GMACs sobre la entrada sintetica pequena de la API), pero no se proporcionan metricas de precision estructural como TM-score, lDDT o RMSD para este checkpoint ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 6,7 GB en safetensors, por lo que la inferencia en precision nativa (fp16/bf16) requiere al menos del orden de 7-8 GB solo para pesos empaquetados, mas memoria para activaciones y el codificador ESMC-6B (que se descarga aparte desde multimolecule/esmc-6b y anade varios GB).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del codificador ESMC-6B (6B parametros congelados), se espera que una GPU de 24 GB o superior (p. ej. RTX 3090/4090, A6000, A100, H100) sea necesaria para ejecutar el flujo completo en precision media; no hay datos confirmados en la model card.
- Cabe en GPU de consumo: no disponible de forma confirmada; el peso del checkpoint (6,7 GB) mas el ESMC-6B hace improbable que quepa en GPUs de 8-12 GB sin cuantizacion, y no se documentan tipos de cuantizacion.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). El despliegue se realiza mediante la libreria ofoldx (`pip install ofoldx`) y su pipeline `"fold"` o `"design"`.
- Latencia y throughput: no disponibles. La model card indica 51,208 GFLOPs y 25,591 GMACs por pasada para la variante completa sobre una entrada sintetica pequena, pero no aporta tiempos de ejecucion ni tasas de procesamiento.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Bloques | MSA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ESMFold2 Experimental Fast Base600M Step500k | 6531,003 (incluye ESMC-6B) | 24 | No | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 Experimental Fast Base300M (varios pasos) | No disponible en detalle | 24 | No | AGPL-3.0 | Hugging Face (oteam) |
| ESMFold2 Fast | 6533,862 | 24 | No | AGPL-3.0 (según el repo, no confirmado en la ficha) | Hugging Face (oteam) |
| ESMFold2 (estandar) | 6579,881 | 48 | Si | AGPL-3.0 (según el repo, no confirmado en la ficha) | Hugging Face (oteam) |
| ESMFold2 Experimental (completo) | 6577,468 | 48 | Si | AGPL-3.0 (según el repo, no confirmado en la ficha) | Hugging Face (oteam) |

La informacion disponible no incluye otros modelos de prediccion estructural comparables (por ejemplo, AlphaFold o ESMFold original) con datos de rendimiento en esta ficha. La comparativa se limita a las variantes de la propia familia ESMFold2 descritas en la model card.

## Limitaciones y advertencias

- Implementacion no oficial: la model card advierte explicitamente de que es una implementacion no oficial de ESMFold2 y que el equipo de Biohub no escribio la model card; las cifras y el comportamiento pueden divergir de la version oficial en Biohub/esm.
- Checkpoint intermedio: "step500k" indica que no es un modelo final; su calidad puede ser inferior a la de checkpoints posteriores (1000k, 1500k) y al modelo ESMFold2 estandar.
- Variante Fast sin MSA: al no usar evidencia MSA, la precision en proteinas con homologia informativa puede ser menor que la de la variante de 48 bloques con MSA.
- Licencia AGPL-3.0: es copyleft fuerte; el uso comercial en productos distribuidos puede exigir la liberacion del codigo fuente derivado. Es un caveat importante para produccion.
- Riesgo de alucinacion estructural: como modelo de prediccion, puede producir plegados plausibles pero incorrectos; la model card incluye cabezas de confianza, pero no se han publicado metricas de calibracion.
- Dependencias externas: el flujo de diseno de binderes requiere HMMER (`hmmscan` en `PATH`) y ANARCI; el codificador ESMC-6B se descarga por separado a traves de la cache de Hugging Face, lo que anade requisitos de red y almacenamiento.
- Sin datos de entrenamiento detallados: no se especifican tokens, composicion del dataset, ni sesgos conocidos; no se puede evaluar el sesgo hacia familias proteicas sobrerrepresentadas.
- Sin datos de idiomas ni cuantizacion: no aplica para uso linguistico; no se documentan formatos GGUF ni cuantizaciones, lo que limita el despliegue en hardware modesto.
- Uso previsto: investigacion en biologia estructural y diseno de proteinas; no es un modelo generalista y no debe usarse como sustituto de validacion experimental.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/esmfold2-experimental-fast-base600m-step500k
- Variante experimental completa: https://huggingface.co/oteam/esmfold2-experimental
- Variante experimental fast: https://huggingface.co/oteam/esmfold2-experimental-fast
- Variante fast: https://huggingface.co/oteam/esmfold2-fast
- Variante estandar: https://huggingface.co/oteam/esmfold2
- Codificador ESMC-6B: https://huggingface.co/multimolecule/esmc-6b
- Codigo OFoldX (modelo esmfold2): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/esmfold2
- Repositorio oficial ESMFold2 (Biohub): https://github.com/Biohub/esm
- Articulo: "Language Modeling Materializes a World Model of Protein Biology": https://biohub.ai/papers/esm_protein.pdf
- Libreria ofoldx: https://ofoldx.valtech.ai/
