# rouskinlab/Albatross

## Resumen

Albatross es un modelo de lenguaje enmascarado (masked language model) especializado en ARN, desarrollado por el Rouskin Lab de la Harvard Medical School. Se trata de un ajuste por continuacion del preentrenamiento (continued pretraining) de RiNALMo-giga, con 650 millones de parametros, sobre 50.000 secuencias diversas de sitios internos de entrada al ribosoma (IRES) de picornavirus.

El modelo infiere estructura secundaria de ARN y contactos terciarios de largo alcance unicamente a partir de la secuencia, mediante mapas de dependencia de perturbacion mononucleotidica que requieren 3N + 1 pasadas hacia delante y calculan desplazamientos en log2-odds. Segun el autor, alcanza una precision comparable a la sondaje quimico *in cellulo*.

Su relevancia actual radica en que demuestra que un modelo entrenado solo con secuencia puede revelar la logica estructural de los IRES, con aplicaciones directas en virologia y diseno de ARN. El repositorio incluye pesos en `float32` sin perdida listos para inferencia y un checkpoint completo de PyTorch Lightning, y se acompana de un atlas con 75.229 estructuras de IRES precalculadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo masked language model basado en RiNALMo-giga |
| Parametros totales | 650 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible (modelo de secuencias de ARN, no de lenguaje natural) |
| Licencia | Apache-2.0 para el codigo; parametros subyacentes de RiNALMo bajo CC BY 4.0 |
| Formato de pesos | safetensors (`albatross.safetensors`, 2,60 GB) y checkpoint PyTorch Lightning (`.ckpt`, 7,81 GB) |

## Arquitectura y entrenamiento

Albatross parte de RiNALMo-giga (Penic et al., *Nat Commun* 16, 5671, 2025) y continua su preentrenamiento como modelo de lenguaje enmascarado sobre 50.000 secuencias de IRES de picornavirus. El objetivo de entrenamiento es de tipo masked language modeling sobre nucleotidos. El checkpoint publicado corresponde a la epoca 5, paso 39.096, del entrenamiento `extendedIRESv1`.

La innovacion tecnica principal no esta en la arquitectura sino en el procedimiento de extraccion de estructura: a partir de la secuencia se generan mapas de dependencia de perturbacion mononucleotidica mediante 3N + 1 pasadas hacia delante del modelo, que se convierten en desplazamientos de log2-odds. Los valores por defecto del articulo para extraer estructura binaria son α = 3, τ = 0,11 y γ = 4 (divisor de normalizacion 20,0), seguidos de un emparejamiento de Blossom de Edmonds y una eliminacion voraz de pseudoknots. No se informa de uso de RLHF, DPO ni datos de interaccion humana.

## Capacidades

- Modelado de lenguaje enmascarado sobre secuencias de ARN.
- Inferencia de estructura secundaria de ARN a partir de la secuencia, sin datos de sondaje experimental.
- Prediccion de contactos terciarios de largo alcance mediante mapas de dependencia de perturbacion.
- Extraccion de estructura binaria con emparejamiento de Blossom de Edmonds y eliminacion de pseudoknots.
- Generacion de mapas de dependencia mononucleotidica con 3N + 1 pasadas hacia delante.
- Analisis de IRES de picornavirus.
- No dispone de soporte de tool calling, agentes, vision ni audio.
- No se documentan capacidades multilingues en el sentido habitual: el dominio es la secuencia de ARN.

## Casos de uso

- Anotacion estructural de IRES virales: dada una secuencia de IRES, el modelo genera un mapa de dependencia y deriva la estructura secundaria con los parametros α, τ y γ del articulo, sin necesidad de sondaje quimico.
- Cribado de variantes en IRES: perturbaciones mononucleotidicas sistematicas permiten evaluar el efecto estructural de mutaciones puntuales en miles de secuencias de forma computacional.
- Priorizacion de candidatos para validacion experimental: el atlas con 75.229 estructuras precalculadas permite seleccionar constructos antes de ensayos de sondaje quimico o mutagensis.
- Analisis de contactos terciarios de largo alcance: los desplazamientos en log2-odds de pares de nucleotidos alejados en la secuencia sirven para proponer contactos que no se ven en la estructura secundaria.
- Integracion en pipelines bioinformaticos: el CLI del repositorio incluye subcomandos `dependency_map`, `filters`, `blossom` y `metrics`, lo que permite encadenar la inferencia con filtros y evaluacion de forma reproducible.
- Estudio comparativo de familias de IRES de picornavirus: al haberse entrenado sobre 50.000 secuencias diversas de IRES, el modelo puede usarse para comparar patrones estructurales entre secuencias y detectar motivos conservados.
- Docencia y visualizacion: el espacio interactivo de Hugging Face permite obtener predicciones en vivo sin instalacion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card afirma que la precision es comparable a la del sondaje quimico *in cellulo*, pero no se proporcionan cifras concretas ni comparaciones tabuladas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en `float32` ocupan 2,60 GB, por lo que se requiere al menos ese espacio mas la memoria de activaciones; no se publican cifras oficiales de VRAM pico.
- Coste computacional del metodo: la extraccion de un mapa de dependencia exige 3N + 1 pasadas hacia delante para una secuencia de N nucleotidos, de modo que el coste crece linealmente con la longitud pero con un factor elevado de pasadas por secuencia.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una GPU con 8-16 GB de memoria seria suficiente para los pesos, pero el autor no indica modelos concretos.
- Encaje en GPU de consumo: no confirmado por el autor; los pesos de 2,60 GB en `float32` son compatibles con GPUs de consumo de gama media-alta, siempre que la memoria de activaciones lo permita.
- Opciones de despliegue: el repositorio se instala con `pip install -e .` y expone un CLI propio; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Albatross | 650 M | no disponible | Apache-2.0 (codigo) / CC BY 4.0 (parametros RiNALMo) | Hugging Face, GitHub, HF Space |
| RiNALMo-giga | no disponible | no disponible | CC BY 4.0 | GitHub del LBCB-SCI |
| Otros modelos de ARN | no disponible | no disponible | no disponible | no disponible |

Albatross es un continuado de RiNALMo-giga, por lo que ambos comparten arquitectura y tamano de parametros; la diferencia es el preentrenamiento adicional sobre 50.000 secuencias de IRES de picornavirus. No hay datos suficientes en la informacion proporcionada para comparar resultados numericos con modelos alternativos.

## Limitaciones y advertencias

- Sesgo de dominio: el ajuste se realizo sobre 50.000 secuencias de IRES de picornavirus, por lo que el rendimiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion estructural: la prediccion de contactos terciarios derivada de mapas de dependencia puede producir pares no reales; la model card no reporta tasas de falsos positivos.
- Restriccion de longitud: no se documenta la longitud maxima de secuencia soportada, y el coste de 3N + 1 pasadas por secuencia limita el uso en secuencias largas.
- Licencia dual: el codigo es Apache-2.0, pero los parametros subyacentes de RiNALMo estan bajo CC BY 4.0, lo que exige atribucion en uso comercial.
- Sin datos de cuantizacion: no hay pesos en GGUF ni versiones cuantizadas publicadas, lo que dificulta el despliegue en entornos con poca memoria.
- Repositorio con 10,4 GB: ademas de los pesos de inferencia (2,60 GB), el checkpoint completo de 7,81 GB incluye estados del optimizador y no es necesario para inferencia.
- Modelo de secuencias de ARN: no es un modelo de lenguaje natural y no debe evaluarse con benchmarks de texto como MMLU o HumanEval.
- Advertencia de madurez: el preprint es de 2026 y la model card no incluye evaluaciones externas independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rouskinlab/Albatross
- Espacio interactivo: https://huggingface.co/spaces/Bongrand/albatross
- Atlas de IRES: https://albatrossrna.org/
- Codigo y CLI: https://github.com/rouskinlab/Albatross
- Preprint en bioRxiv: https://doi.org/10.64898/2026.05.19.726202
- Preprint (URL directa): https://www.biorxiv.org/content/early/2026/05/20/2026.05.19.726202
- Repositorio de RiNALMo: https://github.com/lbcb-sci/RiNALMo
- Articulo de RiNALMo: https://doi.org/10.1038/s41467-025-60872-5
