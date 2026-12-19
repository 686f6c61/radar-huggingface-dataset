# shareit/gemma-4-12b-super

## Resumen

`shareit/gemma-4-12b-super` es un ajuste continuado (continual learning) del modelo `google/gemma-4-12B-it`, un modelo multimodal de 11.959.730.224 paramentos con arquitectura densa "unified encoder-free" (sin encoder de vision independiente) desarrollado por el usuario `shareit`. El modelo se publica en Hugging Face bajo licencia Apache 2.0 y se presenta como una mejora del checkpoint base mediante un ciclo de entrenamiento continuado denominado "Cycle 3".

El modelo resuelve tareas de razonamiento multimodal y generacion de texto, codigo y matematicas, con capacidad de "thinking mode" (etiquetas think) y una ventana de contexto de 32.768 tokens segun el protocolo de evaluacion declarado. Su relevancia radica en que, segun la model card, supera al modelo base en 6 de 7 benchmarks evaluados, con una mejora media macro de +1,37 puntos porcentuales (65,07% a 66,44%), aunque con intervalos de confianza amplios que incluyen el cero.

El checkpoint ocupa 24,0 GB en el repositorio y se distribuye en formato safetensors, integrandose con `transformers >= 5.10` mediante `AutoModelForMultimodalLM` y con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal "unified encoder-free" (`gemma4_unified`) |
| Parametros totales | 11.959.730.224 (aproximadamente 11,96 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (segun protocolo de evaluacion `max_model_len=32768`) |
| Tipos de cuantizacion | No disponible (la model card solo menciona inferencia en BF16) |
| Idiomas soportados | No disponible (se evalua MMMLU en 14 idiomas, pero no se lista el conjunto completo) |
| Licencia | Apache 2.0 (heredada de `google/gemma-4-12B-it`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, descrito en la model card como un modelo denso multimodal de razonamiento "unified encoder-free": no emplea un encoder de vision separado, sino que procesa las modalidades de forma unificada dentro del mismo transformer. El checkpoint publicado corresponde al "Cycle 3" de un proceso de entrenamiento continuado basado en lo que el autor denomina "Continual Learning Laws".

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realizo con decodificacion determinista en vLLM en BF16, con `enable_thinking=True`, temperatura 1.0, top_p 0.95, top_k 64 y semillas fijas, sobre un total de 4.177 ensayos y con intervalos de confianza del 95% calculados mediante bootstrap pareado con 10.000 remuestreos.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada imagen-texto, pipeline `any-to-any`).
- Razonamiento matematico avanzado: evaluado en AIME 2026 (77,08% avg@8) y MATH-Vision (51,64%).
- Generacion de codigo: evaluado en LiveCodeBench v6 con 69,14%.
- Modo de razonamiento explicito ("thinking mode") mediante etiquetas think, activado con `enable_thinking=True`.
- Capacidades multilingues parciales: evaluado en MMMLU sobre 14 idiomas (80,07%).
- Razonamiento de sentido comun y conocimiento general: MMLU-Pro (75,14%) y BBEH (42,83%).
- Compatibilidad con vLLM y con la API de `transformers` (`AutoModelForMultimodalLM`, `AutoProcessor`).
- No se documenta soporte explicito de tool calling, function calling ni uso agentico en la informacion disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo alcanza 77,08% en AIME 2026, por lo que es adecuado para resolver problemas de competicion y explicar el desarrollo paso a paso en modo thinking.
- Analisis de documentos con imagenes y texto: al ser un modelo multimodal `any-to-any`, puede procesar capturas, graficos o diagramas junto con texto para extraer informacion y responder preguntas sobre ellos.
- Generacion y revision de codigo: con 69,14% en LiveCodeBench v6, puede integrarse en asistentes de programacion o pipelines de revision de codigo en entornos donde se despliegue con vLLM.
- Tutoria multilingue: su rendimiento en MMMLU sobre 14 idiomas (80,07%) lo hace util para explicaciones y resumenes en varios idiomas, aunque sin lista oficial de idiomas soportados.
- Evaluacion comparativa de modelos: el checkpoint sirve como referencia para estudiar el efecto del continual learning sobre un modelo base, dado que el autor publica deltas e intervalos de confianza pareados.
- Prototipado de aplicaciones multimodales: al ser compatible con `transformers >= 5.10` y vLLM, permite montar demos de entrada imagen-texto con pocas lineas de codigo.
- Investigacion sobre decodificacion con thinking mode: el modelo esta disenado para operar con `enable_thinking=True` y parametros de muestreo concretos (T=1.0, top_p=0.95, top_k=64), lo que facilita reproducir experimentos.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, con evaluaciones locales en vLLM BF16 y protocolo de 32K tokens.

| Benchmark | Referencia oficial | Base (`gemma-4-12B-it`) | `gemma-4-12b-super` | Delta | IC 95% pareado | Resultado |
|---|---|---|---|---|---|---|
| MMLU-Pro | 77,2% | 74,93% | 75,14% | +0,21 pp | [-1,57%, +2,07%] | Victoria |
| GPQA Diamond | 78,8% | 68,18% | 69,19% | +1,01 pp | [-5,56%, +7,58%] | Victoria |
| AIME 2026 (avg@8) | 77,5% | 74,17% | 77,08% | +2,91 pp | [-1,67%, +7,50%] | Victoria |
| LiveCodeBench v6 | 72,0% | 65,71% | 69,14% | +3,43 pp | [-2,29%, +9,14%] | Victoria |
| MMMLU (14 idiomas) | 83,4% | 81,00% | 80,07% | -0,93 pp | [-2,57%, +0,64%] | Sin mejora |
| MATH-Vision (multimodal) | 79,7% | 50,66% | 51,64% | +0,98 pp | [-4,61%, +6,25%] | Victoria |
| BBEH | 53,0% | 40,87% | 42,83% | +1,96 pp | [-1,30%, +5,22%] | Victoria |
| Media macro | — | 65,07% | 66,44% | +1,37 pp | [-0,34%, +3,08%] | 6/7 victorias |

El autor indica que la mejora media macro tiene un p-valor bootstrap pareado unilateral de 0,0571. Todos los intervalos de confianza del 95% incluyen el cero, por lo que las mejoras no son estadisticamente concluyentes con el tamano de muestra empleado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 24 GB solo para pesos (11,96 mil millones de parametros a 2 bytes), mas memoria para KV cache y activaciones; con contexto de 32K se recomienda al menos 40-48 GB en BF16.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- En GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB) por los pesos mas KV cache; seria necesario cuantizar a 8 o 4 bits, aunque la model card no documenta cuantizaciones oficiales.
- Opciones de despliegue: vLLM (usado por el autor en las evaluaciones), `transformers >= 5.10` con `AutoModelForMultimodalLM` y `AutoProcessor`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| `shareit/gemma-4-12b-super` | 11,96 B (denso) | 32K (protocolo evaluado) | Apache 2.0 | Media macro 66,44% en 7 benchmarks | Hugging Face |
| `google/gemma-4-12B-it` | 11,96 B (denso) | No disponible | Apache 2.0 | Media macro 65,07% en los mismos 7 benchmarks | Hugging Face |
| Otros modelos de ~12 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es frente al modelo base, del que el checkpoint supera en 6 de 7 benchmarks con una media macro de +1,37 pp, pero con intervalos de confianza que incluyen el cero. No se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las mejoras sobre el modelo base no son estadisticamente concluyentes: todos los IC del 95% incluyen el cero y el p-valor unilateral es 0,0571.
- El rendimiento en MMMLU empeora ligeramente (-0,93 pp), lo que sugiere una posible perdida de capacidad multilingue tras el ajuste continuado.
- Los benchmarks se midieron con un protocolo muy especifico (32K, T=1.0, top_p=0.95, top_k=64, thinking activado); otros ajustes de decodificacion pueden dar resultados distintos.
- Los resultados son autoinformados por el autor y no proceden de una evaluacion independiente.
- El modelo no tiene descargas ni likes registrados en el momento de la consulta, lo que reduce la evidencia de uso en produccion.
- No se documentan sesgos conocidos, riesgos de alucinacion ni lista oficial de idiomas soportados.
- Aunque la licencia es Apache 2.0, el modelo base procede de Google, por lo que conviene revisar los terminos heredados aplicables antes de un uso comercial.
- La cuantizacion y el despliegue en hardware de consumo no estan documentados; la unica configuracion validada por el autor es vLLM en BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shareit/gemma-4-12b-super
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Los resultados de busqueda web solo devuelven paginas de la aplicacion de transferencia de archivos SHAREit (softonic.com, ushareit.com, pc.ushareit.com, play.google.com), sin relacion con el modelo; no se encontraron papers, blogs ni repositorios adicionales.
