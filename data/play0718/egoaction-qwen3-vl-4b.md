# play0718/EgoAction-Qwen3-VL-4B

## Resumen

EgoAction-Qwen3-VL-4B es un ajuste fino del modelo multimodal Qwen3-VL-4B-Instruct, desarrollado por el usuario play0718, especializado en la segmentacion y descripcion densa de acciones manuales en video en primera persona (egocentric video). Dado un clip y su duracion, el modelo genera leyendas en ingles con marcas de inicio y fin en segundos para la mano izquierda, la mano derecha y ambas manos.

El modelo se presenta como el checkpoint de referencia del benchmark EgoActionBench, un conjunto de evaluacion para captioning denso de acciones en videos de actividad humana en primera persona. El ajuste se realizo en dos fases: un fine-tuning supervisado seguido de optimizacion con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo. El checkpoint seleccionado para la comparativa principal corresponde al paso 170 del entrenamiento con GRPO, con un muestreo de video a 2 fps y una puntuacion EgoActionScore de 41,8 sobre 100.

Con 4.437.815.808 parametros (aproximadamente 4,4 mil millones) y un repositorio de 9,7 GB, el modelo hereda la arquitectura vision-language de la familia Qwen3-VL. Su relevancia actual radica en la escasez de modelos abiertos especializados en comprension de acciones egocentricas, un dominio clave para robotica asistencial, analisis deportivo, formacion profesional y sistemas de asistencia en primera persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL), ajuste fino del backbone Qwen3-VL-4B-Instruct |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de carga usa bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible en la model card; la licencia del modelo base Qwen3-VL-4B-Instruct se identifica como Apache License 2.0 |
| Formato de pesos | safetensors (repo de 9,7 GB con pesos, configuracion, tokenizer y procesador visual) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3-VL-4B-Instruct, un transformer multimodal denso de aproximadamente 4,4 mil millones de parametros que procesa entradas de imagen y video junto con texto. Sobre esa base, el autor aplico un ajuste fino supervisado (SFT) seguido de entrenamiento con GRPO, un algoritmo de aprendizaje por refuerzo que optimiza directamente una recompensa agregada sobre grupos de respuestas muestreadas. El checkpoint publicado corresponde al paso 170 de la fase GRPO.

El entrenamiento se orienta a una tarea de segmentacion temporal y captioning: el modelo debe localizar intervalos de accion manual y describirlos en ingles con marcas temporales en segundos para cada mano. El muestreo de video durante la evaluacion se fija a 2 fps. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni los detalles de la funcion de recompensa empleada en GRPO. El entorno de inferencia de referencia usa Transformers 4.57.1.

## Capacidades

- Segmentacion temporal de acciones manuales en video egocentrico, con marcas de inicio y fin en segundos.
- Captioning denso en ingles de acciones para mano izquierda, mano derecha y ambas manos.
- Comprension de video en primera persona (egocentric video understanding).
- Procesamiento conjunto de imagen, video y texto como modelo vision-language.
- Generacion de texto conversacional heredada del backbone Qwen3-VL-4B-Instruct.
- Integracion con el pipeline de inferencia y evaluacion de EgoActionBench (salida en `predictions.jsonl` a nivel de accion).
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Analisis de videos de formacion profesional: el modelo segmenta y describe acciones manuales en grabaciones en primera persona de aprendices de oficios, permitiendo generar transcripciones temporales de cada paso ejecutado y compararlas con el procedimiento de referencia.
- Asistencia remota en primera persona: en escenarios de soporte tecnico con gafas o camaras corporales, el modelo puede identificar cuando el usuario realiza una accion con cada mano y describirla con marcas temporales para guiar la correccion.
- Robotica y aprendizaje por imitacion: la segmentacion de acciones manuales con limites temporales precisos sirve como etiquetado automatico para datasets de demostracion egocentrica usados en entrenamiento de politicas.
- Analisis deportivo y de rehabilitacion: en grabaciones en primera persona de ejercicios o movimientos, el modelo describe que mano ejecuta cada accion y en que intervalo, util para seguimiento de rutinas.
- Investigacion en vision por computador: como checkpoint de referencia de EgoActionBench para comparar metodos de captioning denso de acciones egocentricas con una metrica estandarizada (EgoActionScore).
- Etiquetado y anotacion semiautomatica de video: generacion de leyendas temporales a nivel de accion que reducen el trabajo manual en la construccion de datasets de video en primera persona.
- Analisis de contenido de cocina o manipulacion de objetos: descripcion de secuencias de acciones manuales en videos de preparacion de alimentos o ensamblaje, con marcas temporales por mano.

## Benchmarks y rendimiento

El unico dato de rendimiento publicado en la informacion disponible es la puntuacion del modelo en el benchmark propio:

| Benchmark | Metrica | Configuracion | Resultado |
|---|---|---|---|
| EgoActionBench | EgoActionScore (0-100) | GRPO, paso 170, muestreo 2 fps | 41,8 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9-10 GB solo para pesos, mas memoria para el procesador visual, cache de atencion y frames de video; en la practica se recomienda al menos 16-24 GB de VRAM para clips con multiples frames.
- GPU recomendadas: A100 (40/80 GB) o H100 para lotes grandes y clips largos; RTX 4090 (24 GB) viable para inferencia de un solo clip en bfloat16.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion, potencialmente en GPUs de 16 GB; no se documentan pesos cuantizados oficiales.
- Opciones de despliegue: Transformers 4.57.1 con `AutoModelForImageTextToText` y `AutoProcessor` (ruta oficial documentada); el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EgoAction-Qwen3-VL-4B | 4,4 B | no disponible | Captioning denso de acciones egocentricas | no disponible (base Apache 2.0) | Hugging Face, acceso bajo solicitud |
| Qwen3-VL-4B-Instruct | ~4,4 B | no disponible | Vision-language general | Apache 2.0 | Hugging Face, abierto |
| Alternativas especializadas en video egocentrico | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos especializados en captioning de acciones egocentricas no esta disponible en la informacion proporcionada. El referente inmediato es su modelo base, Qwen3-VL-4B-Instruct, del que hereda arquitectura y capacidades generales de vision-language, pero que no esta especificamente ajustado para segmentacion temporal de acciones manuales.

## Limitaciones y advertencias

- Acceso restringido: la model card indica que es necesario solicitar acceso en la pagina del repositorio y autenticarse con `hf auth login` antes de descargar los pesos.
- Idioma: el modelo solo esta entrenado y evaluado para generar leyendas en ingles; no se documenta soporte multilingue.
- Dominio acotado: esta especializado en video egocentrico de acciones manuales; su rendimiento en otras tareas de vision-language no esta caracterizado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como modelo generativo de descripciones temporales, puede producir intervalos o descripciones de acciones inexistentes, especialmente en clips con oclusiones, movimiento de camara o manos fuera de cuadro.
- Licencia: la licencia del checkpoint no esta declarada en la informacion disponible; solo se identifica la licencia Apache 2.0 del modelo base. Antes de uso comercial debe verificarse la licencia aplicable al ajuste fino.
- Puntuacion de referencia moderada: un EgoActionScore de 41,8 sobre 100 en el propio benchmark indica margen sustancial de mejora en la tarea objetivo.
- Dependencia de version: el entorno de inferencia de referencia fija Transformers 4.57.1; otras versiones pueden no reproducir los resultados publicados.
- Sin datos de sesgo: no se documentan analisis de sesgos demograficos, culturales o de otro tipo.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/play0718/EgoAction-Qwen3-VL-4B
- Paper EgoActionBench: https://arxiv.org/abs/2611.03646
- Pagina del proyecto: https://egoaction-bench.github.io/
- Repositorio de inferencia y evaluacion: https://github.com/player0718/EgoActionBench
- Instrucciones de entorno e inferencia: https://github.com/player0718/EgoActionBench/blob/main/inference/README.md
- Protocolo de evaluacion EgoActionScore: https://github.com/player0718/EgoActionBench#evaluation-protocol
- Dataset EgoActionBench: https://huggingface.co/datasets/play0718/EgoActionBench
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
