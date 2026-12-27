# Tamarillo/phishing-guard-tiny-en

## Resumen

Tamarillo/phishing-guard-tiny-en es un clasificador de texto binario (benigno frente a phishing) desarrollado por Tamarillo y construido sobre el encoder jhu-clsp/ettin-encoder-32m, de arquitectura ModernBERT y 32,03 millones de parámetros. Su objetivo es detectar correos de phishing, URL sospechosas y salidas de herramientas de agentes de IA que intentan exfiltrar credenciales, todo con una única pasada de inferencia en CPU.

El modelo se distribuye bajo licencia Apache 2.0 y en formatos safetensors, ONNX y cuantizaciones listas para ejecución local, incluyendo Transformers.js para navegador. Su relevancia actual radica en que ofrece una barrera de seguridad ligera (67,2 MB en ONNX INT8, 8,99 ms en CPU a 64 tokens) que puede integrarse como guardrail en pipelines de agentes y aplicaciones web sin dependencia de GPU ni de código remoto (`trust_remote_code` desactivado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder de jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.031.746 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos usan `max_length=1536`) |
| Tipos de cuantizacion | ONNX INT8 (`onnx/model_quantized.onnx`, 67,2 MB) y ONNX FP16 (`onnx/model_fp16.onnx`, 61,3 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tipo ModernBERT de 32,03 millones de parámetros, inicializado desde jhu-clsp/ettin-encoder-32m y adaptado como `AutoModelForSequenceClassification` para clasificación binaria. La model card indica que la entrada se procesa sin `token_type_ids` y con truncamiento configurable (los ejemplos emplean 1536 tokens). No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

Los datos de entrenamiento referenciados en los metadatos son cuatro conjuntos: Tamarillo/agent-phishing-scam-2026, flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus. La model card no menciona el uso de RLHF, DPO ni otras etapas de alineación, algo coherente con un clasificador supervisado. Como innovación práctica, el autor destaca la distribución en ONNX cuantizado y FP16 para inferencia en navegador (WASM) y CPU, y la ausencia de `trust_remote_code`.

## Capacidades

- Clasificación binaria de texto en dos etiquetas: benigno y phishing.
- Detección de correos de phishing (cabeceras `From`/`Subject` y cuerpo).
- Detección de URL sospechosas o de suplantación.
- Detección de salidas de herramientas de agentes de IA con intentos de robo de credenciales (agent phishing).
- Ejecución en CPU con latencias bajas (8,99 ms a 64 tokens en INT8).
- Ejecución en navegador mediante Transformers.js y ONNX WASM.
- Integración con Python (`transformers`, `onnxruntime`, SDK `tamarillo-guardrails`) y JavaScript (`@huggingface/transformers`).
- Soporte declarado para text-embeddings-inference y endpoints compatibles.
- No soporta generación de texto, razonamiento generativo, visión, audio ni tool calling: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de correo corporativo: clasificar correos entrantes como phishing antes de entregarlos al usuario, aprovechando la inferencia en CPU para procesar volumen sin coste de GPU.
- Guardrail de agentes de IA: inspeccionar las salidas de herramientas (respuestas de navegadores, correo o APIs) para bloquear intentos de exfiltración de credenciales antes de que el agente actúe.
- Protección en el navegador: ejecutar el modelo ONNX FP16 vía Transformers.js en una extensión o aplicación web para advertir al usuario de URL o formularios sospechosos sin enviar datos a un servidor.
- Enriquecimiento en pipelines anti-spam: añadir una puntuación de phishing como señal adicional en un sistema de correo o gateway de seguridad existente.
- Moderación de contenido generado: analizar enlaces y textos producidos por LLM u otros agentes antes de mostrarlos a usuarios finales.
- Análisis de URL en tiempo real en APIs: clasificar dominios o rutas sospechosas con latencias de milisegundos para servicios de acortamiento, mensajería o revisiones de enlaces.
- Evaluación de corpus de seguridad: usar el modelo como baseline o filtro previo en investigaciones sobre datasets de phishing, gracias a su licencia permisiva y su tamaño reducido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| External Public OOD Phishing Detection | External Public OOD Pair (LLM-Gen Phishing + Zefang Phishing Emails, n=2.691) | ROC-AUC medio (2 suites OOD) | 0,9221 |
| External Public OOD Phishing Detection | External Public OOD Pair (LLM-Gen Phishing + Zefang Phishing Emails, n=2.691) | F1@0,50 medio | 0,8004 |
| Unified Email, URL & AgentPhishing Diagnostic | 4-Suite Zero-Touch OOD Phishing Benchmark (n=3.931) | ROC-AUC medio (4 suites OOD) | 0,9109 |
| Unified Email, URL & AgentPhishing Diagnostic | 4-Suite Zero-Touch OOD Phishing Benchmark (n=3.931) | F1@0,50 medio (logits por defecto) | 0,7566 |
| Unified Email, URL & AgentPhishing Diagnostic | 4-Suite Zero-Touch OOD Phishing Benchmark (n=3.931) | FPR@0,50 en correo transaccional benigno (n=140, menor es mejor) | 0,3857 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales, algo esperable en un clasificador especializado.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquiera de las variantes; el modelo pesa 32 millones de parámetros y el artefacto ONNX FP16 ocupa 61,3 MB y el INT8 cuantizado 67,2 MB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna. En GPU, cualquier tarjeta con más de 1 GB de VRAM es suficiente (RTX 4090, A100 o H100 no aportan ventaja significativa por el tamaño del modelo).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer, e incluso en dispositivos sin GPU mediante CPU o WASM.
- Opciones de despliegue: `transformers` (PyTorch con `attn_implementation="eager"`), `onnxruntime` en CPU, `@huggingface/transformers` (Transformers.js) en navegador o Node.js, SDK `tamarillo-guardrails[onnx]`, y compatibilidad declarada con text-embeddings-inference y endpoints.
- Latencia y throughput: el autor reporta 8,99 ms en CPU con la variante INT8 a 64 tokens, y 11,03 ms en CPU con FP16 en WASM. El throughput agregado no está disponible en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio modelo base jhu-clsp/ettin-encoder-32m comparte arquitectura y tamaño (32 millones de parámetros), pero está orientado a embeddings y no a clasificación de phishing. No se dispone de cifras de benchmarks de alternativas como clasificadores de phishing basados en BERT o DeBERTa para una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); el rendimiento en otros idiomas no está documentado.
- Es un clasificador binario: no explica el motivo de la clasificación ni genera justificaciones.
- La tasa de falsos positivos en correos transaccionales benignos es alta con el umbral por defecto: FPR@0,50 de 0,3857 sobre una muestra de 140 ejemplos, por lo que en producción conviene ajustar el umbral o calibrar.
- Los resultados de benchmarks son declarados por el autor y aparecen como no verificados en el model-index.
- El contexto máximo no se especifica en la información disponible; los ejemplos usan truncamiento a 1536 tokens, por lo que entradas más largas pueden perder información.
- El modelo puede presentar sesgos derivados de los datasets de entrenamiento (correos y URL de fuentes concretas) y degradarse frente a campañas de phishing nuevas o generadas adversarialmente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de origen si se redistribuyen datos derivados.
- Al ser un guardrail, no debe considerarse una defensa completa: puede fallar ante ataques evasivos y debe combinarse con otras capas de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-tiny-en
- Demo en navegador (Space): https://huggingface.co/spaces/Tamarillo/phishing-guard-demo
- SDK en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/Tamarillo/agent-phishing-scam-2026
  - https://huggingface.co/datasets/flwrlabs/fed-phishing-urls
  - https://huggingface.co/datasets/pirocheto/phishing-url
  - https://huggingface.co/datasets/kudzaiprichard/aura-phishing-email-corpus

Nota: los resultados de búsqueda web devueltos hacen referencia al fruto tamarillo (Solanum betaceum) y no son relevantes para este modelo; se han descartado.
