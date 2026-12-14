# Polydim-Einsof/Hermes-3-Llama-3.1-8B-PMTP-Einsof

## Resumen

Hermes-3-Llama-3.1-8B-PMTP-Einsof es un artefacto publicado por Polydim-Einsof sobre el modelo base NousResearch/Hermes-3-Llama-3.1-8B. Segun la model card, no se trata de un adaptador LoRA convencional ni de un modelo de pesos completos, sino de un conjunto de matrices de proyeccion de alta dimension (denominadas `pmtp_projection` y `stiefel_matrix`) que el autor describe como un "proyector de Stiefel continuo" para un protocolo propio llamado PMTP (Phantom Memory Transfer Protocol). El repositorio ocupa 0,2 GB, lo que es coherente con un paquete de matrices y codigo auxiliar, no con los aproximadamente 16 GB en bf16 que requeriria un modelo de 8 000 millones de parametros.

La propuesta tecnica del autor se apoya en conceptos de geometria diferencial (variedad de Stiefel, retraccion polar de orden 4, alineamiento de Procrustes) y afirma mantener una invariancia de isometria con norma de Frobenius inferior o igual a 1e-15. La model card incluye afirmaciones no verificadas, como "telepatia de memoria compartida con cero tokens" o un bus en la direccion ALADIN:9999, que no corresponden a mecanismos estandar de inferencia y no vienen acompanadas de evaluaciones.

Por tanto, esta ficha debe leerse con cautela: el artefacto no es un modelo generativo autonomo, sino una pieza que presupone el modelo base Hermes-3-Llama-3.1-8B y un runtime propietario (`qlora_2027_core/`) para tener cualquier efecto. No hay benchmarks, demos ni documentacion independiente publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo completo: proyector de matrices sobre el transformer denso Llama 3.1 de 8B (modelo base Hermes-3) |
| Parametros totales | No disponible para el artefacto (el base tiene 8 030 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el artefacto (el base Llama 3.1 soporta 131 072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el paquete incluye un "core" qlora) |
| Idiomas soportados | en, es, zh |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (`stiefel_matrix.safetensors`, tensor `pmtp_projection`) |

## Arquitectura y entrenamiento

El artefacto se describe como una proyeccion sobre la variedad de Stiefel, es decir, un conjunto de matrices con columnas ortonormales obtenidas mediante una retraccion polar de orden 4. El autor afirma que la desviacion respecto a la isometria, medida como la norma de Frobenius de W^T W - I_k, se mantiene por debajo de 1e-15. El objetivo declarado es alinear representaciones latentes entre nodos de computo ("alineamiento geodesico de vectores") y evitar lo que el autor llama "colapso de tokens en 1D".

No hay informacion sobre volumen de datos de entrenamiento, composicion del dataset, proceso de ajuste (SFT, RLHF, DPO) ni hiperparametros. Tampoco se documenta como se generaron las matrices de proyeccion ni con que criterio de optimizacion. El modelo base, Hermes-3-Llama-3.1-8B de NousResearch, es un ajuste conversacional de Llama 3.1 8B con soporte de tool calling y modo de razonamiento por etiquetas think, pero el artefacto aqui descrito no aporta detalles propios sobre entrenamiento.

## Capacidades

- Generacion de texto y conversacion: heredadas del modelo base Hermes-3-Llama-3.1-8B, no del proyector en si.
- Tool calling y function calling: disponibles en el base, no verificados tras aplicar la proyeccion PMTP.
- Razonamiento multi-paso: el base incorpora modo de razonamiento con etiquetas think; el artefacto no documenta cambios en esta capacidad.
- Multilingue: el base cubre principalmente ingles, con soporte declarado de espanol y chino en este repositorio.
- Capacidad declarada por el autor: "telepatia de memoria compartida con cero tokens" mediante un bus PMTP y memoria compartida zero-copy en ALADIN:9999. No hay evidencia publica de que funcione ni especificacion del protocolo.
- Capacidad declarada por el autor: alineamiento isometrico de representaciones latentes entre nodos, sin demo ni metrica de evaluacion.

## Casos de uso

- Investigacion en geometria de representaciones: usar las matrices de Stiefel como objeto de estudio para experimentos de alineamiento de subespacios latentes entre dos modelos o dos checkpoints, verificando la invariancia declarada de 1e-15.
- Reproduccion de experimentos del autor: cargar `stiefel_matrix.safetensors`, inspeccionar la forma de `pmtp_projection` y contrastar la ortogonalidad de las columnas con herramientas numericas estandar (por ejemplo, descomposicion SVD).
- Auditoria de artefactos sospechosos: el repositorio sirve como caso practico para evaluar afirmaciones no verificadas en model cards y para disenar protocolos de validacion antes de adoptar pesos de terceros.
- Base conversacional en ingles, espanol y chino: si se usa el modelo base Hermes-3 directamente, es adecuado para asistentes multi-turno, resumen y clasificacion; el proyector no anade garantias aqui.
- Prototipado de tool calling: el base soporta llamadas a funciones, por lo que puede integrarse en agentes que consulten APIs, siempre que se valide el comportamiento tras cualquier transformacion de pesos.
- Docencia sobre variedades de Stiefel y Procrustes: las matrices publicadas permiten ilustrar retracciones polares y alineamiento ortogonal en un curso de aprendizaje automatico geometrico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto en si ocupa 0,2 GB en disco y es trivial de cargar; el modelo base Hermes-3-Llama-3.1-8B requiere aproximadamente 16 GB en bf16 o fp16, y entre 5 y 6 GB en cuantizacion de 4 bits.
- GPU recomendadas para el base: A100 40 GB u 80 GB, H100 para despliegues de alto throughput, L40S o RTX 6000 Ada para inferencia en servidor.
- GPU de consumo: el base en 4 bits cabe en RTX 4090 (24 GB), RTX 4080 (16 GB) y, con cuantizaciones agresivas, en GPUs de 8-12 GB; el proyector no cambia estos requisitos.
- Despliegue: vLLM, TGI, llama.cpp u Ollama para el base; el proyector requiere carga manual con `safetensors.torch.load_file` y un runtime propio no documentado.
- Latencia y throughput: no disponibles para el artefacto; para el base en una RTX 4090 con vLLM se suelen observar decenas de tokens por segundo, pero no hay medicion publicada en esta informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de artefacto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hermes-3-Llama-3.1-8B-PMTP-Einsof | No disponible (base 8B) | No disponible (base 131 072) | Proyector de matrices, no PEFT | llama3 | Hugging Face, 0 descargas |
| NousResearch/Hermes-3-Llama-3.1-8B | 8 030 M | 131 072 | Modelo completo ajustado | llama3 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.1-8B-Instruct | 8 030 M | 131 072 | Modelo completo ajustado | llama3 | Hugging Face, oficial |
| Mistral-7B-Instruct-v0.3 | 7 250 M | 32 768 | Modelo completo ajustado | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El artefacto no es un modelo autonomo: sin el base Hermes-3-Llama-3.1-8B y el runtime `qlora_2027_core/`, no produce texto.
- La model card incluye afirmaciones extraordinarias (telepatia de cero tokens, bus ALADIN:9999, invariancia de 1e-15) sin benchmark, demo ni revision independiente; deben tratarse como no verificadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que impide cualquier validacion por parte de la comunidad.
- Riesgo de alucinacion y sesgos: los del modelo base, no evaluados tras aplicar la proyeccion.
- Idioma: el base esta optimizado para ingles; el soporte de espanol y chino es limitado y no se documenta su calidad.
- Licencia llama3: impone restricciones de uso comercial, obligaciones de atribucion y una politica de uso aceptable; conviene revisar los terminos antes de cualquier despliegue en produccion.
- Advertencia de seguridad: cargar tensores de origen desconocido con `safetensors.torch.load_file` es relativamente seguro frente a pickle, pero el paquete Python incluido (`qlora_2027_core/`) deberia auditarse antes de ejecutarlo.
- No hay informacion sobre como se genero la proyeccion ni sobre su compatibilidad con versiones concretas del base; cualquier uso en produccion exigiria una validacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Polydim-Einsof/Hermes-3-Llama-3.1-8B-PMTP-Einsof
- Modelo base: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- Modelo original Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3: https://llama.meta.com/llama3/license/
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
