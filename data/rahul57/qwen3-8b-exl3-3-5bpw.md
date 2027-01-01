# Rahul57/Qwen3-8B-EXL3-3.5bpw

## Resumen

`Rahul57/Qwen3-8B-EXL3-3.5bpw` es una cuantizacion experimental en formato EXL3 (ExLlamaV3) del modelo Qwen3-8B de Alibaba Qwen, publicada por el usuario Rahul57 en Hugging Face. El checkpoint empaqueta el modelo original con una asignacion de bits muy agresiva (3.5 bits por peso de media) orientada a ejecutar un modelo de 8.000 millones de parametros en GPUs de gama media con 12 GB de VRAM, como una RTX 3060.

La relevancia de esta ficha es doble: por un lado, demuestra que es posible servir Qwen3-8B con ventanas de contexto de 8.192 tokens en hardware consumer por debajo de 5 GiB de VRAM medidos; por otro, es un ejemplo de cuantizacion reproducible y auditable mediante la herramienta `exl3-budget`, que documenta el reparto exacto de bits entre embeddings, cabeza de salida y cuerpo del transformer. El autor advierte explicitamente de que la calidad frente a FP16 o Q4_K_M no ha sido evaluada con benchmarks.

Al tratarse de una cuantizacion y no de un modelo entrenado desde cero, la arquitectura, el entrenamiento y las capacidades son las de Qwen3-8B; esta ficha se centra en las especificaciones de la cuantizacion, el despliegue y las limitaciones derivadas de ella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (modelo base Qwen/Qwen3-8B), cuantizado en formato EXL3 |
| Parametros totales | 1.791.516.032 (metadatos del Hub para los tensores cuantizados); el modelo base Qwen3-8B tiene ~8.200 millones de parametros |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens verificados en las pruebas del autor; el modelo base Qwen3-8B soporta hasta 32.768 tokens |
| Tipos de cuantizacion | EXL3 a 3.5 bpw globales (3,499596 bpw reales); embeddings a 3 bits, cabeza de salida (head) a 4 bits y cuerpo a 3,4867 bpw |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

El checkpoint es una conversion cuantizada de `Qwen/Qwen3-8B` (revision `b968826d9c46dd6066d109eabc6255188de91218`) realizada con ExLlamaV3 (versiones 1.7.4 a 1.7.6) y la herramienta `exl3-budget`. El export contiene 1.159 tensores y 3.583.033.076 bytes de tensores, con un total de 3,499596 bpw y 413.644 bytes de margen bajo el limite de 3,500 bpw. El reparto de bits es distinto al plan estandar de EXL3: el plan de referencia usa 16 bits para embeddings y 6 para la cabeza con un cuerpo de 2,1486 bpw, mientras que este checkpoint baja embeddings a 3 bits y cabeza a 4 bits para poder subir el cuerpo a 3,4867 bpw dentro del mismo presupuesto.

No se ha realizado ningun entrenamiento adicional: el autor indica que se verificaron el diseno de los tensores, la carga offline, la generacion y la VRAM de inferencia, pero no se ha medido la calidad resultante frente a FP16 ni frente a una cuantizacion Q4_K_M. El proceso de conversion requiere mas VRAM que la inferencia y no se incluye en el repositorio el directorio de auditoria local ni los ficheros de hash. Para reproducir la asignacion se documentan los comandos `exl3-budget --model Qwen/Qwen3-8B --bpw 3.500 --out ./Qwen3-8B-EXL3-3.5bpw` y `exl3-budget --verify`.

## Capacidades

- Generacion de texto en modo conversacional y de completado, heredadas del modelo base Qwen3-8B.
- Razonamiento y modo de pensamiento (thinking mode) del modelo base, mediante las etiquetas think de su plantilla de chat.
- Generacion de codigo, matematicas y tareas de conocimiento general propias de Qwen3-8B; no se han publicado mediciones especificas para esta cuantizacion.
- Soporte de la plantilla de chat del tokenizer de Qwen3, necesaria para obtener el comportamiento esperado.
- Ejecucion en ExLlamaV3 directamente y en TabbyAPI con configuracion de cache KV.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no verificados en este checkpoint; dependen heredarse del modelo base.

## Casos de uso

- Inferencia local en GPUs de 12 GB: con un pico medido de 3,93 GiB a 2.048 tokens y 4,51 GiB a 8.192 tokens (batch 1, K8/V8), cabe holgadamente en una RTX 3060 de 12 GB y deja espacio para otras aplicaciones graficas o para un paralelismo mayor de peticiones.
- Servicio de chat en TabbyAPI: el autor proporciona una configuracion concreta (`max_seq_len: 8192`, `cache_size: 8192`, `cache_mode: "8,8"`, `chunk_size: 2048` y `EXL3_QC_STAGING=2`), lo que permite desplegar un endpoint compatible con la API de OpenAI para aplicaciones de asistente de codigo o de documentacion tecnica.
- Prototipado de agentes con contexto largo: la ventana de 8.192 tokens verificada permite mantener conversaciones multi-turno con documentos o historiales de herramientas sin superar los 5 GiB de VRAM medidos.
- Evaluacion de cuantizaciones extremas: el checkpoint sirve como caso de estudio reproducible para comparar el impacto de 3,5 bpw frente a Q4_K_M o FP16 en tareas de generacion, dado que el propio autor deja esa comparacion pendiente.
- Entornos de investigacion con presupuesto de memoria reducido: util para investigadores que necesitan ejecutar un modelo de la familia Qwen3 en estaciones de trabajo sin GPUs de datacenter.
- Reproduccion de auditorias de empaquetado: la combinacion de `exl3-budget` con el pin de revision permite verificar el reparto de bits y el tamano exacto de los tensores en un pipeline propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la calidad frente a FP16 y Q4_K_M no ha sido evaluada.

Los unicos datos de rendimiento publicados son de memoria:

| Capacidad de cache | VRAM de proceso prevista | Pico medido (local) |
|---|---:|---:|
| 2.048 tokens | 4,16 GiB | 3,93 GiB |
| 8.192 tokens | 4,69 GiB | 4,51 GiB |

Las mediciones se realizaron en Windows con el contador PDH de VRAM de proceso, batch 1, cache K8/V8, chunk de 2.048 tokens y staging completo, con procesos nuevos, un calentamiento y tres repeticiones cronometradas; las salidas con decodificacion greedy fueron identicas entre repeticiones.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,93 GiB de pico con contexto de 2.048 tokens y 4,51 GiB con 8.192 tokens, medidos en batch 1 con K8/V8 y chunk de 2.048.
- GPU recomendadas: RTX 3060 de 12 GB es la referencia validada por el autor; cualquier GPU consumer con 8 GB o mas deberia ser suficiente para contexto de 8K, aunque no se han publicado mediciones en otros modelos.
- Cabe en GPU consumer: si, en tarjetas de 12 GB (RTX 3060, RTX 4070, RTX 4080) y presumiblemente en tarjetas de 8 GB con margen reducido, sin datos verificados.
- Opciones de despliegue: ExLlamaV3 1.7.4 a 1.7.6 con PyTorch CUDA compatible, y TabbyAPI con la configuracion indicada y `EXL3_QC_STAGING=2`. No hay soporte para llama.cpp, Ollama ni vLLM, al ser un formato EXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada. TabbyAPI puede consumir VRAM adicional respecto a las mediciones con ExLlamaV3 directo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Rahul57/Qwen3-8B-EXL3-3.5bpw | ~1,79 B (tensores EXL3, base 8 B) | 8.192 verificado (base hasta 32.768) | safetensors EXL3, 3,5 bpw | Apache-2.0 | Calidad sin evaluar; despliegue solo con ExLlamaV3/TabbyAPI |
| Qwen/Qwen3-8B | ~8,2 B | 32.768 | safetensors en BF16/FP16 | Apache-2.0 | Modelo base, referencia de calidad y tamano completo en VRAM |
| Cuantizacion Q4_K_M de Qwen3-8B | ~8,2 B originales, ~4,7-5 GB en disco | 32.768 | GGUF | Apache-2.0 | Compatible con llama.cpp y Ollama; calidad conocida, mas VRAM que este checkpoint |

No hay datos de benchmarks que permitan comparar el rendimiento relativo entre las tres opciones con numeros.

## Limitaciones y advertencias

- Modelo experimental: el autor califica la publicacion de experimental y subraya que la calidad frente a FP16 y Q4_K_M no esta medida.
- El repositorio apenas tiene uso (0 descargas, 0 likes) y el checkpoint se ha publicado en la misma fecha de consulta, por lo que los datos de VRAM proceden de un unico entorno (Windows, RTX 3060 12 GB, batch 1).
- La cuantizacion a 3,5 bpw globales, con embeddings a 3 bits, es agresiva y puede degradar la coherencia en idiomas distintos del ingles y del chino, aunque no hay evaluaciones disponibles.
- Sesgos conocidos: no disponibles en la informacion proporcionada; heredados del modelo base Qwen3-8B sin mitigacion documentada.
- Riesgo de alucinacion: no evaluado en esta cuantizacion; el modelo base presenta el riesgo habitual de los LLM de 8 B.
- El formato EXL3 solo se carga con ExLlamaV3 y TabbyAPI; no es compatible con llama.cpp, Ollama, TGI ni vLLM, lo que limita las opciones de produccion.
- La conversion necesita mas VRAM que la inferencia; los ficheros de auditoria y hash no estan en el Hub.
- Requiere usar la plantilla de chat del tokenizer para obtener el comportamiento de Qwen3.
- Licencia Apache-2.0: permite uso comercial, pero al ser una modificacion del checkpoint de Qwen se recomienda revisar las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Rahul57/Qwen3-8B-EXL3-3.5bpw
- Modelo base Qwen3-8B (revision fijada): https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Repositorio exl3-budget: https://github.com/RahulGo123/exl3-budget
- Paquete PyPI exl3-budget: https://pypi.org/project/exl3-budget/
- Documentacion de mediciones del autor: https://github.com/RahulGo123/exl3-budget/blob/v1.2.0/docs/qwen3-8b-audit.md
