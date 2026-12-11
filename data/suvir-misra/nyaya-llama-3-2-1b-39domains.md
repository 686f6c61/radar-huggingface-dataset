# Suvir-Misra/Nyaya-Llama-3.2-1B-39Domains

## Resumen

Nyaya-Llama-3.2-1B-39Domains es un ajuste fino de Llama-3.2-1B-Instruct (en su variante ya cuantizada a 4 bits por mlx-community) orientado a razonamiento jurídico sobre derecho indio y, en particular, sobre el impuesto sobre bienes y servicios (GST). Lo desarrolla Suvir-Misra y se distribuye en formato MLX de 4 bits, lo que lo hace ejecutable en hardware Apple Silicon. El modelo parte de una base muy pequena (1.235.814.400 parametros totales) y busca un comportamiento especializado mediante un pipeline de fusion de pesos y entrenamiento por etapas, no mediante escalado de parametros.

La propuesta tecnica combina la fusion de pesos preexistentes (adaptadores locales de GST y checkpoints de derecho indio de Hugging Face) mediante DARE-TIES y "Darwin V7", seguida de tres etapas: SFT con DoRA multi-fuente, DPO anclado a referencias con entrenamiento contrastivo negativo, y interpolacion WiSE-FT. El autor reporta una puntuacion de 20/25 (80,0 %) en un benchmark propio de 25 casos multi-dominio denominado ColdWeight.

Es relevante ahora como ejemplo de especializacion agresiva sobre un modelo tiny: demuestra que tecnicas de fusion de pesos y alineamiento por preferencias pueden producir un asistente de dominio acotado con un coste computacional minimo, aunque con las limitaciones inherentes a una base de 1B parametros y a una evaluacion todavia muy reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado sobre la variante Instruct 4-bit de MLX |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (formato MLX); no se documentan otras variantes |
| Idiomas soportados | ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-1B-Instruct, un transformer decoder-only denso de aproximadamente 1.230 millones de parametros. Sobre esa base, el autor aplica una fusion de pesos y adaptadores preexistentes (adaptadores locales de GST y checkpoints de derecho indio de Hugging Face) mediante DARE-TIES combinado con un procedimiento denominado Darwin V7. El resultado se somete a un entrenamiento en tres etapas.

La etapa 1 consiste en SFT multi-fuente con DoRA sobre los corpus `nyaya_coldweight`, el conjunto de 39 dominios `Moe-from-scratch/trinity` y ejercicios estatutarios dirigidos, seguido de "souping" de checkpoints con SWA. La etapa 2 aplica DPO anclado a referencias junto con entrenamiento contrastivo negativo orientado a abstenerse estrictamente cuando no hay base, a citar fuentes con marcadores del tipo `[SRC-i]` y a respetar plazos estatutarios, con replay de SFT. La etapa 3 realiza una interpolacion WiSE-FT evaluada sobre el benchmark ColdWeight de 25 casos. No se especifican el numero de tokens de entrenamiento ni la composicion detallada de los datasets.

## Capacidades

- Generacion de texto conversacional en ingles con especializacion en derecho indio y GST.
- Razonamiento juridico sobre 39 dominios normativos segun el autor.
- Citas de fuentes mediante marcadores `[SRC-i]` como mecanismo de grounding.
- Abstención estricta ante preguntas fuera de su base documental (entrenada explicitamente en la etapa 2).
- Manejo de plazos estatutarios y referencias temporales normativas.
- Capacidades heredadas de Llama-3.2-1B-Instruct: generacion de texto general e instrucciones.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento explicito (etiquetas think), vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Consulta de GST para pequenas empresas: el modelo puede responder preguntas sobre tipos, registros y plazos del impuesto sobre bienes y servicios indio, apoyandose en los corpus de GST usados en el SFT.
- Primera linea de triaje legal: clasificar consultas de ciudadanos en una de las 39 areas cubiertas y derivar al especialista adecuado, aprovechando la abstención estricta cuando la consulta queda fuera de dominio.
- Asistencia a estudiantes de derecho indio: explicacion de conceptos estatutarios y plazos con citas `[SRC-i]` que permiten verificar la fuente.
- Generacion de borradores con trazabilidad: redactar respuestas preliminares que incluyan referencias normativas, utiles como punto de partida para revision humana.
- Despliegue local en portatiles Apple Silicon: al estar en formato MLX 4-bit y pesar 0,8 GB, puede ejecutarse en un Mac sin GPU dedicada para prototipos y demos offline.
- Filtrado y enrutamiento en pipelines RAG: usar el modelo como componente de bajo coste para decidir si una consulta es de dominio juridico indio antes de invocar un modelo mayor.
- Evaluacion comparativa de tecnicas de fusion: sirve como caso de estudio reproducible de DARE-TIES, DoRA, DPO y WiSE-FT sobre un modelo tiny.

## Benchmarks y rendimiento

El unico dato publicado por el autor es una evaluacion propia sobre el benchmark ColdWeight de 25 casos multi-dominio:

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ColdWeight (25 casos, derecho indio multi-dominio) | Diverse Mixed Boost, lambda = 1,00 | 20/25 (80,0 %) |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El benchmark ColdWeight es de creacion propia del autor y no es directamente comparable con evaluaciones externas.

## Requisitos de hardware

- VRAM estimada: al estar cuantizado a 4 bits y pesar 0,8 GB el repositorio, la inferencia requiere del orden de 1 GB de memoria, mas overhead de runtime.
- GPU recomendadas: no aplica en sentido estricto; el formato MLX esta pensado para Apple Silicon (series M1, M2, M3, M4). En GPU NVIDIA seria necesario reconvertir los pesos.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de memoria tras conversion, y de forma nativa en Mac con memoria unificada.
- Opciones de despliegue: libreria MLX (mlx-lm) como via principal; para otros entornos habria que convertir los pesos a safetensors estandar o GGUF, lo que no esta documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyaya-Llama-3.2-1B-39Domains | 1,23 B | no disponible | Derecho indio y GST | llama3.2 | MLX 4-bit en Hugging Face |
| Llama-3.2-1B-Instruct | 1,23 B | 128k (segun model card original de Meta) | Generalista | llama3.2 | Multiples formatos |
| Modelos juridicos indios de mayor tamano | no disponible | no disponible | Derecho indio | variable | variable |

La comparacion con alternativas especializadas en derecho indio no esta disponible en la informacion proporcionada. Frente a Llama-3.2-1B-Instruct, la diferencia principal es la especializacion y el formato MLX 4-bit, no el tamano ni el contexto.

## Limitaciones y advertencias

- Base de solo 1,23 B parametros: capacidad de razonamiento y conocimiento factual muy limitada en comparacion con modelos de 7B o superiores.
- Evaluacion sobre 25 casos propios: la puntuacion del 80 % no es evidencia solida de calidad general y no ha sido validada de forma independiente.
- Riesgo de alucinacion juridica: a pesar del entrenamiento en abstención, un modelo de este tamano puede inventar articulos, plazos o referencias normativas.
- Solo ingles: no cubre otros idiomas oficiales de India ni castellano.
- Contexto no documentado: se desconoce la ventana efectiva tras el ajuste, lo que limita el diseno de aplicaciones con documentos largos.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse antes de produccion.
- Formato MLX: dependencia de hardware Apple Silicon o de conversion manual para otros entornos.
- Sin datos de sesgos: no se documenta evaluacion de sesgos ni de robustez frente a entradas adversarias.
- No apto como sustituto de asesoramiento juridico profesional: cualquier salida debe pasar por revision humana cualificada.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suvir-Misra/Nyaya-Llama-3.2-1B-39Domains
- Modelo base: https://huggingface.co/mlx-community/Llama-3.2-1B-Instruct-4bit
- Resultados de evaluacion: https://huggingface.co/Suvir-Misra/Nyaya-Llama-3.2-1B-39Domains/blob/main/eval_39domains_1b_results.txt
- Libreria MLX: https://github.com/ml-explore/mlx
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
