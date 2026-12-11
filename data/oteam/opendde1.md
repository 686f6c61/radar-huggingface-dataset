# oteam/opendde1

## Resumen

OpenDDE v1 es un modelo de prediccion de estructura biomolecular a nivel de todos los atomos (all-atom) desarrollado por el OpenDDE Project de Aureka AI Research. Resuelve el problema de predecir la estructura tridimensional de proteinas, acidos nucleicos (ADN y ARN), moleculas pequenas y sus complejos a partir de moleculas de entrada fijas, incorporando opcionalmente plantillas estructurales alineadas. Es relevante porque aborda simultaneamente proteinas y acidos nucleicos en un unico modelo, una tarea que tradicionalmente requiere herramientas especializadas y separadas.

El modelo combina embeddings de atomos y tokens con un tronco Pairformer condicionado por MSA y con reciclado, expansion y refinamiento de tokens estructurales, difusion de coordenadas EDM y cabezas de distograma y confianza. Cuenta con 655.955.858 parametros totales (655,709 M segun la model card) y una configuracion de 48 bloques Pairformer, 4 etapas de MSA, tamano single de 384 y tamano pair de 384, con 10 pasadas de tronco.

Esta ficha corresponde a `oteam/opendde1`, una implementacion NO oficial distribuida por el equipo OFoldX a traves de la libreria `ofoldx`. El repositorio oficial del modelo es de Aureka AI Research y el checkpoint original se distribuye bajo licencia Apache 2.0, mientras que la implementacion de OFoldX se publica bajo AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de estructura biomolecular all-atom basado en Pairformer con refinamiento de tokens estructurales y difusion de coordenadas EDM |
| Parametros totales | 655.955.858 (655,709 M segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estructural, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0-or-later para esta implementacion OFoldX; checkpoint original Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Tamano del repo | 2.6 GB |
| Bloques Pairformer | 48 |
| Etapas MSA | 4 |
| Tamano single | 384 |
| Tamano pair | 384 |
| Pasadas de tronco | 10 |

## Arquitectura y entrenamiento

OpenDDE v1 emplea una arquitectura basada en Pairformer: combina embeddings de atomos y de tokens con un tronco Pairformer condicionado por MSA y con reciclado (10 pasadas de tronco, 4 etapas de MSA, 48 bloques). Sobre ese tronco se anaden expansion y refinamiento de tokens estructurales, un modulo de difusion de coordenadas EDM para generar las posiciones atomicas, y cabezas de distograma y de confianza. El pipeline predice coordenadas a partir de moleculas de entrada fijas y puede aprovechar plantillas estructurales alineadas.

El entrenamiento se realizo sobre estructuras ponderadas del PDB, predicciones multiméricas de AlphaFold Database, estructuras Teddymer reproducidas, monomeros de MGnify, entradas de Swiss-Prot, motivos desordenados y estructuras de anticuerpos de SAbDab. Las estructuras de referencia y las bases de datos de plantillas se filtraron con fecha de corte en septiembre de 2021. Los objetivos de entrenamiento incluyen denoising de coordenadas y confianza, junto con perdidas smooth lDDT y de complementariedad de forma. El procedimiento uso un calentamiento seguido de cuatro etapas, alternando entre estructuras experimentales y datos destilados, con aumento progresivo del tamano de recorte. La etapa final incluyo una rama solo de confianza y una rama de modelo completo con recorte mayor. El computo total fue de 400 GPU NVIDIA Ampere durante seis semanas y 64 GPU NVIDIA Hopper durante una semana adicional.

## Capacidades

- Prediccion de estructura tridimensional all-atom de proteinas.
- Prediccion de estructura de acidos nucleicos (ADN y ARN).
- Prediccion de estructura de moleculas pequenas.
- Prediccion de complejos formados por proteinas, acidos nucleicos y ligandos.
- Uso opcional de plantillas estructurales alineadas para guiar la prediccion.
- Generacion de multiples muestras de estructura en orden de muestreo, con valores de confianza asociados.
- Salida de distograma y puntuaciones de confianza junto a las coordenadas predichas.
- No dispone de soporte de tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Descubrimiento de farmacos: el modelo puede predecir la estructura de complejos proteina-ligando a nivel atomico, lo que permite evaluar el ajuste de moleculas pequenas en bolsillos de union antes de pasar a simulaciones de dinamica molecular mas costosas.
- Biologia estructural de acidos nucleicos: prediccion de estructuras de ARN y ADN y de sus complejos con proteinas, cubriendo un hueco que muchos predictores centrados en proteinas no abordan.
- Diseno de anticuerpos: gracias al entrenamiento con estructuras de SAbDab, puede emplearse para modelar la interfaz de union de anticuerpos con sus antigenos y apoyar el diseno racional de variantes.
- Anotacion estructural a gran escala: dado que procesa moleculas de entrada fijas y devuelve confianza por muestra, puede integrarse en pipelines que estructuren librerias de secuencias o candidatos generados por otros modelos.
- Modelado con plantillas: en casos donde existe una estructura homologa, el uso de plantillas alineadas permite refinar predicciones y mejorar la coherencia estructural en regiones conservadas.
- Investigacion en plegamiento y dinamica: la generacion de multiples muestras con confianza asociada permite estudiar la incertidumbre estructural y las conformaciones alternativas de un mismo sistema.
- Validacion de estructuras experimentales: la comparacion de estructuras cristalograficas o criomicroscopicas con predicciones del modelo puede servir como control de calidad y deteccion de regiones mal resueltas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 655,9 M de parametros y pesos en safetensors (repo de 2,6 GB), la inferencia en precision completa requiere del orden de varios GB de VRAM, aunque el consumo real depende del tamano del sistema de entrada (numero de atomos y tokens), de las 10 pasadas de tronco y de la difusion de coordenadas.
- GPU recomendadas: no especificadas por el autor. El entrenamiento uso NVIDIA Ampere y Hopper, lo que sugiere compatibilidad con A100 y H100; no hay datos publicados sobre GPUs de consumo.
- Cabe en GPU de consumo: no confirmado. El tamano de parametros es compatible con GPUs de consumo de gama alta, pero la memoria necesaria crece con el tamano del complejo de entrada y no se han publicado mediciones.
- Opciones de despliegue: la unica via documentada es la libreria `ofoldx` (`pip install ofoldx`), con pipeline `ofoldx.pipeline("fold", model="./opendde1")`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cobertura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenDDE v1 (esta ficha) | 655,9 M | Proteinas, ADN, ARN, moleculas pequenas y complejos | No aplica | AGPL-3.0 (impl. OFoldX) / Apache 2.0 (checkpoint original) | Hugging Face (implementacion no oficial) |
| AlphaFold 2 | No disponible en la informacion | Proteinas y complejos proteicos | No aplica | No disponible en la informacion | No disponible en la informacion |
| AlphaFold 3 | No disponible en la informacion | Proteinas, acidos nucleicos, ligandos y modificaciones | No aplica | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a cobertura y disponibilidad.

## Limitaciones y advertencias

- Esta ficha describe una implementacion NO oficial: el equipo de OpenDDE no escribio esta model card y no la ha validado.
- El modelo no es un modelo de lenguaje: no soporta generacion de texto, razonamiento conversacional, tool calling ni agentes.
- Los atomos de entrada deben tener elementos conocidos y cargas formales definidas; entradas mal formateadas pueden producir resultados invalidos.
- Las estructuras de referencia y plantillas se filtraron a septiembre de 2021, por lo que el modelo no ha visto estructuras posteriores y puede tener sesgos hacia ese corte temporal.
- Riesgo de alucinacion estructural: en regiones desordenadas o con poca cobertura de MSA, las coordenadas predichas pueden ser poco fiables; se recomienda consultar las puntuaciones de confianza.
- La licencia de esta implementacion es AGPL-3.0-or-later, con obligaciones de copyleft que afectan a servicios en red; el checkpoint original es Apache 2.0, por lo que conviene revisar que licencia aplica al uso previsto.
- No se han publicado benchmarks ni mediciones de latencia o VRAM en la informacion disponible, lo que dificulta estimar el rendimiento en produccion.
- La libreria `ofoldx` es un requisito de ejecucion; no hay soporte documentado para otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/opendde1
- Paper: https://arxiv.org/abs/2607.03787
- Repositorio oficial de OpenDDE: https://github.com/aurekaresearch/OpenDDE
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/opendde1
- Repositorio OFoldX: https://github.com/OTeam-AI4S/OFoldX
- Documentacion de OFoldX: https://ofoldx.valtech.ai/
- Licencia OFoldX: https://github.com/OTeam-AI4S/OFoldX/blob/main/license.md
- FAQ de licencia: https://github.com/OTeam-AI4S/OFoldX/blob/main/license-faq.md
- Licencia del checkpoint original: https://github.com/aurekaresearch/OpenDDE/blob/main/LICENSE
- PDB: https://www.rcsb.org/
