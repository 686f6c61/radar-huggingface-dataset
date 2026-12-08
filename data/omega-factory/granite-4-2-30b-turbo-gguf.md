# Omega-Factory/Granite-4.2-30B-Turbo-GGUF

## Resumen

Granite-4.2-30B-Turbo-GGUF es una compilacion de pesos en formato GGUF derivada del modelo denso ibm-granite/granite-4.2-30b de IBM. La publica Omega-Factory, un tercero independiente, y no se trata de un modelo nuevo ni de un fine-tune, sino de una version comprimida y cuantizada del original. El objetivo es reducir el espacio en disco y la memoria necesaria para servir el modelo manteniendo un comportamiento cercano al del modelo base en BF16.

El modelo base es un transformer denso de 25.451.565.056 parametros (unos 25,4 mil millones) con 64 capas y una anchura de FFN que pasa de 32768 a 27904. La longitud de contexto declarada es de 131072 tokens. Esta version concreta combina una poda estructural de las capas feed-forward con cuantizacion posterior, lo que explica que el repositorio ocupe 53,8 GB frente a los 58,56 GB del BF16 original, aunque el artefacto recomendado Q4_K_M pesa solo 16,25 GB.

La relevancia practica esta en que permite ejecutar un modelo de clase 30B con contexto muy largo en hardware de gama alta de consumo o en una sola GPU profesional, usando llama.cpp, llama-server u Ollama. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita el uso comercial. No obstante, conviene tener en cuenta que la poda y la cuantizacion introducen degradaciones medibles, especialmente en la variante Q2_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE) |
| Parametros totales | 25.451.565.056 (aprox. 25,4 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131072 tokens |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada), Q2_K |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Datos adicionales de arquitectura: 64 capas, anchura de FFN 32768 reducida a 27904 tras la poda. El repositorio incluye tambien pesos en BF16 como referencia (58,56 GB). El artefacto principal Q4_K_M tiene un tamano exacto de 16.247.354.304 bytes.

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 64 capas, sin mezcla de expertos, con un FFN de anchura 32768. La variante Turbo aplica una poda estructural de las capas feed-forward, reduciendo esa anchura a 27904, y despues cuantiza el resultado a GGUF. Segun la model card, la relacion con el modelo base se etiqueta como "quantized" en el Hub porque ese campo no admite "pruned", pero la derivacion real incluye ambas operaciones. La revision base utilizada es `9e668ce1c538387ef24d3644e9b0606647762636`.

No se documentan en la informacion disponible los detalles del entrenamiento original de granite-4.2-30b: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones de decodificacion. La model card de esta compilacion solo describe el proceso de compresion y la evaluacion pareada frente al BF16, no el preentrenamiento. Los benchmarks pareados se realizaron con decodificacion greedy (temperatura 0,0, semilla 42) sobre 200 preguntas por tarea.

## Capacidades

- Generacion de texto conversacional en ingles, con modo de chat interactivo (temperatura 0,6-0,7, min_p 0,01).
- Razonamiento y resolucion de problemas matematicos, evidenciado por resultados en GSM8K (90,5% en Q4_K_M) y MATH-500 (39% en Q4_K_M).
- Razonamiento de sentido comun y preguntas de opcion multiple (ARC-MC: 93% en Q4_K_M).
- Inferencia local mediante llama.cpp, llama-server y Ollama, con soporte de offload completo a GPU (`-ngl 99`) y Flash Attention (`-fa on`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio.
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada. La model card solo declara modalidad de texto.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno con contexto de hasta 131072 tokens, adecuado para sesiones largas o documentos extensos en una sola GPU de 24 GB con Q4_K_M.
- Resolucion de problemas matematicos y razonamiento cuantitativo: con un 90,5% en GSM8K en Q4_K_M, sirve para tutoria o generacion de soluciones paso a paso en entornos educativos.
- Evaluacion de conocimiento general y sentido comun: util para clasificacion de preguntas de opcion multiple o filtrado de contenido, con un 93% en ARC-MC.
- Despliegue en hardware de consumo: al pesar 16,25 GB en Q4_K_M, cabe en GPUs como RTX 4090 (24 GB) con margen para KV cache moderada, lo que permite prototipado sin infraestructura de datacenter.
- Servicio de inferencia ligero con llama-server: se puede exponer como API compatible con endpoints en una estacion de trabajo, reduciendo costes frente a servir el BF16 de 58,56 GB.
- Procesamiento de documentos largos: la ventana de 131072 tokens permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada, siempre que el contenido este en ingles.
- Entornos con restricciones de memoria: la variante Q2_K (10,55 GB) permite ejecucion en GPUs de 12-16 GB, aunque con degradacion severa, por lo que solo es adecuada para tareas tolerantes a errores.

## Benchmarks y rendimiento

Resultados de la evaluacion pareada publicada por Omega-Factory (200 preguntas por tarea, decodificacion greedy):

| Variante | ARC-MC | GSM8K | MATH-500 |
|---|---:|---:|---:|
| Base BF16 | 95,50% | 92,50% | 41,00% |
| Q8_0 | 93,00% (-2,50 pp) | 93,00% (+0,50 pp) | 40,00% (-1,00 pp) |
| Q4_K_M (recomendada) | 93,00% (-2,50 pp) | 90,50% (-2,00 pp) | 39,00% (-2,00 pp) |
| Q2_K | 76,50% (-19,00 pp) | 50,50% (-42,00 pp) | 17,50% (-23,50 pp) |

Intervalos de confianza al 95% para Q4_K_M: ARC-MC [-5,43, 0,43], GSM8K [-5,67, 1,67], MATH-500 [-7,19, 3,19]. Todos cruzan cero, por lo que la diferencia no es estadisticamente separable del BF16 con este tamano de muestra. La variante Q2_K muestra una degradacion clara y no debe considerarse equivalente al modelo base. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 16,25 GB en disco; con KV cache y overhead de runtime, se recomienda al menos 20-24 GB de VRAM para contexto moderado. Q8_0 (27,05 GB) requiere 32 GB o mas. Q2_K (10,55 GB) puede caber en 12-16 GB.
- El tamano en disco no equivale a VRAM real: la model card advierte que el consumo depende de arquitectura, backend, batch y longitud de contexto, y recomienda perfilado de memoria pico.
- GPUs recomendadas: H200 (entorno evaluado por el autor, 2x H200), A100 40/80 GB, H100. Para Q4_K_M, una RTX 4090 (24 GB) es viable con contexto moderado.
- Cabe en GPU de consumo: si, Q4_K_M en RTX 4090 o RTX 3090 (24 GB); Q2_K en GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Opciones de despliegue: llama.cpp (`llama-cli`), llama-server, Ollama (`ollama run hf.co/Omega-Factory/Granite-4.2-30B-Turbo-GGUF`). No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Granite-4.2-30B-Turbo-GGUF (Q4_K_M) | 25,4 mil M (podado) | 131072 | GGUF | Apache 2.0 | Version comprimida y cuantizada; GSM8K 90,5%, ARC-MC 93% |
| ibm-granite/granite-4.2-30b (BF16) | 25,4 mil M | 131072 | safetensors | Apache 2.0 | Modelo base sin poda; GSM8K 92,5%, ARC-MC 95,5% |
| Granite-4.2-30B-Turbo-GGUF (Q2_K) | 25,4 mil M (podado) | 131072 | GGUF | Apache 2.0 | Variante de bajo peso; GSM8K 50,5%, degradacion severa |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La poda estructural del FFN y la cuantizacion introducen perdida de precision; en Q4_K_M se observan caidas de hasta 2,5 pp en ARC-MC, aunque dentro del intervalo de confianza.
- Q2_K presenta una degradacion severa (hasta -42 pp en GSM8K) y no es apta para tareas que requieran exactitud.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la model card.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la compilacion es un tercero (Omega-Factory) y no IBM; conviene verificar la procedencia y los hashes SHA-256 antes de desplegar.
- El campo `base_model_relation` del Hub figura como "quantized" aunque la derivacion real incluye poda; la model card lo aclara, pero herramientas automaticas pueden interpretarlo mal.
- El tamano en disco no es una medida de VRAM; es necesario perfilar el consumo real en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Granite-4.2-30B-Turbo-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Pagina de release y benchmarks: https://omega-factory.ai/models/granite-4-2-30b-turbo-gguf-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
