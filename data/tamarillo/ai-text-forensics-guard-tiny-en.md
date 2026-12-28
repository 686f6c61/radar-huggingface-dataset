# Tamarillo/ai-text-forensics-guard-tiny-en

## Resumen

Tamarillo/ai-text-forensics-guard-tiny-en es un clasificador binario de texto en inglés disenado para detectar texto generado por IA, incluido texto sometido a procesos de "humanizacion" adversarial. Lo desarrolla Tamarillo y esta construido sobre el encoder moderno jhu-clsp/ettin-encoder-32m, con 32.031.746 parametros totales y una ventana de contexto de 2.048 tokens segun los ejemplos de inferencia de la model card.

Su relevancia actual radica en el equilibrio entre coste computacional y rendimiento: con solo 32 millones de parametros ofrece un ROC-AUC medio de 0,9758 en el suite OOD-6 y 0,9993 frente a generadores humanizados de 2026, con una tasa de falsos positivos del 5,58 % sobre escritura humana no nativa (IELTS ESL). El modelo esta pensado para ejecutarse en CPU o en navegador via WASM/ONNX, con un unico fichero ONNX FP16 de 64 MB y sin dependencia de trust_remote_code, lo que lo hace apto para guardrails de contenido en el borde.

La version actual es la v4, entrenada con destilacion por conjunto de dos profesores de arquitecturas distintas. Se publica bajo licencia Apache-2.0, con pesos en safetensors y ONNX, y esta integrado en el paquete PyPI tamarillo-guardrails y en el ecosistema transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) basado en jhu-clsp/ettin-encoder-32m |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (segun el ejemplo de tokenizacion de la model card) |
| Tipos de cuantizacion | FP16 (ONNX, 64,3 MB), FP32 (ONNX, 128,4 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Tarea | Clasificacion de texto (text-classification) |
| Etiquetas | 0 = human, 1 = ai_generated |
| Tamano del repositorio | 1,9 GB |
| Modelo base | jhu-clsp/ettin-encoder-32m |

## Arquitectura y entrenamiento

El modelo parte del encoder jhu-clsp/ettin-encoder-32m y se reentrena desde cero en la version v4 como clasificador de secuencia binario (humano frente a generado por IA). La arquitectura es de tipo encoder bidireccional ModernBERT, con 32,0 millones de parametros y una ventana de 2.048 tokens, suficiente para clasificar documentos de varias paginas en una sola pasada sin trucos de chunking.

El entrenamiento de la v4 emplea destilacion de conocimiento con un ensamble de dos profesores de arquitecturas distintas: un 50 % de base-en v3 (396M) y un 50 % de small v2.1 (141M), ademas de feature-KD sobre la penultima capa de 1.024 dimensiones. Los datos de entrenamiento incluyen prosa pre-LLM de 2019 de allenai/c4 (disjunta), pares de contexto largo humano e IA de 2K tokens, y negativos de calibracion no-prosa estrictamente disjuntos de las sondas de evaluacion. El conjunto de datos propio es Tamarillo/ai-text-forensics-2026, y entre las fuentes complementarias figuran allenai/c4, liamdugan/raid, yaful/MAGE y ChristophSchuhmann/essays-with-instructions. No se detalla el uso de RLHF ni DPO.

La inferencia aplica una temperatura de calibracion de T=1,0206 sobre los logits antes del softmax, y los identificadores de etiqueta son id2label {0: "human", 1: "ai_generated"}. El modelo no requiere trust_remote_code.

## Capacidades

- Deteccion binaria de texto generado por IA en ingles, con salida de probabilidad ai_prob y etiqueta.
- Deteccion robusta frente a texto humanizado de forma adversarial (suite Humanizer 2026 con ROC-AUC de 0,9993).
- Funcionamiento en dominios fuera de distribucion, incluidos dominios no vistos de RAID (AUC de 0,9214).
- Clasificacion de contexto largo de hasta 2.000 tokens (AUC de 0,9616 en la cola de contexto largo).
- Baja tasa de falsos positivos sobre escritura humana no nativa (IELTS ESL, 5,58 % a umbral 0,50).
- Ejecucion en CPU x86 con ONNX Runtime sin PyTorch, y en navegador via transformers.js/WASM.
- Integracion directa con vLLM/transformers y con text-embeddings-inference y endpoints compatibles.
- Clasificacion de entradas degeneradas (vacio, solo espacios, puntuacion o un solo caracter) con retorno seguro de "human".
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Guardrail de moderacion en foros y redes sociales: clasificar publicaciones de 30 a 50 palabras o mas y marcar automaticamente las que superen un umbral de probabilidad de IA, aprovechando el bajo FPR en escritura no nativa para no penalizar a autores extranjeros.
- Control de integridad academica: puntuar ensayos en ingles de hasta 2.048 tokens en una sola pasada, con deteccion especifica de humanizacion adversarial (AUC de 0,9993 en Humanizer 2026).
- Filtrado de datos sinteticos en pipelines de entrenamiento: como filtro previo para separar prosa humana pre-LLM de generaciones modernas y reducir contaminacion de datasets.
- Ejecucion en el navegador para plataformas de edicion: el modelo ONNX FP16 de 64 MB puede correr en WASM con transformers.js, permitiendo avisar al usuario mientras redacta sin enviar el texto a un servidor.
- Deteccion en el borde de formularios publicos: clasificar mensajes recibidos en un servicio de atencion al cliente en CPU (9,1 ms FP32 a 64 tokens con 4 hilos), integrandolo en un servicio ligero en Python con tamarillo-guardrails.
- Auditoria de contenido generado en CMS: ejecutar el modelo sobre articulos almacenados para etiquetar retroactivamente piezas generadas por IA antes de la adopcion de politicas editoriales.
- Deteccion en contextos de contexto largo: analizar informes o ensayos de hasta 2.000 tokens, donde los detectores basados en 512 tokens pierden rendimiento (AUC de 0,9616 en la cola de 2K frente a 0,5518 de desklib).
- Calibracion de umbrales por vertical: la probabilidad devuelta permite fijar umbrales distintos por caso de uso en funcion del coste relativo de falsos positivos y falsos negativos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre los suites OOD-6, RAID Unseen Domains, cola de contexto largo 2K, Humanizer 2026 e IELTS ESL:

| Modelo | Parametros | OOD-6 Mean AUC | RAID Domains AUC [OOD] | 2K LC-Tail AUC / F1 [OOD] | Humanizer 26 AUC [OOD] | IELTS ESL FPR [OOD] | CPU @ 64t |
|---|---:|---:|---:|---|---:|---:|---|
| ai-text-forensics-guard-tiny-en (v4) | 32,0M | 0,9758 | 0,9214 | 0,9616 / 0,6421 | 0,9993 | 5,6 % | 9,1 ms FP32 |
| ai-text-forensics-guard-tiny-en (v3 previa) | 32,0M | 0,9756 | 0,8943 | 0,8662 / 0,1553 | 0,9987 | 3,8 % | 9,5 ms FP32 |
| ai-text-forensics-guard-small-en | 150,0M | 0,9659 | 0,8425 | 0,8859 / 0,2650 | 0,9981 | 5,2 % | 23 ms FP32 |
| ai-text-forensics-guard-base-en | 396,0M | 0,9751 | 0,8924 | 0,9241 / 0,4737 | 0,9970 | 5,0 % | 55 ms FP32 |
| desklib/ai-text-detector-v1.01 | 434,0M | 0,9924 | 0,9801 | 0,5518 / 0,0926 | 0,9993 | 49,5 % | Sin ONNX |
| TrustSafeAI/RADAR-Vicuna-7B | 355,0M | 0,9329 | 0,8826 | 0,5000 / 0,0385 | 0,8961 | 24,0 % | Sin ONNX |

Notas: la model card indica que la v4 mejora frente a la v3 en RAID Domains (0,8943 a 0,9214) y en la cola de contexto largo (F1 de 0,1553 a 0,6421), con un ligero aumento del FPR en IELTS ESL (3,8 % a 5,6 %). La latencia declarada por el autor es de 9,1 ms en FP32 y 11,3 ms en FP16 sobre CPU x86 a 64 tokens con 4 hilos.

## Requisitos de hardware

- Inferencia en CPU: es el escenario principal. La model card reporta 9,1 ms en FP32 y 11,3 ms en FP16 sobre x86 a 64 tokens con 4 hilos.
- VRAM estimada: minimo. En FP16 el modelo pesa 64,3 MB en ONNX y en FP32 128,4 MB; cabe en cualquier GPU consumer y en dispositivos con poca memoria.
- GPU recomendadas: ninguna especifica; cualquier GPU consumer (por ejemplo, RTX 3090 o RTX 4090) ejecuta el modelo con holgura. No se publican datos para A100/H100, pero el modelo no los requiere.
- Cabe en GPU consumer: si, en cualquier GPU con 1 GB o mas de VRAM, y tambien en Apple Silicon via ONNX Runtime o transformers.js.
- Opciones de despliegue: ONNX Runtime (via tamarillo-guardrails), transformers.js/WASM en navegador, transformers con AutoModelForSequenceClassification, vLLM/text-embeddings-inference segun la model card. No hay version GGUF publicada.
- Latencia/throughput: 9,1 ms FP32 / 11,3 ms FP16 por inferencia de 64 tokens segun el autor; no se publican metricas de throughput agregado.

## Comparativa con modelos similares

| Aspecto | guard-tiny-en (v4) | guard-small-en | guard-base-en | desklib/ai-text-detector-v1.01 | RADAR-Vicuna-7B |
|---|---|---|---|---|---|
| Parametros | 32,0M | 150,0M | 396,0M | 434,0M | 355,0M |
| OOD-6 Mean AUC | 0,9758 | 0,9659 | 0,9751 | 0,9924 | 0,9329 |
| 2K LC-Tail AUC | 0,9616 | 0,8859 | 0,9241 | 0,5518 | 0,5000 |
| IELTS ESL FPR | 5,6 % | 5,2 % | 5,0 % | 49,5 % | 24,0 % |
| ONNX / CPU | Si (64,3 MB FP16) | no disponible | no disponible | No | No |
| Licencia | Apache-2.0 | no disponible | no disponible | no disponible | no disponible |
| Disponibilidad | Hugging Face, PyPI, demo WASM | Hugging Face | Hugging Face | Hugging Face | Hugging Face |

La comparativa muestra el eje diferencial del modelo: frente a detectores mas grandes con mejor AUC agregado (desklib, 0,9924), el tiny-en mantiene AUC competitivo en contexto largo y un FPR mucho mas bajo en escritura no nativa, ademas de ser desplegable en CPU y navegador.

## Limitaciones y advertencias

- Solo soporta ingles; no hay cobertura multilingue (el autor remite a guard-small para 10 idiomas).
- Recomendacion del autor: usar al menos 30-50 palabras de prosa natural; entradas vacias, solo espacios, solo puntuacion o de un solo caracter devuelven "human" de forma segura.
- Es un clasificador estadistico y puede cometer errores en textos muy cortos, generos atipicos o escritos por autores no nativos, con un FPR medido del 5,58 % sobre IELTS ESL en OOD.
- Los resultados de OOD-6 y Humanizer 2026 estan declarados por el autor y marcados como no verificados en el model-index; conviene validar sobre el corpus propio antes de usar en produccion.
- Aunque el autor incluye ataques de RAID y texto humanizado, no hay garantia frente a generadores o tecnicas de evasion no vistas; la deteccion de texto IA es adversarialmente fragil.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones especificas de uso. Conviene conservar el aviso de licencia y verificar los terminos de los datasets de entrenamiento (C4, RAID, MAGE, essays-with-instructions) si se redistribuye el modelo.
- No apto para generacion, tool calling, agentes, vision ni audio.
- El modelo base es Ettin (ModernBERT), por lo que hereda la dependencia de un tokenizador con contexto de 2.048 tokens; textos mas largos se truncan en la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo hermano pequeno (10 idiomas): https://huggingface.co/Tamarillo/ai-text-forensics-guard-small
- guard-small-en: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small-en
- guard-base-en: https://huggingface.co/Tamarillo/ai-text-forensics-guard-base-en
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Suite multimodal WASM: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- Paquete PyPI tamarillo-guardrails: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Dataset C4: https://huggingface.co/datasets/allenai/c4
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
- Dataset essays-with-instructions: https://huggingface.co/datasets/ChristophSchuhmann/essays-with-instructions
- Modelo comparable desklib: https://huggingface.co/desklib/ai-text-detector-v1.01
- Modelo comparable RADAR: https://huggingface.co/TrustSafeAI/RADAR-Vicuna-7B
