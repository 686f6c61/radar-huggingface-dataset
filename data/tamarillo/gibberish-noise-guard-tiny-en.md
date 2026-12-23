# Tamarillo/gibberish-noise-guard-tiny-en

## Resumen

Tamarillo/gibberish-noise-guard-tiny-en es un clasificador de texto de 32 millones de parametros disenado para detectar texto sin sentido (gibberish), ruido de teclado, "ensalada de palabras" y corrupcion textual en ingles y codigo. Lo desarrolla Tamarillo y se construye sobre el encoder jhu-clsp/ettin-encoder-32m, un modelo de arquitectura ModernBERT de 32 millones de parametros totales (12,7 millones en el cuerpo). Su proposito es servir como filtro de validacion de entrada y salida en pipelines de LLM, sustituyendo directamente al clasificador madhurjindal/autonlp-Gibberish-Detector-492513457 que utiliza protectai/llm-guard.

El modelo resuelve un problema concreto de produccion: los detectores de gibberish existentes generan una tasa muy alta de falsos positivos sobre codigo, JSON y consultas tecnicas (hasta un 72 % segun la model card), lo que obliga a subir el umbral a 0,97 y degrada la deteccion de gibberish sutil. Esta version reduce ese FPR a 0,0 % en 600 muestras de codigo y JSON a umbral 0,50, es 2,1 veces mas pequena y entre 1,98 y 2,35 veces mas rapida en CPU x86 con ONNX. Ademas incorpora defensa frente a sufijos adversarios GCG, con un ROC-AUC de 0,9997 sobre sufijos GCG reales.

Es relevante ahora porque la observabilidad y las guardas de agentes (agent guardrails) se han convertido en una capa obligatoria en despliegues de LLM, y este modelo cabe en CPU, en el navegador via transformers.js/WASM y en entornos edge, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder Ettin), clasificacion de secuencias de 4 clases |
| Parametros totales | 32.032.516 (32,0 M); cuerpo 12,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 tokens nativos por RoPE |
| Tipos de cuantizacion | FP32 y FP16 (ONNX); no se detallan otras |
| Idiomas soportados | Ingles y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 122,4 MB / FP16 61,3 MB), transformers.js |
| Modelo base | jhu-clsp/ettin-encoder-32m |
| Clases de salida | 4: clean, mild gibberish, noise, word salad |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 millones de parametros (12,7 millones en el cuerpo), afinado como clasificador de secuencias con cuatro etiquetas: texto limpio, gibberish leve, ruido y ensalada de palabras. Se entreno con ventana de 2.048 tokens, aunque la arquitectura soporta 8.192 tokens nativos gracias a su implementacion de RoPE. La model card indica que se aplico label smoothing y que las probabilidades softmax de las cuatro clases estan calibradas, lo que permite fijar un umbral operativo de 0,50 sin disparar los falsos positivos.

Los datasets citados en la model card son lmarena-ai/arena-human-preference-140k, MatanBT/gcg-evaluated-data, google-research-datasets/mbpp, qwedsacf/competition_math y FiscalNote/billsum. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo RLHF o DPO (en un clasificador encoder no aplica de forma directa). La innovacion tecnica destacable es el entrenamiento orientado a robustez adversarial frente a sufijos GCG, junto con la preservacion de codigo y JSON como clase limpia, que es precisamente donde fallan los detectores previos.

## Capacidades

- Clasificacion de texto en cuatro clases: clean, mild gibberish, noise y word salad.
- Deteccion de ruido de teclado, cadenas aleatorias y texto corrupto.
- Deteccion de gibberish leve, incluyendo texto parcialmente coherente con palabras reales mal ensambladas.
- Defensa frente a sufijos adversarios GCG (ROC-AUC 0,9997 en sufijos GCG reales).
- Preservacion de codigo, JSON y consultas tecnicas como texto limpio (FPR 0,0 % en 600 muestras a umbral 0,50).
- Capacidad cero-shot parcial en ruso (ROC-AUC 0,851) pese a estar entrenado solo en ingles y codigo.
- Integracion directa como scanner de entrada y salida en protectai/llm-guard con el mapeo de etiquetas exacto {0: clean, 1: mild gibberish, 2: noise, 3: word salad}.
- Ejecucion en navegador via transformers.js/WASM y en CPU via ONNX Runtime.
- No dispone de generacion de texto, tool calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.

## Casos de uso

- Validacion de entrada en chatbots y asistentes: el modelo se coloca como filtro previo al LLM para descartar mensajes de ruido o spam antes de gastar tokens de contexto. Su ventana de 2.048 tokens y su velocidad en CPU (9,15 ms a 64 tokens) lo hacen adecuado para preprocesado en linea.
- Guarda de salida en pipelines de LLM: se ejecuta sobre la respuesta generada para detectar degeneraciones, repeticiones o ensalada de palabras antes de mostrarla al usuario. El umbral recomendado es 0,50, no el 0,97 heredado de llm-guard.
- Defensa frente a jailbreaks con sufijos GCG: el modelo detecta sufijos adversarios optimizados por GCG con ROC-AUC 0,9997, por lo que puede integrarse en la capa de input validation de un gateway de LLM.
- Filtrado de codigo y JSON en herramientas de desarrollo: al mantener un FPR de 0,0 % sobre codigo y JSON, puede usarse en pipelines de CI/CD o en gateways de API para validar payloads tecnicos sin bloquear consultas legitimas.
- Observabilidad de agentes: en un sistema multi-agente, el clasificador etiqueta las trazas y mensajes intercambiados para detectar corrupcion textual o bucles degenerados, alimentando dashboards de calidad.
- Ejecucion en navegador o edge: con el formato ONNX FP16 (61,3 MB) y soporte de transformers.js, puede desplegarse en el cliente para validar formularios o entradas de usuario sin enviar datos al servidor.
- Moderacion de contenido en foros y comentarios: deteccion de spam y texto basura en ingles con un coste computacional minimo, adecuado para volumeres altos en CPU.

## Benchmarks y rendimiento

Datos publicados en la model card (comparativa con madhurjindal y con los otros tiers de la familia Tamarillo):

| Metrica | tiny-en (este modelo) | small-en | small (multilingue) |
|---|---|---|---|
| Parametros (total / cuerpo) | 32,0 M / 12,7 M | 68,4 M / 42,6 M | 140,6 M / 42,3 M |
| NLie2 Mild AUC / TPR@5%FPR | 0,737 / 0,349 | 0,741 / 0,343 | 0,750 / 0,397 |
| Zero-Shot RU AUC | 0,851 | 0,903 | 0,943 |
| Public OOD-3 Mean ROC-AUC | 0,862 | 0,881 | 0,898 |
| Code/JSON FPR@0,5 | 0,0 % | 0,0 % | 0,0 % |
| Multi Clean FPR@0,5 | 9,5 % | 21,5 % | 2,7 % |
| CPU FP32 @ 64 tokens | 9,15 ms | 25,62 ms | 26,33 ms |
| Tamano ONNX FP16 | 61,3 MB | 130,9 MB | 268,7 MB |

Comparativa directa con madhurjindal/autonlp-Gibberish-Detector-492513457 segun la model card: 32,0 M frente a 67,0 M de parametros; 9,15 ms frente a 18,12 ms a 64 tokens en CPU x86 ONNX de 4 hilos; 71,02 ms frente a 166,60 ms a 512 tokens; FPR en codigo/JSON de 0,0 % frente a 72,0 %; ROC-AUC OOD de 0,862 frente a 0,850; TPR@5%FPR en NLie2 mild gibberish de 0,349 frente a 0,176. ROC-AUC de 0,9997 en sufijos GCG reales. No se han publicado resultados de benchmarks estandar tipo MMLU o HumanEval, ya que el modelo es un clasificador y no generativo.

## Requisitos de hardware

- Inferencia en CPU: es el escenario principal. FP32 ONNX a 64 tokens en 9,15 ms y a 512 tokens en 71,02 ms con 4 hilos x86; FP16 ONNX a 64 tokens en 10,78 ms.
- VRAM: no requiere GPU. En GPU, el modelo FP32 ocupa del orden de 122,4 MB de pesos mas activaciones; con FP16, 61,3 MB.
- GPU recomendadas: no aplica; cualquier GPU consumer (RTX 4090, RTX 3060, incluso integradas) puede ejecutarlo con holgura. En servidor, A100 o H100 no aportan ventaja significativa frente a CPU para este tamano.
- Cabe en cualquier consumer GPU y en CPU de portatil; el cuello de botella es la latencia de red, no el computo.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js/WASM en navegador, text-embeddings-inference, endpoints compatibles, integracion con llm-guard, SDK tamarillo-guardrails, y despliegue via NeMo/MCP segun la model card.
- Nota de dependencias: requiere transformers>=4.48,<5 para cargar ModernBERT/Ettin; en PyTorch 2.4.x + CUDA con lotes de mas de 512 tokens con padding, usar attn_implementation="eager". Si el entorno de llm-guard fija una version antigua de optimum que no carga grafos ONNX de ModernBERT, ejecutar en modo PyTorch (use_onnx=False).
- Throughput estimado: no disponible de forma explicita; a partir de las latencias por lote de 64 y 512 tokens, el orden de magnitud es de cientos de inferencias por segundo en CPU de 4 hilos para textos cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/gibberish-noise-guard-tiny-en | 32,0 M | 2.048 entrenados / 8.192 nativos | OOD-3 AUC 0,862; FPR codigo 0,0 %; GCG AUC 0,9997 | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| Tamarillo/gibberish-noise-guard-small-en | 68,4 M | no disponible | OOD-3 AUC 0,881; FPR codigo 0,0 % | Apache-2.0 | Hugging Face |
| Tamarillo/gibberish-noise-guard-small (multilingue) | 140,6 M | no disponible | OOD-3 AUC 0,898; FPR codigo 0,0 %; 15+ idiomas | Apache-2.0 | Hugging Face |
| madhurjindal/autonlp-Gibberish-Detector-492513457 | 67,0 M | no disponible | OOD-3 AUC 0,850; FPR codigo 72,0 % | no disponible | Hugging Face, default de llm-guard |
| wajidlinux99/gibberish-text-detector | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La ventaja diferencial de tiny-en frente a madhurjindal es el FPR nulo en codigo y JSON, la velocidad 2x en CPU y la defensa GCG, con un coste de 2,1x menos parametros. Frente a los tiers superiores de la propia familia, tiny-en sacrifica algo de AUC (0,862 frente a 0,898) y multilingue a cambio de menor latencia y tamano.

## Limitaciones y advertencias

- Solo ingles y codigo: no esta entrenado para otros idiomas; la capacidad cero-shot en ruso (AUC 0,851) es parcial y no debe asumirse para produccion multilingue.
- FPR del 9,5 % en el conjunto Multi Clean a umbral 0,50: puede marcar como sospechosos algunos textos limpios, por lo que conviene revisar el umbral segun el caso de uso.
- El umbral recomendado es 0,50, no el 0,97 por defecto de llm-guard; mantener 0,97 reduce gravemente el recall sobre gibberish leve y sufijos GCG.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de falsos positivos y falsos negativos en la clasificacion; no es un filtro de seguridad completo y debe combinarse con otras guardas.
- Dependencia de versiones: requiere transformers>=4.48,<5; entornos con optimum antiguo pueden fallar al cargar ONNX de ModernBERT.
- En PyTorch 2.4.x + CUDA con lotes de mas de 512 tokens y padding, usar attn_implementation="eager" para evitar problemas.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero no se ofrece garantia ni soporte por parte del autor.
- El modelo no genera texto ni ejecuta herramientas; cualquier expectativa de razonamiento o tool calling es fuera de su alcance.
- Los enlaces de busqueda web encontrados corresponden a la fruta tamarillo y no son relevantes para este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-tiny-en
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Suite de guardrails de agentes (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- protectai/llm-guard (scanner Gibberish): https://github.com/protectai/llm-guard
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo sustituido: https://huggingface.co/madhurjindal/autonlp-Gibberish-Detector-492513457
- Modelo sustituido (alternativa): https://huggingface.co/wajidlinux99/gibberish-text-detector
