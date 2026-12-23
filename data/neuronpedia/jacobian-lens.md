# neuronpedia/jacobian-lens

## Resumen

`neuronpedia/jacobian-lens` no es un modelo de lenguaje generativo, sino un repositorio de lentes de interpretabilidad (Jacobian Lenses, J++ Lenses y R-Lenses) preajustadas para decenas de modelos abiertos concretos. Lo publica Neuronpedia, la plataforma de interpretabilidad mecanicista conocida por su explorador de características y circuitos, y se apoya en la librería `jacobian-lens` de Anthropic para el ajuste y la carga de los mapas.

El problema que resuelve es la falta de artefactos reutilizables para analizar representaciones internas: en lugar de que cada investigador recalcule los mapas jacobianos de un modelo, este repositorio entrega los ficheros `.pt` ya ajustados y verificados para modelos como Gemma 2 y 3, Llama 3.1 y 3.3, GPT-2, GPT-OSS-20b, Olmo 3, Pythia o DeepSeek-V4-Flash. Es relevante ahora porque el ecosistema de interpretabilidad se está estandarizando alrededor de lentes y diccionarios de características, y disponer de artefactos comparables entre familias de modelos reduce el coste de reproducir experimentos.

El repositorio ocupa 139,1 GB, agrupa lentes con licencia mixta (`other`) y suma 141 likes con 0 descargas registradas en el momento de la consulta. Cada lente se ajusta leyendo hasta 1.000 prompts de `Salesforce/wikitext` (`wikitext-103-raw-v1`) de 128 tokens cada uno, deteniéndose cuando los mapas dejan de cambiar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: artefactos de interpretabilidad (mapas jacobianos) para modelos transformer de terceros |
| Parametros totales | No disponible (depende del modelo base al que corresponde cada lente) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los ajustes usan prompts de 128 tokens) |
| Tipos de cuantizacion | No disponible; los mapas se distribuyen en fp32 y algunos se convierten a fp16 |
| Idiomas soportados | No disponibles |
| Licencia | `other` / `mixed` (ver enlace de licencia en la model card) |
| Formato de pesos | Ficheros `.pt` (PyTorch) con sufijos `_jacobian_lens.pt` y `_jacobian_lens_cblank.pt`; etiqueta `safetensors` en el repo |
| Tamano del repositorio | 139,1 GB |
| Modelos cubiertos | Gemma 2 (2b, 9b, 27b, variantes base e instruct), Gemma 3 (270m, 1b, 4b, 12b, 27b, base e instruct), Gemma 4 (E2B, E4B, 31B), Llama 3.1-8B, Llama 3.1-8B-Instruct, Llama 3.3-70B-Instruct, GPT-2, GPT-OSS-20b, Olmo 3 (7B, 32B), Pythia-70m-deduped, Dolos-1.5B, DeepSeek-V4-Flash |
| Tipo de lentes incluidas | `jacobian_lens`, `jpp_lens`, `r_lens` |

## Arquitectura y entrenamiento

Los artefactos son lentes jacobianas: mapas que aproximan cómo un cambio en una activación intermedia de un transformer se propaga hasta la capa de salida, permitiendo proyectar representaciones internas al espacio de vocabulario y leer qué tokens se ven favorecidos en cada capa. Se generan con la librería `jacobian-lens` de Anthropic, que también sirve para cargar la lente y ejecutar el visualizador local. El repositorio incluye además J++ Lenses y R-Lenses, variantes del mismo marco de análisis.

El procedimiento de ajuste que describe la model card es iterativo: se leen hasta 1.000 prompts de `Salesforce/wikitext` (`wikitext-103-raw-v1`) de 128 tokens y se detiene el proceso cuando los mapas dejan de cambiar. El número real de prompts empleados varía mucho entre lentes: desde 25 en la de DeepSeek-V4-Flash ajustada por Camila Blank y 64 en la de Dolos-1.5B ajustada por bubskee, hasta 861 en Gemma-4-31B, 844 en Gemma-3-12b-it y 828 en Gemma-3-27b-it. Las lentes marcadas como "Neuronpedia" fueron ajustadas por el propio equipo; las de otros autores se conservan sin modificar los mapas, aunque algunas se convirtieron de fp32 a fp16, y cada una lleva un `CREDIT.md` con autoría y enlace a los ficheros originales.

## Capacidades

- Exploración de representaciones internas de modelos transformer mediante proyección al espacio de vocabulario por capa.
- Compatibilidad con tres familias de lentes: Jacobian Lens, J++ Lens y R-Lens.
- Cobertura de una docena de familias de modelos, incluidas variantes base e instruct, lo que permite comparar el mismo modelo antes y después del ajuste de instrucciones.
- Integración con el visualizador local de la librería `jacobian-lens` de Anthropic.
- Exploración interactiva en la web de Neuronpedia (`neuronpedia.org/jlens`).
- Trazabilidad de autoría mediante ficheros `CREDIT.md` por lente.
- No ofrece generación de texto, tool calling, capacidades de agente, visión ni audio: es un conjunto de artefactos de análisis, no un modelo servible.

## Casos de uso

- Investigación en interpretabilidad mecanicista: cargar la lente de un modelo concreto con la librería de Anthropic y proyectar activaciones de una capa intermedia al vocabulario para identificar qué tokens se anticipan en cada profundidad, sin recalcular los mapas.
- Auditoría de modelos instruct frente a base: comparar las lentes de `gemma-3-4b-pt` y `gemma-3-4b-it`, o de `llama3.1-8b` y `llama3.1-8b-it`, para localizar capas donde el ajuste de instrucciones desplaza las representaciones.
- Análisis de seguridad y alineamiento: inspeccionar en qué capas aparecen representaciones asociadas a tokens sensibles o a comportamientos no deseados, usando la lente como sonda barata antes de diseñar intervenciones.
- Reproducibilidad de experimentos: partir de los mismos mapas ya ajustados y con número de prompts documentado, de modo que dos grupos obtengan resultados comparables sobre el mismo modelo base.
- Estudio de escalado entre tamanos: recorrer la serie Gemma 3 (270m, 1b, 4b, 12b, 27b) con lentes ajustadas con el mismo pipeline y el mismo dataset para estudiar cómo evolucionan las representaciones con el número de parámetros.
- Docencia y formación técnica: usar el visualizador local y la demo de Neuronpedia para mostrar de forma práctica cómo se lee una activación intermedia en un transformer.
- Comparación entre familias: contrastar GPT-2, Pythia-70m, Llama 3.1-8B, Olmo 3 y GPT-OSS-20b con artefactos homogéneos para estudiar diferencias de estructura representacional entre arquitecturas y recetas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta métricas de rendimiento, precisión de las lentes ni comparaciones cuantitativas con otras herramientas de interpretabilidad.

## Requisitos de hardware

- El repositorio completo ocupa 139,1 GB en disco; conviene descargar solo las carpetas de los modelos que se vayan a analizar.
- Para cargar una lente y ejecutar el visualizador local se necesita, además del espacio de la lente, memoria suficiente para el modelo base correspondiente: GPT-2 o Pythia-70m caben en cualquier GPU consumer; Gemma 3-270m, 1b, 4b y Gemma 2-2b caben en GPUs de 8-24 GB; modelos de 8-12B requieren 16-24 GB en fp16 o menos con cuantización; los de 27B, 31B, 32B y 70B exigen GPUs de 48-80 GB (A100, H100) o descarga en CPU.
- El ajuste de nuevas lentes es más costoso que la carga: implica lecturas repetidas de hasta 1.000 prompts de 128 tokens y cálculo de mapas jacobianos, por lo que se recomienda GPU de centro de datos para modelos grandes.
- Opciones de despliegue: la librería `jacobian-lens` de Anthropic para carga y visualizador local, y la web de Neuronpedia para exploración sin infraestructura propia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo servible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo de artefacto | Cobertura de modelos | Licencia | Disponibilidad |
|---|---|---|---|---|
| `neuronpedia/jacobian-lens` | Lentes jacobianas, J++ y R-Lenses preajustadas | Gemma 2/3/4, Llama 3.1/3.3, GPT-2, GPT-OSS-20b, Olmo 3, Pythia, Dolos, DeepSeek-V4-Flash | `other` / `mixed` | Hugging Face y Neuronpedia |
| Librería `jacobian-lens` de Anthropic | Código para ajustar y cargar lentes | Cualquiera que el usuario ajuste | No disponible en la información proporcionada | GitHub |
| SAEs de Neuronpedia / Gemma Scope | Diccionarios de características dispersas | Principalmente familia Gemma | No disponible en la información proporcionada | Hugging Face y Neuronpedia |

La diferencia principal frente a un SAE es que la lente jacobiana no descompone la activación en características dispersas, sino que la proyecta al vocabulario; frente a la librería de Anthropic, este repositorio aporta los mapas ya calculados y con autoría documentada, lo que ahorra el coste de ajuste.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde prompts y no debe desplegarse como servicio de inferencia.
- La licencia es `other` con nombre `mixed`: cada lente puede heredar restricciones del modelo base y del autor que la ajustó, por lo que hay que revisar el enlace de licencia y el `CREDIT.md` antes de cualquier uso comercial o redistribución.
- Los ajustes se hicieron con un máximo de 1.000 prompts de 128 tokens de `wikitext-103-raw-v1`; lentes ajustadas con muy pocos prompts (25 en DeepSeek-V4-Flash, 64 en Dolos-1.5B, 125 en Llama-3.3-70B-Instruct) son sustancialmente menos fiables que las de 800 o más.
- Algunas lentes se convirtieron de fp32 a fp16, lo que introduce una pérdida de precisión numérica no cuantificada en la model card.
- La calidad de la lente está acotada por la del modelo base: los modelos pequeños (Pythia-70m, Gemma 3-270m) ofrecen representaciones menos ricas.
- No hay métricas publicadas de fidelidad de las lentes ni comparaciones con alternativas, de modo que la validez de cada mapa debe verificarse en el caso de uso concreto.
- El tamaño del repositorio (139,1 GB) complica la descarga completa y el almacenamiento en entornos con espacio limitado.
- No se declaran idiomas soportados ni sesgos conocidos; el corpus de ajuste es wikitext en inglés, lo que puede sesgar las lentes hacia ese idioma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neuronpedia/jacobian-lens
- Licencia: https://huggingface.co/neuronpedia/jacobian-lens#license
- Explorador de lentes en Neuronpedia: https://neuronpedia.org/jlens
- Librería Jacobian Lens de Anthropic: https://github.com/anthropics/jacobian-lens
- Dataset de ajuste: https://huggingface.co/datasets/Salesforce/wikitext
