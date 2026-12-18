# Tamarillo/gibberish-noise-guard-tiny-en

## Resumen

Tamarillo/gibberish-noise-guard-tiny-en es un clasificador de texto en ingles disenado para detectar contenido sin sentido, ruido y "word salad", asi como sufijos adversarios generados con GCG. Lo desarrolla Tamarillo y se construye sobre el encoder jhu-clsp/ettin-encoder-32m (familia ModernBERT), con 32,0 millones de parametros totales y 12,7 millones en el cuerpo. Su proposito es sustituir con una sola linea al detector hardcodeado en protectai/llm-guard (madhurjindal/autonlp-Gibberish-Detector-492513457), que presenta una tasa de falsos positivos del 72,0 % en codigo, matematicas y JSON.

El modelo se entrena con 2.048 tokens de contexto y utiliza RoPE nativo de 8.192 tokens. Su relevancia actual radica en que reduce el tamano un factor de 2,1 (32,0M frente a 67,0M) y mejora la velocidad entre 1,98x y 2,35x en CPU x86 con ONNX a 4 hilos, manteniendo un ROC-AUC medio de 0,862 en tres suites OOD publicas. Se distribuye con pesos safetensors y ONNX en FP32 (122,4 MB) y FP16 (61,3 MB), y esta pensado para inferencia en edge, CPU y WASM en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / Ettin), 12,7M en cuerpo |
| Parametros totales | 32.032.516 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; RoPE nativo de 8.192 |
| Tipos de cuantizacion | FP32 y FP16 (ONNX); safetensors en PyTorch |
| Idiomas soportados | Ingles y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | jhu-clsp/ettin-encoder-32m |
| Tarea | text-classification (4 clases: clean, mild gibberish, noise, word salad) |
| Tamano del repo | 0,4 GB |
| Descargas / likes | 99 / 0 |

## Arquitectura y entrenamiento

El modelo emplea un encoder tipo ModernBERT (Ettin) con 32,0 millones de parametros totales, de los cuales 12,7 millones corresponden al cuerpo. Se entrena con secuencias de hasta 2.048 tokens, aunque la posicion RoPE soporta de forma nativa hasta 8.192 tokens. La cabeza de clasificacion produce cuatro etiquetas: `clean`, `mild gibberish`, `noise` y `word salad`, con probabilidades calibradas mediante label smoothing.

El entrenamiento combina cinco conjuntos de datos: lmarena-ai/arena-human-preference-140k, MatanBT/gcg-evaluated-data, google-research-datasets/mbpp, qwedsacf/competition_math y FiscalNote/billsum. Esta mezcla introduce ejemplos de codigo, matematicas, resumenes legales y sufijos adversarios GCG, lo que explica la tasa de falsos positivos del 0,0 % en codigo y JSON con umbral 0,50 y el ROC-AUC de 0,9997 sobre sufijos GCG reales. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en un encoder de clasificacion). No se mencionan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de texto en cuatro clases: contenido limpio, gibberish leve, ruido y word salad.
- Deteccion de ruido de teclado, cadenas aleatorias y texto corrupto.
- Deteccion de sufijos adversarios GCG con ROC-AUC de 0,9997.
- Tolerancia a codigo, matematicas y JSON con tasa de falsos positivos del 0,0 % a umbral 0,50.
- Deteccion zero-shot de gibberish en ruso (ROC-AUC 0,851), pese a estar entrenado solo en ingles y codigo.
- Integracion directa con protectai/llm-guard como reemplazo de una linea de los escaneres Gibberish de entrada y salida.
- Compatibilidad con transformers.js (WASM en navegador), ONNX Runtime, text-embeddings-inference y endpoints compatibles.
- Uso como filtro de validacion de entrada en pipelines de agentes, observabilidad LLM, LiteLLM y Open WebUI.

## Casos de uso

- Validacion de entrada en agentes LLM: filtrar prompts corruptos o ruidosos antes de enviarlos al modelo principal, con 9,15 ms de latencia en CPU a 64 tokens, lo que permite ejecutarlo en linea sin penalizacion perceptible.
- Defensa frente a ataques GCG: detectar sufijos adversarios inyectados en prompts de usuario con ROC-AUC de 0,9997, integrandolo como capa de guardrails previa al modelo de generacion.
- Reemplazo directo en llm-guard: sustituir madhurjindal/autonlp-Gibberish-Detector-492513457 en los escaneres de entrada y salida con umbral 0,50, reduciendo el FPR en codigo del 72,0 % al 0,0 %.
- Filtrado de salidas de modelos en produccion: descartar respuestas que degeneran en ruido o word salad antes de mostrarlas al usuario, aprovechando la ventana de 2.048 tokens.
- Observabilidad de trazas de agentes: clasificar cientos de miles de mensajes JSON o SQL por lotes en CPU, dado que el modelo no requiere GPU y cabe en 61,3 MB en FP16 ONNX.
- Deteccion de spam y texto generado automaticamente: usar la clase `word salad` y `mild gibberish` como senal de baja calidad en formularios, comentarios o resenas.
- Ejecucion en navegador con transformers.js: validar texto en el cliente antes de enviarlo al backend, util en aplicaciones web con requisitos de privacidad o de latencia estricta.
- Filtrado previo en pipelines RAG: eliminar consultas corruptas o documentos con ruido antes de la etapa de recuperacion, reduciendo coste en el LLM.

## Benchmarks y rendimiento

| Metrica | gibberish-noise-guard-tiny-en | gibberish-noise-guard-small-en | gibberish-noise-guard-small |
|---|---|---|---|
| NLie2 Mild AUC | 0,737 | 0,741 | 0,750 |
| NLie2 Mild TPR@5%FPR | 0,349 | 0,343 | 0,397 |
| Zero-Shot RU AUC | 0,851 | 0,903 | 0,943 |
| Public OOD-3 Mean | 0,862 | 0,881 | 0,898 |
| Code/JSON FPR@0,5 | 0,0 % | 0,0 % | 0,0 % |
| Multi Clean FPR@0,5 | 9,5 % | 21,5 % | 2,7 % |
| CPU FP32 @ 64 tok | 9,15 ms | 25,62 ms | 26,33 ms |
| FP16 ONNX | 61,3 MB | 130,9 MB | 268,7 MB |

Frente al modelo que sustituye (madhurjindal/autonlp-Gibberish-Detector-492513457), la model card reporta:

| Metrica | tiny-en | madhurjindal |
|---|---|---|
| Parametros | 32,0M | 67,0M |
| CPU ONNX @ 64 tok | 9,15 ms | 18,12 ms |
| CPU ONNX @ 512 tok | 71,02 ms | 166,60 ms |
| Code/JSON FPR | 0,0 % (0/600) | 72,0 % |
| Public OOD-3 Mean ROC-AUC | 0,862 | 0,850 |
| NLie2 Mild TPR@5%FPR | 0,349 | 0,176 |
| ROC-AUC en sufijos GCG | 0,9997 | no disponible |

No se han publicado resultados de benchmarks estandar como MMLU o HumanEval, ya que no es un modelo generativo sino un clasificador binario/multiclase.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; 122,4 MB en FP32 ONNX y 61,3 MB en FP16 ONNX para inferencia en CPU.
- GPU recomendadas: innecesarias; en caso de usar GPU, cualquier tarjeta consumer (RTX 3060 o superior) es sobrada.
- Cabe en cualquier GPU consumer y en CPU de sobremesa o portatil; incluso en navegador via WASM.
- Opciones de despliegue: ONNX Runtime, transformers.js, text-embeddings-inference, endpoints compatibles, PyTorch con `transformers>=4.48,<5`, integracion en llm-guard.
- Latencia estimada: 9,15 ms a 64 tokens y 71,02 ms a 512 tokens en CPU x86 a 4 hilos con FP32 ONNX; 10,78 ms a 64 tokens en FP16 ONNX.
- En PyTorch 2.4.x + CUDA con lotes de mas de 512 tokens con padding, la model card recomienda `attn_implementation="eager"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | OOD-3 Mean | Code/JSON FPR | Licencia |
|---|---|---|---|---|---|---|
| Tamarillo/gibberish-noise-guard-tiny-en | 32,0M | 2.048 (RoPE 8.192) | EN + codigo | 0,862 | 0,0 % | Apache-2.0 |
| Tamarillo/gibberish-noise-guard-small-en | 68,4M | no disponible | EN + codigo | 0,881 | 0,0 % | Apache-2.0 |
| Tamarillo/gibberish-noise-guard-small | 140,6M | no disponible | 15+ idiomas | 0,898 | 0,0 % | Apache-2.0 |
| madhurjindal/autonlp-Gibberish-Detector-492513457 | 67,0M | no disponible | no disponible | 0,850 | 72,0 % | no disponible |

La variante tiny-en es la opcion mas ligera y rapida de la familia, con un rendimiento OOD ligeramente inferior a small-en y small (0,862 frente a 0,881 y 0,898) pero con un FPR en texto limpio multilingue mucho menor que small-en (9,5 % frente a 21,5 %), a costa de no cubrir idiomas distintos del ingles.

## Limitaciones y advertencias

- Entrenado solo en ingles y codigo; el rendimiento zero-shot en otros idiomas (0,851 ROC-AUC en ruso) es inferior al de la variante small multilingue (0,943).
- La tasa de falsos positivos en texto limpio multilingue es del 9,5 % a umbral 0,50, superior al 2,7 % de la variante small.
- El umbral recomendado es 0,50 y no el 0,97 por defecto en llm-guard; mantener 0,97 reduce de forma significativa la recall en gibberish leve y sufijos GCG.
- Requiere `transformers>=4.48,<5` para cargar correctamente ModernBERT/Ettin/mmBERT; versiones antiguas de optimum pueden no cargar los grafos ONNX.
- Riesgo de alucinacion no aplica como tal, pero si de clasificacion erronea en textos muy cortos, tecnicos o con jerga no representada en el entrenamiento.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas.
- El modelo tiene solo 99 descargas y 0 likes en el momento de redactar la ficha, por lo que su validacion en produccion por terceros es limitada.
- No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset, lo que dificulta evaluar sesgos potenciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Suite de guardrails (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- protectai/llm-guard: https://github.com/protectai/llm-guard
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo sustituido: https://huggingface.co/madhurjindal/autonlp-Gibberish-Detector-492513457
