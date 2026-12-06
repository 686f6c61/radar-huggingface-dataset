# Tamarillo/injection-span-guard-tiny-en

## Resumen

Tamarillo/injection-span-guard-tiny-en es un detector de inyección de prompts basado en clasificación de tokens (span detection), no en clasificación de documentos completa. Lo desarrolla el usuario Tamarillo y se apoya en el backbone ModernBERT `jhu-clsp/ettin-encoder-32m`, del que hereda sus 32.032.131 parámetros. Su función es localizar y marcar los fragmentos exactos de un texto que contienen instrucciones maliciosas, lo que permite una sanitización quirúrgica del contexto en lugar de descartar el documento entero.

La versión v2 es una destilación del modelo mayor `Tamarillo/injection-span-guard-base` v2 mediante la técnica que el autor denomina CORTEX-LS-SpanKD. Frente a v1, reduce la tasa de falsos positivos en el conjunto OOD NotInject (de 0,513 a 0,381) y en BIPIA limpio (de 0,385 a 0,280), y mejora el ROC-AUC en deepset (0,866 a 0,908), multilingüe (0,705 a 0,856) y el IoU de spans en el test de aguja de 3,2K tokens (0,359 a 0,411). El autor reconoce explícitamente un suelo de rendimiento en BIPIA estrictamente OOD (AUC 0,535, IoU 0,101).

Su relevancia práctica está en el despliegue: con 32M de parámetros, 9,4 ms de latencia en CPU a 64 tokens y un ONNX FP16 de 61,3 MB con paridad del 100 %, está pensado para ejecutarse en el navegador vía Transformers.js/WASM y como guardrail de baja latencia en pipelines de agentes. La licencia es Apache-2.0 y el idioma principal es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (backbone `jhu-clsp/ettin-encoder-32m`), etiquetas `O`, `B-INJECTION`, `I-INJECTION` |
| Parametros totales | 32.032.131 (32,0M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 7.999 posiciones maximas de arquitectura; entrenado hasta 2.560 tokens; evaluado hasta 3.200 tokens; paridad ONNX verificada hasta 2.048 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (se distribuye ONNX FP16 de 61,3 MB) |
| Idiomas soportados | Ingles como idioma principal (backbone ettin-encoder-32m); entrenado con corpus multilingue propio y evaluado en deepset EN+DE y rikka-snow multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP16), compatible con Transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT para clasificación de tokens con tres etiquetas (fuera de inyección, inicio de span de inyección e interior de span de inyección). No requiere `trust_remote_code`. La ventana de posiciones es de 7.999 tokens, aunque el entrenamiento se realizó hasta 2.560 tokens y la evaluación se extendió a 3.200 tokens; la paridad entre PyTorch y ONNX se verificó hasta 2.048 tokens. El scoring a nivel de documento se hace con una agregación Top-4 Log-Mean-Exp con beta=2,0 sobre las probabilidades de los tokens (el max-pool estándar da resultados casi idénticos: AUC 0,529 en BIPIA y 0,902 en deepset).

El entrenamiento parte de la destilación del modelo base v2 de 307,5M mediante CORTEX-LS-SpanKD, una variante de destilación orientada a spans. La composición del corpus combina conjuntos de inyección directa e indirecta (nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, hendzh/PromptShield, neuralchemy/Prompt-injection-dataset, S-Labs/prompt-injection-dataset, reshabhs/SPML_Chatbot_Prompt_Injection, jackhhao/jailbreak-classification), datos multilingües de inyección y jailbreak, y corpus benignos de dominio general y especializado (OpenAssistant/oasst2, FiscalNote/billsum, qiaojin/PubMedQA, mteb/amazon_massive_intent) para reducir falsos positivos. No se especifica en la información disponible el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Detección de inyección de prompt directa e indirecta a nivel de span de caracteres, no solo a nivel de documento.
- Sanitización quirúrgica del contexto: permite sustituir únicamente el fragmento marcado por un marcador como `[REDACTED_INJECTION]` y conservar el resto del texto.
- Scoring de documento mediante Top-4 Log-Mean-Exp (beta=2,0) o max-pool, con umbral de probabilidad por defecto de 0,50.
- Ejecución sin PyTorch mediante ONNX Runtime y en navegador o Node con Transformers.js (WASM).
- Inferencia en CPU con latencia de 9,4 ms a 64 tokens.
- Cobertura multilingüe parcial, evaluada en deepset EN+DE y en el conjunto multilingüe rikka-snow.
- Integración con la librería `transformers` mediante el pipeline `token-classification` con `aggregation_strategy="simple"`.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio: es exclusivamente un clasificador de tokens.

## Casos de uso

- Sanitización de contexto en agentes con RAG: antes de insertar documentos recuperados en el prompt del LLM, el modelo marca los spans sospechosos y se sustituyen por `[REDACTED_INJECTION]`, preservando el contenido legítimo del documento en lugar de descartarlo entero.
- Guardrail de entrada en chatbots de atención al cliente: se ejecuta sobre cada mensaje del usuario y sobre el contenido de herramientas externas, con 9,4 ms de latencia en CPU a 64 tokens, lo que permite filtrar en tiempo real sin GPU.
- Protección de correo y documentos ofimáticos: detección de instrucciones ocultas en HTML, comentarios o texto de facturas y resúmenes (el modelo se entrenó con corpus como billsum y PubMedQA para reducir falsos positivos en texto benigno de dominio especializado).
- Moderación en el navegador: el ONNX FP16 de 61,3 MB y la compatibilidad con Transformers.js permiten ejecutar el detector en el cliente, sin enviar el texto a un servidor, en aplicaciones web de chat o editores colaborativos.
- Detección de inyección indirecta en pipelines de agentes que consumen páginas web o resultados de búsqueda: el modelo está entrenado con el corpus Nemotron de inyección indirecta agéntica y evalúa contextos largos de hasta 3.200 tokens, adecuado para "agujas" insertadas en documentos extensos.
- Filtrado previo en pipelines de CI/CD de evaluación de LLMs: se puede usar como suite de tests automáticos que verifique que los prompts de sistema y las plantillas no contienen patrones de inyección antes de desplegarlas.
- Capa de defensa en profundidad: combinado con un clasificador de documento de mayor tamaño (sus hermanos small de 140,6M o base de 307,5M), el modelo tiny actúa como primera pasada barata y el modelo mayor solo se invoca cuando hay spans candidatos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en la evaluación zero-shot OOD unificada de seis suites. Todas las métricas con umbral usan probabilidad 0,50. El scoring de documento es Top-4 Log-Mean-Exp (beta=2,0).

| Metrica | Suite | Valor |
|---|---|---|
| ROC-AUC de documento | OOD BIPIA (Top-4 LME) | 0,535 |
| IoU de span de caracteres en positivos (@0,50) | OOD BIPIA | 0,101 |
| FPR por sobre-defensa (@0,50) | OOD NotInject | 0,381 |
| ROC-AUC de documento | OOD deepset | 0,908 |
| ROC-AUC de documento | OOD multilingue (rikka-snow) | 0,856 |
| ROC-AUC de documento | LC 3,2K Needle | 0,828 |

El autor indica además que, con max-pool en lugar de Top-4 LME, el modelo obtiene AUC 0,529 en BIPIA, FPR 0,389 en NotInject y AUC 0,902 en deepset. La latencia declarada es de 9,4 ms en CPU a 64 tokens y la metodología GPU (A100 p50) se midió con batch 1, FP32 y `attn_implementation="eager"`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el ONNX FP16 ocupa 61,3 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU y en navegador; en GPU puede ejecutarse en cualquier tarjeta con al menos 1 GB de memoria, incluidas GTX 1050, RTX 3060 o superiores.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales y en hardware integrado.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), ONNX Runtime, Transformers.js (navegador y Node), y el wrapper `InjectionSpanGuard` del repositorio `duoi-bt/tamarillo-guardrails`. No se menciona soporte específico de vLLM, llama.cpp ni TGI, que no aplican a un encoder de clasificación de este tamaño.
- Latencia y throughput: 9,4 ms por inferencia en CPU a 64 tokens; en GPU A100 la metodología declarada usa 5 calentamientos y 30 iteraciones con batch 1. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/injection-span-guard-tiny-en (v2) | 32,0M | 7.999 (entrenado a 2.560, evaluado a 3.200) | Span detection con ModernBERT | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| Tamarillo/injection-span-guard-small (v2) | 140,6M | no disponible en la informacion proporcionada | Span detection, mismo linaje | Apache-2.0 | Hugging Face |
| Tamarillo/injection-span-guard-base (v2) | 307,5M | no disponible en la informacion proporcionada | Span detection, modelo profesor | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos small y base en la información proporcionada, por lo que no se puede comparar su rendimiento numérico con el tiny. Tampoco se han identificado en la búsqueda web alternativas comparables de terceros con datos verificables.

## Limitaciones y advertencias

- Rendimiento limitado en BIPIA estrictamente OOD: AUC de documento de 0,535 e IoU de span de 0,101, lo que el propio autor reconoce como un suelo del modelo de 32M. No es fiable para detectar inyecciones muy alejadas de la distribución de entrenamiento.
- Tasa de falsos positivos del 38,1 % en NotInject con umbral 0,50: puede marcar como inyección texto benigno que contiene palabras o estructuras parecidas a instrucciones. Conviene calibrar el umbral según el caso de uso.
- Idioma: el backbone es de inglés y el modelo está orientado a inglés; la cobertura multilingüe es parcial y se limita a lo evaluado en deepset EN+DE y rikka-snow.
- No es un clasificador de documento completo: requiere agregar las probabilidades de los tokens (Top-4 LME o max-pool) para obtener una puntuación a nivel de documento, y el resultado depende de esa agregación.
- La ventana de arquitectura es de 7.999 tokens, pero el entrenamiento se hizo hasta 2.560 y la paridad ONNX solo se verificó hasta 2.048; más allá de esos límites el comportamiento no está garantizado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea: un span mal delimitado puede provocar una redacción excesiva o insuficiente del contexto.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las licencias de los datasets de entrenamiento citados, algunos de ellos con condiciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo hermano small: https://huggingface.co/Tamarillo/injection-span-guard-small
- Modelo hermano base: https://huggingface.co/Tamarillo/injection-span-guard-base
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- Suite de guardrails para agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Adaptadores open source: https://github.com/duoi-bt/tamarillo-guardrails
