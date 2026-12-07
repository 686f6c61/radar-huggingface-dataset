# yeniguno/qwen3.5-2b-banking77-turkish-intent-lora

## Resumen

El modelo `yeniguno/qwen3.5-2b-banking77-turkish-intent-lora` es un adaptador LoRA para clasificacion de intenciones en turco, construido sobre el modelo base Qwen/Qwen3.5-2B y especializado en el dominio bancario. Resuelve el problema de enrutar mensajes de clientes hacia una de 77 intenciones predefinidas (herederas del dataset Banking77) en un unico forward pass, devolviendo una distribucion de probabilidad sobre las 77 clases. Lo desarrolla el usuario yeniguno como parte de una serie de articulos en Medium sobre fine-tuning de LLM.

La relevancia practica del modelo reside en su sistema de enrutamiento calibrado: ademas de clasificar, incorpora una regla que decide si el mensaje puede resolverse de forma automatica o debe derivarse a un agente humano, con umbrales ajustados sobre validacion para alcanzar el 97% de precision. Sobre un conjunto de test de 6.134 consultas en turco, el adaptador pasa de un macro F1 de 0,460 en zero-shot a 0,942.

Tecnicamente es un adaptador PEFT (LoRA r=16, alpha=32) con una cabeza lineal de clasificacion sobre 77 etiquetas, montado sobre un transformer con capas de atencion lineal. El repositorio ocupa 0,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen3.5-2B; `Qwen3_5ForSequenceClassification` con pooling del ultimo token y cabeza lineal de 77 clases |
| Parametros totales | no disponible (adaptador de 15,8 M parametros entrenables, 0,71% del total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (max_len configurable en `inference_config.json`) |
| Tipos de cuantizacion | no disponible (entrenado y documentado en bf16) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B` en bf16. La torre de vision del modelo base se mantiene congelada y sin uso. La clasificacion se realiza con `Qwen3_5ForSequenceClassification`: pooling del ultimo token no-pad y una cabeza lineal completamente entrenada sobre 77 intenciones. El adaptador LoRA (r=16, alpha=32, dropout 0) se inyecta en las proyecciones de atencion, atencion lineal y MLP del modelo de lenguaje, sumando 15,8 M parametros entrenables. La plantilla de entrada es `Banka müşteri mesajı: {text}\nMüşterinin niyeti:`.

El entrenamiento usa el dataset `yeniguno/banking77-tr-expanded`, una traduccion automatica al turco de Banking77 con una version limpia y otra ruidosa (erratas, dialecto, ausencia de caracteres turcos, jerga, abreviaturas) de cada consulta. Se emplearon 16.970 filas de entrenamiento y 1.782 de validacion agrupadas por ejemplo fuente, eliminando filas que coincidian con frases del test. La optimizacion fue AdamW con lr 2e-4, schedule coseno, 5% warmup, weight decay 0,01, batch 32, 3 epocas, bf16 y gradient checkpointing. La seleccion del checkpoint se hizo por mejor macro F1 de validacion (0,947), evaluando cuatro veces por epoca. Todo el entrenamiento se completo en una RTX 5090 en unos 6 minutos.

## Capacidades

- Clasificacion de intenciones en turco sobre 77 clases del dominio bancario en un unico forward pass.
- Salida de probabilidades calibradas (temperatura T=1,66) apta para umbrales de confianza.
- Enrutamiento automatico frente a derivacion a humano mediante regla de confianza y red de seguridad para intenciones criticas.
- Deteccion de 10 intenciones criticas de fraude, seguridad y dinero en riesgo (`compromised_card`, `lost_or_stolen_card`, `lost_or_stolen_phone`, `card_swallowed`, `card_payment_not_recognised`, `cash_withdrawal_not_recognised`, `direct_debit_payment_not_recognised`, `transaction_charged_twice`, `wrong_amount_of_cash_received`, `transfer_not_received_by_recipient`).
- Robustez ante entradas ruidosas: macro F1 de 0,947 en reescrituras con erratas, dialecto, jerga y abreviaturas.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es exclusivamente un clasificador de secuencias.

## Casos de uso

- Enrutamiento de tickets bancarios: cada mensaje entrante se clasifica en una de las 77 intenciones y, si la confianza supera 0,593, se envia al flujo automatico correspondiente; en caso contrario se deriva a un agente, reduciendo carga manual con precision del 96,9% en el conjunto autoenrutado.
- Deteccion temprana de fraude: la red de seguridad critica deriva a humano cualquier mensaje cuya masa de probabilidad sobre intenciones criticas supere 0,01 aunque la prediccion principal sea otra, con 0,0% de mensajes criticos autoenrutados a flujos no criticos en test.
- Triaje en atencion al cliente multicanal: el modelo procesa mensajes de chat, correo o formulario en una sola pasada de 24 ms p95 en RTX 5090, adecuado para preclasificar volumen alto antes de un agente o de un sistema de respuesta.
- Priorizacion de colas de soporte: las intenciones criticas (tarjeta perdida, cargo duplicado, transferencia no recibida) pueden enrutarse a colas especializadas con SLA distinto gracias a la recall de grupo critico de 0,974.
- Analitica de motivos de contacto: agregar las predicciones sobre historicos de mensajes permite cuantificar la distribucion de intenciones y detectar picos en categorias concretas.
- Filtro previo a un LLM generativo: usar el clasificador como primera etapa de bajo coste que decide si un mensaje requiere un modelo generativo o puede resolverse con una respuesta plantilla asociada a la intencion detectada.
- Evaluacion de robustez en produccion: la version ruidosa del dataset permite probar el modelo frente a entradas reales con erratas y jerga antes de desplegarlo.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado de 6.134 consultas en turco, comparando Qwen3.5-2B zero-shot (con prompt) frente al adaptador:

| Metrica | Qwen3.5-2B zero-shot | Este modelo |
|---|---|---|
| Macro F1 | 0,460 | 0,942 |
| Accuracy | 0,479 | 0,942 |
| F1 minimo por intencion | 0,000 | 0,861 |
| Expected calibration error | 0,154 | 0,009 |
| Recall de intencion critica (minimo por intencion) | 0,163 | 0,825 |
| Recall de grupo critico | 0,606 | 0,974 |
| Proporcion autoenrutada / precision (regla de enrutamiento) | 10,4% / 92,6% | 92,6% / 96,9% |
| Mensajes criticos autoenrutados a flujo no critico | 0,25% | 0,0% |
| Latencia p95, consulta unica, RTX 5090 | 145 ms | 24 ms |

Desglose por tipo de entrada: macro F1 de 0,937 en traducciones directas y 0,947 en reescrituras ruidosas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 2B parametros en bf16 (unos 4-5 GB de pesos) mas el adaptador (0,1 GB) y la cabeza de clasificacion.
- GPU recomendadas: RTX 5090 para la latencia reportada (24 ms p95); cualquier GPU con al menos 8 GB de VRAM deberia poder ejecutar el modelo en bf16, aunque la latencia no esta documentada para otras tarjetas.
- Cabe en GPU de consumo: si, dado el tamano del modelo base (2B); se desconoce el rendimiento en GPUs de gama baja.
- Opciones de despliegue: transformers>=5 con peft; la libreria `flash-linear-attention` acelera las capas de atencion lineal de Qwen3.5 y reduce su uso de memoria. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador de clasificacion.
- Latencia: 24 ms p95 por consulta unica en RTX 5090. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-2B + LoRA) | 2B base + 15,8 M adaptador | no disponible | Clasificacion de 77 intenciones en turco | Apache 2.0 | Hugging Face |
| Qwen3.5-2B zero-shot | 2B | no disponible | Clasificacion via prompt | Apache 2.0 | Hugging Face |
| Clasificadores dedicados de Banking77 en ingles | no disponible | no disponible | Clasificacion de 77 intenciones en ingles | no disponible | no disponible |

No se dispone de datos publicados de otros adaptadores turcos de Banking77 en la informacion proporcionada para una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Los datos de entrenamiento y test son traducciones automaticas de Banking77 al turco, no mensajes reales de clientes; es imprescindible validar sobre trafico propio antes de un uso en produccion.
- Las convenciones de etiquetado de Banking77 introducen ambiguedad: en la revision manual de errores en intenciones criticas, solo 19 de 56 fueron errores claros del modelo; el resto eran casos ambiguos, etiquetas fuente dudosas o deriva de traduccion (por ejemplo, "congelar mi tarjeta" se etiqueta como `compromised_card` aunque encaja igual de bien en `lost_or_stolen_card`).
- El modelo solo clasifica; no genera respuestas ni mantiene conversaciones multi-turno.
- Soporte limitado al turco; no se documenta comportamiento en otros idiomas.
- El umbral de confianza (0,593) y el de masa critica (0,01) se ajustaron sobre validacion y pueden requerir recalibracion segun la distribucion real de trafico.
- Requiere transformers>=5 y una GPU; no se documenta ejecucion en CPU.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3.5-2B antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeniguno/qwen3.5-2b-banking77-turkish-intent-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/yeniguno/banking77-tr-expanded
- Serie de articulos en Medium sobre fine-tuning de LLM: no disponible (URL no incluida en la informacion proporcionada)
