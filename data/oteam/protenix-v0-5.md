# oteam/protenix-v0.5

## Resumen

Protenix-v0.5 es un modelo de predicción de estructura biomolecular a nivel de todos los átomos (all-atom), capaz de predecir la conformación tridimensional de proteínas, ácidos nucleicos (ADN y ARN), moléculas pequeñas y sus complejos. Se trata de una reproducción no oficial de AlphaFold3 desarrollada originalmente por el equipo AML AI4Science de ByteDance, y publicada en Hugging Face por el equipo OFoldX bajo la librería `ofoldx`. La versión v0.5 corresponde al checkpoint base inicial, con 368 millones de parámetros y un tronco Pairformer de 48 bloques.

El modelo resuelve el problema de la predicción estructural generalizada: a diferencia de AlphaFold2, que se centraba en proteínas, Protenix incorpora embeddings de átomos y tokens, un tronco Pairformer condicionado por MSA, difusión de coordenadas EDM y cabezas de distograma y confianza, lo que le permite modelar interacciones proteína-ligando y proteína-ácido nucleico. Es relevante porque ofrece una alternativa de código abierto (aunque con licencia AGPL-3.0) a AlphaFold3, cuyo código y pesos no son públicos.

La ficha corresponde al checkpoint v0.5 base, no al v1.0 ni al v2, que son versiones posteriores con mejoras como plantillas estructurales alineadas. El modelo requiere la librería `ofoldx` para su ejecución y no es un modelo de lenguaje: no genera texto ni admite instrucciones en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con embeddings de atomos y tokens, difusion de coordenadas EDM, cabezas de distograma y confianza |
| Parametros totales | 368.174.515 (368,153 M segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada limitada por numero de atomos y tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Bloques Pairformer | 48 |
| Etapas MSA | 4 |
| Single size | 384 |
| Pair size | 128 |
| Trunk passes | 10 |
| Tamano del repo | 1,5 GB |
| Libreria | ofoldx |
| Pipeline | other |

## Arquitectura y entrenamiento

Protenix-v0.5 emplea una arquitectura basada en Pairformer, heredera del diseño de AlphaFold3. Combina embeddings de átomos y tokens con un tronco Pairformer condicionado por MSA y reciclado, sobre el que se aplica un módulo de difusión de coordenadas EDM para generar las posiciones atómicas. Incluye además cabezas de distograma y de confianza que permiten evaluar la calidad de la predicción. El checkpoint v0.5 base consta de 48 bloques Pairformer, 4 etapas de MSA, tamaño single de 384, tamaño pair de 128 y 10 pasadas de tronco.

Los detalles concretos sobre el volumen de tokens de entrenamiento, la composición del dataset y el uso de RLHF o DPO no están disponibles en la información proporcionada. La model card remite a la sección de Training Details del repositorio original, pero no se incluyen cifras en el material disponible. Cabe señalar que las versiones v1.0 y v2 (posteriores a v0.5) incorporan plantillas estructurales alineadas, lo que sugiere que el entrenamiento del v0.5 no las utilizaba o lo hacía de forma limitada. Existen variantes con condicionamiento estructural y con restricciones (constraint), así como variantes Mini y Tiny con arquitecturas más compactas.

## Capacidades

- Predicción de estructura tridimensional all-atom de proteínas, ADN, ARN, moléculas pequeñas y complejos mixtos.
- Modelado de interacciones proteína-ligando y proteína-ácido nucleico.
- Generación de múltiples muestras estructurales por semilla (el resultado contiene estructuras en orden de muestreo).
- Valores de confianza asociados a cada predicción (cabezas de confianza).
- Guiado químico opcional durante el muestreo mediante `ProtenixTfgGuidance` (desactivado por defecto).
- Soporte de restricciones de contacto atómico mediante `ProtenixAtomContact` en las variantes constraint.
- Condicionamiento por estructura en las variantes structure-conditioned.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step en el sentido de los modelos de lenguaje.
- No es multilingüe ni procesa texto: la entrada es una estructura en formato CIF con elementos y cargas formales conocidos.

## Casos de uso

- Predicción de estructura de proteínas individuales: se introduce una secuencia o estructura parcial en formato CIF y el pipeline `ofoldx.pipeline("fold", model="oteam/protenix")` devuelve conformaciones con valores de confianza, útil para anotación funcional previa a experimentación.
- Modelado de complejos proteína-ligando: el modelo incorpora moléculas pequeñas y permite estudiar modos de unión, adecuado para cribado virtual estructural y diseño de fármacos en fases tempranas.
- Predicción de estructuras de ácidos nucleicos y complejos proteína-ADN/ARN: permite abordar dianas que AlphaFold2 no cubría, como ribosomas o complejos de transcripción.
- Guiado químico en el muestreo: mediante `ProtenixTfgGuidance` se puede dirigir la generación hacia conformaciones compatibles con restricciones químicas conocidas, útil en refinamiento estructural.
- Uso con restricciones de contacto atómico: las variantes constraint aceptan registros `ProtenixAtomContact`, lo que permite integrar datos experimentales (por ejemplo, entrecruzamientos) en la predicción.
- Docencia e investigación metodológica: al ser código abierto y reproducible, sirve para estudiar y extender el paradigma AlphaFold3 en entornos académicos.
- Integración en pipelines bioinformáticos: la API de `ofoldx` permite incorporar la predicción como un paso más en flujos automatizados de análisis estructural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 368 millones de parámetros en safetensors (aproximadamente 1,5 GB de pesos en fp32), la memoria necesaria para los pesos es moderada, pero el coste real depende del número de tokens y átomos de la entrada y del reciclado del tronco.
- GPU recomendadas: no disponible. Por el tamaño del modelo, es plausible que quepa en GPUs de consumo, pero no se confirma en la información.
- ¿Cabe en consumer GPU?: no confirmado; el tamaño de pesos lo permite en principio, pero la memoria de activaciones para entradas grandes puede ser el factor limitante.
- Opciones de despliegue: librería `ofoldx` (instalable con `pip install ofoldx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Protenix-v0.5 (este) | 368 M | no aplica | AGPL-3.0 | Hugging Face (oteam) | Reproduccion no oficial de AlphaFold3, checkpoint base |
| Protenix v1.0 | 368,579 M | no aplica | AGPL-3.0 | Hugging Face (oteam) | Version posterior, admite plantillas estructurales |
| Protenix-v2 | 464,564 M | no aplica | AGPL-3.0 | Hugging Face (oteam) | Pair size 256, admite plantillas |
| AlphaFold3 (original) | no disponible | no aplica | no disponible (no abierto) | Solo servidor de DeepMind | Referencia de la que deriva Protenix; pesos no publicos |

No se dispone de datos de benchmarks que permitan comparar el rendimiento predictivo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una implementación no oficial: el equipo de ByteDance no escribió esta model card ni avala necesariamente este checkpoint.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red puede requerir liberar el código derivado. Revisar antes de producción.
- Los átomos de entrada deben tener elementos y cargas formales conocidos; entradas mal formadas pueden producir resultados inválidos.
- No es un modelo de lenguaje: no procesa texto, no admite instrucciones en lenguaje natural ni tool calling.
- Riesgo de predicciones estructurales incorrectas en regiones desordenadas, complejos grandes o ligandos poco representados en el entrenamiento; los valores de confianza deben interpretarse con cautela.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre su composición.
- Las variantes Mini, Tiny, Mini ESM e ISM requieren un repositorio local de OFoldX convertido desde el checkpoint original; las variantes ESM e ISM requieren además el checkpoint ESM2.
- La fecha de creación indicada (2026-12-11) y el escaso número de descargas (10) sugieren un modelo reciente y poco validado por la comunidad en el momento de la consulta.
- No se han publicado benchmarks en la información disponible, por lo que no es posible verificar su precisión frente a AlphaFold3 u otras alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/protenix-v0.5
- Variante base: https://huggingface.co/oteam/protenix-base
- Variante v1.0: https://huggingface.co/oteam/protenix
- Variante v1.0 con corte de datos posterior: https://huggingface.co/oteam/protenix-20250630
- Variante constraint: https://huggingface.co/oteam/protenix-constraint
- Variante mini con plantillas: https://huggingface.co/oteam/protenix-mini-tmpl
- Codigo del modelo en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/protenix
- Libreria OFoldX: https://ofoldx.valtech.ai/
- Repositorio original de Protenix: https://github.com/bytedance/Protenix
- Paper Protenix (AlphaFold3 reproduction): https://doi.org/10.1101/2025.01.08.631967
- Paper Protenix-Mini: https://arxiv.org/abs/2507.11839
- Paper Protenix-v1: https://doi.org/10.64898/2026.02.05.703733
- Paper Protenix-v2: https://doi.org/10.64898/2026.04.10.717613
