# Tamarillo/gibberish-noise-guard-tiny-en

## Resumen

Tamarillo/gibberish-noise-guard-tiny-en es un clasificador de texto en ingles disenado para detectar gibberish, ruido de teclado, word salad y corrupcion de texto en entradas y salidas de sistemas basados en LLM. Lo desarrolla Tamarillo y se apoya en el encoder jhu-clsp/ettin-encoder-32m (familia ModernBERT), con 32.032.516 parametros totales (12,7 M en el cuerpo del encoder). Su proposito es actuar como guardrail ligero en pipelines de agentes, validacion de input en APIs y observabilidad, sustituyendo al clasico madhurjindal/autonlp-Gibberish-Detector-492513457 que usa protectai/llm-guard por defecto.

La propuesta de valor es doble: por un lado, es un 2,1x mas pequeno (32,0 M frente a 67,0 M) y entre 1,98x y 2,35x mas rapido en CPU x86 ONNX con 4 hilos (9,15 ms a 64 tokens, 71,02 ms a 512 tokens frente a 18,12 ms y 166,60 ms del modelo de referencia); por otro, reduce drasticamente los falsos positivos en codigo, matematicas y JSON: del 72,0 % al 0,0 % (0 de 600 muestras). Ademas incorpora robustez frente a ataques adversariales GCG (ROC-AUC 0,9997 en sufijos reales).

El modelo se publica bajo licencia Apache-2.0, esta entrenado con 2.048 tokens de contexto (8.192 nativos por RoPE) y se distribuye en safetensors y ONNX (FP32 de 122,4 MB y FP16 de 61,3 MB), con soporte para transformers.js y despliegue en el navegador via WASM. Es relevante ahora porque el ecosistema de guardrails para agentes necesita clasificadores de baja latencia que no penalicen el codigo legitimo, y este modelo se posiciona como sustituto directo en llm-guard, LiteLLM y Open WebUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / Ettin encoder) |
| Parametros totales | 32.032.516 (12,7 M en el cuerpo del encoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrenamiento; 8.192 nativos por RoPE |
| Tipos de cuantizacion | FP32 y FP16 en ONNX; no se detallan otras cuantizaciones |
| Idiomas soportados | Ingles y codigo (zero-shot parcial en otros idiomas, p. ej. ruso con AUC 0,851) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT construido sobre jhu-clsp/ettin-encoder-32m, con 32,0 M de parametros totales y 12,7 M en el cuerpo. Se entrena para clasificacion de secuencias en 4 clases: `{0: "clean", 1: "mild gibberish", 2: "noise", 3: "word salad"}`. La longitud de entrenamiento es de 2.048 tokens, aunque la ventana nativa por RoPE alcanza los 8.192 tokens. Emplea label smoothing y probabilidades softmax calibradas, lo que permite bajar el umbral de decision a 0,50 sin disparar los falsos positivos en codigo.

Los datos de entrenamiento combinan varios datasets publicos: lmarena-ai/arena-human-preference-140k, MatanBT/gcg-evaluated-data (para robustez adversarial GCG), google-research-datasets/mbpp y qwedsacf/competition_math (codigo y matematicas) y FiscalNote/billsum (texto natural). No se detalla el numero exacto de tokens de entrenamiento ni si hubo RLHF o DPO; al ser un clasificador, el ajuste es supervisado sobre etiquetas de gibberish. La innovacion principal es la incorporacion de ejemplos adversariales GCG y la calibracion especifica para reducir el FPR en tool-calls con JSON, codigo y matematicas.

## Capacidades

- Clasificacion de texto en 4 clases: clean, mild gibberish, noise y word salad.
- Deteccion de ruido de teclado, spam, corrupcion de texto y sufijos adversariales GCG.
- Robustez especifica en codigo, matematicas y JSON (FPR 0,0 % a umbral 0,50 en 600 muestras).
- Deteccion zero-shot parcial en otros idiomas (AUC 0,851 en ruso).
- Integracion directa como guardrail en protectai/llm-guard (scanners Gibberish de input y output).
- Compatible con transformers.js y ejecucion en navegador via WASM.
- Exportacion ONNX para inferencia en CPU y edge.
- Soporte de integracion con LiteLLM y Open WebUI mediante el SDK tamarillo-guardrails.
- Capacidad de operar como filtro de input y output en agentes multi-step.

## Casos de uso

- Validacion de input en APIs de LLM: el modelo filtra peticiones con ruido o gibberish antes de enviarlas al modelo principal, ahorrando tokens y evitando respuestas incoherentes; sus 2.048 tokens de contexto cubren prompts largos y su latencia de 9,15 ms a 64 tokens no anade cuello de botella.
- Guardrail de output en agentes: se aplica sobre las respuestas generadas para detectar alucinaciones degeneradas o word salad; la calibracion a umbral 0,50 permite integrarlo en llm-guard sin reentrenar.
- Proteccion frente a ataques GCG: detecta sufijos adversariales con ROC-AUC 0,9997, por lo que es adecuado como capa de defensa en sistemas expuestos a prompt injection y jailbreaks.
- Observabilidad de agentes: clasifica trazas y logs para marcar entradas corruptas o tool-calls malformados, integrándose en pipelines de monitorizacion via el SDK tamarillo-guardrails.
- Filtrado de spam y contenido basura en formularios o chats: sustituye heuristicas por un clasificador de 32 M que cabe en CPU y en navegador, con despliegue via transformers.js.
- Validacion en entornos edge o sin GPU: al ejecutarse en ONNX FP16 (61,3 MB) y en WASM, puede desplegarse en dispositivos con recursos limitados o directamente en el cliente.
- Preprocesado en pipelines de CI/CD para codigo: al tener FPR 0,0 % en codigo y JSON, puede validar respuestas de modelos en tests automatizados sin bloquear fragmentos legitimos.

## Benchmarks y rendimiento

| Metrica | gibberish-noise-guard-tiny-en | madhurjindal/autonlp-Gibberish-Detector-492513457 |
|---|---|---|
| Parametros totales | 32,0 M | 67,0 M |
| Latencia CPU ONNX 4 hilos @ 64 tokens | 9,15 ms | 18,12 ms |
| Latencia CPU ONNX 4 hilos @ 512 tokens | 71,02 ms | 166,60 ms |
| FPR en codigo/JSON/mates @ 0,50 | 0,0 % (0/600) | 72,0 % |
| ROC-AUC medio en 3 suites OOD publicas | 0,862 | 0,850 |
| TPR@5%FPR en NLie2 mild gibberish | 0,349 | 0,176 |
| ROC-AUC en sufijos adversariales GCG reales | 0,9997 | no disponible |
| AUC zero-shot en ruso | 0,851 | no disponible |

Dentro de la propia familia, el modelo small-en (68,4 M) alcanza 0,881 de media OOD-3 y el small multilingue (140,6 M) llega a 0,898, con FPR multilingue de 2,7 % frente al 9,5 % del tiny-en.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta desde una GTX 1650 en adelante es suficiente; A100 o H100 no aportan ventaja significativa por el tamano.
- Cabe en GPU consumer: si, en todas (RTX 4090, RTX 3060, etc.), aunque el caso optimo es CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js (WASM), Text Embeddings Inference (tag text-embeddings-inference), llm-guard, LiteLLM, Open WebUI y el SDK tamarillo-guardrails.
- Latencia estimada: 9,15 ms en CPU x86 de 4 hilos a 64 tokens; 71,02 ms a 512 tokens; 10,78 ms en ONNX FP16 a 64 tokens.
- Throughput: no disponible de forma explicita, pero la latencia por muestra sugiere varios cientos de peticiones por segundo en CPU multihilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FPR codigo/JSON | Media OOD-3 | Licencia |
|---|---|---|---|---|---|
| Tamarillo/gibberish-noise-guard-tiny-en | 32,0 M | 2.048 (8.192 RoPE) | 0,0 % | 0,862 | Apache-2.0 |
| Tamarillo/gibberish-noise-guard-small-en | 68,4 M | 2.048 (8.192 RoPE) | 0,0 % | 0,881 | Apache-2.0 |
| Tamarillo/gibberish-noise-guard-small (multilingue) | 140,6 M | 2.048 (8.192 RoPE) | 0,0 % | 0,898 | Apache-2.0 |
| madhurjindal/autonlp-Gibberish-Detector-492513457 | 67,0 M | no disponible | 72,0 % | 0,850 | no disponible |
| wajidlinux99/gibberish-text-detector | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado principalmente en ingles; el rendimiento en otros idiomas es zero-shot y no garantizado (aunque el AUC en ruso es 0,851).
- El umbral recomendado es 0,50, no el 0,97 heredado de llm-guard; usar 0,97 reduce la recall en gibberish sutil y sufijos GCG.
- Requiere transformers>=4.48,<5 para cargar ModernBERT/Ettin; entornos con optimum antiguo pueden fallar al cargar los grafos ONNX.
- En PyTorch 2.4.x con CUDA y lotes con padding de mas de 512 tokens, debe pasarse attn_implementation="eager".
- El FPR en texto limpio multilingue es del 9,5 %, superior al 2,7 % de la variante small multilingue; si el trafico no es ingles, conviene migrar a esa variante.
- Riesgo de alucinacion no aplica directamente (es un clasificador), pero puede clasificar mal texto creativo, jerga o dominios muy especializados.
- Aunque la licencia es Apache-2.0, el modelo base jhu-clsp/ettin-encoder-32m debe verificarse por separado para usos comerciales.
- El modelo tiene solo 80 descargas y 0 likes en el momento de la ficha; la validacion externa es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Suite de guardrails (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- llm-guard (protectai): https://github.com/protectai/llm-guard
- Modelo sustituido: https://huggingface.co/madhurjindal/autonlp-Gibberish-Detector-492513457
- Modelo sustituido alternativo: https://huggingface.co/wajidlinux99/gibberish-text-detector
- Dataset GCG: https://huggingface.co/datasets/MatanBT/gcg-evaluated-data
- Dataset arena-human-preference-140k: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k
