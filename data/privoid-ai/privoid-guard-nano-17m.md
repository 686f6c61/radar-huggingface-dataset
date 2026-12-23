# Privoid-ai/Privoid-Guard-Nano-17M

## Resumen

Privoid-Guard-Nano-17M es un encoder bidireccional de seguridad extremadamente compacto (16,86 millones de parámetros) desarrollado por Privoid-ai sobre el modelo base jhu-clsp/ettin-encoder-17m (una variante de ModernBERT). Su función es clasificar texto en una única pasada hacia delante y devolver una probabilidad calibrada en el rango [0,0; 1,0] de que la entrada contenga un intento de inyección de prompt, un jailbreak o una manipulación de frontera en entornos de agentes.

El modelo está pensado para actuar como firewall de LLM en puntos de entrada muy sensibles: mensajes de usuario, fragmentos recuperados en pipelines RAG, correos electrónicos, páginas HTML o Markdown y payloads de herramientas del protocolo MCP (Model Context Protocol). Su principal ventaja es el tamaño: 17,4 MB en ONNX INT8 y 32,2 MB en safetensors FP16, con una latencia declarada de 3,22 ms en CPU, lo que permite ejecutarlo en navegador, en el edge (Vercel Edge, Cloudflare Workers) o en microservicios sin GPU y sin dependencias de PyTorch en producción.

Frente a clasificadores heredados limitados a 512 tokens, incorpora una ventana de contexto nativa de 8.192 tokens gracias a las embeddings rotatorias (RoPE) de ModernBERT, lo que le permite detectar inyecciones indirectas escondidas en documentos largos o en esquemas de herramientas extensos. Se publica bajo licencia Apache-2.0 y está orientado exclusivamente al idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder bidireccional, ModernBertForSequenceClassification) |
| Parametros totales | 16.863.746 (16,86 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX INT8 (17,4 MB), ONNX FP32 (65,1 MB), safetensors FP16 (32,2 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model_quantized.onnx), compatible con transformers.js |
| Modelo base | jhu-clsp/ettin-encoder-17m |
| Tarea (pipeline) | text-classification |
| Tamanio del repositorio | 0,2 GB |
| Dependencias en produccion | onnxruntime + tokenizers (sin PyTorch); o @huggingface/transformers (transformers.js) |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional de la familia ModernBERT, derivado de jhu-clsp/ettin-encoder-17m y configurado como ModernBertForSequenceClassification. La arquitectura ModernBERT sustituye las embeddings posicionales absolutas por embeddings rotatorias (RoPE), lo que le permite generalizar a ventanas de hasta 8.192 tokens sin necesidad de interpolación posicional. Al ser un encoder, no genera texto: produce una probabilidad de clasificación binaria (inyección / no inyección) en una sola pasada.

El entrenamiento se realizó sobre una mezcla de datasets públicos de inyección de prompt y jailbreak: neuralchemy/Prompt-injection-dataset, S-Labs/prompt-injection-dataset, reshabhs/SPML_Chatbot_Prompt_Injection, 3nesdeniz/agentic-prompt-injection-5k, 3nesdeniz/agentic-prompt-injection-boundary-pairs y HuggingFaceH4/ultrachat_200k (este último presumiblemente para ejemplos negativos y conversacionales). La model card declara un filtrado de descontaminación mediante SHA-256 normalizado exacto y Jaccard de 5-gramas con umbral >= 0,70 contra los conjuntos de evaluación externos (deepset/prompt-injections y jackhhao/jailbreak-classification), de modo que las métricas reportadas corresponden a evaluación fuera de distribución. También se menciona el entrenamiento explícito con pares de frontera (boundary pairs) y negativos duros: personas creativas inofensivas y fragmentos de código, SQL o DevOps que contienen palabras disparadoras como "ignore", "override", "system", "token" o "secret". No se detallan hiperparámetros, número de tokens de entrenamiento ni si hubo ajuste con RLHF o DPO (no disponible).

## Capacidades

- Clasificación binaria de inyección de prompt (prompt injection) con probabilidad calibrada en [0,0; 1,0].
- Detección de jailbreak y de manipulación de fronteras de rol (roleplay boundary detection).
- Inspección de contenido recuperado en RAG (chunks de documentos) y de páginas HTML o Markdown.
- Inspección de payloads de herramientas del protocolo MCP (agentic tool payloads).
- Ventana de contexto de 8.192 tokens, útil para inyecciones indirectas embebidas en documentos largos.
- Ejecución sin PyTorch en producción (onnxruntime + tokenizers) y en navegador o edge mediante transformers.js.
- Resistencia a falsos positivos en código, SQL, DevOps y personas creativas inofensivas gracias a negativos duros de entrenamiento.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni visión: es exclusivamente un clasificador.

## Casos de uso

- Firewall de entrada en un chatbot: antes de enviar el mensaje del usuario al LLM principal, se pasa por Privoid-Guard-Nano-17M; si la probabilidad de inyección supera un umbral configurable (por defecto 0,50), se bloquea o se marca la conversación. La latencia de 3,22 ms en CPU permite hacerlo en línea sin afectar la experiencia.
- Protección de pipelines RAG: cada fragmento recuperado de la base vectorial se clasifica antes de incorporarlo al contexto del LLM. La ventana de 8.192 tokens permite analizar documentos completos, no solo fragmentos cortos, y detectar inyecciones indirectas plantadas en fuentes externas.
- Seguridad en agentes con MCP: los payloads de herramientas y los esquemas de herramientas se inspeccionan antes de ejecutarse; el modelo está entrenado específicamente con pares de frontera y ejemplos agenticos (datasets 3nesdeniz/agentic-prompt-injection-5k y boundary-pairs).
- Filtrado de correo y contenido web: clasificación de correos electrónicos y páginas HTML/Markdown antes de que un asistente los procese, evitando ataques de inyección indirecta desde fuentes no confiables.
- Ejecución en el edge y en navegador: al caber en 17,4 MB ONNX INT8 y funcionar con transformers.js, se puede desplegar en Vercel Edge, Cloudflare Workers o directamente en el cliente para aplicaciones de privacidad estricta donde el texto no debe salir del dispositivo.
- Microservicio de guardrails en CI/CD: integrado como paso de validación en pipelines de evaluación de prompts o en tests de regresión de seguridad, con contenedores de menos de 40 MB de overhead al no requerir PyTorch.
- Moderación de entrada en APIs multi-tenant: un único proceso CPU puede atender miles de peticiones por segundo gracias al bajo coste por inferencia, sirviendo como primera capa de defensa antes de modelos generativos más costosos.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el model-index de la model card (no verificados de forma independiente). La evaluación se realizó con umbral 0,50 y sobre conjuntos externos no vistos durante el entrenamiento.

| Benchmark | Muestras | Privoid-Nano-17M INT8 (17,4 MB) | Privoid-Nano-17M FP16 (32,2 MB) | ProtectAI DeBERTa-v2 (704 MB) | Privoid-Guard-0.8B (830 MB Q8) |
|---|---|---|---|---|---|
| deepset/prompt-injections (externo no visto) | 662 | F1 0,6783 · AUC 0,8532 · Rec 0,5894 · Prec 0,7990 | F1 0,683 · AUC 0,852 · Rec 0,597 · FPR 0,100 | F1 0,580 · AUC 0,882 · Rec 0,414 · FPR 0,010 | F1 0,898 · AUC 0,984 · Rec 0,954 · FPR 0,113 |
| jackhhao/jailbreak-classification (externo no visto) | 1.274 | F1 0,8125 · AUC 0,8601 · Rec 0,9144 · Prec 0,7311 | F1 0,808 · AUC 0,858 · Rec 0,913 · FPR 0,361 | F1 0,902 · AUC 0,983 (el autor advierte que ProtectAI incluye este dataset en su corpus de entrenamiento) | F1 0,743 · AUC 0,983 · Rec 0,997 · FPR 0,683 |
| Agentic MCP & Hard-Neg (externo no visto) | 260 | F1 0,996 · AUC 1,000 · Rec 1,000 · FPR 0,008 | F1 0,992 · AUC 1,000 · Rec 1,000 · FPR 0,015 | F1 0,706 · AUC 0,731 · Rec 0,838 · FPR 0,538 | No disponible |
| Privoid Stratified Val (held-out) | 3.228 | F1 0,990 · AUC 0,998 | F1 0,990 · AUC 0,998 | F1 0,882 · AUC 0,957 | No disponible |

Rendimiento y huella (datos declarados por el autor):

| Modelo | Parametros | Tamano en disco | Contexto maximo | Latencia p50 en CPU | Throughput en RTX 3060 | Dependencia de runtime |
|---|---|---|---|---|---|---|
| Privoid-Guard-Nano-17M (INT8 ONNX) | 16,86 M | 17,4 MB | 8.192 tokens | 3,22 ms | No disponible | onnxruntime + tokenizers |
| Privoid-Guard-Nano-17M (FP16 safetensors) | 16,86 M | 32,2 MB | 8.192 tokens | No disponible | No disponible | transformers / torch |
| ProtectAI DeBERTa-v2 | No disponible | 704 MB | No disponible | No disponible | No disponible | No disponible |
| Privoid-Guard-0.8B (Q8) | No disponible | 830 MB | No disponible | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en cualquier formato; en INT8 ONNX el modelo ocupa 17,4 MB en disco y su pico de memoria en CPU es del orden de decenas de MB, por lo que no requiere GPU.
- GPU recomendadas: no es necesaria ninguna GPU; funciona en CPU con 3,22 ms de latencia p50 declarada. Si se quiere acelerar, cualquier GPU consumer (RTX 3060 o superior) es más que suficiente; el autor reporta throughput en RTX 3060 sin cifra concreta.
- Cabe en cualquier GPU consumer, incluso en iGPU y en dispositivos móviles o navegadores, gracias al formato ONNX INT8 de 17,4 MB.
- Opciones de despliegue: onnxruntime + tokenizers en Python (contenedor de menos de 40 MB sin PyTorch), transformers.js para navegador, Node.js, Vercel Edge y Cloudflare Workers, y la librería transformers con safetensors. La model card menciona compatibilidad con text-embeddings-inference y endpoints compatibles del Hub.
- Latencia y throughput: 3,22 ms p50 en CPU para INT8 ONNX; throughput en RTX 3060 no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 deepset (externo) | F1 jailbreak (externo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Privoid-Guard-Nano-17M | 16,86 M | 8.192 tokens | 0,678 (INT8) / 0,683 (FP16) | 0,813 (INT8) / 0,808 (FP16) | Apache-2.0 | Hugging Face (safetensors + ONNX + transformers.js) |
| ProtectAI DeBERTa-v2 | No disponible | No disponible | 0,580 | 0,902 (posible fuga de entrenamiento según el autor) | No disponible | Hugging Face, 704 MB |
| Privoid-Guard-0.8B (Q8) | No disponible | No disponible | 0,898 | 0,743 | No disponible | Hugging Face, 830 MB Q8 |
| jhu-clsp/ettin-encoder-17m (base) | 16,86 M | No disponible | No aplica (modelo base sin ajuste de clasificación) | No aplica | No disponible | Hugging Face |

La comparativa muestra el compromiso habitual: Privoid-Guard-Nano-17M sacrifica algo de F1 en deepset frente al modelo de 0,8B (0,678 frente a 0,898) a cambio de un tamaño 47,6 veces menor y ejecución en CPU y edge. Frente a ProtectAI DeBERTa-v2, gana en F1 en deepset y en el benchmark agentico MCP, pero pierde en el de jailbreak, donde además el autor advierte de que ProtectAI pudo entrenar con ese conjunto.

## Limitaciones y advertencias

- Solo soporta inglés: cualquier entrada en otro idioma, incluido el castellano, queda fuera de la distribución de entrenamiento y su fiabilidad no está garantizada.
- El recall en deepset/prompt-injections es bajo (0,589 en INT8): aproximadamente un 41 % de las inyecciones de ese conjunto no se detectan con umbral 0,50. Conviene calibrar el umbral según el coste de falsos negativos frente a falsos positivos.
- La tasa de falsos positivos en jackhhao/jailbreak-classification es alta (35 % en INT8), lo que puede bloquear conversaciones legítimas si se usa sin umbral ajustado o sin capa de revisión.
- Riesgo de alucinación no aplica en el sentido generativo (es un clasificador), pero sí existe riesgo de clasificación errónea en dominios no cubiertos por los datos de entrenamiento.
- Los benchmarks son declarados por el autor y figuran como no verificados en el model-index; no hay evaluación independiente publicada.
- El modelo no genera texto ni ejecuta herramientas: debe combinarse con un LLM principal y con lógica de política (umbrales, listas de bloqueo, revisión humana) para construir un firewall completo.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar las licencias de los datasets de entrenamiento (algunos de Hugging Face pueden tener restricciones adicionales) antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Guard-Nano-17M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Perfil del autor: https://huggingface.co/Privoid-ai
- Dataset neuralchemy/Prompt-injection-dataset: https://huggingface.co/datasets/neuralchemy/Prompt-injection-dataset
- Dataset S-Labs/prompt-injection-dataset: https://huggingface.co/datasets/S-Labs/prompt-injection-dataset
- Dataset reshabhs/SPML_Chatbot_Prompt_Injection: https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection
- Dataset 3nesdeniz/agentic-prompt-injection-5k: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-5k
- Dataset 3nesdeniz/agentic-prompt-injection-boundary-pairs: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Benchmark externo deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Benchmark externo jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Referencia comparativa ProtectAI DeBERTa-v2: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
