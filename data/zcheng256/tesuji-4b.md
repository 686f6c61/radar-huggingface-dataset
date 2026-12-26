# zcheng256/Tesuji-4B

## Resumen

Tesuji-4B es un modelo de vision-lenguaje (VLM) especializado en manipulacion robotica en bucle cerrado dentro de simulacion, desarrollado por zcheng256 mediante fine-tuning de Qwen/Qwen3.5-4B. En cada turno de interaccion, el modelo predice un unico comando para el efector final del robot y, tras observar el resultado (nueva imagen y nuevo estado), decide el siguiente movimiento; no es, por tanto, un planificador offline, sino un agente de control reactivo que se realimenta de la simulacion.

El modelo alcanza un 87,15 % de exito global en los cuatro suites del benchmark LIBERO (1.743 de 2.000 episodios), con un coste declarado de 10,69 horas-GPU de A100-80GB para el post-entrenamiento sobre un total de ocho aceleradores. Esto lo convierte en una referencia interesante para quien necesite un agente de manipulacion con licencia Apache 2.0, pesos BF16 completos, procesador y plantilla de conversacion incluidos, y un formato de salida estructurado (JSON por turno) facilmente integrable en un bucle de control.

El repositorio publica los pesos y el processor, pero la metodologia de entrenamiento, los datos, el codigo y el informe tecnico estan marcados como "coming soon", lo que limita la reproducibilidad completa y obliga a tratar como preliminares las cifras declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), derivado de Qwen/Qwen3.5-4B; tipo exacto no disponible |
| Parametros totales | 5.174.964.736 (aproximadamente 5,17 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repositorio; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers), con tokenizer, processor y chat template incluidos |
| Pipeline | image-text-to-text |
| Repositorio | 10,4 GB |
| Etiquetas | robotics, robot-use-agent, libero, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte del base model Qwen/Qwen3.5-4B, un transformer multimodal con torre de vision, y se adapta por fine-tuning para predecir exactamente un comando de efector final por turno. Cada inferencia recibe la instruccion de la tarea, el historial de interaccion, el estado actual del robot y dos imagenes RGB (primero la camara fija y despues la camara de muneca). La salida es un objeto JSON con siete campos: cambios relativos de posicion (`x`, `y`, `z`), de orientacion (`roll`, `pitch`, `yaw`) y apertura de pinza (`width`). La traslacion y la pinza se expresan en centimetros y la rotacion en radianes.

El entrenamiento consistio en post-entrenamiento sobre ocho NVIDIA A100 de 80 GB, con 10,69 horas-GPU registradas (1 h 20 min 12 s) contabilizando unicamente las actualizaciones registradas para este checkpoint; el autor excluye explicitamente el preentrenamiento base, la preparacion de datos, la inferencia del profesor, la extraccion de caracteristicas offline y las ejecuciones de desarrollo. No se han publicado datos sobre el volumen de tokens, la composicion del dataset, ni sobre si se emplearon tecnicas como RLHF, DPO o aprendizaje por imitacion; la seccion de metodo y schedule aparece como "coming soon". Se recomienda inferencia con `enable_thinking=False` y `do_sample=False`, lo que implica decodificacion greedy y ausencia de modo razonamiento. Los parametros activos y la longitud de contexto no estan disponibles.

## Capacidades

- Generacion de comandos de manipulacion en formato JSON estructurado, con siete campos con unidades definidas.
- Control en bucle cerrado: el modelo observa el resultado del comando anterior antes de elegir el siguiente.
- Comprension de imagenes RGB desde dos puntos de vista simultaneos (camara fija y camara de muneca).
- Seguimiento de instrucciones de tarea en lenguaje natural e integracion del historial de interaccion y del estado del robot en la decision.
- Evaluacion publicada en los cuatro suites de LIBERO: Spatial, Object, Goal y Long.
- Conversacional en el sentido de que el chat template se aplica al bucle multi-turno de la interaccion robotica.
- No hay evidencia en la informacion disponible de soporte de tool calling generico, function calling arbitrario, modo thinking activado, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Manipulacion robotica en bucle cerrado en simulacion: el modelo recibe estado y dos imagenes por turno y devuelve un delta de pose de efector final en JSON; es el proposito principal declarado y esta validado a 87,15 % en LIBERO.
- Evaluacion de politicas de control en entornos tipo LIBERO: con 24 episodios concurrentes por GPU y una latencia media de 1,64 s por turno, es viable lanzar baterias de 2.000 episodios en aproximadamente 65 minutos sobre ocho A100, como reporta el autor.
- Generacion de datos de demostracion en simulacion: el modelo puede actuar como politica generadora de trayectorias que despues se reutilizan para entrenar otras politicas o para analizar modos de fallo por suite (por ejemplo, la suite Long, que cae al 74,2 %).
- Investigacion en agentes de manipulacion con VLM: al ser licencia Apache 2.0 y publicar pesos BF16 completos, es una base legalmente permisiva para derivar checkpoints propios, aunque la falta de codigo de entrenamiento limita la reproduccion.
- Integracion como nodo de decision en un pipeline de robotica existente: el contrato JSON de siete campos con unidades explicitas (cm y rad) simplifica el adaptador hacia cinematica inversa o controladores de bajo nivel.
- Benchmarking comparativo de VLM para robotica: el grid de resultados por suite (Object 98,8 %, Spatial 88,8 %, Goal 86,8 %, Long 74,2 %) sirve como referencia cuantitativa frente a otros agentes de manipulacion.
- Analisis de latencia en produccion simulada: el autor publica percentiles (mediana 1,52 s, p95 2,88 s con hasta 24 episodios concurrentes por GPU), datos utiles para dimensionar bucles de control que requieran respuestas por debajo de 3 s.

## Benchmarks y rendimiento

Evaluacion en LIBERO: 40 tareas con 50 estados iniciales cada una, decodificacion greedy, thinking deshabilitado.

| Suite | Episodios exitosos | Tasa de exito |
|---|---:|---:|
| Spatial | 444 / 500 | 88,8 % |
| Object | 494 / 500 | 98,8 % |
| Goal | 434 / 500 | 86,8 % |
| Long | 371 / 500 | 74,2 % |
| **Global** | **1.743 / 2.000** | **87,15 %** |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparativas numericas frente a otros modelos dentro de la model card.

## Requisitos de hardware

- Entrenamiento y evaluacion originales: ocho NVIDIA A100 de 80 GB; 10,69 horas-GPU de post-entrenamiento y 8,77 horas-GPU para la evaluacion completa de 2.000 episodios (1 h 05 min 47 s de tiempo transcurrido).
- Inferencia en BF16: con 5,17 mil millones de parametros, los pesos ocupan aproximadamente 10,4 GB en BF16, mas activaciones y cache de vision; se requiere una GPU con al menos 16-24 GB de VRAM en la practica, aunque el autor no publica cifras de VRAM medidas.
- GPU consumer: no hay mediciones publicadas; con 5,17 mil millones de parametros en BF16, tarjetas de 24 GB como la RTX 4090 deberian ser suficientes en teoria, y cuantizaciones de 8 bits o 4 bits (no publicadas) reducirian el requisito por debajo de 8 GB.
- Latencia declarada: 1,64 s por turno de media (mediana 1,52 s, p95 2,88 s) con hasta 24 episodios concurrentes por GPU en A100, incluyendo cola de peticiones y excluyendo la ejecucion del simulador.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles (tag `endpoints_compatible`). No se ha publicado verificacion con vLLM, llama.cpp, Ollama ni TGI, ni existen conversiones GGUF en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tesuji-4B | 5,17 B | no disponible | 87,15 % global (LIBERO) | Apache 2.0 | Pesos, tokenizer y processor publicos; codigo y datos "coming soon" |
| Qwen/Qwen3.5-4B (base model) | no disponible en la informacion | no disponible | no disponible (no es agente de manipulacion) | no disponible en la informacion | Hugging Face |
| Otros VLM para robotica de tamano 3-8 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado resultados de benchmarks de otras alternativas en la informacion disponible, por lo que la comparativa cuantitativa se limita a la fila de Tesuji-4B.

## Limitaciones y advertencias

- Evaluacion exclusivamente en simulacion (LIBERO); los resultados out-of-distribution estan marcados como "coming soon", por lo que no hay evidencia publicada de transferencia al mundo real.
- El ratio de exito desciende a 74,2 % en tareas largas frente al 98,8 % en manipulacion de objetos; el rendimiento es sensible a la complejidad temporal de la tarea.
- Idiomas: solo se declara ingles; no hay garantia de comportamiento correcto con instrucciones en castellano u otras lenguas.
- Longitud de contexto no publicada: el mecanismo de historial multi-turno no tiene limite documentado.
- Entrenamiento y datos no disponibles: no se puede auditar la composicion del dataset, el metodo de post-entrenamiento ni el posible uso de datos del benchmark; el riesgo de contaminacion no se puede evaluar.
- Riesgo de alucinacion en la salida estructurada: el modelo podria emitir JSON con valores fuera de rango o no conformes al esquema; se necesita validacion y saneado en produccion.
- Riesgo de sesgos heredados del modelo base (Qwen3.5-4B) y de los datos de simulacion, sin analisis publicado.
- Licencia Apache 2.0 permisiva para uso comercial; el propio autor la aplica a los pesos, pero el modelo base tiene su propia licencia y terminos, no detallados en la informacion disponible.
- No se ha publicado codigo de entrenamiento, evaluación ni datos; la reproducibilidad independiente esta limitada.
- La invocacion debe hacerse con la plantilla de chat incluida, `enable_thinking=False` y decodificacion greedy (`do_sample=False`); desviarse de esta configuracion puede degradar el rendimiento y no hay resultados publicados con otras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zcheng256/Tesuji-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://huggingface.co/zcheng256/Tesuji-4B/blob/main/LICENSE
- Otros enlaces (paper, blog, repositorio de codigo, demo) no disponibles en la informacion proporcionada.
