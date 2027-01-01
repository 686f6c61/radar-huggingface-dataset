# Xylolabs/WoRV-0-9B-EXL3

## Resumen

WoRV-0-9B-EXL3 es la version cuantizada en formato EXL3 (libreria exllamav3) del checkpoint WoRV-0-9B, un modelo vision-language de 9.000 millones de parametros desarrollado por worv-ai y distribuido en este repositorio por Xylolabs. El modelo original controla un robot a traves de su propia salida de texto: cada episodio se plantea como una unica conversacion multi-turno en la que el modelo describe lo que ve, decide que recordar y actualiza su plan antes de emitir un comando en forma de keyposes del efector final.

Su relevancia tecnica radica en que unifica percepcion, memoria y planificacion en un solo modelo sin cabeza de accion separada, apoyandose en la arquitectura Qwen3.5-9B (`Qwen3_5ForConditionalGeneration`) ajustada por completo sobre WoRV-0-9B-Base. La variante EXL3 que nos ocupa ofrece pesos cuantizados en cinco tasas de bits (3, 4, 5, 6 y 8 bpw) que reducen el peso en disco a entre 6,1 GB y 10,4 GB, frente a los cerca de 40 GB que ocupa el repositorio completo, lo que facilita su despliegue en hardware con memoria limitada.

La licencia Apache-2.0 y la disponibilidad de pesos en safetensors con la libreria exllamav3 convierten a este checkpoint en una opcion practica para investigacion en robotica simulada y para entornos donde la VRAM disponible no permite cargar el modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B (`Qwen3_5ForConditionalGeneration`), transformer vision-language |
| Parametros totales | 9.000 millones (9B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 278.192 tokens en el modelo base reportado por el autor (supera los 262.144 del modelo preentrenado); sin confirmar para el checkpoint EXL3 |
| Tipos de cuantizacion | EXL3 en 3,0, 4,0, 5,0, 6,0 y 8,0 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors cuantizados en EXL3 (exllamav3) |

Tamano de los ficheros de pesos por tasa de bits (en GB decimales, segun la model card): 6,098 GB a 3,0 bpw; 6,962 GB a 4,0 bpw; 7,826 GB a 5,0 bpw; 8,690 GB a 6,0 bpw; y 10,418 GB a 8,0 bpw. El repositorio completo ocupa 40,0 GB.

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3.5-9B, que el autor describe con la clase `Qwen3_5ForConditionalGeneration`. Todos los parametros se ajustaron por fine-tuning completo a partir de WoRV-0-9B-Base y no existe una cabeza de accion independiente: el control se produce integramente mediante texto generado. El mecanismo central, denominado Adaptive Keypose, hace que cada comando sea una secuencia de keyposes del efector final que indica como alcanzarlas, que hace el gripper al llegar y cuando solicitar nueva realimentacion; un ejecutor externo las convierte en comandos conjuntos y devuelve el control al modelo.

El entrenamiento se realizo sobre 26.000 demostraciones expertas simuladas procedentes de LIBERO, RoboMME y Mind2Act World, intercaladas con ejemplos de razonamiento encarnado (un 8 % de los tokens). El proceso consumio 4,23.000 millones de tokens repartidos en 5.698 actualizaciones, con un coste de 401 horas de GPU H200 y calculo de perdida unicamente sobre los tokens de respuesta. La model card menciona tambien una capa `model-mtp.safetensors` de prediccion multi-token heredada de Qwen3.5-9B para decodificacion especulativa. La cuantizacion EXL3 fue medida por Xylolabs con ExLlamaV3 1.7.5 sobre NVIDIA H200 y comparada contra BF16 en WikiText-2, chat y texto retenido.

## Capacidades

- Razonamiento visual encarnado: interpreta fotogramas de camara junto con la pose y apertura del gripper para decidir acciones.
- Memoria multi-turno dentro de un episodio: el prompt incluye el historial de observaciones y comandos, y el modelo escribe explicitamente que debe recordar.
- Planificacion y replanteamiento del plan ante cambio de contexto o nueva realimentacion.
- Generacion de comandos en texto mediante el esquema Adaptive Keypose, interpretable por un ejecutor externo.
- Capacidades heredadas de Qwen3.5-9B: generacion de texto, razonamiento y comprehension de imagenes, con etiquetas think desactivables en la plantilla de chat.
- Modo de decodificacion especulativa con prediccion multi-token (MTP) en vLLM.
- Soporte de conversacion con plantilla de chat y tokens especiales (`<|im_end|>`, `<|endoftext|>`).
- Informacion sobre tool calling, agentes generales y capacidades multilingues: no disponible en la documentacion proporcionada.

## Casos de uso

- Control de manipulacion en simulacion robotica: servir como politica vision-language en LIBERO, RoboMME y Mind2Act World mediante el servidor `worv0.robomme.server`, donde cada episodio se mantiene como una conversacion y se reutiliza la cache de prefijo.
- Evaluacion de modelos de robotica en entornos perturbados: usar LIBERO-PRO para medir robustez ante cambios de camara, objetos o instrucciones, aprovechando que el modelo genera comandos en texto auditables.
- Investigacion en memoria en tareas encarnadas: emplear las 16 tareas de memoria de RoboMME para estudiar como el modelo selecciona que recordar y como actualiza su plan cuando la informacion cambia.
- Prototipado en hardware con VRAM limitada: desplegar la variante de 3,0 bpw (6,098 GB) en una GPU de consumo de 8-12 GB para pruebas de bucle cerrado con el ejecutor de keyposes.
- Despliegue como servidor multimodal general: cargar el modelo con ExLlamaV3 o vLLM para tareas de image-text-to-text no roboticas con contexto muy largo (hasta 278.192 tokens en el modelo base).
- Generacion de datos sinteticos de razonamiento roboticos: capturar las trazas de "que ve, que recuerda, como cambia el plan" para construir datasets de imitacion o de evaluacion de agentes encarnados.
- Integracion en pipelines de evaluacion automatizada: ejecutar `vla-eval run` con configuraciones de RoboMME para comparar checkpoints cuantizados frente a BF16 con el mismo prompt.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por Xylolabs (ExLlamaV3 1.7.5, NVIDIA H200, comparacion contra BF16). Mean KL y top-1 medio ponderan por igual WikiText-2, chat y texto retenido.

| Variante | Tamano (GB) | Wiki KL | Chat KL | Held-out KL | Mean KL | Mean top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3,0 bpw | 6,098 | 0,028983 | 0,066463 | 0,032268 | 0,042571 | 91,01 % |
| 4,0 bpw | 6,962 | 0,006844 | 0,017552 | 0,006111 | 0,010169 | 95,40 % |
| 5,0 bpw | 7,826 | 0,002215 | 0,005626 | 0,002214 | 0,003352 | 97,27 % |
| 6,0 bpw | 8,690 | 0,000518 | 0,001246 | 0,000576 | 0,000780 | 98,61 % |
| 8,0 bpw | 10,418 | 0,000157 | 0,000281 | 0,000163 | 0,000200 | 99,23 % |

Resultados del modelo base WoRV-0-9B en tareas robóticas simuladas, segun la model card:

| Benchmark | Split | Resultado |
|---|---|---|
| RoboMME (16 tareas de memoria) | test, 800 episodios | 93,1 % de exito |
| Mind2Act World, Clean | validacion, 900 ensayos | 33,8 global (Mind 56,7; Act 43,0; Mind2Act 17,7) |
| LIBERO | 2.000 ensayos | 89,8 % de exito |
| LIBERO-PRO | 8.000 ensayos perturbados | 71,5 % de exito |

No se han publicado resultados de benchmarks del checkpoint EXL3 en las tareas roboticas, solo las metricas de fidelidad de cuantizacion de la tabla anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos el tamano de los pesos mas la cache KV; con 3,0 bpw se parte de 6,098 GB de pesos, y con 8,0 bpw de 10,418 GB. La cache crece con la ventana de contexto y con la resolucion del procesador de imagenes, por lo que el autor limita a 8.000 imagenes por prompt y a 2.048 tokens maximos en el ejemplo de ExLlamaV3.
- GPU recomendadas: las mediciones de cuantizacion se hicieron en NVIDIA H200; el modelo base se entrenó con 401 horas de H200. Para inferencia, cualquier GPU Ampere o posterior con suficiente VRAM; una RTX 4090 (24 GB) sera suficiente para las variantes de 3,0 a 8,0 bpw con contextos moderados.
- GPU de consumo: las variantes de 3,0 bpw y 4,0 bpw estan pensadas expresamente para entornos con memoria limitada y pueden cargar en tarjetas de 8-12 GB; las de 6,0 y 8,0 bpw requieren 12-16 GB o mas.
- Opciones de despliegue: ExLlamaV3 (libreria nativa, con el ejemplo de `Model.from_config`, `Cache`, `Generator`); vLLM para el modelo base con decodificacion especulativa MTP (`--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`); y el servidor de la propia libreria `worv0.robomme.server`. No se documenta soporte en llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible; no se publican medidas de tokens por segundo ni latencia de episodio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WoRV-0-9B-EXL3 (este) | 9B, cuantizacion EXL3 3-8 bpw | 278.192 tokens reportados para el base | Apache-2.0 | Hugging Face (repo de Xylolabs) |
| WoRV-0-9B (base, BF16) | 9B | 278.192 tokens | Apache-2.0 | Hugging Face, repo de worv-ai |
| WoRV-0-9B-Base | 9B | No disponible | No disponible | Hugging Face, repo de worv-ai |
| Qwen3.5-9B | 9B | 262.144 posiciones | No disponible en la informacion | Referenciado como arquitectura base |

No se dispone de otros modelos comparables de robotica vision-language de 9B en la informacion proporcionada para comparar rendimiento. La comparacion principal es entre el checkpoint EXL3 y el modelo base; la tabla de fidelidad de cuantizacion y los resultados de los benchmarks roboticos son los datos objetivos disponibles.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un modelo de razonamiento generativo, puede describir elementos no presentes en los fotogramas o justificar planes incorrectos; las trazas de texto deben monitorizarse en produccion.
- Validacion solo en simulacion: los resultados publicados provienen de LIBERO, RoboMME y Mind2Act World; no hay evidencia de transferencia a robots reales en la documentacion disponible.
- Degradacion por cuantizacion: la variante de 3,0 bpw tiene un Mean KL de 0,042571 y un top-1 del 91,01 %, con un Chat KL notablemente alto (0,066463); es la mas adecuada solo cuando la memoria es el factor limitante.
- Dependencia del ejecutor: el modelo no genera joint targets directamente; requiere el ejecutor Adaptive Keypose del repositorio para el bucle cerrado, y la latencia total incluye la del ejecutor y la captura de imagen.
- Longitud de contexto: la ventana de 278.192 tokens excede la del modelo preentrenado, por lo que vLLM requiere `VLLM_ALLOW_LONG_MAX_MODEL_LEN=1`; cargar contextos de este tamano implica un consumo de memoria importante.
- Idiomas: no se declara el conjunto de idiomas soportados; no asumir capacidades multilingues sin evaluacion previa.
- Disponibilidad del checkpoint: el repositorio presenta 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el NOTICE del repositorio debe revisarse en profundidad antes de redistribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WoRV-0-9B-EXL3
- Modelo base en Hugging Face: https://huggingface.co/worv-ai/WoRV-0-9B
- Modelo base preentrenado: https://huggingface.co/worv-ai/WoRV-0-9B-Base
- Articulo: https://arxiv.org/abs/2612.47164
- Repositorio de codigo: https://github.com/worv-ai/WoRV-0
- Pagina del proyecto: https://worv-ai.github.io/worv-0/
- Detalles de benchmark (archivo referenciado en la model card, BENCHMARKS.md): ruta relativa dentro del repositorio de Xylolabs
- CSV de precision por tamano (accuracy-by-size.csv): ruta relativa dentro del repositorio de Xylolabs
