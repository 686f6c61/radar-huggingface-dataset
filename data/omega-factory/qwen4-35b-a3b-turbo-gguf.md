# Omega-Factory/Qwen4-35B-A3B-Turbo-GGUF

## Resumen

Qwen4-35B-A3B-Turbo-GGUF es una distribucion cuantizada y podada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por Omega-Factory. Se trata de un modelo de arquitectura MoE (mixture of experts) con vision integrada, orientado a tareas de image-text-to-text, que ha sido comprimido mediante poda de expertos y cuantizacion GGUF para reducir su huella en disco de 111,09 GB a 31,17 GB en la variante recomendada Q4_K_M (una reduccion del 71,9 %).

El modelo base declara 50.481.624.192 parametros en los metadatos del Hub y una longitud de contexto de 1.048.576 tokens. La relevancia de esta build radica en que permite desplegar un modelo MoE multimodal de gran contexto en hardware de gama alta con llama.cpp, manteniendo el rendimiento del BF16 original dentro del margen de error estadistico en varias tareas de evaluacion, aunque con una caida medible en MATH-500.

La ficha se centra en la build GGUF publicada por Omega-Factory, no en el modelo original de Qwen, y todos los datos de rendimiento provienen de la evaluacion emparejada publicada por el propio autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), 40 capas, 256 expertos enrutados reducidos a 216, top-8 |
| Parametros totales | 50.481.624.192 (metadatos del Hub); 50.928.195.440 segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (recomendada) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 40 capas y 256 expertos enrutados, de los cuales se seleccionan los 8 mas relevantes por token (top-8). La build de Omega-Factory aplica un proceso de derivacion en dos fases: primero poda expertos del modelo base (reduciendo el numero de expertos enrutados de 256 a 216) y despues cuantiza el resultado a GGUF. El Hub solo admite los valores `adapter`, `finetune`, `merge` y `quantized` en el campo `base_model_relation`, por lo que el autor declara `quantized` como valor mas cercano y documenta la poda en la propia model card.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La model card indica que la evaluacion se realizo con decodificacion greedy (`temperature = 0.0`, `seed = 42`) y que para chat interactivo se recomiendan los parametros por defecto del modelo base (`temperature = 0.6-0.7`, `min_p = 0.01`). La build incluye un proyector multimodal `Qwen4-35B-A3B-Turbo-GGUF-mmproj-BF16.gguf` para habilitar la entrada de imagenes mediante `llama-mtmd-cli`.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Procesamiento multimodal image-text-to-text mediante el proyector mmproj incluido.
- Razonamiento matematico y resolucion de problemas (evaluado en GSM8K y MATH-500).
- Razonamiento de sentido comun y conocimiento general (evaluado en ARC-MC).
- Conversacion multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Compatibilidad con endpoints y con el ecosistema llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`).
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Analisis de imagenes con descripcion y preguntas: mediante `llama-mtmd-cli` con el proyector mmproj, el modelo puede recibir una imagen y un prompt de texto para generar descripciones o responder preguntas sobre el contenido visual.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens permite ingerir libros completos, expedientes o bases de codigo extensas en una sola pasada sin troceado previo.
- Asistente conversacional en ingles desplegado en local: con `llama-server` y la cuantizacion Q4_K_M, se puede servir una API compatible con OpenAI en un servidor con GPU de gama alta.
- Evaluacion de razonamiento matematico: util para prototipar pipelines de resolucion de problemas aritmeticos y algebraicos, aunque con la advertencia de la caida de 6 puntos en MATH-500 respecto al BF16.
- Generacion de codigo y asistencia tecnica en ingles: el modelo puede integrarse en editores o pipelines de CI/CD como backend de completado, siempre que el contexto y el idioma encajen con el soporte declarado.
- Investigacion sobre compresion de modelos MoE: la build sirve como caso de estudio reproducible para medir el impacto de la poda de expertos y la cuantizacion en tareas especificas, gracias a los datos de McNemar publicados.
- Despliegue en entornos con memoria limitada: la reduccion de 111,09 GB a 31,17 GB permite ejecutar el modelo en una unica GPU de gama alta donde el BF16 no cabria.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluacion emparejada, 200 items por tarea, decodificacion greedy):

| Variante | Tamano en disco | ARC-MC | GSM8K | MATH-500 |
|---|---:|---:|---:|---:|
| Base-BF16 | 111,09 GB | 99,00 % | 96,00 % | 47,50 % |
| Q8_0 | 46,05 GB | 98,00 % (-1,00 pp) | 95,50 % (-0,50 pp) | 43,00 % (-4,50 pp) |
| Q4_K_M (recomendada) | 31,17 GB | 98,50 % (-0,50 pp) | 95,00 % (-1,00 pp) | 41,50 % (-6,00 pp) |

Intervalos de confianza al 95 % para Q4_K_M: ARC-MC [-2,20, 1,20]; GSM8K [-3,78, 1,78]; MATH-500 [-11,13, -0,87]. Solo la caida en MATH-500 es estadisticamente separable del BF16 con esta muestra.

Detalle de flips McNemar para Q4_K_M: ARC-MC 197/200 correctos frente a 198 del base (2 rotos, 1 arreglado); GSM8K 190/200 frente a 192 (5 rotos, 3 arreglados); MATH-500 83/200 frente a 95 (20 rotos, 8 arreglados).

## Requisitos de hardware

- VRAM estimada: el autor advierte explicitamente que el tamano en disco no equivale a la VRAM necesaria; el runtime y la cache KV dependen de la arquitectura, el backend, el batch y la longitud de contexto. La model card indica que la build fue evaluada en un host con NVIDIA H200.
- GPU recomendadas: NVIDIA H200 (host de evaluacion declarado). No se especifican otras GPU validadas.
- Cabe en GPU de consumo: no disponible; con 31,17 GB en Q4_K_M y contexto de 1M tokens, es improbable que quepa en GPU de consumo sin cuantizacion adicional o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), Ollama (`ollama run hf.co/Omega-Factory/Qwen4-35B-A3B-Turbo-GGUF`) y descarga directa con `huggingface-cli`. Se recomienda `-ngl 99 -fa on` para descargar todas las capas a GPU con Flash Attention.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Turbo-GGUF (Q4_K_M) | 50,48 B (MoE, top-8) | 1.048.576 | Apache 2.0 | GGUF | Build podada y cuantizada; 31,17 GB |
| Qwen/Qwen4-35B-A3B (base BF16) | 50,48 B (MoE, top-8) | 1.048.576 | Apache 2.0 | safetensors | Modelo original sin poda ni cuantizacion; 111,09 GB |
| Qwen4-35B-A3B-Turbo-GGUF (Q8_0) | 50,48 B (MoE, top-8) | 1.048.576 | Apache 2.0 | GGUF | Variante casi sin perdida; 46,05 GB |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no se declara soporte multilingue.
- La poda de expertos (256 a 216) y la cuantizacion introducen una caida medible en MATH-500 de 6 puntos porcentuales respecto al BF16, con intervalo de confianza que no cruza cero.
- Los benchmarks se basan en 200 items por tarea, por lo que las diferencias pequenas pueden ser varianza de evaluacion y no una mejora real.
- El autor advierte que el tamano en disco no es una medida de VRAM; hay que perfilar el uso real de memoria antes de desplegar.
- El campo `base_model_relation` del Hub no refleja la poda real; la derivacion completa solo esta documentada en la model card.
- No se documenta soporte de tool calling ni de modo de razonamiento extendido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la build deben verificarse contra los terminos del modelo original de Qwen.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Qwen4-35B-A3B-Turbo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina de release y benchmarks: https://omega-factory.ai/models/qwen4-35b-a3b-turbo-gguf-v3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
