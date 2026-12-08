# stdlogits/rs-lenses-qwen3

## Resumen

`stdlogits/rs-lenses-qwen3` no es un modelo generativo, sino un paquete de lentes lineales de interpretabilidad (R-lens y S-lens) ajustadas para toda la familia Qwen3 de Qwen: desde las variantes densas de 0,6B, 1,7B, 4B, 8B y 14B (tanto post-entrenadas como base) hasta el modelo de mezcla de expertos Qwen3-30B-A3B. Cada lente es una matriz lineal que transforma un vector interno del modelo en un ranking sobre el vocabulario, lo que permite leer qué "dice" el modelo en una capa intermedia concreta.

La R-lens lee lo que un vector del flujo residual en la capa L provoca en la salida una vez aplicadas las capas posteriores (usando la normalización final y la matriz de desanclaje W_U). La S-lens hace el camino inverso: identifica qué entradas del vocabulario colocan un vector en la capa L (usando la matriz de embeddings W_E). Ambas se ajustan con un único estimador sobre los mismos 1.000 documentos web, lo que hace comparables las lecturas entre modelos y capas.

El interés actual de este artefacto es metodológico: proporciona una infraestructura estandarizada para analizar el comportamiento interno de los modelos Qwen3, incluida la lectura de cada neurona MLP y cada cabeza de atención (publicadas como dataset aparte). Está vinculado al artículo arXiv:2508.21258 y al repositorio `stdlogits/neuron-lens`. No obstante, el repositorio ocupa 244,6 GB, lo que refleja el coste de almacenar matrices de ancho completo por capa para once modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Lentes lineales (matrices densas por capa) aplicadas sobre modelos transformer Qwen3 |
| Parámetros totales | No aplica: no es un modelo generativo; las lentes son matrices [d, d] por capa |
| Parámetros activos | No aplica (aunque cubre un modelo MoE, Qwen3-30B-A3B, con 128 expertos por capa) |
| Longitud de contexto | No aplica al artefacto; heredada del modelo base subyacente (Qwen3) |
| Tipos de cuantización | No disponible (matrices almacenadas en fp32) |
| Idiomas soportados | No disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | `.pt` (diccionarios de matrices fp32 por capa: `lens.pt`, `mid.pt`, `out.pt`, `scale.pt`) |

## Arquitectura y entrenamiento

El artefacto contiene dos familias de lentes lineales. La R-lens (`J[L]`) mapea la salida de la capa L al vector residual que entra en el último bloque (la penúltima capa), con `J[n-2]` y `J[n-1]` iguales a la identidad. La variante `mid.pt` mapea la entrada del MLP de la capa L a esa misma salida penúltima. La S-lens (`K[L]`) mapea los embeddings de tokens a la entrada del MLP (`mid.pt`) o a la salida de la capa (`out.pt`). Además, `scale.pt` guarda la desviación típica por coordenada en la entrada de cada normalización (`in[L]` y `mid[L]`), necesaria para interpretar las lecturas.

Todas las lentes de los once modelos se ajustaron con un único estimador sobre los mismos 1.000 documentos web, lo que garantiza comparabilidad entre tamaños y linajes. Cada fichero es un diccionario de matrices fp32 indexadas por capa, con tamaño [d, d] para un modelo de anchura d y n capas (por ejemplo, 67 MB por capa y 2,4 GB por fichero en Qwen3-8B). La model card detalla las diferencias split-half por capa como medida de fiabilidad, con valores típicamente entre 0,00 y 0,06 según modelo y lente. Se documenta también que Qwen3-4B y Qwen3-0.6B son podas de anchura de Qwen3-8B y Qwen3-1.7B respectivamente, y que los modelos pequeños atan sus embeddings (W_U y W_E son la misma matriz).

## Capacidades

- Lectura de vectores residuales intermedios como distribuciones sobre el vocabulario (R-lens).
- Lectura inversa: identificar qué tokens de entrada producen un vector dado en una capa (S-lens).
- Análisis por capa de todos los modelos Qwen3 cubiertos: 28 capas en 0,6B y 1,7B; 36 en 4B y 8B; 40 en 14B; 48 en 30B-A3B.
- Lectura de cada neurona MLP y cada cabeza de atención mediante el dataset asociado `stdlogits/neuron-lens-qwen3`.
- Soporte para modelos densos post-entrenados y base, permitiendo comparar el efecto del post-entrenamiento en las representaciones internas.
- Soporte para el modelo de mezcla de expertos Qwen3-30B-A3B, con enrutamiento por token a 128 expertos de 768 neuronas por capa.
- No genera texto ni realiza tareas de razonamiento, código o visión: es una herramienta de análisis.

## Casos de uso

- Interpretabilidad mecanicista de Qwen3: usar la R-lens para inspeccionar qué tokens "predice" el modelo en cada capa y localizar dónde se forma una decisión concreta.
- Análisis de circuitos neuronales: combinar la S-lens y la R-lens para trazar qué entradas activan una neurona MLP o una cabeza de atención y qué salida produce, usando el dataset de neuronas asociado.
- Comparación base vs. post-entrenado: las lentes ajustadas sobre los mismos documentos permiten medir cómo cambia la legibilidad de las representaciones tras el ajuste por instrucciones y RLHF en Qwen3-8B frente a Qwen3-8B-Base.
- Estudio de poda de anchura: comparar las lentes de Qwen3-4B con las de Qwen3-8B (su modelo padre) para evaluar qué información se conserva tras la poda.
- Auditoría de modelos en producción: leer capas intermedias para detectar representaciones asociadas a sesgos o contenidos problemáticos antes de que lleguen a la salida final.
- Investigación en seguridad y alineación: analizar el flujo residual en modelos con etiquetas think para estudiar cómo se representa el razonamiento intermedio en capas profundas.
- Análisis de mezcla de expertos: estudiar el enrutamiento de Qwen3-30B-A3B leyendo la contribución de expertos concretos a través de las lentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta diferencias split-half por capa como medida de fiabilidad de las lentes (rangos entre 0,00 y 0,06 según modelo y lente), que no constituyen benchmarks de rendimiento de tareas.

## Requisitos de hardware

- Almacenamiento: el repositorio completo ocupa 244,6 GB; conviene descargar solo las carpetas de los modelos de interés.
- Memoria para carga: cada fichero de lentes de Qwen3-8B pesa 2,4 GB (67 MB por capa); los de modelos mayores escalan con d² y el número de capas.
- GPU: no requiere GPU para el uso básico de las matrices; para aplicar las lentes sobre activaciones del modelo base se necesita la VRAM del modelo subyacente (Qwen3-0.6B cabe en cualquier GPU consumer; Qwen3-14B requiere cuantización o GPUs de 24 GB o más; Qwen3-30B-A3B necesita al menos 24-48 GB según cuantización).
- Despliegue: las lentes se cargan con PyTorch (`torch.load`); el modelo base se sirve con vLLM, llama.cpp, Ollama o TGI según el caso.
- Latencia y throughput: no disponibles; dependen enteramente del modelo base y del pipeline de extracción de activaciones.

## Comparativa con modelos similares

| Artefacto | Modelos cubiertos | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| `stdlogits/rs-lenses-qwen3` | 11 variantes Qwen3 (0,6B a 30B-A3B) | R-lens y S-lens lineales, estimador único sobre 1.000 documentos | cc-by-4.0 | Hugging Face |
| `stdlogits/rs-lenses-qwen3.5` | Familia Qwen3.5 | Mismo método | cc-by-4.0 | Hugging Face |
| `stdlogits/rs-lenses-gemma-4` | Gemma 4 12B | Mismo método | cc-by-4.0 | Hugging Face |
| `stdlogits/rs-lenses-olmo-3` | OLMo 3 7B | Mismo método | cc-by-4.0 | Hugging Face |
| `camilablank/workspace-lenses` | No disponible | Lentes de espacio de trabajo; referencia metodológica citada | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para tareas de texto, código o razonamiento; solo para análisis interno de los modelos Qwen3.
- Las lentes son aproximaciones lineales: las diferencias split-half de hasta 0,06 indican cierta variabilidad según capa, por lo que las lecturas deben interpretarse con cautela.
- El ajuste se realizó sobre 1.000 documentos web; el comportamiento puede degradarse en dominios muy distintos (código, matemáticas, multilingüe).
- La R-lens de esta versión termina en la penúltima capa (§30), no en la última; hay que tenerlo en cuenta al comparar con lecturas de la capa final.
- El repositorio de 244,6 GB exige planificar la descarga por carpetas; descargar todo es inviable en la mayoría de entornos.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero conviene verificar las licencias de los modelos Qwen3 subyacentes para el uso combinado.
- No se documentan sesgos propios del artefacto, pero las lentes reflejan los sesgos de los modelos base sobre los que se ajustaron.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/rs-lenses-qwen3
- Dataset de neuronas: https://huggingface.co/datasets/stdlogits/neuron-lens-qwen3
- Repositorio de código y métodos: https://github.com/stdlogits/neuron-lens
- Artículo: https://arxiv.org/abs/2508.21258
- Lentes para Qwen3.5: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Lentes para Gemma 4 12B: https://huggingface.co/stdlogits/rs-lenses-gemma-4
- Lentes para OLMo 3 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Lentes para Pythia: https://huggingface.co/stdlogits/rs-lenses-pythia
- Referencia metodológica: https://huggingface.co/camilablank/workspace-lenses
