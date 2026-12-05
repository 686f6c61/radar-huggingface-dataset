# stdlogits/rs-lenses-pythia

## Resumen

`stdlogits/rs-lenses-pythia` no es un modelo de lenguaje generativo, sino un conjunto de lentes lineales (linear lenses) de interpretabilidad para la familia Pythia de EleutherAI. Concretamente, contiene dos tipos de transformaciones lineales: la R-lens, que proyecta un vector del residual stream en la capa L hacia la salida de la penúltima capa (lo que el modelo "diría" tras las capas posteriores), y la S-lens, que proyecta los embeddings de tokens hacia la entrada del MLP o la salida de una capa concreta (qué entradas producen ese vector).

El repositorio cubre siete tamanos de Pythia (14m, 70m, 160m, 410m, 1b, 1.4b y 2.8b), todos modelos GPT-NeoX entrenados sobre el mismo orden de datos, lo que los hace especialmente utiles para estudios de interpretabilidad comparativa entre escalas. Las lentes se ajustaron con un unico estimador sobre los mismos 1.000 documentos web, en fp16, y permiten leer cada neurona MLP y cada cabeza de atencion de estos modelos.

La relevancia es metodologica: facilita el analisis mecanicista de redes transformer sin reentrenar lentes por modelo, y estandariza el formato de ficheros (compatible con el layout de `camilablank/workspace-lenses`). El tamano del repo es de 6,6 GB, dominado por las matrices `[d, d]` en fp32 por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (R-lens y S-lens) sobre modelos GPT-NeoX (Pythia) |
| Parametros totales | No aplica (artefactos de interpretabilidad); modelos base de 14M a 2,8B |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (heredada de Pythia, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (matrices en fp32; ajuste en fp16) |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.pt` (dicts de matrices fp32 por capa) |

## Arquitectura y entrenamiento

Las lentes son transformaciones lineales de dimension `[d, d]` por capa, donde `d` es la anchura del modelo base. La R-lens (`J[L]`) mapea la salida de la capa L al output de la penúltima capa (el residual que entra en el ultimo bloque), y se aplica con la norm final y el unembedding `W_U` del modelo. La S-lens (`K[L]`) mapea los embeddings de tokens `W_E` hacia la entrada del MLP o la salida de la capa L. Los ficheros `r-lens/lens.pt`, `r-lens/mid.pt`, `s-lens/mid.pt` y `s-lens/out.pt` siguen el layout de `camilablank/workspace-lenses`, con campos `J`/`K`, `n_prompts`, `source_layers`, `d_model` y `provenance`.

El ajuste se realizo con un unico estimador sobre 1.000 documentos web, en fp16 (el dtype de entrenamiento de Pythia). La model card detalla reglas especificas para Pythia: el rsqrt de LayerNorm se trata como en RMSNorm manteniendo el centrado (hay que centrar la fila o escritura antes de leerla, y centrar `J_L h` antes de la norm final); el MLP es ungated (`W_out GELU(W_in x + b_in) + b_out`), con un polo por neurona leido a traves de su fila de entrada. El fichero `scale.pt` guarda la desviacion tipica por coordenada en la entrada de cada norm.

## Capacidades

- Lectura de vectores del residual stream: la R-lens convierte un vector de la capa L en un ranking de tokens que refleja lo que el modelo produciria tras las capas posteriores.
- Lectura inversa de entradas: la S-lens identifica que tokens de embedding producen un vector dado en la entrada del MLP o en la salida de una capa.
- Analisis de neuronas MLP: cada neurona se puede leer a traves de su fila de entrada y su escritura.
- Analisis de cabezas de atencion: la escritura de una cabeza se lee con `r-lens/lens.pt` y `s-lens/out.pt`.
- Comparacion entre escalas: siete tamanos de Pythia entrenados sobre el mismo orden de datos permiten estudios controlados de scaling de interpretabilidad.
- Metrica de fiabilidad: diferencias split-half por capa incluidas en `provenance` (p. ej., 0,01-0,48 para R-lens en pythia-2.8b).
- No es un modelo generativo: no soporta tool calling, agentes ni generacion de texto por si mismo.

## Casos de uso

- Analisis mecanicista de neuronas MLP: leer la direccion de entrada y la escritura de cada neurona en cualquier capa de Pythia para identificar que conceptos codifica, usando `r-lens/mid.pt` y `s-lens/out.pt`.
- Estudio de circuitos de atencion: descomponer la escritura de cada cabeza de atencion en la salida de su capa y proyectarla con la R-lens para ver que tokens favorece.
- Investigacion de scaling en interpretabilidad: comparar como cambia la fiabilidad de las lentes (diferencias split-half) entre 14M y 2,8B parametros sobre el mismo corpus de 1.000 documentos.
- Validacion de hipotesis sobre el residual stream: comprobar si un vector intermedio "contiene" un token concreto proyectandolo con la R-lens y el unembedding del modelo.
- Docencia y divulgacion: ilustrar el funcionamiento del logit lens, el J-lens y sus variantes R/S sobre modelos publicos y bien documentados como Pythia.
- Reproducibilidad de estudios: reutilizar el formato estandar (`workspace-lenses`) para comparar hallazgos con las lentes de Qwen3, Gemma 4 u OLMo 3 publicadas por el mismo autor.
- Auditoria de sesgos internos: inspeccionar que tokens se activan en capas intermedias ante prompts sensibles, sin necesidad de generar texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta diferencias split-half por capa como medida de fiabilidad de las lentes:

| Modelo | Capas, d | R-lens (salidas, entradas MLP) | S-lens (a entradas MLP, a salidas) |
|---|---|---|---|
| pythia-14m | 6, 128 | 0,01-0,01 / 0,01-0,04 | 0,00-0,04 / 0,01-0,04 |
| pythia-70m | 6, 512 | 0,01-0,02 / 0,01-0,02 | 0,00-0,02 / 0,01-0,02 |
| pythia-160m | 12, 768 | 0,01-0,03 / 0,01-0,03 | 0,00-0,03 / 0,00-0,04 |
| pythia-410m | 24, 1.024 | 0,01-0,05 / 0,01-0,05 | 0,00-0,05 / 0,00-0,05 |
| pythia-1b | 16, 2.048 | 0,01-0,08 / 0,01-0,09 | 0,00-0,09 / 0,00-0,09 |
| pythia-1.4b | 24, 2.048 | 0,01-0,22 / 0,01-0,25 | 0,00-0,25 / 0,00-0,25 |
| pythia-2.8b | 32, 2.560 | 0,01-0,48 / 0,01-0,53 | 0,00-0,53 / 0,00-0,53 |

## Requisitos de hardware

- VRAM para inferencia: las lentes son matrices fp32 de `[d, d]` por capa; para pythia-2.8b son 26 MB por capa y 0,8 GB por fichero, por lo que caben en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: no se requiere hardware especializado; una RTX 3060 o superior es suficiente para cargar las lentes. Para ejecutar el modelo base Pythia asociado se necesita VRAM segun su tamano (pythia-2.8b en fp16 requiere aproximadamente 5,6 GB).
- Cabe en GPU consumer: si, todas las lentes y los modelos base hasta 2.8b.
- Opciones de despliegue: los ficheros `.pt` se cargan con PyTorch; el codigo de metodos esta en el repositorio GitHub `stdlogits/neuron-lens`. No hay soporte declarado para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelos base | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|
| stdlogits/rs-lenses-pythia | Pythia 14m-2.8b (7 tamanos) | CC-BY-4.0 | `.pt` (fp32) | Hugging Face |
| stdlogits/rs-lenses-qwen3 | Qwen3 | CC-BY-4.0 (segun repo) | `.pt` | Hugging Face |
| stdlogits/rs-lenses-gemma-4 | Gemma 4 12B | CC-BY-4.0 (segun repo) | `.pt` | Hugging Face |
| stdlogits/rs-lenses-olmo-3 | OLMo 3 7B | CC-BY-4.0 (segun repo) | `.pt` | Hugging Face |
| camilablank/workspace-lenses | Distintos | No disponible | `.pt` (layout compatible) | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; es un artefacto de analisis.
- Las lentes se ajustaron sobre 1.000 documentos web, por lo que pueden no generalizar a dominios muy alejados (codigo, matematicas, lenguas no inglesas).
- La fiabilidad decae con el tamano: en pythia-2.8b las diferencias split-half llegan a 0,48-0,53, lo que indica ruido considerable en capas concretas.
- Las reglas de LayerNorm requieren centrado manual de filas y escrituras; un uso incorrecto produce lecturas sesgadas.
- El repositorio esta en construccion: pythia-6.9b aun no esta disponible y el contenido puede cambiar.
- Licencia CC-BY-4.0 permite uso comercial con atribucion, pero no se especifican restricciones adicionales sobre los modelos base Pythia (que tienen su propia licencia Apache 2.0).
- No hay garantias de sesgo ni de alucinacion en sentido generativo, pero las lecturas pueden reflejar sesgos presentes en el corpus de ajuste.
- No se declaran idiomas soportados; la utilidad depende del modelo base y del corpus de ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/rs-lenses-pythia
- Dataset de neuronas: https://huggingface.co/datasets/stdlogits/neuron-lens-pythia
- Codigo y metodos: https://github.com/stdlogits/neuron-lens
- Lentes Qwen3: https://huggingface.co/stdlogits/rs-lenses-qwen3
- Lentes Qwen3.5: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Lentes Gemma 4 12B: https://huggingface.co/stdlogits/rs-lenses-gemma-4
- Lentes OLMo 3 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Layout de referencia: https://huggingface.co/camilablank/workspace-lenses
- Paper citado (arXiv:2508.21258): https://arxiv.org/abs/2508.21258
- Pythia 6.9b: https://huggingface.co/EleutherAI/pythia-6.9b
