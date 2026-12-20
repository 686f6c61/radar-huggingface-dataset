# vimalkumar7/gemma4-e2b-ticket-triage-lora

## Resumen

`vimalkumar7/gemma4-e2b-ticket-triage-lora` es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-4-E2B-it` de Google, publicado por el usuario vimalkumar7. Su propósito es convertir un mensaje de soporte al cliente en una única etiqueta JSON con dos campos (`category` e `intent`), cubriendo 11 categorías y 27 intenciones definidas en el fichero `labels.json`. Está diseñado para ejecutarse completamente offline en dispositivo mediante LiteRT-LM, el runtime de Google AI Edge.

El adaptador añade 2.678.784 parámetros entrenables sobre el modelo base, con rango LoRA r=16 y alpha=16 aplicado a las proyecciones `q_proj` (35 capas) y `v_proj` (15 capas). El entrenamiento se realizó sobre el dataset Bitext de customer support, con un total de 1.080 filas de entrenamiento, 135 de validación y 405 de test. El modelo está etiquetado como `text-generation` y `text-classification`, con licencia Apache 2.0 heredada de Gemma 4.

Es relevante ahora porque demuestra un patrón de despliegue de modelos pequeños en el borde (on-device) para tareas de triaje de tickets sin conexión, con un coste de entrenamiento bajo (24,6 minutos en un Apple M4 Pro) y un formato de salida estructurado pensado para integrarse en pipelines de enrutamiento automático.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B) con adaptador LoRA |
| Parámetros totales | No disponible (2.678.784 parámetros entrenables en el adaptador LoRA) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 512 tokens) |
| Tipos de cuantización | No disponible (formato LiteRT-LM `.litertlm` para on-device) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); `.litertlm` para LiteRT-LM |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA de `google/gemma-4-E2B-it`. El adaptador LoRA tiene rango 16, alpha 16 y dropout 0,05, aplicado a `q_proj` en 35 capas y `v_proj` en 15 capas (las otras 20 capas comparten KV y no tienen `v_proj`). El número total de parámetros entrenables es de 2.678.784.

El entrenamiento se realizó sobre el dataset `bitext/Bitext-customer-support-llm-chatbot-training-dataset`, con un muestreo balanceado de 40 / 5 / 15 filas por intención (train 1.080, val 135, test 405), semilla 42. Se ejecutaron 2 épocas, 270 pasos, batch efectivo 8 (1 × 8 de acumulación), learning rate 1e-4 con decaimiento coseno, 5% de warmup, gradient clipping 0,3, longitud máxima 512 y pérdida calculada solo sobre la respuesta. El hardware fue un Apple M4 Pro de 48 GB con PyTorch MPS, base en fp16 y sin AMP, con un tiempo total de 24,6 minutos. La pérdida final de evaluación fue 0,0112 y la precisión de tokens en evaluación fue del 99,67%. Versiones: torch 2.16.0, transformers 5.27.1, trl 1.20.0, peft 0.22.0.

## Capacidades

- Generación de texto con salida estructurada en JSON de dos campos (`category` e `intent`).
- Clasificación de mensajes de soporte al cliente en 11 categorías y 27 intenciones.
- Ejecución completamente offline en dispositivo mediante LiteRT-LM (backend GPU).
- Integración con PyTorch mediante PEFT y `AutoModelForMultimodalLM`.
- Conversación multi-turno con mensaje de sistema obligatorio (`labels.json`).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Triaje automático de tickets de soporte: el modelo recibe el mensaje del usuario con el system prompt de `labels.json` y devuelve una etiqueta JSON con categoría e intención, lista para enrutar el ticket al equipo correspondiente.
- Enrutamiento en centros de contacto: al ejecutarse offline con LiteRT-LM, permite clasificar tickets en dispositivos locales sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Preclasificación en pipelines de helpdesk: la salida JSON estructurada se puede validar contra `labels.json` y usar como entrada para sistemas de ticketing (Jira, Zendesk) antes de la asignación humana.
- Aplicaciones de escritorio o móviles de atención al cliente: el formato `.litertlm` y el backend GPU de LiteRT-LM permiten inferencia local en equipos Apple con M4 Pro y similares.
- Filtrado y priorización de bandejas de entrada: la categoría y la intención permiten agrupar mensajes por tipo (por ejemplo, `ACCOUNT` / `delete_account`) para priorizar colas de soporte.
- Prototipado de clasificadores con presupuesto reducido: el adaptador LoRA (2,7 M de parámetros entrenables) se puede reentrenar en minutos en hardware consumer para adaptar el esquema de etiquetas a un dominio concreto.
- Validación de calidad en producción: la salida de baja entropía permite detectar casos dudosos comparando la intención devuelta con el conjunto de etiquetas válidas y derivando a revisión humana los inválidos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 100 mensajes de test reservados con decodificación greedy:

| Modelo | Runtime | JSON válido | Precisión de intención | Precisión de categoría | Velocidad |
|---|---|---|---|---|---|
| Gemma 4 E2B-it (base) | PyTorch / MPS | 100% | 77% | 92% | 0,52 s/msg |
| Este fine-tune | PyTorch / MPS | pendiente | pendiente | pendiente | pendiente |
| Este fine-tune | LiteRT-LM GPU (Mac M4 Pro) | pendiente | pendiente | pendiente | p50 pendiente |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Gemma 4 E2B es de tamaño reducido y el adaptador LoRA añade 2.678.784 parámetros entrenables.
- GPU recomendadas: Apple M4 Pro (48 GB) es el hardware documentado para entrenamiento e inferencia con LiteRT-LM GPU.
- Cabe en GPU consumer: sí, el entrenamiento se realizó en un Apple M4 Pro de 48 GB; no se documentan requisitos para GPUs NVIDIA concretas.
- Opciones de despliegue: LiteRT-LM (`.litertlm`, backend GPU) y PyTorch con PEFT + transformers (`AutoModelForMultimodalLM`).
- Latencia y throughput: el modelo base reporta 0,52 s/msg en PyTorch/MPS; los valores del fine-tune están pendientes de publicación (p50 pendiente en LiteRT-LM GPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fine-tune (LoRA sobre Gemma 4 E2B) | 2.678.784 entrenables (adaptador) | No disponible (entrenamiento a 512) | Precisión base: 77% intención, 92% categoría; fine-tune pendiente | Apache 2.0 | Hugging Face (5 descargas) |
| Gemma 4 E2B-it (base) | No disponible | No disponible | 100% JSON válido, 77% intención, 92% categoría, 0,52 s/msg | Apache 2.0 | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente sobre las 27 intenciones de Bitext; los mensajes fuera de alcance se fuerzan a una de ellas porque no existe clase "other".
- Solo inglés; el texto de entrenamiento son mensajes de soporte de estilo sintético.
- Salidas muy confiadas (baja entropía) incluso cuando son incorrectas; se recomienda validar la intención parseada contra `labels.json` y derivar a un humano cualquier salida inválida.
- Es obligatorio enviar el system prompt de `labels.json` como mensaje de sistema; de lo contrario no se garantiza el formato de salida ni el conjunto de etiquetas.
- Los resultados del fine-tune en PyTorch y LiteRT-LM están marcados como pendientes en la model card; no hay métricas finales publicadas para el adaptador.
- Licencia Apache 2.0 heredada de Gemma 4; los datos de entrenamiento son CDLA-Sharing-1.0 y no se redistribuyen en el repositorio.
- El repositorio tiene un tamaño de 0,0 GB y solo 5 descargas y 1 like, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/vimalkumar7/gemma4-e2b-ticket-triage-lora
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Dataset: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
- Repositorio de código y write-up: enlace no disponible (la model card indica `<github-repo-link>` sin URL concreta)
