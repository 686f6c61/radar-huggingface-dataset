# QijiaHe/ADM-Decoder-4B-WebShop

## Resumen

ADM-Decoder-4B-WebShop es un adaptador LoRA de seleccion de acciones (action decision model, ADM) construido sobre Qwen/Qwen3.5-4B. Lo publica el usuario QijiaHe como componente del pipeline GiGPO para el entorno WebShop, un benchmark de compra web simulada en el que un agente navega un catalogo y ejecuta acciones para satisfacer un objetivo humano. El modelo no actua directamente sobre el entorno: recibe el estado y cinco acciones candidatas generadas por un actor congelado (GiGPO-Qwen2.5-7B-Instruct-WebShop) y emite un unico indice entre 1 y 5 indicando cual seleccionar.

El repositorio contiene solo el adaptador LoRA original (64.929.792 parametros entrenables, unos 260 MB, repo de 0,3 GB), no los pesos fusionados del modelo base de 4B. Se debe cargar sobre la revision fijada de Qwen3.5-4B. El checkpoint publicado es `checkpoint-300`, elegido por menor perdida de desarrollo, tras 626 pasos de optimizador y 2 epocas sobre 5.000 estados de entrenamiento y 500 de validacion.

Su relevancia es acotada pero concreta: documenta un experimento controlado de seleccion pre-ejecucion sobre politicas de agente, con procedencia verificable (SHA-256 del adaptador, hashes de dataset y revisiones fijadas). No es un modelo de proposito general ni un sustituto del actor; es una pieza de investigacion reproducible para evaluar seleccion de acciones en agentes web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B; inferencia via `Qwen3_5ForConditionalGeneration` |
| Parametros totales | Base 4B (no redistribuido) + 64.929.792 parametros entrenables del adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Corte de entrenamiento de 32.768 tokens; el actor asociado opera con contexto de 16.384 tokens |
| Tipos de cuantizacion | No disponible (el autor no publica versiones cuantizadas; el adaptador se distribuye en bf16 safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible (los pesos base y del actor conservan sus terminos upstream) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base Qwen3.5-4B en safetensors |

Otros datos de configuracion: LoRA con rank 32, alpha 64 y dropout 0.05; learning rate 1e-4; batch efectivo 16; decodificacion greedy con 32 tokens de salida en la ruta historica.

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 insertado sobre Qwen3.5-4B, un transformer denso de 4.000 millones de parametros. La tarea formulada es de clasificacion generativa: el prompt contiene el estado de WebShop y cinco acciones candidatas producidas por el actor congelado GiGPO-Qwen2.5-7B-Instruct-WebShop, y el modelo debe emitir `{"selection": N}` con N entre 1 y 5. La ruta de inferencia usa `Qwen3_5ForConditionalGeneration`, precision bf16, atencion SDPA, decodificacion greedy y plantilla de chat con thinking desactivado (etiquetas think deshabilitadas).

El entrenamiento se realizo sobre el dataset QijiaHe/ADM-WebShop-Data (5.000 estados de entrenamiento, 500 de validacion), con etiquetado de profesor `gpt-6.1-sol` en modalidad pre-ejecucion, es decir, la decision se toma antes de ejecutar la accion. Se completaron 626 pasos de optimizador en 2 epocas, con corte de secuencia de 32.768 tokens, y se selecciono el checkpoint de menor perdida de desarrollo (no el ultimo paso). El autor indica que el archivo de pesos es byte-identico al adaptador usado en la evaluacion nativa completada; solo se sustituyo la ruta local del base por el ID publico con revision fija. No se produjo reentrenamiento, fusion, cuantizacion ni reevaluacion en la subida publica.

## Capacidades

- Seleccion de acciones discretas: dado un estado y cinco candidatas, devuelve un indice de 1 a 5 como decision pre-ejecucion.
- Razonamiento sobre estado de entorno web: interpreta observaciones textuales de catalogo y objetivo del usuario para puntuar candidatas.
- Formato de salida estructurado y restringido: JSON `{"selection": N}`, lo que facilita el parseo en pipelines.
- Integracion como componente de agente: se combina con un actor congelado y un entorno externo; no ejecuta acciones por si mismo.
- Capacidades heredadas del base Qwen3.5-4B (generacion de texto y comprension en ingles), aunque el adaptador esta especializado en la tarea de seleccion.
- Sin soporte documentado de tool calling, vision, audio ni modo thinking en esta configuracion (thinking desactivado en la ruta de inferencia).
- Multilingue: solo ingles declarado.

## Casos de uso

- Investigacion en seleccion de acciones para agentes web: usar el adaptador como modulo de reranking de candidatas generadas por un actor en entornos tipo WebShop, comparando su tasa de exito frente a politicas greedy.
- Experimentos de destilacion de profesor: el modelo esta etiquetado por `gpt-6.1-sol`; sirve para estudiar como un selector pequeno aproxima decisiones de un profesor en tareas de navegacion.
- Evaluacion reproducible de pipelines GiGPO: al fijar revisiones del base y del actor, permite replicar el protocolo de comparacion de selectores (greedy, Sol y ADM) sobre las mismas 500 tareas.
- Seleccion pre-ejecucion en entornos simulados: como filtro de seguridad que elige entre acciones propuestas antes de que el actor las ejecute, reduciendo acciones erroneas en entornos con coste de error.
- Benchmark de adaptadores PEFT: ejemplo de referencia para medir el impacto de un LoRA de ~65M parametros sobre un base de 4B en una tarea de decision.
- Componente de sistemas de agentes multi-paso: integrarlo como arbitro entre varias muestras del actor (temperature 0.7, top-p 0.9) para consolidar una accion por paso.

## Benchmarks y rendimiento

Evaluacion historica sobre 500 tareas de test con objetivos humanos nativos (indices 0-499), catalogo completo, maximo 30 acciones por tarea, semilla 42, observaciones solo texto e historial de dos pasos. El selector compara cinco muestras del actor GiGPO; el actor tiene limite de salida de 4.096 tokens y contexto de 16.384.

| Metodo | Tareas exitosas | Tasa de exito |
|---|---:|---:|
| Actor GiGPO greedy | 201/500 | 40,2% |
| GiGPO + selector Sol | 221/500 | 44,2% |
| GiGPO + este ADM | 209/500 | 41,8% |

El autor advierte que son comparaciones controladas de selectores con presupuestos de candidatas distintos (greedy frente a cinco candidatas) y que no reproducen el protocolo del paper original de GiGPO. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el base Qwen3.5-4B en bf16 ocupa aproximadamente 8 GB de pesos; sumando el adaptador (~260 MB) y overhead de activaciones, se recomienda al menos 12-16 GB de VRAM para la ruta de inferencia documentada.
- GPU recomendadas: A100, H100 o L40S para lotes y contexto largo; RTX 4090 (24 GB) suficiente para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 y previsiblemente en RTX 3090 (24 GB); en GPUs de 16 GB puede requerir cuantizacion del base, no publicada por el autor.
- Despliegue: Transformers con soporte Qwen3.5, PEFT 0.18.1 o superior y PyTorch compatible; ruta documentada con `Qwen3_5ForConditionalGeneration`, SDPA y decodificacion greedy. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. La generacion es de solo 32 tokens en greedy, lo que mantiene el coste por decision bajo, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADM-Decoder-4B-WebShop (este) | Base 4B + LoRA 65M | 32.768 (entrenamiento) | Seleccion entre 5 acciones en WebShop | No disponible | Hugging Face, adaptador |
| GiGPO-Qwen2.5-7B-Instruct-WebShop (actor) | 7B | 16.384 | Generacion de acciones en WebShop | Upstream (no disponible en la ficha) | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Generacion de texto general | Upstream | Hugging Face |
| Selector Sol (`gpt-6.1-sol`) | No disponible | No disponible | Seleccion de acciones (profesor) | Propietaria | No disponible |

La comparativa directa de rendimiento entre estos componentes solo existe en la tabla de benchmarks anterior (40,2% greedy, 44,2% Sol, 41,8% ADM sobre 500 tareas). No se dispone de comparaciones con otros ADM publicos.

## Limitaciones y advertencias

- Especializacion estrecha: solo selecciona entre cinco candidatas en WebShop; no genera acciones ni opera sobre el entorno por si mismo.
- Rendimiento inferior al selector Sol en la evaluacion historica (41,8% frente a 44,2%), por lo que no es el mejor selector del experimento.
- Presupuestos de comparacion no equivalentes entre greedy y seleccion de cinco candidatas; los resultados no son directamente extrapolables al protocolo del paper GiGPO.
- Solo ingles declarado; el comportamiento en otros idiomas no esta documentado.
- Licencia no disponible: no se puede asumir uso comercial sin verificar los terminos del base Qwen3.5-4B y del actor upstream.
- Riesgo de alucinacion y de salida fuera de rango: el modelo puede emitir un indice no valido; el pipeline debe validar el JSON y el rango 1-5.
- Requiere revisiones fijas del base y del actor para reproducir resultados; usar otras revisiones invalida la comparacion.
- No se redistribuyen pesos del base ni del actor; el adaptador depende de descargar ambos por separado.
- Sin versiones cuantizadas ni integraciones de servido de alto rendimiento documentadas.
- Cero descargas y cero likes en el momento de la consulta: ecosistema de validacion externa practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QijiaHe/ADM-Decoder-4B-WebShop
- Dataset de entrenamiento: https://huggingface.co/datasets/QijiaHe/ADM-WebShop-Data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Actor congelado GiGPO: https://huggingface.co/langfeng01/GiGPO-Qwen2.5-7B-Instruct-WebShop
- Documentacion de Qwen3.5 en Transformers: https://huggingface.co/docs/transformers/model_doc/qwen3_5
