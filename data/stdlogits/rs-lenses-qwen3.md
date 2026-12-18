# stdlogits/rs-lenses-qwen3

## Resumen

`stdlogits/rs-lenses-qwen3` es un repositorio de lentes lineales de interpretabilidad (R-lens y S-lens) ajustadas sobre la familia Qwen3 de Alibaba, no un modelo generativo. Las lentes son matrices `[d, d]` en fp32 que transforman vectores del residual stream de una capa `L` en un ranking sobre el vocabulario, permitiendo leer qué "dice" o qué "escucha" el modelo en cada punto de su cómputo interno. El paquete cubre once checkpoints: las versiones post-entrenadas y base de Qwen3-0.6B, 1.7B, 4B, 8B y 14B, más el modelo de mezcla de expertos Qwen3-30B-A3B.

La propuesta se apoya en el artículo arXiv:2508.21258 y en el código del repositorio `stdlogits/neuron-lens`. Su relevancia radica en que generaliza el clásico logit lens: la R-lens lee el efecto de las capas posteriores sobre un vector del residual stream (usando la norm final y la matriz de unembedding `W_U`), mientras que la S-lens invierte el sentido y lee qué entradas producen un vector dado (usando la matriz de embeddings `W_E`). Todas las lentes se ajustan con un único estimador sobre los mismos 1.000 documentos web, lo que facilita comparaciones entre tamaños y entre modelos base y post-entrenados.

El repositorio ocupa 68,4 GB y se publica bajo licencia CC-BY-4.0. No incluye pesos del modelo original: para usarlo hay que descargar por separado el checkpoint Qwen3 correspondiente desde Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (matrices `[d, d]` en fp32) ajustadas sobre modelos transformer Qwen3; no es un modelo generativo |
| Parametros totales | No aplica (las lentes son matrices por capa; 67 MB por capa en Qwen3-8B, 2,4 GB por fichero) |
| Parametros activos | No aplica (los modelos base Qwen3-30B-A3B son MoE con 128 expertos por capa de 768 neuronas) |
| Longitud de contexto | No disponible (heredada del modelo Qwen3 base correspondiente) |
| Tipos de cuantizacion | No aplica (ficheros `.pt` en fp32) |
| Idiomas soportados | No disponibles |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Las lentes son estimadores lineales que aproximan transformaciones entre espacios de representación del modelo. La R-lens (`J[L]`) mapea la salida de la capa `L` a la salida de la penúltima capa (el residual que entra en el último bloque), con `J[n-2]` y `J[n-1]` iguales a la identidad; la variante `mid.pt` mapea la entrada de la MLP de la capa `L` a esa misma salida. La S-lens (`K[L]`) hace el recorrido inverso: mapea embeddings de tokens a la entrada de la MLP (`mid.pt`) o a la salida de la capa `L` (`out.pt`). El fichero `scale.pt` guarda la desviación típica por coordenada en la entrada de cada normalización (`in[L]`, `mid[L]`), útil para normalizar lecturas.

Todas las lentes se ajustaron con un único estimador sobre los mismos 1.000 documentos web. El repositorio documenta diferencias split-half por capa (fiabilidad) en el rango 0,00-0,06 según modelo y tipo de lente. Se incluyen además detalles de linaje: Qwen3-4B y Qwen3-0.6B son versiones podadas en anchura de Qwen3-8B y Qwen3-1.7B respectivamente, y los modelos de 0.6B y 1.7B (y sus bases) atan embeddings, de modo que `W_U` y `W_E` son la misma matriz. Qwen3-30B-A3B enruta cada token por 128 expertos de 768 neuronas por capa bajo los pesos del router.

## Capacidades

- Lectura de vectores del residual stream de una capa `L` como distribución sobre tokens mediante la R-lens (`lens.pt`, `mid.pt`).
- Lectura inversa: dado un vector de embedding, identificar qué entradas lo producen mediante la S-lens (`mid.pt`, `out.pt`).
- Normalización por coordenada con `scale.pt` para estabilizar lecturas entre capas.
- Cobertura de once checkpoints Qwen3: 0.6B, 1.7B, 4B, 8B y 14B (post-entrenados y base) más el MoE 30B-A3B.
- Compatibilidad con el dataset `stdlogits/neuron-lens-qwen3`, que contiene lecturas de cada neurona MLP y cabeza de atención a través de estas lentes.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües propias.

## Casos de uso

- Auditoría de mecanismos internos: aplicar la R-lens capa a capa sobre un prompt para observar en qué capa aparece un concepto o una respuesta candidata, útil para depurar comportamientos anómalos en modelos Qwen3 desplegados.
- Análisis de neuronas y cabezas: cruzar las lentes con el dataset `neuron-lens-qwen3` para identificar qué neuronas MLP o cabezas de atención contribuyen a una predicción concreta.
- Comparación base vs. post-entrenado: usar las lentes de Qwen3-8B y Qwen3-8B-Base para medir cómo el post-entrenamiento (RLHF/DPO) desplaza las representaciones internas en capas concretas.
- Estudio de modelos podados: aprovechar que Qwen3-4B es una poda de Qwen3-8B y Qwen3-0.6B de Qwen3-1.7B para comparar lentes entre padre e hijo y evaluar el efecto de la poda en la representación.
- Investigación en MoE: usar la lente de Qwen3-30B-A3B para leer el residual stream pese al enrutamiento por expertos, algo que el logit lens clásico no cubre bien.
- Enseñanza y divulgación de interpretabilidad: reproducir experimentos de logit lens, J-lens y K-lens sobre modelos Qwen3 pequeños (0.6B, 1.7B) que caben en GPU de consumo.
- Validación de pipelines de interpretabilidad: comprobar que una implementación propia de lentes lineales reproduce las matrices publicadas con diferencias split-half dentro del rango 0,00-0,06.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo reporta métricas de fiabilidad split-half de las propias lentes (diferencias por capa en el rango 0,00-0,06 según modelo y tipo), no resultados de tareas estándar como MMLU o HumanEval.

## Requisitos de hardware

- Las lentes en sí son ligeras: 67 MB por capa en Qwen3-8B y 2,4 GB por fichero completo; caben en CPU o en cualquier GPU con unos pocos GB de VRAM.
- Para aplicar las lentes hay que ejecutar el modelo Qwen3 base correspondiente. VRAM estimada en fp16: Qwen3-0.6B ~1,5 GB; Qwen3-1.7B ~3,5 GB; Qwen3-4B ~8 GB; Qwen3-8B ~16 GB; Qwen3-14B ~28 GB; Qwen3-30B-A3B ~60 GB (o menos con cuantización, ya que solo activa una fracción de parámetros).
- GPU recomendadas: RTX 4090 (24 GB) para hasta Qwen3-8B en fp16 o Qwen3-14B cuantizado; A100 40/80 GB o H100 para Qwen3-14B y Qwen3-30B-A3B en precisión completa.
- Modelos de 0.6B y 1.7B caben en GPU de consumo (RTX 3060 12 GB, RTX 4070, etc.) con margen amplio.
- Opciones de despliegue: el repositorio es PyTorch puro; para el modelo base se puede usar transformers, vLLM o llama.cpp, pero las lentes requieren acceso a los estados internos, por lo que en la práctica se usan con transformers y hooks.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Familia | Checkpoints cubiertos | Licencia |
|---|---|---|---|
| `stdlogits/rs-lenses-qwen3` | Qwen3 | 11 (0.6B a 30B-A3B, base y post-entrenado) | cc-by-4.0 |
| `stdlogits/rs-lenses-qwen3.5` | Qwen3.5 | No disponible | No disponible |
| `stdlogits/rs-lenses-gemma-4` | Gemma 4 12B | 1 | No disponible |
| `stdlogits/rs-lenses-olmo-3` | OLMo 3 7B | 1 | No disponible |
| `stdlogits/rs-lenses-pythia` | Pythia | No disponible | No disponible |
| `camilablank/workspace-lenses` | Distintas familias | No disponible | No disponible |

La ventaja de `rs-lenses-qwen3` frente a los otros repositorios de la misma serie es la cobertura: once checkpoints que permiten comparar escalas, linajes de poda y modelos base frente a post-entrenados con el mismo estimador y el mismo corpus de ajuste.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; es un artefacto de interpretabilidad.
- Las lentes son aproximaciones lineales; su fidelidad varía por capa y modelo, con diferencias split-half de hasta 0,06.
- Requiere descargar por separado el checkpoint Qwen3 correspondiente y acceder a sus estados internos, lo que limita el uso a entornos con transformers y hooks.
- El repositorio pesa 68,4 GB; conviene descargar solo la carpeta del modelo de interés.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no cubre los pesos Qwen3 base, que tienen su propia licencia.
- No hay información sobre sesgos, alucinación o idiomas porque las lentes no son un modelo generativo; esos riesgos dependen del Qwen3 subyacente.
- La fiabilidad de las lentes en Qwen3-30B-A3B es la más baja del conjunto (0,00-0,04), lo que refleja la dificultad de ajustar lentes sobre un MoE.
- No se han publicado benchmarks de rendimiento de las lentes frente a alternativas como el logit lens clásico o el J-lens en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stdlogits/rs-lenses-qwen3
- Dataset de lecturas de neuronas: https://huggingface.co/datasets/stdlogits/neuron-lens-qwen3
- Código y método: https://github.com/stdlogits/neuron-lens
- Artículo: https://arxiv.org/abs/2508.21258
- Lentes Qwen3.5: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Lentes Gemma 4 12B: https://huggingface.co/stdlogits/rs-lenses-gemma-4
- Lentes OLMo 3 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Lentes Olmo Hybrid 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid
- Lentes Olmicro: https://huggingface.co/stdlogits/rs-lenses-olmicro
- Lentes Pythia: https://huggingface.co/stdlogits/rs-lenses-pythia
- Referencia de lentes de workspace: https://huggingface.co/camilablank/workspace-lenses
- Modelos base Qwen3: https://huggingface.co/Qwen/Qwen3-0.6B, https://huggingface.co/Qwen/Qwen3-1.7B, https://huggingface.co/Qwen/Qwen3-4B, https://huggingface.co/Qwen/Qwen3-8B, https://huggingface.co/Qwen/Qwen3-14B, https://huggingface.co/Qwen/Qwen3-30B-A3B
