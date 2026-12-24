# stdlogits/rs-lenses-qwen3.5

## Resumen

`stdlogits/rs-lenses-qwen3.5` es un paquete de lentes lineales de interpretabilidad (R-lens y S-lens) para la familia de modelos Qwen3.5 de Alibaba, que combina capas Gated DeltaNet con capas de atención softmax con puerta. No es un modelo generativo en sí, sino un conjunto de matrices de proyección que permiten leer vectores internos del modelo (residual stream, entradas de MLP, salidas de capas) como distribuciones de tokens, tanto hacia delante (qué hace el modelo con un vector) como hacia atrás (qué entradas producen un vector).

El paquete cubre nueve checkpoints de Qwen3.5: las variantes post-entrenadas y base de 0.8B, 2B, 4B y 9B, además del modelo MoE 35B-A3B. Todas las lentes se ajustaron con un único estimador sobre los mismos 1.000 documentos web, con documentos de 128 tokens para las lentes textuales. El repositorio ocupa 30,6 GB en total y se publica bajo licencia MIT.

Su relevancia es práctica para investigadores de mecánica interpretativa: permite aplicar técnicas de logit-lens y Jacobian-lens a arquitecturas híbridas (Gated DeltaNet + atención softmax con puerta) sobre las que no existían utilidades específicas, e incluye lecturas de neuronas MLP, neuronas OV y cabezas de atención catalogadas en el dataset asociado `stdlogits/neuron-lens-qwen3.5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de lentes lineales (matrices de proyeccion fp32) para modelos Qwen3.5, de arquitectura hibrida Gated DeltaNet + atencion softmax con puerta |
| Parametros totales | No aplica (artefacto de interpretabilidad, no un modelo); los modelos base cubiertos van de 0,8B a 35B-A3B |
| Parametros activos | No aplica (el modelo base MoE Qwen3.5-35B-A3B tiene 3B activos segun su denominacion) |
| Longitud de contexto | No disponible para los modelos base; las lentes textuales se ajustaron sobre documentos de 128 tokens |
| Tipos de cuantizacion | No disponible (matrices almacenadas en fp32) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `.pt` (diccionarios de matrices fp32 por capa) |

Cobertura por modelo (capas, dimension `d`, fiabilidad de las lentes entre mitades):

| Modelo | Carpeta | Capas, d | R-lens (salidas, entradas MLP) | S-lens (entradas MLP, salidas) | Escala |
|---|---|---|---|---|---|
| Qwen3.5-0.8B | `qwen3.5-0.8b/` | 24, 1.024 | 0,00-0,02 / 0,00-0,02 | 0,01-0,03 / 0,01-0,03 | 0,00-0,01 |
| Qwen3.5-0.8B-Base | `qwen3.5-0.8b-base/` | 24, 1.024 | 0,00-0,03 / 0,00-0,03 | 0,01-0,03 / 0,01-0,04 | 0,00-0,02 |
| Qwen3.5-2B | `qwen3.5-2b/` | 24, 2.048 | 0,00-0,03 / 0,00-0,03 | 0,01-0,04 / 0,01-0,04 | 0,00-0,02 |
| Qwen3.5-2B-Base | `qwen3.5-2b-base/` | 24, 2.048 | 0,00-0,04 / 0,00-0,04 | 0,01-0,04 / 0,01-0,05 | 0,00-0,02 |
| Qwen3.5-4B | `qwen3.5-4b/` | 32, 2.560 | 0,00-0,04 / 0,00-0,04 | 0,01-0,05 / 0,01-0,05 | 0,00-0,01 |
| Qwen3.5-4B-Base | `qwen3.5-4b-base/` | 32, 2.560 | 0,00-0,04 / 0,00-0,04 | 0,01-0,05 / 0,01-0,05 | 0,00-0,02 |
| Qwen3.5-9B | `qwen3.5-9b/` | 32, 4.096 | 0,00-0,05 / 0,00-0,05 | 0,01-0,05 / 0,01-0,05 | 0,01-0,02 |
| Qwen3.5-9B-Base | `qwen3.5-9b-base/` | 32, 4.096 | 0,00-0,05 / 0,00-0,05 | 0,01-0,05 / 0,01-0,05 | 0,01-0,02 |
| Qwen3.5-35B-A3B | `qwen3.5-35b-a3b/` | 40, 2.048 | 0,00-0,04 / 0,00-0,04 | 0,00-0,06 / 0,00-0,06 | 0,01-0,02 |

## Arquitectura y entrenamiento

Las lentes se construyen sobre la arquitectura de Qwen3.5, que intercala tres capas Gated DeltaNet con una capa de atención softmax con puerta. En una capa DeltaNet, la salida por cabeza de valor se expresa como `o = A v`, donde `A` es la matriz de mezcla de la regla delta (a través de queries, keys, la fuerza de escritura β y el decaimiento); como `A` no depende de `v`, las lentes se definen empujando tangentes a través de ella de forma análoga al patrón de atención softmax. Ambos mecanismos aplican una puerta elementwise a la salida (atención con puerta mediante `σ(gate)`, DeltaNet mediante su normalización de salida y `silu(z)`), lo que convierte cada canal de salida en una unidad con la simetría de una neurona MLP; a estas unidades el autor las denomina neuronas OV.

El ajuste de las lentes se realizó con un único estimador sobre los mismos 1.000 documentos web para toda la familia. Las lentes de texto se ajustaron con documentos de 128 tokens; segun el autor, en modelos DeltaNet las lentes varían menos con la longitud de los documentos que en modelos softmax. Los archivos son diccionarios de matrices fp32 indexadas por capa: `r-lens/lens.pt` mapea la salida de la capa `L` al output de la penúltima capa (con `J[n-2]` y `J[n-1]` igual a la identidad); `r-lens/mid.pt` mapea la entrada de MLP de la capa `L` al output de la penúltima capa; `s-lens/mid.pt` y `s-lens/out.pt` mapean los embeddings de tokens a la entrada de MLP y a la salida de la capa `L`, respectivamente; y `scale.pt` almacena la escala del residual (σ por coordenada) en la entrada de cada normalización. El autor indica además que Qwen3.5-0.8B fue podado a partir de Qwen3.5-2B, y Qwen3.5-4B a partir de Qwen3.5-9B.

## Capacidades

- Lectura hacia delante (R-lens): dado un vector del residual stream en la capa `L`, estima qué tokens haría decir el modelo tras aplicar las capas posteriores, usando la normalización final y la matriz de unembedding `W_U`.
- Lectura hacia atrás (S-lens): dado un vector en la capa `L`, estima qué embeddings de entrada (`W_E`) lo producirían.
- Análisis por componente: permite leer neuronas MLP, neuronas OV y cabezas de atención de los nueve checkpoints citados; el catálogo completo está en el dataset `stdlogits/neuron-lens-qwen3.5`.
- Cobertura de modelos base y post-entrenados, útil para comparar comportamientos antes y después de la fase de post-entrenamiento.
- Incluye mapas de escala del residual por coordenada (`in`, `mid`) para normalizar lecturas entre capas.
- No es un modelo generativo: no soporta generación de texto, tool calling, agentes ni multimodalidad.

## Casos de uso

- Analisis de representaciones latentes en Qwen3.5: aplicar la R-lens a vectores intermedios de la capa `L` para obtener una distribución sobrada de tokens y estudiar en qué capa se forma una predicción concreta, cómodo en modelos de 0,8B y 2B que caben en GPU de consumo.
- Auditoria de prompts y sesgos: usar la S-lens sobre vectores intermedios para identificar qué tokens de entrada activan un componente, lo que ayuda a detectar asociaciones estereotipadas en neuronas concretas.
- Estudios de componentes individuales: leer neuronas MLP, neuronas OV y cabezas de atención con las lentes para documentar su función, apoyándose en el catálogo publicado en el dataset asociado.
- Investigación sobre arquitecturas híbridas: comparar la evolución de las representaciones en capas Gated DeltaNet frente a capas de atención softmax, ya que las lentes exponen ambos tipos por separado.
- Comparativa post-entrenamiento: aplicar las lentes a Qwen3.5-2B y Qwen3.5-2B-Base (u otras parejas) sobre el mismo prompt para medir cómo cambia la trayectoria de representaciones entre capas antes y después del ajuste.
- Reproducción de análisis de mecánica interpretativa: replicar estudios de logit-lens o Jacobian-lens con el estimador del autor sobre los 1.000 documentos de ajuste, y extenderlos a otros conjuntos.
- Detección de circuitos en modelos MoE: usar Qwen3.5-35B-A3B con las lentes para analizar la representación en las 40 capas de un modelo con 3B parámetros activos por token, cuando se dispone de hardware para inferencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta las diferencias entre mitades (fiabilidad) por capa, recogidas en la tabla de cobertura anterior, con valores que van de 0,00 a 0,06.

## Requisitos de hardware

- Las lentes en sí son matrices fp32 de `[d, d]` por capa; para almacenamiento, el repositorio completo ocupa 30,6 GB, repartidos entre los nueve modelos cubiertos. El análisis de un modelo concreto solo requiere cargar su carpeta, de tamaño proporcional a `capas × d²`.
- El modelo base debe ejecutarse para extraer activaciones: Qwen3.5-0.8B y 2B se pueden cargar en GPU de consumo (RTX 4090, RTX 3090) en fp16/bf16 sin problemas; 4B y 9B requieren tarjetas de 24 GB o más en bf16 (o cuantización para hacerlos caber en 24 GB); Qwen3.5-35B-A3B, con 3B activos, requiere GPUs de alta capacidad (A100, H100) o configuración con offload.
- Opciones de despliegue: no se especifican en la model card; la extracción de activaciones debe hacerse con el framework original de cada checkpoint (transformers/Hugging Face), y las lentes se cargan como tensores PyTorch (`torch.load`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Paquete de lentes | Familia cubierta | Modelos incluidos | Licencia |
|---|---|---|---|
| `stdlogits/rs-lenses-qwen3.5` (este) | Qwen3.5 (hibrida DeltaNet + atencion) | 9 checkpoints: 0.8B a 9B (base y post) + 35B-A3B | MIT |
| `stdlogits/rs-lenses-qwen3` | Qwen3 | no disponible | MIT (segun Paquete de lentes similares) |
| `stdlogits/rs-lenses-gemma-4` | Gemma 4 12B | 1 modelo | MIT (segun Paquete de lentes similares) |
| `stdlogits/rs-lenses-olmo-3` | OLMo 3 7B | 1 modelo | MIT (segun Paquete de lentes similares) |
| `stdlogits/rs-lenses-olmo-hybrid` | Olmo Hybrid 7B | 1 modelo | MIT (segun Paquete de lentes similares) |
| `stdlogits/rs-lenses-olmicro` y `rs-lenses-pythia` | Olmicro y Pythia | no disponible | MIT (segun Paquete de lentes similares) |

Los distintos paquetes comparten estimador, número de documentos de ajuste (1.000) y convenciones; la diferencia principal es el modelo destapado, con lo que las comparaciones entre familias son directas.

## Limitaciones y advertencias

- Las lentes son aproximaciones lineales de transformaciones no lineales (atención, MLP, normalización); las lecturas pueden degradarse en capas concretas y los valores de fiabilidad entre mitades (hasta 0,06) indican ruido no despreciable.
- Las lentes de texto se ajustaron con documentos de 128 tokens; su validez en contextos mucho más largos no está verificada, aunque el autor indica que los modelos DeltaNet son menos sensibles a la longitud.
- El ajuste sobre 1.000 documentos web introduce un sesgo de dominio: fuera de registros similares, la calidad de las lecturas puede empeorar.
- No se proporciona pipeline ni plantillas de chat; no es un artefacto listo para inferencia generativa.
- El autor reporta internamente referencias a secciones (§N) de su informe, pero los datos completos dependen de documentación en GitHub que no se ha reproducido íntegramente en la model card.
- Aunque la licencia del paquete es MIT, el uso de los modelos Qwen3.5 subyacentes se rige por sus propias licencias; compruebe las condiciones de cada checkpoint base antes de redistribuir combinaciones.
- El modelo 0,8B procede de poda de 2B y el 4B de poda de 9B: los análisis estructurales sobre los modelos podados pueden no ser directamente extrapolables a los modelos de los que derivan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Dataset asociado: https://huggingface.co/datasets/stdlogits/neuron-lens-qwen3.5
- Código y metodología: https://github.com/stdlogits/neuron-lens
- Paper de referencia: https://arxiv.org/abs/2508.21258
- Paquetes de lentes relacionados: https://huggingface.co/stdlogits/rs-lenses-qwen3, https://huggingface.co/stdlogits/rs-lenses-gemma-4, https://huggingface.co/stdlogits/rs-lenses-olmo-3, https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid, https://huggingface.co/stdlogits/rs-lenses-olmicro, https://huggingface.co/stdlogits/rs-lenses-pythia
- Modelos base: https://huggingface.co/Qwen/Qwen3.5-0.8B, https://huggingface.co/Qwen/Qwen3.5-0.8B-Base, https://huggingface.co/Qwen/Qwen3.5-2B, https://huggingface.co/Qwen/Qwen3.5-2B-Base, https://huggingface.co/Qwen/Qwen3.5-4B, https://huggingface.co/Qwen/Qwen3.5-4B-Base, https://huggingface.co/Qwen/Qwen3.5-9B, https://huggingface.co/Qwen/Qwen3.5-9B-Base, https://huggingface.co/Qwen/Qwen3.5-35B-A3B
