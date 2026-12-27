# shubha07m/vlm-time-machine-qwen3-vl-2b-lora

## Resumen

vlm-time-machine-qwen3-vl-2b-lora es un adaptador LoRA de tipo PEFT que se aplica sobre el modelo base Qwen3-VL-2B-Instruct para una tarea muy acotada: describir cambios visibles entre dos fotografias fechadas a partir de contexto cronologico aportado y devolver la respuesta en un esquema JSON denominado Schema 3. Lo publica el usuario de Hugging Face shubha07m dentro del proyecto "VLM Time Machine" ("Down the Live Memory Lane"), y se distribuye como prototipo de investigacion e ingenieria, no como sistema de monitorizacion validado.

El adaptador entrena 8.716.288 parametros sobre el modelo de 2.000 millones de parametros (Qwen3-VL-2B-Instruct), congelando el codificador de vision, los mergers multimodales y el resto de pesos preentrenados. La motivacion es conseguir que un modelo de 2B emita JSON estructuralmente valido y clasifique tipos de cambio con una latencia notablemente menor que la de un modelo profesor de 4B, un requisito habitual en pipelines de analisis visual por lotes.

Su relevancia es limitada pero ilustrativa: el adaptador ocupa apenas unos megabytes (el repositorio figura con 0,0 GB) y demuestra que un LoRA de rango 8 sobre 196 proyecciones del modelo de lenguaje basta para transformar una salida multimodal generica en una salida estructurada. No obstante, con 40 ejemplos de entrenamiento, una sola semilla y un conjunto de test de 10 ejemplos, la evidencia de generalizacion es muy debil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un VLM transformer multimodal base, Qwen3-VL-2B-Instruct |
| Parametros totales | Modelo base de 2B (valor exacto no disponible) mas 8.716.288 parametros entrenables del adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye y se evalua en BF16 con carga FP32 del LoRA |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere los pesos base Qwen3-VL-2B-Instruct en revision 89644892e4d85e24eaac8bacfd4f463576704203 |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 8, alpha 16 y dropout 0,05 sobre 196 proyecciones del modelo de lenguaje (q, k, v, o, gate, up y down). El codificador de vision, los mergers multimodales y todos los pesos preentrenados permanecen congelados. La entrada son dos imagenes RGB con cotas del procesador de 65.536 a 262.144 pixeles y las plantillas de prompt exactas "temporal-v4"; la supervision cubre toda la respuesta JSON revisada por humanos mas el token de terminacion, mientras que los tokens de sistema, usuario, imagen y relleno quedan enmascarados.

El entrenamiento se ejecuto en un Apple M4 Max con backend MPS, carga del modelo en BF16, LoRA en FP32, gradient checkpointing y AMP desactivado. El bucle usa microbatch 1, acumulacion de gradiente 4, perdida de entropia cruzada normalizada por tokens, AdamW con LR 1e-4 y weight decay 0,01, semilla 42. El experimento completo preveia cinco epocas y 50 actualizaciones; el checkpoint publicado corresponde a la epoca 4 (actualizacion 40), con la menor perdida de validacion (0,490138). El conjunto de datos consta de 40 ejemplos de entrenamiento, 10 de validacion y 10 de test, disjuntos por ubicacion fisica; las etiquetas incluyen salidas de un profesor 4B corregidas manualmente. La carga se hace mediante PEFT sin fusionar pesos, validando la revision base, la identidad temporal-v4 y las cotas de imagen; la integridad del peso esta fijada por el SHA-256 6a764f53d5c396ccf4dde74b70f1b4ce8d7c39070b9a988366b89e514d74c067.

## Capacidades

- Salida en JSON estricto conforme al esquema "Schema 3" a partir de dos imagenes y contexto cronologico provisto.
- Clasificacion de presencia de cambio y del tipo de cambio entre las dos fotografias.
- Razonamiento temporal-visual asistido: utiliza el contexto cronologico suministrado, no una nocion autonoma del tiempo.
- Capacidad multimodal heredada del modelo base (imagenes RGB como entrada, texto como salida).
- Capacidad multilingue: solo ingles.
- Tool calling, modo pensamiento, audio: no disponible o no verificado en esta adaptacion.
- Compatible con inferencia codiciosa determinista (greedy decoding) segun la evaluacion publicada.

## Casos de uso

- Analisis por lotes de series de fotografias geoposicionadas: el adaptador emite JSON estructurado que puede persistirse directamente en una base de datos o en un sistema de informes sin post-procesado fragil.
- Preprocesado para revision humana: genera una primera propuesta de tipos de cambio que un revisor valida, reduciendo el tiempo de etiquetado manual.
- Prototipado de pipelines de monitorizacion visual repetitiva en entornos con limitaciones de VRAM, donde un modelo de 2B cabe en GPU de consumo.
- Investigacion sobre tecnicas LoRA para salida estructurada en VLMs, reutilizando el adaptador como referencia metodologica y el repositorio con la implementacion de inferencia.
- Experimentos academicos sobre aislacion geografica de datos y evaluacion de pequenos conjuntos de validacion/test, dado que el estudio documenta su protocolo (ubicacion disjunta, semilla unica).
- demostraciones educativas de ajuste fino de un VLM en hardware Apple Silicon (MPS), ya que el entrenamiento se ejecuto integramente en un M4 Max.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test existente de diez ejemplos, con inferencia BF16 comun, decodificacion greedy y denominadores normalizados sobre todos los intentos:

| Metrica | Base 2B | Adaptador BF16 E4 | Profesor 4B |
|---|---:|---:|---:|
| Validez estricta Schema 3 | 0% | 90% | 80% |
| Validez normalizada Schema 3 | 70% | 90% | 80% |
| Precision de presencia de cambio | 50% | 80% | 70% |
| Concordancia exacta de tipo de cambio | 0% | 60% | 60% |
| Micro F1 de tipo de cambio | 0,105 | 0,500 | 0,762 |
| Macro F1 por clase de tipo de cambio | 0,061 | 0,333 | 0,528 |
| Latencia media de inferencia | 7,94 s | 10,75 s | 17,93 s |

El adaptador es un 40,1% mas rapido en media que el profesor 4B, pero mantiene micro y macro F1 inferiores a este. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 2B parametros y el adaptador anade 8,7 millones, por lo que la carga en BF16 es compatible con GPUs de 8 a 16 GB de VRAM, aunque no hay mediciones publicadas.
- GPU recomendadas: el estudio se ejecuto en Apple M4 Max con MPS; el codigo del repositorio admite el parametro --device mps. Soporte CUDA no verificado segun la propia model card.
- GPU de consumo: previsiblemente cabe en GPUs de 8 GB o mas en BF16, aunque no consta ninguna prueba publicada.
- Despliegue: el adaptador esta disenado para la implementacion de inferencia del repositorio GitHub del proyecto (scripts/demo.py y scripts/infer.py), cargando el base por separado y aplicando el adaptador via PEFT. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni formato GGUF.
- Latencia y throughput: latencia media de 10,75 s por ejemplo en el test de diez casos, incluyendo procesamiento de entrada y generacion sincronizada, sin contar carga del modelo; throughput no disponible.
- Requiere fijar la revision del modelo base 89644892e4d85e24eaac8bacfd4f463576704203 y preservar release_metadata.json, training_identity.json y tensor_checksums.json para una reproduccion exacta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test 10 ejemplos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vlm-time-machine-qwen3-vl-2b-lora | 2B base + 8,7M LoRA | No disponible | Validez estricta 90%; micro F1 0,500; 10,75 s | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-VL-2B-Instruct (base) | 2B | No disponible | Validez estricta 0%; micro F1 0,105; 7,94 s | Apache 2.0 | Hugging Face |
| Profesor 4B del proyecto | 4B (valor exacto no disponible) | No disponible | Validez estricta 80%; micro F1 0,762; 17,93 s | No disponible | No distribuido en el repositorio |

No se comparan modelos de proposito general como GPT-4V o Llama 3.2 Vision porque no hay resultados de esquema comun en la informacion disponible; la tabla se limita a los tres modelos evaluados por el propio estudio.

## Limitaciones y advertencias

- Datos insuficientes: 40 ejemplos de entrenamiento, una sola semilla, test de 10 ejemplos parcialmente inspeccionado y etiquetas imperfectas con puntuacion semantica humana incompleta. El aumento de metricas no demuestra generalizacion ni superioridad semantica.
- Riesgo de alucinacion: el modelo puede inventar cambios donde no existen, asignar etiquetas de vegetacion inadecuadas y confundir condiciones meteorologicas con cambios permanentes.
- El profesor 4B se usa como referencia, no como verdad absoluta; el adaptador mantiene micro F1 (0,500 frente a 0,762) y macro F1 (0,333 frente a 0,528) inferiores a el.
- El adaptador esta ajustado al harness del proyecto y no es un formato de prompt universal; no funciona como modelo autonomo sin el base Qwen3-VL-2B-Instruct y la plantilla temporal-v4.
- Solo ingles; no verificado en castellano ni en otros idiomas.
- Hardware: MPS verificado, CUDA y otros aceleradores no comprobados. La inferencia es mas lenta que el base 2B (10,75 s frente a 7,94 s).
- Uso responsable: no debe emplearse como unica base para decisiones consecuentes de monitorizacion; se requiere revision humana.
- Distribucion: no se incluyen ejemplos de entrenamiento ni referencias humanas en el repositorio. El tamano del repo figura como 0,0 GB y la licencia Apache 2.0 permite uso comercial, pero las metricas proceden de un conjunto de diez ejemplos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/shubha07m/vlm-time-machine-qwen3-vl-2b-lora
- Repositorio GitHub del proyecto, aplicacion y demo de resultados guardados: https://github.com/shubha07m/vlm-time-machine
- Mecanica de entrenamiento: https://github.com/shubha07m/vlm-time-machine/blob/main/docs/training.md
- Evaluacion completa de seis modelos: https://github.com/shubha07m/vlm-time-machine/blob/main/docs/evaluation.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct (revision 89644892e4d85e24eaac8bacfd4f463576704203)
