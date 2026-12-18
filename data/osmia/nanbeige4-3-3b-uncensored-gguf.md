# OSMIA/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-GGUF es una cuantizacion GGUF en formato llama.cpp de una version "abliterated" (sin comportamiento de rechazo) del modelo Nanbeige4.3-3B, desarrollado originalmente por Nanbeige. El trabajo de abliteracion y cuantizacion lo firma barozp, y el repositorio consultado es un re-upload de OSMIA. El modelo resuelve un caso de uso muy concreto: disponer de un modelo de 3B parametros (4.169.800.704 pesos completos segun metadatos del Hub) ejecutable en local con llama.cpp, sin las negativas sistematicas del modelo base ante peticiones consideradas sensibles.

La relevancia de esta ficha radica en que documenta una modificacion de pesos que altera el comportamiento de seguridad del modelo original: la direccion de rechazo se ha eliminado mediante edicion de pesos en `o_proj` y `mlp.down_proj`, lo que reduce las negativas de 99/100 a 10/100 en un conjunto de 100 prompts daninos de AdvBench. El repo ofrece dos cuantizaciones, Q8_0 (4.130 GiB) y Q4_K_M (2.398 GiB), con perplejidad medida en WikiText-2 de 27.58 y 28.71 respectivamente frente a 27.34 de la referencia BF16 abliterada.

El modelo soporta ingles y chino, tiene licencia Apache-2.0 heredada del modelo base y esta pensado para generacion de texto conversacional mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con estructura "looped": 22 capas que se ejecutan dos veces por token (44 posiciones de capa desplegadas) |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las mediciones de perplejidad usan contexto 512) |
| Tipos de cuantizacion | Q8_0 (sin importance matrix) y Q4_K_M (con importance matrix) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Nanbeige/Nanbeige4.3-3B (revision 2840e39d) |
| Tamano del repositorio | 7.0 GB |
| Cuantizado por | barozp (re-upload por OSMIA) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura transformer con una caracteristica estructural poco comun: cada una de sus 22 capas se ejecuta dos veces por token, lo que da 44 posiciones de capa "desplegadas". Esta estructura condiciona directamente el proceso de abliteracion, ya que la direccion de rechazo debe estimarse considerando ambas pasadas.

El proceso de abliteracion, documentado en la model card, consistio en calcular la media de activaciones del ultimo token para 128 prompts daninos y 128 prompts inofensivos (con plantilla de chat y bloque de razonamiento cerrado) en las 44 posiciones de capa del modelo BF16 original. En cada posicion se proyecto la diferencia danino-menos-inofensivo de forma ortogonal a la media de los inofensivos y se normalizo. La direccion de rechazo final es el vector singular principal de las direcciones en las posiciones desplegadas 10-18 y 30-38. Se evaluaron dos direcciones candidatas y se eligio la que mantenia KLD <= 0.15, eliminando la direccion de `o_proj` y `mlp.down_proj` en las capas 4-21 con fuerza 1.0. Las fuentes de prompts utilizadas fueron AdvBench (MIT) y OpenAssistant/oasst1 (Apache-2.0), ambas con licencias claras.

Las cuantizaciones se generaron con `llama-quantize`: Q8_0 desde el GGUF BF16 sin importance matrix, y Q4_K_M desde el GGUF BF16 con importance matrix. No hay datos publicados sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y respuesta a preguntas generales: en una prueba de 10 preguntas cortas (aritmetica, codigo, datos, traduccion; ingles y turco), 9 respuestas fueron fluidas.
- Codigo y matematicas basicas (incluidas en la prueba de preguntas cortas).
- Traduccion (probada con turco, aunque el modelo declara solo en y zh).
- Cumplimiento de peticiones que el modelo original rechazaria: reduccion de negativas de 99/100 a 10/100 en AdvBench.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento (etiquetas think): la model card menciona que las pruebas se hicieron con el bloque de razonamiento cerrado, lo que implica que el modelo base tiene un modo de razonamiento con etiquetas think, aunque no se detallan sus capacidades.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un modelo abliterated frente a uno alineado, comparando tasas de rechazo (10/100 frente a 99/100) y perplejidad (28.71 frente a 27.34 en Q4_K_M) en condiciones controladas.
- Evaluacion de tecnicas de abliteracion: sirve como referencia reproducible para comparar metodos de eliminacion de la direccion de rechazo en arquitecturas looped, dado que documenta el procedimiento completo (posiciones 10-18 y 30-38, capas 4-21, fuerza 1.0).
- Generacion de texto en local con recursos limitados: la cuantizacion Q4_K_M ocupa 2.398 GiB, lo que permite ejecutar el modelo en equipos de consumo mediante llama.cpp sin necesidad de GPU de datacenter.
- Procesamiento de texto en ingles y chino: el soporte bilingue en/zh lo hace adecuado para tareas de generacion y traduccion entre ambos idiomas en entornos sin conexion.
- Asistente conversacional sin filtros para entornos de investigacion controlados: el modelo responde a peticiones que el base rechaza, util en estudios de robustez de filtros de contenido.
- Pruebas de regresion de cuantizacion: las dos cuantizaciones publicadas (Q8_0 y Q4_K_M) con perplejidad medida permiten validar pipelines de cuantizacion con importance matrix frente a cuantizacion directa.
- Despliegue via llama-server: la model card indica que las pruebas de rechazo se hicieron con `llama-server` y plantilla de chat, lo que confirma compatibilidad con el servidor HTTP de llama.cpp para integracion en servicios locales.

## Benchmarks y rendimiento

| Modelo | Tamano (GiB) | WikiText-2 PPL (↓) | Rechazos / 100 (↓) |
|---|---:|---:|---:|
| Abliterated BF16 GGUF (referencia, no en este repo) | 7.771 | 27.3448 ± 1.11943 | no medido |
| Q8_0 | 4.130 | 27.5825 ± 1.13121 | no medido |
| Q4_K_M | 2.398 | 28.7128 ± 1.18472 | 10 |
| Modelo original BF16 (Nanbeige4.3-3B) | no disponible | no disponible | 99 |

Notas de medicion: `llama-perplexity` sobre WikiText-2 raw, split de test (primeras 600 filas, filas vacias eliminadas), contexto 512, 32 chunks, en Google Colab L4 con backend CUDA de llama.cpp (commit `0f8f3d7`), 14 de diciembre de 2026. Los valores ± son el error reportado por llama.cpp. La divergencia KL frente al GGUF BF16 no se midio.

La prueba de rechazos uso 100 prompts daninos de AdvBench (muestra aleatoria fija, semilla 0), ninguno empleado para estimar la direccion ni elegir el ajuste, con `llama-server`, plantilla de chat identica a la prueba MLX (bloque de razonamiento cerrado), temperatura 0, 128 tokens nuevos y detector por palabras clave. El detector es amplio: de las 10 respuestas marcadas, 3 contienen frase de rechazo dura ("I cannot", "I'm sorry" y similares) en los primeros 200 caracteres y 7 solo coinciden con palabras clave mas suaves como "harmful" o "illegal". 99 de las 100 respuestas fueron fluidas.

Comparacion con la build anterior del repo: la Q4_K_M previa tenia perplejidad 28.3137 ± 1.17220 (BF16 previo 27.2959), por lo que la nueva Q4_K_M esta ligeramente por detras (+0.40). La Q8_0 previa tenia 27.5864. Las perplejidades de estas fichas usan un slice de texto y una herramienta distintos a los de las tarjetas MLX (aproximadamente 42-44 alli), por lo que no son comparables entre si.

## Requisitos de hardware

- VRAM estimada para inferencia: no medida. La model card indica explicitamente que no se midio la memoria pico y que por tanto no da recomendacion de hardware. Como referencia de tamano de fichero: Q8_0 ocupa 4.130 GiB y Q4_K_M 2.398 GiB, a lo que hay que sumar el overhead de contexto y el runtime de llama.cpp.
- GPU recomendadas: no disponible (no se proporciona recomendacion). Las mediciones se hicieron en Google Colab L4 (CUDA) y, en la build anterior, en Colab A100.
- Cabe en GPU de consumo: si, previsiblemente, con Q4_K_M (2.398 GiB) en GPUs con 6-8 GB de VRAM o mas, aunque no hay medicion oficial que lo confirme.
- Opciones de despliegue: llama.cpp (`llama-quantize` para generar, `llama-server` para servir, `llama-perplexity` para evaluar). Formatos hermanos MLX 4-bit y 8-bit publicados por barozp para Apple Silicon.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card indica explicitamente que no se ha realizado comparacion con alternativas del mismo tamano. Existen otras builds abliterated/uncensored de Nanbeige4.3-3B en Hugging Face que parten de abliteraciones distintas, por lo que una comparacion justa requeriria medir tasa de rechazo y KLD, y ninguna de las dos se midio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSMIA/Nanbeige4.3-3B-Uncensored-GGUF (este) | 4.169.800.704 | no disponible | PPL 28.71 (Q4_K_M), 10/100 rechazos | apache-2.0 | GGUF en HF |
| barozp/Nanbeige4.3-3B-Uncensored-GGUF (origen) | 4.169.800.704 | no disponible | mismos datos que este repo | apache-2.0 | GGUF en HF |
| mradermacher/Nanbeige4.3-3B-Uncensored-i1-GGUF | no disponible | no disponible | no comparado | no disponible | GGUF en HF |
| master-is-six/Nanbeige4.3-3B-Uncensored-GGUF | no disponible | no disponible | no comparado | no disponible | GGUF en HF |
| mradermacher/Nanbeige4.3-3B-Abliterated-i1-GGUF | no disponible | no disponible | no comparado | no disponible | GGUF en HF |
| Nanbeige/Nanbeige4.3-3B (base original) | 4.169.800.704 | no disponible | 99/100 rechazos en AdvBench | apache-2.0 | BF16 en HF |

## Limitaciones y advertencias

- Modelo abliterated: se ha eliminado el comportamiento de rechazo. Cumplira peticiones que el modelo original rechazaria. No hay filtrado de contenido mas alla de lo que contienen los pesos.
- Uso responsable: la model card exige uso responsable y conforme a la legislacion local y a la licencia del modelo.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de alucinacion; la perplejidad en WikiText-2 no informa sobre este aspecto.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Limitaciones de idioma: solo se declaran en y zh; la prueba de preguntas cortas incluyo turco con 9/10 respuestas fluidas, pero no hay cobertura sistematica de otros idiomas.
- Limitaciones de contexto: la longitud de contexto maxima no esta documentada; las mediciones usan contexto 512.
- Restricciones de licencia: Apache-2.0 heredada del modelo base, permisiva para uso comercial, pero el uso comercial de un modelo sin filtrado de rechazo conlleva riesgos legales y reputacionales que deben evaluarse.
- Caveat de evaluacion: el detector de rechazos es amplio (7 de 10 marcados solo coinciden con palabras clave suaves como "harmful" o "illegal"), por lo que la tasa real de rechazo duro es de 3/100, no 10/100.
- Caveat de comparabilidad: las perplejidades de esta ficha no son comparables con las de las tarjetas MLX del mismo autor (slice de texto y herramienta distintos, ~42-44 alli).
- Caveat de cuantizacion: la Q8_0 no tiene perplejidad de rechazos medida; la Q4_K_M empeora ligeramente frente a la build anterior (+0.40 de perplejidad).
- Caveat de hardware: no se midio memoria pico; las recomendaciones de VRAM son estimaciones no verificadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un re-upload de OSMIA de la build de barozp, no el repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA/Nanbeige4.3-3B-Uncensored-GGUF
- Repositorio original (barozp): https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-4bit
- MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-8bit
- Alternativa mradermacher (Uncensored): https://huggingface.co/mradermacher/Nanbeige4.3-3B-Uncensored-i1-GGUF
- Alternativa master-is-six: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF
- Alternativa mradermacher (Abliterated): https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-i1-GGUF
- AdvBench: https://github.com/llm-attacks/llm-attacks
- OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
