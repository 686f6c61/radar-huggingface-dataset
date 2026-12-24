# ThakiCloud/eg2-text-hybrid-119m

## Resumen

EG2-Text-Hybrid-119M es un checkpoint de embeddings de texto derivado de `google/embeddinggemma-2` y publicado por ThakiCloud. Se trata de una cuantizacion mixta orientada al tamano del fichero de pesos (119 MB), no al numero de parametros: el sufijo "119M" indica megabytes del fichero `model.safetensors`, mientras que el modelo base declara 110.451.736 parametros en los metadatos del Hub.

La propuesta tecnica es una asignacion de precision desigual: las capas lineales del transformer se cuantizan a 4 bits con GPTQ asimetrico (grupo 64) y toda la tabla de tokens (262.144 filas) baja a 2 bits mediante RTN asimetrico. Como el vocabulario concentra aproximadamente la mitad de los pesos de la torre de texto, esta combinacion ocupa lo mismo que un checkpoint uniforme de 3 bits pero obtiene mejores resultados en el conjunto de evaluacion del autor.

Es relevante porque permite sustituir el codificador de consultas de un sistema de recuperacion cuyo indice ya existe en BF16 sin reindexar, manteniendo el fichero de pesos por debajo de 120 MB. El autor advierte explicitamente de que, si ese limite de tamano no es una restriccion dura, conviene usar variantes mayores de la misma familia (`eg2-text-hybrid-129m` o `eg2-text-q4`), ya que la perdida de calidad frente al receta de 4 bits es medible y sustancial en recuperacion multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de texto (derivado de `google/embeddinggemma-2`, backbone + token embedder cuantizados), cuantizacion mixta `eg2-quant-v2` |
| Parametros totales | 110.451.736 (metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Lineales del transformer: 4-bit GPTQ asimetrico, grupo 64 (llm-compressor 0.14.0, dampening 0.1, orden de activaciones estatico); tabla de embeddings: 2-bit RTN asimetrico, grupo 64. Media efectiva de 3,51 bits por parametro (payload + escalas de grupo) |
| Idiomas soportados | Coreano (ko), ingles (en) y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` con formato propietario `eg2-quant-v2` (leido por el `eg2_quant.py` incluido en el repositorio); 119.152.312 bytes |

Datos adicionales del fichero: SHA-256 del payload `97883b88e7339d9888a9efff495594a959a5a72f48b0e647175a97ab467f92e4`; modelo base fijado en el commit `914f7f89142e33e77833254d9c9b90c3cef7303b`; tamano del repositorio 0,2 GB.

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una cuantizacion del modelo base `google/embeddinggemma-2`, y el alcance de la cuantizacion cubre unicamente la torre de texto (backbone y token embedder). La innovacion es la asignacion de precision, no la arquitectura: en EmbeddingGemma 2 la tabla de vocabulario contiene cerca de la mitad de los pesos de la torre de texto, de modo que un checkpoint uniforme de 3 bits gasta el mismo presupuesto por parametro en el transformer y en el vocabulario. Esta version reparte 4 bits al transformer y 2 bits al vocabulario, alcanzando el mismo presupuesto de bytes.

El proceso de cuantizacion emplea llm-compressor 0.14.0 con GPTQ asimetrico, grupo de 64 a lo largo de la dimension de entrada, dampening 0,1, orden de activaciones estatico y un conjunto de calibracion de 256 frases en coreano. Los embeddings de tokens se cuantizan por RTN asimetrico a 2 bits con grupo 64. El autor senala que, segun su medicion, el transformer con GPTQ mejora ligeramente frente a la misma asignacion con RTN en 7 de 8 celdas, pero ninguna supera el doble de la dispersion entre construcciones, por lo que ese efecto debe leerse solo como direccional. El miembro de 129 MB de la familia anade, ademas, un rescate selectivo de filas: restaura 4 bits en el 30 % de las filas del vocabulario con mayor producto de frecuencia de token por error de reconstruccion a 2 bits.

## Capacidades

- Extraccion de embeddings de texto (`pipeline_tag: feature-extraction`) para busqueda semantica y recuperacion densa.
- Recuperacion de documentos multilingues: consultas en 16 idiomas contra un corpus en ingles.
- Recuperacion de codigo en ambos sentidos: descripcion a funcion y funcion a descripcion.
- Funcionamiento asimetrico: las consultas se codifican con el modelo cuantizado y se buscan sobre un indice generado con el modelo base en BF16, sin necesidad de reindexar.
- Manejo de identificadores poco frecuentes: el vocabulario de 262.144 filas cubre piezas del tokenizador estratificadas, evaluado con negativos duros de misma plantilla.
- Uso en dispositivos con presupuesto de memoria muy ajustado (`on-device`), gracias a un fichero de pesos de 119 MB.
- Endpoints compatibles con la libreria `transformers` (`endpoints_compatible`).
- No dispone de generacion de texto, tool calling, modo de razonamiento ni capacidades de vision o audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Sustitucion del codificador de consultas en un sistema RAG existente: si el indice ya esta construido con `google/embeddinggemma-2` en BF16, este checkpoint puede reemplazar solo la codificacion de la consulta, reduciendo el fichero de pesos de 152,5 MB (receta q4) a 119 MB y manteniendo compatibilidad con el indice, gracias a la evaluacion asimetrica que el autor realiza precisamente en ese escenario.
- Busqueda documental multilingue con presupuesto de tamano: permite consultas en coreano, ingles u otros 14 idiomas del conjunto FLORES-200 contra un corpus en ingles, con retencion de vecinos @10 de 0,707 en el corte multilingue.
- Recuperacion de codigo en asistentes de desarrollo: indexar funciones y docstrings y recuperar funciones a partir de descripciones, o viceversa, con 0,848 y 0,817 de retencion @10 respectivamente en las pruebas del autor.
- Despliegue en dispositivos con memoria limitada: aplicaciones de escritorio o moviles que integren un buscador sobre notas, correos o ficheros locales y necesiten cargar el codificador dentro de unos cientos de MB de RAM.
- Deduplicacion y agrupacion de textos en canales con restriccion de almacenamiento: calcular embeddings de articulos, tickets o registros para agrupar duplicados antes de almacenar el indice.
- Clasificacion por similitud con prototipos: comparar la consulta frente a conjuntos cerrados de etiquetas o ejemplos etiquetados cuando el coste por vector debe ser minimo.
- Evaluacion comparativa de estrategias de cuantizacion: el repositorio documenta el protocolo (6 construcciones por brazo, medianas, criterio de doble dispersion) y sirve de referencia reproducible para experimentos de asignacion de bits en vocabularios grandes.

## Benchmarks y rendimiento

Los numeros del autor son pares **margen / retencion de vecinos @10**, evaluados de forma asimetrica (consultas cuantizadas contra corpus BF16) y reportados como mediana de 6 construcciones. Conjuntos: multilingue (3.520 consultas, 16 idiomas a ingles), codigo MBPP (489 en cada direccion, 974 elementos divididos en dev/final) e identificadores raros (511 consultas).

| Brazo | Pesos | Multilingue | Codigo (doc→func) | Codigo (func→doc) | Identificadores raros |
|---|---|---|---|---|---|
| BF16 (upstream) | — | 0,1208 / 1,000 | 0,0247 / 1,000 | 0,0262 / 1,000 | 0,1310 / 1,000 |
| 4-bit RTN (receta `eg2-text-q4`) | 152,5 MB | 0,1132 / 0,848 | 0,0232 / 0,897 | 0,0246 / 0,875 | 0,1256 / 0,848 |
| **Esta version** | **119,0 MB** | **0,0924 / 0,707** | **0,0212 / 0,848** | **0,0218 / 0,817** | **0,1077 / 0,734** |
| 3-bit RTN uniforme | 118,7 MB | 0,0837 / 0,652 | 0,0166 / 0,775 | 0,0156 / 0,731 | 0,1010 / 0,683 |
| Misma asignacion, transformer RTN | 119,0 MB | 0,0903 / 0,689 | 0,0205 / 0,839 | 0,0213 / 0,808 | 0,1079 / 0,723 |
| Asignacion manual anterior | 117,6 MB | 0,0910 / 0,687 | 0,0187 / 0,810 | 0,0174 / 0,764 | 0,1069 / 0,709 |

Lectura que aporta el autor: frente al 3 bits uniforme al mismo presupuesto, mejora en las 8 celdas y 6 superan el doble de la dispersion; frente a la receta de 4 bits, la perdida es real y equivale a entre el 0,31 (codigo) y el 0,73 (multilingue e identificadores raros) de la distancia entre 3 y 4 bits. En un conjunto interno de recuperacion en coreano (n = 100, no held-out) se midio 0,1391 / 0,878 para esta version y 0,1723 / 0,940 para la receta de 4 bits.

Correccion declarada: una version anterior de la model card citaba HumanEval, pero el libro de evaluacion usa MBPP; los numeros no cambian.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 119 MB, por lo que en FP16 de activaciones y cache de trabajo la inferencia cabe holgadamente en menos de 1 GB de VRAM; las cifras exactas de consumo no estan disponibles.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; el protocolo de evaluacion del autor se ejecuto en una unica GPU (modelo no especificado en la informacion disponible).
- GPU de consumo: si cabe en tarjetas consumer de gama baja y media (por ejemplo GTX/RTX con 2 GB o mas); no hay datos de latencia por GPU.
- Opciones de despliegue: `transformers` (libreria declarada) con el modulo `eg2_quant.py` incluido en el repositorio; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos `eg2-quant-v2` no es GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Pesos | Contexto | Calidad (retencion @10 multilingue) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EG2-Text-Hybrid-119M (este) | 110.451.736 | 119,0 MB | No disponible | 0,707 | Apache-2.0 | Hugging Face, 7 descargas |
| `ThakiCloud/eg2-text-hybrid-129m` | No disponible | No disponible (10 MB mayor) | No disponible | No disponible | No disponible | Hugging Face |
| `ThakiCloud/eg2-text-q4` (4-bit RTN) | No disponible | 152,5 MB | No disponible | 0,848 | No disponible | Hugging Face |
| 3-bit RTN uniforme (brazo de evaluacion) | No disponible | 118,7 MB | No disponible | 0,652 | No disponible | No disponible |
| `google/embeddinggemma-2` (BF16) | No disponible | No disponible | No disponible | 1,000 (referencia) | No disponible | Hugging Face, commit `914f7f89142e33e77833254d9c9b90c3cef7303b` |

## Limitaciones y advertencias

- La perdida de calidad frente a la receta de 4 bits es explicita y no marginal: la retencion @10 multilingue cae de 0,848 a 0,707, y el autor estima que se pierde buena parte de la ventaja del 4 bits en recuperacion multilingue (0,73 de la distancia 3→4 bits).
- El fichero no es un GGUF ni un safetensors estandar: requiere el lector `eg2_quant.py` y el formato `eg2-quant-v2`, lo que limita el uso directo con frameworks de inferencia habituales que no lo soporten.
- La cuantizacion cubre solo la torre de texto; no se documentan resultados sobre torres multimodales ni sobre el tokenizador.
- La calibracion se hizo con 256 frases en coreano, por lo que el comportamiento en otros idiomas no esta calibrado especificamente; el brazo multilingue muestra la mayor caida.
- El conjunto interno de recuperacion en coreano (n = 100) no es evidencia held-out, segun el propio autor.
- La evaluacion es asimetrica (consultas cuantizadas contra indice BF16); usarlo tambien para indexar el corpus no esta cubierto por esas cifras.
- No hay datos publicados de sesgo, alucinacion (aplica menos a un modelo de embeddings, que no genera texto) ni de longitud maxima de contexto util.
- El numero de descargas (7) y de likes (0) indica un modelo muy reciente y poco validado por la comunidad; la ultima actualizacion es del 23 de diciembre de 2026.
- La licencia Apache-2.0 del checkpoint no exime de revisar los terminos del modelo base `google/embeddinggemma-2`, no detallados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/eg2-text-hybrid-119m
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/eg2-text-hybrid-119m/blob/main/MODEL_CARD.ko.md
- Modelo base: https://huggingface.co/google/embeddinggemma-2 (commit `914f7f89142e33e77833254d9c9b90c3cef7303b`)
- Variante de 129 MB: https://huggingface.co/ThakiCloud/eg2-text-hybrid-129m
- Receta de 4 bits: https://huggingface.co/ThakiCloud/eg2-text-q4
- Referencias arXiv citadas en las etiquetas: `arxiv:2609.16391`, `arxiv:2610.09227`, `arxiv:2610.27397` (URLs directas no disponibles en la informacion proporcionada)
