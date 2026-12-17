# steadfastgaze/Qwen4-35B-A3B-Waffle-GGUF

## Resumen

Qwen4-35B-A3B-Waffle-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicadas por el usuario steadfastgaze. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 56.376.690.560 parametros totales en el checkpoint (etiquetado como 35B-A3B, es decir, aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token). La cuantizacion esta pensada para ejecutarse con llama.cpp estandar, sin parches ni forks.

El valor diferencial de esta publicacion no es el modelo base, sino el metodo de cuantizacion: Waffle, un cuantizador experimental que estima la sensibilidad de la distribucion de salida de cada tensor y reparte tipos de cuantizacion estandar de llama.cpp para alcanzar un tamano objetivo. Segun el autor, a igual tamano que las cuantizaciones Dynamic de Unsloth, estas builds reducen la divergencia KL frente a BF16 entre un 3 % y un 10 %. Se publican tres variantes (Q4_K_XL, Q3_K_XL e IQ2_XXS), ademas de la cabeza MTP y la torre de vision en `mmproj-BF16.gguf`.

La relevancia practica es directa: permite desplegar un modelo MoE de ~56.000 millones de parametros en hardware de consumo o en un solo equipo con GPU integrada de gran ancho de banda, con cuantizaciones que van de 11,9 GB a 24,7 GB de pesos, manteniendo calidad cercana a BF16 en el rango de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun la nomenclatura A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | No disponible (la etiqueta A3B sugiere ~3.000 millones, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_XL, Q3_K_XL, IQ2_XXS; tablas de n-gramas en Q8_0; cabeza MTP en Q4_K o superior; torre de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en dos ficheros por carpeta: `00001` pesos del modelo, `00002` tablas de n-gramas) |

Detalle de tamanos por variante:

| Carpeta | Pesos (`00001`) | Bits/peso | Tablas de n-gramas (`00002`, Q8_0) | Total en disco |
|---|---|---|---|---|
| `Q4_K_XL` | 24,7 GB | 5,51 | 21,8 GB | 46,5 GB |
| `Q3_K_XL` | 19,4 GB | 4,31 | 21,8 GB | 41,1 GB |
| `IQ2_XXS` | 11,9 GB | 2,64 | 21,8 GB | 33,6 GB |

Tamano total del repositorio: 78,6 GB. El fichero `mmproj-BF16.gguf` ocupa 0,90 GB.

## Arquitectura y entrenamiento

La model card de esta publicacion no describe la arquitectura ni el entrenamiento del modelo base: solo indica que es una cuantizacion de Qwen/Qwen4-35B-A3B (revision `c93e56b887`). Por la nomenclatura del modelo base se trata de un transformer con mezcla de expertos, pero no hay informacion disponible sobre numero de capas, dimension de atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

Lo que si documenta el autor es el proceso de cuantizacion. Waffle calcula la sensibilidad de la distribucion de salida a cada tensor, distribuye tipos de cuantizacion estandar de llama.cpp para alcanzar un tamano objetivo y aplica codificadores propios. Incluye la cabeza de prediccion multi-token (MTP) de la revision `c93e56b887` en todas las builds a Q4_K o superior, operativa con el mecanismo de drafting de llama.cpp. Los tensores que leen la misma entrada reciben el mismo tipo de cuantizacion para permitir fusion de matmuls en motores que lo soporten (llama.cpp no lo hace actualmente). En Q3_K_XL e IQ2_XXS, los pesos activos en cada token se reajustaron adicionalmente a las predicciones del modelo BF16 tras codificar los expertos. Los datos de calibracion son los de bartowski v5 y texto tecnico de ExLlamaV3, sin tokens de plantilla de chat.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no documentado en la informacion disponible, pero esperable en un modelo Qwen4; no hay confirmacion explicita.
- Soporte multimodal de vision: si, mediante `mmproj-BF16.gguf` pasado con `--mmproj` a `llama-server` u otros clientes de llama.cpp.
- Prediccion multi-token (MTP) para decodificacion especulativa con drafting en llama.cpp.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Uso como agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el Hub no lista idiomas.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Despliegue local en un equipo con GPU integrada de gran ancho de banda (por ejemplo, AMD Strix Halo, plataforma usada por el autor para los benchmarks): la variante IQ2_XXS con 11,9 GB de pesos cabe en memoria unificada y ofrece 58,7 tok/s de decodificacion, suficiente para asistentes interactivos.
- Servidor de chat multimodal en llama.cpp: cargando `Q4_K_XL` junto con `mmproj-BF16.gguf` mediante `llama-server --mmproj`, se obtiene un endpoint compatible con la API de OpenAI con entrada de imagen y texto.
- Inferencia en produccion con presupuesto de VRAM ajustado: la variante Q3_K_XL (19,4 GB de pesos) permite servir un MoE de ~56.000 millones de parametros en una unica GPU de 24 GB si se prescinde de las tablas de n-gramas o se acepta el coste de disco adicional.
- Decodificacion acelerada con MTP: en escenarios de generacion larga, activar el drafting con la cabeza MTP incluida en cada build reduce la latencia por token en llama.cpp.
- Evaluacion de calidad de cuantizaciones: el repositorio sirve como referencia para comparar metodos de cuantizacion midiendo KL frente a BF16 con datos de calibracion controlados.
- Prototipado offline sin conexion: el formato GGUF y la licencia Apache 2.0 permiten distribuir el modelo en entornos aislados y ejecutarlo con llama.cpp sin dependencias de servicios en la nube.
- Fine-tuning posterior no aplica directamente sobre GGUF; para ajuste se requeriria el checkpoint BF16 original de Qwen.

## Benchmarks y rendimiento

Calidad medida como divergencia KL frente al modelo BF16 original en llama.cpp sobre 63 filas de texto reservadas (menor es mejor). Ambos lados se midieron con tablas de n-gramas identicas en IQ4_NL para aislar la calidad de la cuantizacion del modelo.

| Cuantizacion | KL Unsloth | KL Waffle | Ratio | Filas ganadas por Waffle | Ventaja en errores estandar |
|---|---|---|---|---|---|
| `Q4_K_XL` | 0,0306 | **0,0276** | 0,90 | 55 / 63 | 9,7 |
| `Q3_K_XL` | 0,0451 | **0,0436** | 0,97 | 49 / 63 | 4,2 |
| `IQ2_XXS` | 0,1601 | **0,1533** | 0,96 | 54 / 63 | 7,9 |

Las tablas Q8_0 incluidas en este repositorio mejoran aun mas la calidad: sustituir las tablas IQ4_NL de Unsloth por tablas Q8_0 redujo la KL un 11-12 %, y las tablas Q8_0 igualaron a las BF16 (0,998x su KL). El coste es de espacio en disco: 21,8 GB de tablas frente a 11,5 GB, unos 10 GB mas por carpeta.

Rendimiento medido con `llama-bench` en una GPU AMD Strix Halo (`pp512` prefill, `tg128` decode; mediana de 10 repeticiones en dos pasadas, en tok/s), ambos lados con tablas IQ4_NL:

| Cuantizacion | Prefill Unsloth | Prefill Waffle | Decode Unsloth | Decode Waffle |
|---|---|---|---|---|
| `Q4_K_XL` | 1344 | 1328 | 44,8 | 44,5 |
| `Q3_K_XL` | **1376** | 1253 | 46,0 | **50,4** |
| `IQ2_XXS` | 1285 | 1323 | 53,8 | **58,7** |

La variacion entre ejecuciones en esta configuracion es de hasta ~4 %. Fuera de ese margen, Q3_K_XL es ~9 % mas lento en prefill y ~10 % mas rapido en decode, e IQ2_XXS es ~9 % mas rapido en decode.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo, fichero `00001`): ~24,7 GB para Q4_K_XL, ~19,4 GB para Q3_K_XL y ~11,9 GB para IQ2_XXS. Hay que sumar el espacio de contexto KV, no cuantificado en la informacion disponible.
- Las tablas de n-gramas (`00002`, 21,8 GB) se leen fila a fila desde disco; no requieren cargarse integras en VRAM, pero si espacio en disco rapido (NVMe recomendable).
- Torre de vision: 0,90 GB adicionales en BF16 si se usa `mmproj-BF16.gguf`.
- GPU recomendadas: el autor midio en una GPU AMD Strix Halo (memoria unificada). Para Q4_K_XL se necesita un equipo con al menos ~25 GB de memoria dedicada o unificada; Q3_K_XL cabe en GPUs de 24 GB (RTX 3090/4090) con contexto moderado; IQ2_XXS cabe en GPUs de 16 GB. No hay datos de rendimiento en A100/H100 en la informacion disponible.
- Opciones de despliegue: llama.cpp estandar (`llama-server`, `llama-cli`, `llama-bench`). No se mencionan otras (vLLM, TGI, Ollama) en la informacion disponible, aunque el formato GGUF es compatible con Ollama.
- Throughput medido en Strix Halo: prefill de 1253 a 1376 tok/s y decode de 44,5 a 58,7 tok/s segun cuantizacion (ver tabla de benchmarks). No hay datos de latencia en otras plataformas.

## Comparativa con modelos similares

La comparativa natural es con las cuantizaciones Dynamic de Unsloth del mismo modelo base, que es el unico punto de referencia documentado:

| Aspecto | Qwen4-35B-A3B-Waffle-GGUF | Unsloth Dynamic (`UD-*`) |
|---|---|---|
| Modelo base | Qwen/Qwen4-35B-A3B | Qwen/Qwen4-35B-A3B |
| Variantes comparadas | Q4_K_XL, Q3_K_XL, IQ2_XXS | UD-Q4_K_XL, UD-Q3_K_XL, UD-IQ2_XXS |
| Tamano de pesos | Igual que Unsloth en cada variante | Igual que Waffle en cada variante |
| Tablas de n-gramas | Q8_0 (21,8 GB) | IQ4_NL (11,5 GB) |
| KL frente a BF16 (Q4_K_XL) | 0,0276 | 0,0306 |
| KL frente a BF16 (Q3_K_XL) | 0,0436 | 0,0451 |
| KL frente a BF16 (IQ2_XXS) | 0,1533 | 0,1601 |
| Licencia | Apache 2.0 | Apache 2.0 (heredada del base) |
| Runtime | llama.cpp estandar | llama.cpp estandar |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El cuantizador Waffle no es publico ("experimental quantizer, not public yet"), por lo que la reproducibilidad del proceso de cuantizacion no esta garantizada.
- Las tablas de n-gramas en Q8_0 anaden ~10 GB por carpeta respecto a las builds de Unsloth; en discos lentos o con poco espacio esto puede ser un cuello de botella.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-17: no hay evidencia de uso en produccion ni validacion independiente de las cifras de KL y velocidad.
- Las mediciones de calidad y rendimiento provienen del propio autor, sobre 63 filas de texto y una unica plataforma (AMD Strix Halo); la variacion entre ejecuciones es de hasta ~4 %, lo que hace que algunas diferencias de velocidad no sean concluyentes.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto efectiva; al tratarse de una cuantizacion agresiva (hasta 2,64 bits/peso en IQ2_XXS), la degradacion en tareas de razonamiento o codigo puede ser mayor que la reflejada en la KL de texto general.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen4-35B-A3B; conviene verificar los terminos del modelo base antes de desplegar en produccion.
- El soporte multimodal depende de cargar `mmproj-BF16.gguf` por separado; sin el, el modelo es solo de texto.
- El repositorio no lista idiomas ni plantilla de chat; el autor indica que la calibracion se hizo sin tokens de plantilla de chat, por lo que el comportamiento conversacional depende de la plantilla que aplique el cliente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/steadfastgaze/Qwen4-35B-A3B-Waffle-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base citada: `c93e56b887`
- llama.cpp: no se incluye enlace en la informacion disponible
- Paper o blog de Waffle: no disponible
- Demo: no disponible
