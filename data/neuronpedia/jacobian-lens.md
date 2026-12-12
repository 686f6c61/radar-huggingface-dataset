# neuronpedia/jacobian-lens

## Resumen

`neuronpedia/jacobian-lens` no es un modelo de lenguaje, sino un repositorio de artefactos de interpretabilidad: lentes jacobianas (Jacobian Lens), lentes J++ y R-Lenses preajustadas para una coleccion de modelos de lenguaje concretos. Lo publica Neuronpedia, plataforma dedicada a la visualizacion de caracteristicas internas de redes neuronales, y cada lente permite proyectar las activaciones internas de un modelo en el espacio de su capa de salida para inspeccionar que representaciones estan "leyendo" las capas intermedias.

El repositorio resuelve un problema practico de reproducibilidad: en lugar de que cada investigador tenga que ajustar su propia lente sobre cada modelo (un proceso costoso en GPU), Neuronpedia distribuye los mapas ya calculados y verificados, con creditos explicitos cuando el ajuste lo ha hecho un tercero. Las lentes se entrenan con la libreria de codigo abierto de Anthropic y se ajustan leyendo hasta 1.000 prompts de `Salesforce/wikitext` (`wikitext-103-raw-v1`) de 128 tokens cada uno.

El resultado es relevante ahora porque el interes por la interpretabilidad mecanicista ha crecido con los modelos abiertos de gran tamano, y disponer de lentes preajustadas para familias como Gemma 2, Gemma 3, Llama 3.1/3.3, GPT-OSS, Olmo 3 o DeepSeek permite analizar circuitos y caracteristicas sin partir de cero. El repositorio ocupa 139,1 GB y contiene pesos en formato `.pt` (PyTorch), no safetensors, a pesar de la etiqueta del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefactos de interpretabilidad: mapas lineales por capa, no un modelo generativo) |
| Parametros totales | No disponible (depende del modelo objetivo de cada lente) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (las lentes se ajustan con prompts de 128 tokens) |
| Tipos de cuantizacion | No disponible; los mapas se distribuyen en fp32 y, en algunos casos, convertidos a fp16 |
| Idiomas soportados | No disponible (los prompts de ajuste son de wikitext, predominantemente ingles) |
| Licencia | Mixta (`license: other`, `license_name: mixed`); cada lente puede tener condiciones propias segun su autor |
| Formato de pesos | `.pt` (PyTorch); el Hub lo etiqueta como `safetensors` pero la model card describe ficheros `.pt` |

## Arquitectura y entrenamiento

Cada lente es un conjunto de transformaciones lineales ajustadas por capa que aproximan el jacobiano de la salida respecto a las activaciones ocultas, de modo que permiten mapear una activacion intermedia al vocabulario de salida y leer que tokens "favorece" esa representacion. La implementacion de referencia es la libreria `anthropics/jacobian-lens`, que tambien incluye un visualizador local. El ajuste de Neuronpedia lee hasta 1.000 prompts de `wikitext-103-raw-v1` con 128 tokens por prompt y detiene la optimizacion cuando los mapas dejan de cambiar; el numero efectivo de prompts utilizados varia por modelo (desde 25 en DeepSeek-V4-Flash hasta 861 en Gemma 4 31B).

El repositorio agrupa tres familias de artefactos: Jacobian Lenses (`<modelo>/jlens/`), J++ Lenses y R-Lenses. Algunas lentes fueron ajustadas por terceros, identificados en un fichero `CREDIT.md` junto a cada una, con enlace a los ficheros fuente; Neuronpedia no modifico sus mapas, aunque en algunos casos los convirtio de fp32 a fp16. La cobertura incluye modelos pequenos (gpt2, pythia-70m-deduped, Gemma 3 270M), medianos (Gemma 2 2B/9B, Gemma 3 1B/4B/12B, Llama 3.1 8B, Olmo 3 7B, Dolos-1.5B) y grandes (Gemma 2 27B, Gemma 3 27B, Gemma 4 31B, Llama 3.3 70B, Olmo 3 32B, GPT-OSS 20B, DeepSeek-V4-Flash).

## Capacidades

- Inspeccion de representaciones internas: permite proyectar activaciones de capas ocultas al espacio de vocabulario para interpretar que informacion codifican.
- Analisis de circuitos: facilita el estudio de como fluye la informacion entre capas en modelos transformer.
- Lectura de caracteristicas latentes: soporta tecnicas de interpretabilidad mecanicista sobre modelos abiertos de distintos tamanos y familias.
- Visualizacion interactiva: las lentes Jacobian y J++ pueden explorarse en linea en Neuronpedia (`neuronpedia.org/jlens`).
- Compatibilidad con la libreria de Anthropic: carga y visualizacion local mediante `anthropics/jacobian-lens`.
- Cobertura multi-modelo: lentes para mas de 25 modelos, incluyendo variantes base e instruidas.
- No es un modelo generativo: no realiza generacion de texto, razonamiento, codigo, tool calling ni funciones de agente.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: cargar la lente de Gemma 2 9B y analizar que direcciones de activacion predicen tokens concretos en tareas de completado, sin necesidad de ajustar la lente desde cero.
- Auditoria de modelos en produccion: comparar las representaciones internas de la variante base y la instruida de un mismo modelo (por ejemplo, Gemma 3 4B frente a Gemma 3 4B-it) para detectar cambios inducidos por el ajuste de instrucciones.
- Docencia y divulgacion: usar el visualizador de Neuronpedia con lentes ya ajustadas para explicar como un transformer representa conceptos en capas intermedias sin requerir infraestructura de GPU.
- Desarrollo de nuevas tecnicas de interpretabilidad: emplear las lentes como linea base reproducible frente a la que comparar metodos propios (SAEs, sondas lineales, analisis de atencion).
- Estudio de modelos grandes sin acceso a GPU de gran memoria: aprovechar lentes preajustadas de Llama 3.3 70B o Gemma 4 31B para analizar activaciones capturadas en otro entorno.
- Reproducibilidad de articulos: disponer de los mismos mapas que usa la comunidad para replicar experimentos de lectura de caracteristicas y comparar resultados entre laboratorios.
- Analisis de modelos multilingues o de dominio especifico: aplicar la lente correspondiente a modelos como Olmo 3 o DeepSeek-V4-Flash para estudiar representaciones en corpus distintos del de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de las lentes (por ejemplo, fidelidad de reconstruccion o correlacion con la salida real), solo el numero de prompts empleados en cada ajuste.

## Requisitos de hardware

- VRAM estimada: depende del modelo objetivo y del numero de capas; una lente para un modelo de 7B-9B ocupa del orden de cientos de MB a pocos GB en fp16, mientras que las de modelos de 70B o 31B son considerablemente mayores.
- GPU recomendadas: no se especifican; para cargar y aplicar lentes sobre modelos grandes se recomienda A100 o H100 con suficiente memoria para alojar simultaneamente el modelo y la lente.
- GPU de consumo: las lentes de modelos pequenos (gpt2, pythia-70m, Gemma 3 270M, Gemma 2 2B, Gemma 3 1B/4B) pueden manejarse en RTX 4090 o incluso GPUs con 8-12 GB, siempre que el modelo objetivo quepa en memoria.
- Opciones de despliegue: la libreria `anthropics/jacobian-lens` para carga y visualizacion local; el visualizador web de Neuronpedia para exploracion sin instalacion. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Cobertura de modelos | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neuronpedia/jacobian-lens | Lentes jacobianas, J++ y R-Lenses preajustadas | Mas de 25 modelos (Gemma, Llama, Olmo, GPT-OSS, DeepSeek, etc.) | `.pt` (fp32/fp16) | Mixta | Hugging Face y Neuronpedia |
| Libreria `anthropics/jacobian-lens` | Codigo de ajuste y visualizacion | Cualquier modelo transformer compatible | Codigo Python | No disponible | GitHub |
| SAEs publicados por la comunidad (por ejemplo, Gemma Scope) | Autoencoders dispersos para extraer caracteristicas | Principalmente familia Gemma | Safetensors y otros | Segun publicacion | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni ejecuta tareas de NLP; usarlo como sustituto de un LLM es un error conceptual.
- Cobertura limitada: solo existen lentes para los modelos listados; no hay lentes para arquitecturas no transformer o modelos fuera del catalogo.
- Ajuste con corpus reducido: las lentes de Neuronpedia se ajustan con hasta 1.000 prompts de wikitext en ingles, lo que puede sesgar las representaciones hacia ese dominio y ese idioma.
- Numero de prompts desigual: algunas lentes usan tan solo 25 prompts (DeepSeek-V4-Flash, ajustada por Camila Blank), lo que puede reducir su fidelidad frente a las que usan cientos.
- Licencia mixta: cada lente puede tener condiciones distintas segun su autor; es obligatorio revisar el `CREDIT.md` y la seccion de licencia antes de un uso comercial.
- Cambios de precision no documentados en detalle: algunas lentes de terceros se convirtieron de fp32 a fp16, lo que puede introducir diferencias numericas menores.
- Formato inconsistente: el Hub etiqueta el repositorio como `safetensors`, pero los ficheros descritos son `.pt`; conviene verificar el formato real antes de automatizar cargas.
- Sin benchmarks publicados: no hay metricas objetivas de calidad de las lentes, por lo que su utilidad debe validarse empiricamente en cada caso.
- Riesgo de interpretacion erronea: una lente muestra correlaciones lineales aproximadas, no una explicacion causal completa del comportamiento del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neuronpedia/jacobian-lens
- Explorador de lentes en Neuronpedia: https://neuronpedia.org/jlens
- Libreria de Anthropic para Jacobian Lens: https://github.com/anthropics/jacobian-lens
- Dataset de ajuste: https://huggingface.co/datasets/Salesforce/wikitext
- Perfil de Camila Blank (autora de una lente): https://huggingface.co/camilablank
- Modelo DeepSeek-V4-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Modelo Dolos-1.5B: https://huggingface.co/Poseidon-Research/Dolos-1.5B
- Modelo Gemma 2 27B: https://huggingface.co/google/gemma-2-27b
- Modelo Gemma 2 2B: https://huggingface.co/google/gemma-2-2b
- Modelo Gemma 2 2B-it: https://huggingface.co/google/gemma-2-2b-it
- Modelo Gemma 2 9B: https://huggingface.co/google/gemma-2-9b
- Modelo Gemma 2 9B-it: https://huggingface.co/google/gemma-2-9b-it
- Modelo Gemma 3 12B-pt: https://huggingface.co/google/gemma-3-12b-pt
- Modelo Gemma 3 12B-it: https://huggingface.co/google/gemma-3-12b-it
- Modelo Gemma 3 1B-pt: https://huggingface.co/google/gemma-3-1b-pt
- Modelo Gemma 3 1B-it: https://huggingface.co/google/gemma-3-1b-it
- Modelo Gemma 3 270M: https://huggingface.co/google/gemma-3-270m
- Modelo Gemma 3 270M-it: https://huggingface.co/google/gemma-3-270m-it
- Modelo Gemma 3 27B-pt: https://huggingface.co/google/gemma-3-27b-pt
- Modelo Gemma 3 27B-it: https://huggingface.co/google/gemma-3-27b-it
- Modelo Gemma 3 4B-pt: https://huggingface.co/google/gemma-3-4b-pt
- Modelo Gemma 3 4B-it: https://huggingface.co/google/gemma-3-4b-it
- Modelo Gemma 4 31B: https://huggingface.co/google/gemma-4-31B
- Modelo Gemma 4 E2B: https://huggingface.co/google/gemma-4-E2B
- Modelo Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B
- Modelo GPT-OSS 20B: https://huggingface.co/openai/gpt-oss-20b
- Modelo GPT-2: https://huggingface.co/openai-community/gpt2
- Modelo Llama 3.1 8B: https://huggingface.co/meta-llama/Llama-3.1-8B
- Modelo Llama 3.1 8B-Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo Llama 3.3 70B-Instruct: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Modelo Olmo 3 1025-7B: https://huggingface.co/allenai/Olmo-3-1025-7B
- Modelo Olmo 3 1125-32B: https://huggingface.co/allenai/Olmo-3-1125-32B
- Modelo Pythia 70M deduped: https://huggingface.co/EleutherAI/pythia-70m-deduped
