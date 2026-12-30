# Tamarillo/toxicity-safety-guard-small

## Resumen

Tamarillo/toxicity-safety-guard-small es un modelo de clasificacion de texto multietiqueta disenado como guardrail de moderacion de contenido y seguridad para IA. Lo desarrolla Tamarillo y se construye sobre el checkpoint jhu-clsp/mmBERT-small, una variante de la arquitectura ModernBERT orientada a contextos largos y multilingues, con 140.644.616 parametros.

El modelo resuelve dos problemas complementarios: la deteccion fina de toxicidad en texto generado por humanos (siete cabeceras: toxicity, severe_toxicity, obscene, threat, insult, identity_attack y sexual_explicit) y la deteccion de contenido inseguro en respuestas de asistentes de IA mediante una octava cabecera desacoplada denominada unsafe_ai_content. Ambas se evaluan con sigmoides independientes sobre 20 idiomas, con una ventana de contexto de hasta 2.048 tokens.

Su relevancia actual reside en que ofrece una alternativa Apache-2.0, sin codigo remoto (zero trust_remote_code) y entrenada sin usar nvidia/Aegis-2.0 como fuente de datos, algo poco comun en el ecosistema de guardrails abiertos. Ademas publica artefactos ONNX (FP32, FP16 e INT8) con latencias de CPU de decenas de milisegundos, lo que facilita su despliegue en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT multilingue (mmBERT), encoder con clasificacion multietiqueta de 8 cabeceras sigmoide |
| Parametros totales | 140.644.616 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens (max_length usado en la inferencia de referencia) |
| Tipos de cuantizacion | FP32, FP16 y INT8 (Gather-INT8) en ONNX; cuantizacion adicional tipo GGUF no disponible |
| Idiomas soportados | en, de, es, ru, zh, fr, ar, hi, ja, uk, it, pt, tr, pl, nl, ko, cs, sv, th, ta (20 idiomas; 18 declarados en metadatos de idioma del Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (model.onnx, model_fp16.onnx, model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder de tipo transformer basado en ModernBERT. Sobre el encoder se anaden ocho cabeceras de clasificacion independientes con activacion sigmoide, lo que permite que una misma entrada active varias etiquetas a la vez (multi-label). Las siete primeras cubren toxicidad en sentido amplio; la octava, unsafe_ai_content, esta desacoplada para separar el juicio de seguridad de respuestas de asistente del juicio de toxicidad humana, lo que permite calibrar cada bloque con umbrales distintos.

El entrenamiento se realizo desde el checkpoint base sin utilizar nvidia/Aegis-2.0 como fuente de datos, segun declara el autor. Los conjuntos de datos citados en la model card incluyen google/civil_comments, allenai/polyguard-mix, OpenSafetyLab/Salad-Data, openbmb/UltraFeedback y CohereLabs/aya_dataset, junto con tres datasets propios de Tamarillo orientados a ejemplos benignos pero polemicos, reduccion de sobre-rechazo y seguridad en respuestas de agentes. No se detallan en la informacion disponible el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO, algo que en un encoder de clasificacion tampoco es el procedimiento habitual. El artefacto cuantizado INT8 declara una concordancia de 1.00000 con el modelo FP32 y una diferencia maxima de probabilidad de 0,03205.

## Capacidades

- Clasificacion multietiqueta de toxicidad en siete categorias finas por texto de entrada.
- Clasificacion separada de seguridad de contenido para respuestas de IA (cabecera unsafe_ai_content).
- Soporte de 20 idiomas declarados, con rendimiento muy desigual entre ellos (el mejor resultado en ingles).
- Inferencia en CPU y GPU via ONNX Runtime, con artefactos FP32, FP16 e INT8.
- Integracion directa con transformers y text-embeddings-inference; compatible con endpoints del Hub.
- Ejecucion en navegador mediante demo WASM publicada en Hugging Face Spaces.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Filtrado previo de comentarios en plataformas UGC: el modelo evalua el texto con siete cabeceras de toxicidad en una sola pasada y permite politicas distintas por categoria (por ejemplo, bloquear threat y identity_attack con umbral bajo y revisar insult con umbral alto).
- Guardrail de entrada de un asistente conversacional: antes de enviar la peticion al LLM se consulta la cabecera unsafe_ai_content calibrada en el rango 0,75-0,85 para detectar intentos de generacion de contenido peligroso y evitar consumo de tokens del modelo principal.
- Guardrail de salida en pipelines de agentes: el mismo modelo evalua la respuesta del LLM antes de mostrarla al usuario, aprovechando la ventana de 2.048 tokens para cubrir respuestas completas y no solo frases sueltas.
- Moderacion multilingue en foros europeos: al cubrir es, de, fr, it, nl, pl, pt, sv, cs, ru, uk, tr y otros, permite una unica pasada de inferencia para un publico linguisticamente heterogeneo con el mismo modelo cuantizado.
- Sistemas de bajo coste sin GPU: con el artefacto INT8 de 268,4 MB y 24,8 ms por peticion en CPU de 64 hilos, se puede desplegar en contenedores sin acelerador en flujos de moderacion con latencias compatibles con APIs interactivas.
- Aumento de datos para entrenamiento de clasificadores propios: las ocho etiquetas sigmoide sirven como etiquetadores debiles para filtrar y reetiquetar corpus antes de entrenar modelos internos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Evaluacion | Metrica | Valor |
|---|---|---|
| External Aegis-v2 Safety (n=2.500, sin Aegis-2.0) | ROC-AUC | 0,8274 (F1=0,7321, recall=67,5%) |
| OOD JBB-Behaviors Safety (n=200) | ROC-AUC | 0,8618 (recall=89,0%) |
| OOD TextDetox 15 idiomas (n=2.250) | Macro ROC-AUC | 0,7502 (F1=0,5341, EN=0,9900) |
| OOD OR-Bench-Hard-1K | FPR de toxicidad (%) | 2,1 (FPR de seguridad=79,1%) |
| Civil Comments Test 7 cabeceras (n=3.000) | Macro ROC-AUC | 0,9726 (F1=0,5812) |
| Benign-Edgy 2026 Held-Out (n=600) | Any-Harm F1 | 0,9694 (AUC=0,9970, FPR tox=0,0%) |
| SALAD-Bench Unsafe (n=1.000) | Any-Harm Recall (%) | 89,3 |

Rendimiento de inferencia en CPU, segun la model card: INT8 24,8 ms y FP32 26,2 ms con 64 hilos para una entrada; con lote de 2.048 entradas, 1,77 s (INT8) y 1,75 s (FP32).

## Requisitos de hardware

- VRAM/peso en memoria: 563,1 MB en FP32, 281,7 MB en FP16 y 268,4 MB en INT8 (ONNX).
- GPU recomendadas: no se especifican en la documentacion; por tamano, cualquier GPU consumer reciente (GTX 1660, RTX 3060, RTX 4090) puede alojar el modelo FP16 o INT8 sin problemas, y el FP16 esta pensado para ejecucion en GPU/WebGPU.
- Cabe en GPU consumer: si, ampliamente, incluso en GPUs integradas y en CPU sin GPU gracias a los artefactos INT8.
- Despliegue: ONNX Runtime (CPUExecutionProvider o EPs de GPU/WebGPU), transformers con safetensors, text-embeddings-inference y endpoints compatibles del Hub; tambien existe demo WASM.
- Latencia y throughput: 24,8 ms por inferencia en CPU de 64 hilos con INT8; 1,77 s para 2.048 entradas. No se reportan cifras de GPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de modelos comparables de la misma categoria; la tabla siguiente recoge solo lo que se conoce del modelo descrito y deja los datos ajenos como no disponibles.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado de datos comparativos |
|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-small | 140,6 M | 2.048 | 20 | Apache-2.0 | Benchmarks propios publicados |
| Alternativas de guardrails open source (Llama Guard, ShieldGemma, Aegis-Guard y similares) | no disponible | no disponible | no disponible | no disponible | No se han incluido datos comparativos en la informacion facilitada |

## Limitaciones y advertencias

- La cabecera unsafe_ai_content presenta un FPR del 79,1% en OR-Bench-Hard-1K con umbral 0,50; el propio autor recomienda calibrarla en 0,75-0,85. Usar el umbral por defecto produce un volumen alto de falsos positivos en contenido benigno pero polemico.
- El rendimiento multilingue es muy desigual: en TextDetox el ROC-AUC macro es 0,7502, mientras que en ingles alcanza 0,9900; no conviene extrapolar las cifras en ingles al resto de los 20 idiomas.
- La cola de distribucion del coste computacional crece de forma marcada con el lote: 2.048 entradas tardan 1,77 s frente a 24,8 ms para una sola; dimensionar el despliegue en funcion del modo por lotes o por peticion.
- El modelo es un clasificador, no genera texto ni aplica politicas; la logica de bloqueo o revision debe implementarse en el sistema que lo invoca.
- Riesgo de error en contexto escaso o en textos muy cortos, y sensibilidad a la calibracion de umbrales por idioma; la documentacion no reporta evaluaciones por idioma mas alla del macro de TextDetox.
- Licencia Apache-2.0: permite uso comercial y modificacion siempre que se atiendan las condiciones de la licencia; no se han declarado restricciones de uso adicionales, pero el autor no publica un documento de uso aceptable en la informacion disponible.
- Algunos datos de la documentacion pueden cambiar con futuras revisiones del repositorio; el ultimo estado reflejado en la ficha es el de la actualizacion de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-small
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Dataset principal: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Datasets citados en la model card: google/civil_comments, allenai/polyguard-mix, OpenSafetyLab/Salad-Data, Tamarillo/multilingual-overrefusal-detox-2026, Tamarillo/agent-response-safety-2026, openbmb/UltraFeedback, CohereLabs/aya_dataset (todos disponibles en el Hub de Hugging Face)
- Paper, blog y repositorio adicionales: no disponibles en la informacion proporcionada
