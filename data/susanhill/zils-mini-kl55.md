# SusanHill/zils-mini-kl55

## Resumen

KnowLine-4B-Gen5.5 es un modelo de decision derivado por ajuste fino de Qwen/Qwen3.5-4B, publicado por el autor independiente SusanHill bajo el identificador SusanHill/zils-mini-kl55 en Hugging Face. No es un modelo generativo al uso: recibe un estado (texto o conversacion) y hasta 64 preguntas tipadas (si/no, eleccion entre k opciones o puntuacion sobre rubrica) y devuelve, para cada una, una distribucion de probabilidad sobre las etiquetas de respuesta mediante un unico forward pass por pregunta, sin generar texto. La variante Gen5.5 mantiene los pesos byte a byte identicos a KnowLine-4B-Gen5 y solo cambia la capa de servicio: para peticiones de solo texto de hasta 3.000 tokens, el front end reescribe la entrada completa una segunda vez antes de leer la respuesta.

El modelo parte de una arquitectura transformer densa de 4.659.865.088 parametros (4B), con un adaptador LoRA de rango 32 y alpha 64 fusionado en pesos bf16 y una temperatura de calibracion T = 1.50 plegada en el peso de la normalizacion final. Se distribuye con licencia Apache-2.0, en formato safetensors, con un repositorio de 9,3 GB y soporte declarado para ingles y chino (simplificado y tradicional). La model card cita resultados propios en la suite publica Decision Index 0.3 (66,75), C-Eval (80,5) y JevBench (85,3 / 70,3 en la variante hard).

Su relevancia actual es acotada pero concreta: cubre el nicho de clasificacion y decision estructurada de baja latencia (42,1 ms de mediana en una H20 con una peticion simultanea) con una interfaz compatible con clientes Jev existentes, lo que permite sustituir el endpoint sin reescribir integraciones. El coste es un incremento de aproximadamente 1,56 veces los tokens de prompt respecto a Gen5 en la suite Decision Index, derivado de la doble lectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-4B) con cabecera de lectura sobre token de etiqueta |
| Parametros totales | 4.659.865.088 (4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita; la doble lectura se aplica a peticiones de hasta 3.000 tokens |
| Tipos de cuantizacion | FP8 en carga via SGLang; pesos base en bf16 |
| Idiomas soportados | Ingles, chino simplificado, chino tradicional |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); repo de 9,3 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) con LoRA de rango 32 y alpha 64 aplicado unicamente al modelo de lenguaje, posteriormente fusionado en pesos bf16. Sobre esa base se anade una temperatura de lectura T = 1.50, ajustada sobre datos de retencion y plegada en el peso de la normalizacion final, de modo que la salida es directamente una distribucion calibrada sobre las etiquetas de cada opcion. La inferencia se realiza con un unico forward pass por pregunta y lectura del logit del token de etiqueta, sin decodificacion autoregresiva de texto.

La innovacion de la version Gen5.5 no reside en los pesos, que son identicos a Gen5, sino en el esquema de servicio denominado lectura doble: para peticiones de solo texto de hasta 3.000 tokens (el 94,6% de las peticiones de la suite Decision Index), el front end duplica la entrada completa, introducida por la linea "Read the same input again before answering:", y lee la respuesta del token de etiqueta como antes. El fundamento propuesto es que, con atencion causal, la primera copia de un estado largo se procesa antes de que el modelo conozca la pregunta, mientras que en la segunda copia cada token puede atender tambien a la primera, incluida la pregunta. No hubo reentrenamiento. El esquema de lectura doble sigue el trabajo FlexDM (repositorio con licencia MIT). Las peticiones con imagenes y las superiores a 3.000 tokens se envian igual que en Gen5.

## Capacidades

- Decision estructurada: responde hasta 64 preguntas tipadas por peticion en tres formatos (si/no, eleccion entre k opciones y puntuacion sobre rubrica), devolviendo una distribucion de probabilidad por pregunta.
- Clasificacion de texto: el pipeline declarado es text-classification; la salida es la probabilidad del token de etiqueta de cada opcion.
- Entrada multimodal: el tag image-text-to-text indica soporte de peticiones con imagenes, con el mismo tratamiento que en Gen5 (los resultados de imagen de Gen5 son aplicables).
- Multilingue: ingles, chino simplificado y chino tradicional.
- Compatibilidad de interfaz: clientes Jev existentes solo necesitan cambiar la URL base; usuarios de versiones anteriores solo cambian el nombre del modelo.
- Servicio de baja latencia: un forward pass por pregunta, sin generacion de texto.
- Calibracion: temperatura T = 1.50 plegada en los pesos; ECE aproximado de 0,035-0,046 y Brier de 0,27-0,30 segun el metodo del board.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agentico en el sentido habitual; la etiqueta "tools and agents" del Decision Index se refiere a la evaluacion de ese dominio, no a capacidades de agente del modelo.

## Casos de uso

- Triaje de tickets de soporte: enviar el texto del ticket como estado y un conjunto de preguntas tipadas (si requiere reembolso, tono del cliente, categoria) para obtener probabilidades calibradas que alimenten reglas de enrutamiento; la latencia de decenas de milisegundos permite hacerlo en linea.
- Moderacion de contenido con umbrales: formular preguntas de si/no sobre politicas concretas y usar la probabilidad devuelta como score para decidir auto-aprobacion, revision humana o bloqueo, gracias a la calibracion (ECE en torno a 0,04).
- Clasificacion de documentos en pipelines ETL: procesar lotes de textos cortos (hasta 3.000 tokens) con preguntas de eleccion entre k categorias, sustituyendo clasificadores dedicados por un unico endpoint con esquema fijo.
- Enrutamiento de conversaciones en atencion al cliente: dado un historial de chat como estado, responder preguntas sobre intencion, urgencia y sentimiento en una sola llamada con multiples preguntas, reduciendo el numero de invocaciones por turno.
- Evaluacion automatizada de respuestas: puntuar salidas de otros modelos sobre una rubrica definida como preguntas tipadas, aprovechando la salida probabilistica para agregar metricas en lugar de depender de juicios discretos.
- Migracion sin friccion desde Jev: equipos con integraciones Jev existentes pueden apuntar el cliente al nuevo endpoint cambiando solo la URL base, lo que facilita pilotos de sustitucion sin reescribir codigo.
- Analisis de imagenes con preguntas cerradas: al conservar el tratamiento de imagenes de Gen5, puede aplicarse a tareas de verificacion visual con respuestas tipadas, aunque los resultados de referencia son los heredados de Gen5.

## Benchmarks y rendimiento

| Benchmark | Gen5.5 | Gen5 (mismos pesos) |
|---|---|---|
| Decision Index 0.3 (suite publica, puntuacion global) | 66,75 | 65,67 |
| Decision Index: conocimiento y razonamiento | 47,3 | 45,0 |
| Decision Index: lenguaje | 68,2 | 66,8 |
| Decision Index: herramientas y agentes | 87,4 | 87,4 |
| Decision Index: artes y gusto | 61,0 | 61,2 |
| C-Eval | 80,5 | 79,2 |
| JevBench | 85,3 | 83,1 |
| JevBench-hard | 70,3 | 66,7 |
| ECE (metodo del board) | 0,035-0,046 | 0,037-0,049 |
| Brier score | 0,27-0,30 | 0,28-0,31 |
| Puntuacion privada del board | Pendiente de la ejecucion de los mantenedores (Gen5 listado en 53,68) | 53,68 |

Mediciones de latencia propias del autor en una H20 de 96 GB con una peticion simultanea: 42,1 ms de mediana y 83 ms de media para Gen5.5, frente a 31,6 ms y 58,8 ms de Gen5. El coste en tokens de prompt es aproximadamente 1,56 veces el de Gen5 en la suite Decision Index. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 9,3 GB en safetensors; con carga en FP8 via SGLang el consumo se reduce respecto a bf16, aunque no se detalla una cifra exacta en la informacion disponible.
- GPU de referencia del autor: una H20 de 96 GB, con un unico servidor para todas las evaluaciones.
- GPU profesionales: A100 y H100 son adecuadas por capacidad de memoria; no hay mediciones publicadas en ellas.
- GPU de consumo: con 4B parametros y cuantizacion, es plausible en tarjetas de 16-24 GB, pero no se ha verificado ni documentado en la informacion disponible.
- Despliegue: SGLang 0.5.21 con transformers 5.12.1 mediante serve_knowline.sh (FP8 en carga) y el front end knowline_server.py con knowline_layout.py, que solo dependen de transformers y requests. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 42,1 ms de mediana y 83 ms de media por peticion en H20 con una peticion simultanea; no se publica throughput con concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KnowLine-4B-Gen5.5 (este) | 4B | Doble lectura hasta 3.000 tokens | Decision con salida probabilistica | Apache-2.0 | Hugging Face |
| KnowLine-4B-Gen5 | 4B | Igual que Gen5.5 sin doble lectura | Decision con salida probabilistica | Apache-2.0 | Hugging Face (PelaAI) |
| KnowLine-35B-A3B-Gen1.5 | 35B totales, 3B activos (MoE) | No disponible | Decision con lectura doble | No disponible en la informacion | Hugging Face (PelaAI) |
| KnowLine-26B-A4B-Gen2.5 | 26B totales, 4B activos (MoE) | No disponible | Decision con lectura doble | No disponible en la informacion | Hugging Face (PelaAI) |
| Qwen/Qwen3.5-4B | 4B | No disponible | Generacion de texto e imagen-texto | Apache-2.0 | Hugging Face |

Las alternativas de la misma familia comparten el esquema de lectura doble, lo que sugiere que Gen5.5 traslada a la variante de 4B una tecnica ya aplicada en los modelos mayores. No se dispone de datos de benchmarks cruzados entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de decision, no de generacion: no produce texto libre; solo responde preguntas tipadas leyendo el logit de la etiqueta. No es adecuado para tareas generativas.
- Ganancia dependiente del layout: la mejora de Gen5.5 procede exclusivamente de la doble lectura en el front end; los pesos no cambian. Fuera de ese esquema (peticiones largas o con imagenes) el rendimiento es el de Gen5.
- Coste computacional: la doble lectura incrementa los tokens de prompt aproximadamente 1,56 veces y la latencia sube de 31,6 a 42,1 ms de mediana en la medicion del autor.
- Idiomas limitados: solo ingles y chino (simplificado y tradicional); no hay soporte declarado de castellano.
- Puntuacion privada pendiente: la puntuacion privada del board para Gen5.5 aun no existe; la referencia de 53,68 corresponde a Gen5.
- Resultados autoevaluados: las cifras de Decision Index, C-Eval y JevBench son ejecuciones propias del autor, no del board de referencia, y la latencia se midio en hardware distinto al de referencia.
- Riesgo de alucinacion: al ser un modelo de clasificacion probabilistica, el riesgo se traslada a calibracion; aunque el ECE es bajo (0,035-0,046), las probabilidades no son certezas y conviene aplicar umbrales en produccion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B impone sus propios terminos, que deben verificarse por separado.
- Independencia: el autor declara no estar afiliado ni respaldado por TypeSafe ni Jev, pese a la compatibilidad de interfaz.
- Madurez: 20 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SusanHill/zils-mini-kl55
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version anterior KnowLine-4B-Gen5: https://huggingface.co/PelaAI/KnowLine-4B-Gen5
- KnowLine-35B-A3B-Gen1.5: https://huggingface.co/PelaAI/KnowLine-35B-A3B-Gen1.5
- KnowLine-26B-A4B-Gen2.5: https://huggingface.co/PelaAI/KnowLine-26B-A4B-Gen2.5
- FlexDM (esquema de lectura doble, MIT): https://github.com/1000luca/FlexDM
- Paper referenciado en los tags (arXiv:2309.06275): https://arxiv.org/abs/2309.06275
- Guia de inferencia (INFERENCE.md) y README en chino (README.zh.md): referenciados en la model card del repositorio, sin URL directa en la informacion disponible.
