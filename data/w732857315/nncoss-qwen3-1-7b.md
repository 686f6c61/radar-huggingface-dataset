# w732857315/nncoss-Qwen3-1.7B

## Resumen

nncoss-Qwen3-1.7B es una cuantizacion a 4 bits del modelo Qwen3-1.7B de Alibaba Qwen, publicada por el usuario w732857315 dentro del ecosistema del motor de inferencia nncoss. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de los pesos originales al formato propietario `.nncossllm`, que solo puede cargarse con el motor nncoss. La cuantizacion es de tipo minimos cuadrados sin calibracion, con grupos de 32 columnas y un coste medio de aproximadamente 4,25 bits por peso.

El modelo base Qwen3-1.7B es un transformer denso de 1.700 millones de parametros con soporte nativo de razonamiento y capacidades multilingues, distribuido bajo licencia Apache 2.0. Esta version cuantizada conserva esa licencia y esta pensada para ejecucion en CPU o en entornos con memoria muy limitada, ya que el fichero de pesos ocupa unos 917 MB.

La relevancia de esta ficha es acotada: el repositorio tiene cero descargas y cero likes, no declara pipeline de inferencia en Hugging Face y su unico artefacto es un binario que requiere un motor concreto. Es util como referencia de un experimento de cuantizacion, no como sustituto directo del modelo original en pipelines estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B) |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4 por minimos cuadrados sin calibracion, grupos de 32 columnas, ~4,25 bit/peso |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.nncossllm` (formato propietario del motor nncoss) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de la familia Qwen3. La model card de esta publicacion no aporta detalles sobre la composicion del dataset de preentrenamiento, el numero de tokens procesados ni las fases de ajuste (SFT, RLHF o DPO) del modelo original; esa informacion corresponderia a la model card oficial de Qwen.

La innovacion tecnica de esta publicacion es exclusivamente la cuantizacion. Se aplica una minimizacion de error por minimos cuadrados sin calibracion, agrupando pesos en bloques de 32 columnas. El autor indica que intento una exportacion GPTQ con calibracion, pero no completo el proceso en una maquina con 16 GiB de RAM, por lo que no existe version calibrada. Como referencia de calidad, menciona que en el modelo de 0,6B la divergencia KL media frente a f32 sin calibrar es aproximadamente el doble que la de una version calibrada con destilacion (0,215 frente a 0,111); para el 1.7B no se han medido esos valores.

## Capacidades

- Generacion de texto y razonamiento en chino e ingles, heredadas del modelo base Qwen3-1.7B.
- Soporte de modo de razonamiento (thinking) del modelo original, aunque las pruebas publicadas se hicieron en modo no-thinking.
- Capacidad de responder preguntas de opcion multiple de nivel preuniversitario (GAOKAO) en nueve asignaturas.
- No se documenta soporte de tool calling ni function calling en esta publicacion.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del que ofrece el modelo base.
- No se documenta vision, audio ni otras modalidades.
- La tokenizacion usa el fichero `tokenizer.json` incluido en el mismo directorio del repositorio.

## Casos de uso

- Evaluacion de motores de inferencia alternativos: util para comparar el rendimiento del motor nncoss frente a llama.cpp, vLLM o TGI con el mismo modelo base, midiendo latencia y calidad de salida.
- Despliegue en entornos con memoria muy restringida: el fichero de 917 MB permite cargar el modelo en maquinas con pocos gigabytes de RAM, algo inviable con los pesos en f32.
- Pruebas de cuantizacion sin calibracion: sirve como caso de estudio para medir la degradacion de calidad de un esquema Q4 por minimos cuadrados frente a alternativas calibradas como GPTQ o AWQ.
- Procesamiento de texto en chino e ingles en local: tareas de resumen, clasificacion o extraccion sobre documentos en esos dos idiomas, sin depender de servicios en la nube.
- Respuesta a preguntas de opcion multiple: el autor publica resultados en GAOKAO-Bench, por lo que el modelo es adecuado para experimentos de evaluacion academica en ese formato.
- Integracion en el ecosistema Rust de nncoss: el motor se compila con Cargo, lo que facilita incrustar el modelo en aplicaciones Rust que necesiten inferencia local.
- Prototipado de asistentes conversacionales de bajo coste: para demos internas donde la calidad del modelo de 1.7B sea suficiente y no se requiera tool calling.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| GAOKAO-Bench, 9 asignaturas, 108 preguntas de examen | No-thinking, greedy, sin herramientas | 57,4 % |
| GAOKAO-Bench, 108 preguntas de localizacion | No-thinking, greedy, sin herramientas | 54,6 % |
| GAOKAO-Bench, 373 preguntas wide | No-thinking, greedy, sin herramientas | 58,4 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones directas frente a otras cuantizaciones del mismo modelo.

## Requisitos de hardware

- VRAM o RAM estimada para inferencia: al menos 1 GB para los pesos (917 MB) mas el espacio del tokenizador y los buffers del motor; en la practica, unos 1,5-2 GB.
- El autor menciona que la exportacion con calibracion GPTQ no completo en una maquina con 16 GiB de RAM, lo que da una idea del pico de memoria necesario para el proceso de conversion, no para la inferencia.
- GPU recomendadas: no disponible; el motor nncoss se compila como binario Rust y la model card no especifica backend de aceleracion.
- Cabe en GPU de consumo con 4 GB o mas de VRAM si el motor expone backend CUDA; no confirmado en la informacion disponible.
- Opciones de despliegue: exclusivamente el motor nncoss (repositorio `732857315/nncoss`), mediante `cargo run -p nncoss-llm --release --example bench`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El comando de ejemplo sugiere prompts de 24 tokens y decodificacion de 64 tokens, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nncoss-Qwen3-1.7B (esta ficha) | 1,7 B | no disponible | `.nncossllm` | Apache 2.0 | Solo motor nncoss |
| Qwen3-1.7B original | 1,7 B | no disponible | safetensors | Apache 2.0 | Hugging Face, transformers, vLLM, llama.cpp |
| Otras cuantizaciones Q4 de Qwen3-1.7B (GGUF, GPTQ, AWQ) | 1,7 B | no disponible | GGUF, GPTQ, AWQ | Apache 2.0 | Multiples motores y runtimes |

La comparativa se limita a la disponibilidad y el formato, ya que no hay datos de rendimiento comparables publicados en la informacion proporcionada.

## Limitaciones y advertencias

- El formato `.nncossllm` solo lo carga el motor nncoss; no funciona con transformers, vLLM, llama.cpp, Ollama ni TGI.
- La cuantizacion no esta calibrada: el autor estima una divergencia KL aproximadamente el doble que una version calibrada en el modelo de 0,6B, y no ha medido el efecto en el 1.7B.
- El repositorio tiene cero descargas y cero likes, sin pipeline declarado; no hay evidencia de uso en produccion ni validacion por terceros.
- Riesgo de alucinacion inherente a un modelo de 1,7B, especialmente en tareas de conocimiento factual y razonamiento largo.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes.
- La licencia Apache 2.0 permite uso comercial, pero el formato propietario y la dependencia del motor nncoss anaden un coste de integracion y mantenimiento.
- Los resultados de GAOKAO-Bench (57,4 %, 54,6 %, 58,4 %) corresponden a un unico conjunto de pruebas y no permiten extrapolar a otras tareas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/w732857315/nncoss-Qwen3-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Motor nncoss: https://github.com/732857315/nncoss
