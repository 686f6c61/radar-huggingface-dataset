# oteam/proteinmpnn-ca-only-noise002

## Resumen

ProteinMPNN es una red neuronal de message passing autoregresiva para el diseño y puntuación de secuencias de proteínas condicionada a una estructura de backbone fija (inverse folding). Desarrollada originalmente por Justas Dauparas, Ivan Anishchenko, David Baker y colaboradores, esta ficha corresponde a una implementación no oficial mantenida por el equipo OFoldX de OTeam, publicada bajo la librería `ofoldx`.

La variante `proteinmpnn-ca-only-noise002` es una versión restringida al átomo CA del backbone (sin N, C ni O), entrenada con ruido gaussiano de 0,02 Å en las coordenadas de entrada. Cuenta con 1,64 millones de parámetros (1.641.720 según los metadatos del Hub), 128 dimensiones ocultas, 3 bloques de encoder y 3 de decoder, con un grafo de 48 vecinos por residuo.

Es relevante ahora porque OFoldX ofrece una familia completa de checkpoints (backbone completo, soluble, CA-only y distintos niveles de ruido entre 0,02 y 0,30 Å) que permiten evaluar la robustez del modelo frente a imperfecciones estructurales, un escenario habitual cuando el backbone proviene de predicciones como AlphaFold o de modelos de difusión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de message passing (encoder-decoder) autoregresiva sobre grafo espacial de residuos |
| Parametros totales | 1.641.720 (1,642 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el grafo usa 48 vecinos por residuo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo específico de secuencias de aminoácidos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales del checkpoint:

| Parametro | Valor |
|---|---|
| Atómos de backbone usados | CA (solo átomo alfa-carbono) |
| Hidden size | 128 |
| Bloques de encoder | 3 |
| Bloques de decoder | 3 |
| Vecinos por residuo | 48 |
| Ruido de entrenamiento en coordenadas | 0,02 Å |
| Librería | ofoldx |
| Pipeline del Hub | other |

## Arquitectura y entrenamiento

El modelo representa los residuos de la proteína como un grafo de vecinos espaciales más cercanos. La geometría del backbone se codifica mediante bloques de message passing (3 bloques de encoder) que propagan información entre los 48 vecinos de cada residuo, y un decoder autoregresivo (3 bloques) que genera los residuos en un orden causal muestreado.

En esta variante CA-only, la geometría de entrada se limita al átomo CA, reduciendo las entradas disponibles frente a la variante estándar que usa N, CA, C y O. El entrenamiento incorpora ruido de 0,02 Å sobre las coordenadas, lo que hace el modelo menos sensible a pequeñas imprecisiones estructurales en el backbone. Los datos exactos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La generación soporta posiciones fijas, identidades enlazadas (tied identities), restricciones de aminoácidos posición a posición y perfiles de secuencia.

## Capacidades

- Diseño de secuencias de proteínas condicionado a un backbone fijo (inverse folding).
- Puntuación de secuencias existentes sobre un backbone dado (score / negative log-likelihood).
- Generación autoregresiva con orden causal muestreado y soporte de múltiples órdenes de decodificación (`num_decoding_orders`).
- Restricciones de diseño: posiciones fijas, identidades enlazadas, restricciones de aminoácidos por posición y perfiles de secuencia.
- Diseño robusto a ruido de coordenadas (entrenado con 0,02 Å).
- No incluye tool calling, agentes, visión ni capacidades multimodales: es un modelo específico de dominio biológico.

## Casos de uso

- Diseño de proteínas sobre backbones predichos por AlphaFold o modelos de difusión: el entrenamiento con 0,02 Å de ruido hace que el modelo tolere imprecisiones estructurales típicas de estas predicciones.
- Rediseño de secuencias de proteínas experimentales a partir de estructuras cristalográficas o cryo-EM con resolución limitada, donde solo la posición CA es fiable.
- Puntuación y filtrado de bibliotecas de diseños: usar el pipeline `score` con `num_decoding_orders=8` para obtener negative log-likelihood y priorizar candidatos antes de la síntesis.
- Diseño con restricciones para ingeniería de proteínas: fijar posiciones del sitio activo o epítopos mediante posiciones fijas y restricciones de aminoácidos.
- Generación de mutantes para experimentos de escaneo de saturación dirigida a partir de una estructura fija, usando perfiles de secuencia.
- Punto de partida para fine-tuning en pipelines propios de inverse folding, dado el reducido tamaño del checkpoint (1,64 M de parámetros) y su integración con la librería `ofoldx`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 1,64 M de parámetros, el consumo es mínimo para pesos, aunque el coste real depende del tamaño del grafo (número de residuos y 48 vecinos).
- GPU recomendadas: no disponible. Por tamaño de modelo, cualquier GPU convencional (incluso integrada o CPU) debería ser suficiente; no se especifican modelos concretos.
- Cabe en consumer GPU: sí, por tamaño de parámetros; no hay datos oficiales de VRAM.
- Opciones de despliegue: librería `ofoldx` (dependencia obligatoria del modelo); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. El model card cita FLOPs y MACs solo para la variante estándar (0,168 G FLOPs y 0,084 G MACs con el ejemplo sintético pequeño), no para la CA-only.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Ruido de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/proteinmpnn-ca-only-noise002 | CA | 1,642 M | 0,02 Å | AGPL-3.0 | Hugging Face (oteam) |
| oteam/proteinmpnn-ca-only | CA | no disponible | 0,20 Å | no disponible | Hugging Face (oteam) |
| oteam/proteinmpnn | N, CA, C, O | 1,674 M | sin ruido | no disponible | Hugging Face (oteam) |
| oteam/proteinmpnn-noise002 | N, CA, C, O | 1,674 M | 0,02 Å | no disponible | Hugging Face (oteam) |
| ProteinMPNN oficial (dauparas/ProteinMPNN) | N, CA, C, O | ~1,67 M | sin ruido | MIT (según repositorio oficial) | GitHub |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card indica explícitamente que el equipo original no la escribió y que el modelo es una implementación no oficial de ProteinMPNN por el equipo OFoldX.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribución; conviene revisar las implicaciones antes de integrarlo en productos comerciales.
- Modelo CA-only: al usar solo un átomo del backbone, dispone de menos información geométrica que la variante estándar; puede ser menos preciso en escenarios donde N, C y O aportan señal.
- Ruido de entrenamiento fijo (0,02 Å): su robustez frente a estructuras con errores mayores no está caracterizada en la información disponible.
- Riesgo de sobreajuste a los datos de entrenamiento y sesgos en la distribución de proteínas de PDB; no se documentan análisis de sesgo.
- Capacidades de idioma no aplicables: no es un modelo de lenguaje; no se debe usar para tareas de NLP.
- Descargas y likes muy bajos (12 descargas, 0 likes): escasa validación comunitaria.
- No hay benchmarks publicados que respalden su rendimiento frente a la variant estándar ni al modelo oficial.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/proteinmpnn-ca-only-noise002
- Fork oficial de ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Código en OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Paper: https://doi.org/10.1126/science.add2187
- Librería OFoldX: https://ofoldx.valtech.ai/
- Variante CA-only: https://huggingface.co/oteam/proteinmpnn-ca-only
- Variante estándar: https://huggingface.co/oteam/proteinmpnn
