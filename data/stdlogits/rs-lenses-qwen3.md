# stdlogits/rs-lenses-qwen3

## Resumen

`stdlogits/rs-lenses-qwen3` no es un modelo de lenguaje generativo, sino un conjunto de lentes lineales (R-lens y S-lens) entrenadas sobre la familia Qwen3 de Alibaba, tanto variantes post-entrenadas como base, incluido el modelo MoE Qwen3-30B-A3B. Una lente lineal convierte un vector interno del modelo (salida de una capa, entrada a un MLP o embedding de token) en un ranking sobre el vocabulario, lo que permite interpretar qué "diría" el modelo si se leyera ese estado intermedio.

El paquete cubre once checkpoints: Qwen3-0.6B, 1.7B, 4B, 8B, 14B (post-entrenados y base) y Qwen3-30B-A3B. El repositorio ocupa 68,4 GB e incluye matrices fp32 por capa de tamaño `[d, d]`, donde `d` es la anchura del modelo (de 1.024 a 5.120 dimensiones). Todas las lentes se ajustaron con un mismo estimador sobre 1.000 documentos web.

La relevancia es de investigación en interpretabilidad mecanística: las lentes propuestas (R-lens, que lee lo que el flujo residual hace decir al modelo tras las capas posteriores, y S-lens, que lee qué entradas producen un vector dado) se aplican junto al dataset `stdlogits/neuron-lens-qwen3`, que contiene la lectura de cada neurona MLP y cabeza de atención de estos modelos a través de dichas lentes. La licencia es MIT y el código y los métodos están publicados en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (matrices `[d, d]`) ajustadas sobre modelos transformer de la familia Qwen3 (dense y MoE) |
| Parametros totales | No aplica al artefacto; depende del modelo base (de 0,6B a 30B-A3B) |
| Parametros activos | No aplica (Qwen3-30B-A3B base tiene 3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (matrices almacenadas en fp32) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `.pt` (diccionarios de tensores PyTorch fp32) |

## Arquitectura y entrenamiento

Cada carpeta por modelo contiene cinco archivos. `r-lens/lens.pt` almacena `J[L]`, que mapea la salida de la capa `L` a la salida de la penúltima capa (el residual que entra en el último bloque), con `J[n-2]` y `J[n-1]` iguales a la identidad. `r-lens/mid.pt` mapea la entrada del MLP de la capa `L` a la salida de la penúltima capa. `s-lens/mid.pt` y `s-lens/out.pt` mapean los embeddings de token a la entrada del MLP y a la salida de la capa `L`, respectivamente. Por último, `scale.pt` guarda la desviación típica por coordenada en la entrada de cada normalización (`in[L]` y `mid[L]`).

El ajuste se realizó con un único estimador sobre el mismo corpus de 1.000 documentos web para los once modelos. Las lentes se leen con la norma final y la matriz de desanclaje `W_U` del modelo (R-lens) o con la matriz de embeddings `W_E` (S-lens). En los modelos de 0,6B, 1,7B y 4B (post-entrenados y base) los embeddings están atados, de modo que `W_U` y `W_E` son la misma matriz. Qwen3-4B y Qwen3-0.6B derivan de Qwen3-8B y Qwen3-1.7B por poda de anchura, por lo que existen tres linajes y no cinco tamaños independientes. En Qwen3-30B-A3B el router enruta cada token por 128 expertos de 768 neuronas por capa y las reglas de derivación respetan la derivada verdadera del router.

El repositorio publica además, por modelo, diferencias split-half por capa como medida de fiabilidad, con valores típicos entre 0,00 y 0,06 según archivo y capa (por ejemplo, Qwen3-8B: 0,01–0,05 en R-lens y 0,00–0,05 en S-lens).

## Capacidades

- Lectura del flujo residual de una capa intermedia como ranking de tokens mediante la norma final y `W_U` del modelo base.
- Lectura inversa: dado un vector en una capa, recuperar qué embeddings de entrada lo producen.
- Soporte de los once checkpoints de la familia Qwen3, incluidos los modelos base sin post-entrenamiento.
- Soporte del modelo MoE Qwen3-30B-A3B con 128 expertos por capa.
- Fiabilidad split-half por capa publicada para cada archivo.
- Integración con el dataset `stdlogits/neuron-lens-qwen3`, que contiene la lectura por neurona MLP y cabeza de atención.
- Métricas de escala por coordenada (`scale.pt`) para normalizar activaciones.
- No es un modelo generativo: no produce texto ni acepta prompts de chat.

## Casos de uso

- Investigación de interpretabilidad en capas intermedias: aplicar R-lens sobre la salida de la capa `L` de Qwen3-8B para obtener el ranking de tokens que el residual predice tras las capas restantes, útil para estudiar cómo se forma la predicción final.
- Análisis de neuronas MLP y cabezas de atención: cruzar `r-lens/mid.pt` y `s-lens/mid.pt` con el dataset `neuron-lens-qwen3` para atribuir a cada neurona o cabeza un conjunto de tokens de entrada y salida.
- Detección de representaciones sesgadas: la S-lens recupera qué tokens de entrada activan un vector; permite localizar asociaciones estereotipadas en capas concretas sin necesidad de generar texto.
- Comparación entre linajes y post-entrenamiento: aplicar las mismas lentes a Qwen3-8B y Qwen3-8B-Base (o a 4B frente a 8B, dado el linaje por poda) para medir cómo cambia la geometría residual con el ajuste.
- Estudio de enrutamiento en MoE: en Qwen3-30B-A3B, leer la entrada del MLP por experto con R-lens y S-lens para analizar qué tokens activan cada experto y cómo se especializan.
- Normalización de activaciones en pipelines de análisis: usar `scale.pt` para estandarizar coordenadas antes de comparar capas o modelos de distinta anchura (1.024, 2.048, 2.560, 4.096 y 5.120 dimensiones).
- Validación metodológica de lentes: las diferencias split-half publicadas por capa sirven para acotar la incertidumbre de las lecturas en estudios reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo de calidad que aporta la model card son las diferencias split-half por capa, que oscilan entre 0,00 y 0,06 según modelo, archivo y capa (por ejemplo, Qwen3-0.6B: 0,01–0,05 en R-lens; Qwen3-30B-A3B: 0,00–0,04 en R-lens y 0,00–0,03 en S-lens).

## Requisitos de hardware

- VRAM estimada para el artefacto: las matrices son fp32 de `[d, d]` por capa, 67 MB por capa en Qwen3-8B y 2,4 GB por archivo en ese modelo. El repositorio completo ocupa 68,4 GB en disco.
- Para aplicar una lente a un modelo hay que cargar además el modelo base correspondiente (Qwen3-0.6B a Qwen3-14B o Qwen3-30B-A3B), cuyos requisitos de VRAM no se detallan en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no disponible; las dimensiones de las matrices (hasta 5.120x5.120 por capa) sugieren que un modelo de 8B o 14B con sus lentes completas puede acercarse a los límites de GPUs de consumo de 24 GB, pero no hay datos confirmados.
- Opciones de despliegue: el artefacto es un conjunto de tensores `.pt` de PyTorch, por lo que se cargaría con PyTorch y el código del repositorio GitHub. No es desplegable en vLLM, llama.cpp, Ollama ni TGI porque no contiene pesos de modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Cobertura | Formato | Licencia |
|---|---|---|---|---|
| `stdlogits/rs-lenses-qwen3` | Lentes R y S | 11 checkpoints Qwen3 (0,6B a 30B-A3B) | `.pt` fp32 | MIT |
| `stdlogits/rs-lenses-qwen3.5` | Lentes R y S | Familia Qwen3.5 | `.pt` | MIT |
| `stdlogits/rs-lenses-gemma-4` | Lentes R y S | Gemma 4 12B | `.pt` | MIT |
| `stdlogits/rs-lenses-olmo-3` | Lentes R y S | OLMo 3 7B | `.pt` | MIT |
| `stdlogits/rs-lenses-pythia` | Lentes R y S | Familia Pythia | `.pt` | MIT |
| `camilablank/workspace-lenses` | Lentes de trabajo | No disponible | No disponible | No disponible |

No hay benchmarks comparativos publicados en la información disponible entre estas lentes; la comparación se limita a cobertura de familias y formato.

## Limitaciones y advertencias

- El artefacto no es un modelo de lenguaje: no genera texto ni puede usarse como asistente, chatbot o pipeline de inferencia generativa.
- Las lentes son aproximaciones lineales del efecto de las capas posteriores; las diferencias split-half de hasta 0,06 indican variabilidad por capa que conviene tener en cuenta al interpretar lecturas finas.
- Están ajustadas sobre 1.000 documentos web; su comportamiento fuera de ese dominio no está documentado.
- Los nombres de capas y archivos dependen de la convención del código de `stdlogits/neuron-lens`; una carga incorrecta de `J[L]` o de las escalas invalida la lectura.
- En Qwen3-30B-A3B las lentes deben aplicarse por experto y teniendo en cuenta las reglas de enrutamiento del router; tratarlo como un dense daría lecturas erróneas.
- La licencia MIT cubre el artefacto, pero el uso de los pesos base de Qwen3 y de los modelos derivados de ellos está sujeto a las licencias de sus respectivos repositorios.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta, por lo que no hay evidencia pública de validación externa.
- El tamaño de 68,4 GB y las matrices fp32 por capa implican requisitos de disco y memoria no triviales en equipos de investigación modestos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stdlogits/rs-lenses-qwen3
- Dataset de lecturas por neurona: https://huggingface.co/datasets/stdlogits/neuron-lens-qwen3
- Código y métodos: https://github.com/stdlogits/neuron-lens
- Paper referenciado (etiqueta `arxiv:2508.21258`): https://arxiv.org/abs/2508.21258
- Lentes para Qwen3.5: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Lentes para Gemma 4 12B: https://huggingface.co/stdlogits/rs-lenses-gemma-4
- Lentes para OLMo 3 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Lentes para Olmo Hybrid 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid
- Lentes para Olmicro: https://huggingface.co/stdlogits/rs-lenses-olmicro
- Lentes para Pythia: https://huggingface.co/stdlogits/rs-lenses-pythia
- Modelos base: https://huggingface.co/Qwen/Qwen3-0.6B, https://huggingface.co/Qwen/Qwen3-0.6B-Base, https://huggingface.co/Qwen/Qwen3-1.7B, https://huggingface.co/Qwen/Qwen3-1.7B-Base, https://huggingface.co/Qwen/Qwen3-4B, https://huggingface.co/Qwen/Qwen3-4B-Base, https://huggingface.co/Qwen/Qwen3-8B, https://huggingface.co/Qwen/Qwen3-8B-Base, https://huggingface.co/Qwen/Qwen3-14B, https://huggingface.co/Qwen/Qwen3-14B-Base, https://huggingface.co/Qwen/Qwen3-30B-A3B
- Referencia de formato de lentes: https://github.com/camilablank/workspace-lenses
