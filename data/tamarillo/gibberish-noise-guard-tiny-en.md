# Tamarillo/gibberish-noise-guard-tiny-en

## Resumen

Tamarillo/gibberish-noise-guard-tiny-en es un clasificador de texto de 32 millones de parámetros disenado especificamente para detectar gibberish, ruido y corrupcion textual en entradas y salidas de sistemas basados en modelos de lenguaje. Lo desarrolla Tamarillo y se construye sobre el encoder Ettin de 32M (jhu-clsp/ettin-encoder-32m), una variante de ModernBERT optimizada para CPU y entornos edge. Su proposito es sustituir con una sola linea de codigo al detector por defecto del escaner `Gibberish` de `protectai/llm-guard` (madhurjindal/autonlp-Gibberish-Detector-492513457), que presenta una tasa de falsos positivos del 72 % sobre codigo, JSON y llamadas a herramientas.

El modelo resuelve un problema concreto de produccion: los filtros de gibberish tradicionales confunden fragmentos de codigo, expresiones matematicas y JSON estructurado con ruido, lo que degrada pipelines de agentes y tool calling. Este clasificador reduce ese FPR al 0 % sobre un conjunto de 600 muestras de codigo y JSON, manteniendo un ROC-AUC medio de 0,862 en tres suites out-of-distribution publicas. Ademas incorpora robustez frente a sufijos adversariales GCG, con un ROC-AUC de 0,9997 en ese escenario.

La relevancia actual radica en su perfil de despliegue: 32M de parametros, 2.048 tokens de entrenamiento con 8.192 nativos por RoPE, licencia Apache-2.0, pesos en safetensors y ONNX (FP32 y FP16), y ejecucion en navegador via Transformers.js. Es una pieza de infraestructura para observabilidad de agentes, validacion de entradas y defensa frente a prompt injection basada en ruido, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / Ettin), clasificacion de secuencias |
| Parametros totales | 32.032.516 (12,7M en el cuerpo del encoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 nativos por RoPE |
| Tipos de cuantizacion | FP32 y FP16 en ONNX; cuantizacion adicional no disponible |
| Idiomas soportados | Ingles y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 122,4 MB / FP16 61,3 MB) |
| Etiquetas de salida | 4 clases: clean, mild gibberish, noise, word salad |
| Modelo base | jhu-clsp/ettin-encoder-32m |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers (>=4.48,<5), onnxruntime, transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tipo ModernBERT (familia Ettin) con 32M de parametros totales, de los cuales 12,7M corresponden al cuerpo del encoder. Se entrena como clasificador de secuencias de cuatro clases con etiquetas `{0: clean, 1: mild gibberish, 2: noise, 3: word salad}`, empleando label smoothing y probabilidades softmax calibradas. La longitud de entrenamiento es de 2.048 tokens, aunque la atencion rotatoria (RoPE) soporta hasta 8.192 tokens nativos.

Los datos de entrenamiento provienen de cinco fuentes declaradas: lmarena-ai/arena-human-preference-140k, MatanBT/gcg-evaluated-data (sufijos adversariales GCG), google-research-datasets/mbpp y qwedsacf/competition_math (codigo y matematicas, para reducir falsos positivos en esos dominios) y FiscalNote/billsum (texto natural largo). La combinacion apunta a un entrenamiento orientado a distinguir ruido real de contenido tecnico legitimo, incluyendo defensa adversarial. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO (no procede en un clasificador, pero no se confirma el proceso exacto de ajuste).

La innovacion tecnica principal es el diseno como reemplazo directo del escaner de gibberish de llm-guard con el mismo mapeo de etiquetas, junto con la calibracion de umbral (0,50 en lugar del 0,97 heredado) y la inclusion de datos GCG para detectar sufijos adversariales. Tambien destaca la exportacion a ONNX FP32/FP16 y la compatibilidad con Transformers.js para ejecucion WASM en navegador.

## Capacidades

- Clasificacion de texto en cuatro clases: clean, mild gibberish, noise y word salad.
- Deteccion de ruido de teclado, cadenas aleatorias y corrupcion textual.
- Deteccion de "word salad" (texto gramaticalmente plausible pero incoherente).
- Deteccion de sufijos adversariales GCG (ROC-AUC 0,9997 en el conjunto evaluado).
- Baja tasa de falsos positivos sobre codigo, JSON y llamadas a herramientas (0 % en 600 muestras).
- Soporte de entradas largas hasta 2.048 tokens (8.192 nativos por RoPE).
- Capacidad multilingue limitada: el modelo es principalmente ingles y codigo, con ROC-AUC zero-shot de 0,851 en ruso.
- Integracion como escaner de entrada y salida en llm-guard.
- Despliegue en CPU, edge y navegador (ONNX Runtime, Transformers.js WASM).
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Validacion de entradas en pipelines de LLM: colocar el clasificador antes del modelo generativo para descartar consultas corruptas o ruido, con latencia de 9,15 ms en CPU a 64 tokens.
- Proteccion de escaneres de llm-guard: sustitucion directa del detector por defecto en los escaneres `Gibberish` de entrada y salida, corrigiendo el 72 % de falsos positivos sobre codigo y JSON.
- Observabilidad de agentes: monitorizar trazas y mensajes intermedios de agentes para detectar salidas degeneradas o bucles de ruido sin penalizar payloads estructurados (JSON, SQL).
- Defensa frente a prompt injection adversarial: detectar sufijos GCG anadidos a prompts legitimos gracias al entrenamiento con MatanBT/gcg-evaluated-data.
- Filtrado de datos de entrenamiento: limpiar corpus web o conversacionales eliminando muestras de ruido y word salad antes de usarlos en fine-tuning.
- Moderacion de spam y contenido basura en foros o chats: clasificar mensajes de baja calidad con un modelo de 32M ejecutable en CPU.
- Despliegue en navegador o edge: usar la version ONNX FP16 (61,3 MB) via Transformers.js para validar texto en el cliente sin enviar datos al servidor.
- Gateway de LLM (LiteLLM, Open WebUI): integrar el clasificador como paso de validacion previo a la llamada al modelo, aprovechando su compatibilidad declarada con ambos.

## Benchmarks y rendimiento

| Metrica | tiny-en (este modelo) | small-en | small (multilingue) | madhurjindal (referencia) |
|---|---|---|---|---|
| Parametros totales | 32,0M | 68,4M | 140,6M | 67,0M |
| NLie2 mild gibberish AUC | 0,737 | 0,741 | 0,750 | no disponible |
| NLie2 mild TPR@5%FPR | 0,349 | 0,343 | 0,397 | 0,176 |
| Zero-shot ruso AUC | 0,851 | 0,903 | 0,943 | no disponible |
| Public OOD-3 media ROC-AUC | 0,862 | 0,881 | 0,898 | 0,850 |
| FPR codigo/JSON @0,5 | 0,0 % (0/600) | 0,0 % | 0,0 % | 72,0 % |
| FPR multi-clean @0,5 | 9,5 % | 21,5 % | 2,7 % | no disponible |
| Latencia CPU FP32 @64 tok | 9,15 ms | 25,62 ms | 26,33 ms | 18,12 ms |
| Latencia CPU FP32 @512 tok | 71,02 ms | no disponible | no disponible | 166,60 ms |
| ROC-AUC sufijos GCG reales | 0,9997 | no disponible | no disponible | no disponible |
| ONNX FP16 | 61,3 MB | 130,9 MB | 268,7 MB | no disponible |

No se han publicado resultados en benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) porque el modelo no es generativo. Los datos anteriores son los reportados en la model card para tareas de deteccion de gibberish.

## Requisitos de hardware

- VRAM estimada: inferior a 0,5 GB en FP32; alrededor de 0,2 GB en FP16. Cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU x86 con ONNX Runtime (9,15 ms a 64 tokens en 4 hilos). Cualquier GPU (RTX 3060 o superior, A100, H100) acelera la inferencia pero no es necesaria.
- Cabe en consumer GPU: si, en todas, incluida una GTX 1050 o una iGPU.
- Opciones de despliegue: transformers (PyTorch), onnxruntime (CPU/edge), Transformers.js (WASM en navegador), llm-guard (escaner Gibberish), servidores compatibles con text-embeddings-inference y endpoints compatibles declarados en el repo.
- Latencia y throughput: 9,15 ms a 64 tokens y 71,02 ms a 512 tokens en CPU x86 de 4 hilos (ONNX FP32); 10,78 ms a 64 tokens en FP32 ONNX CPU segun la model card. Throughput exacto en GPU no disponible.
- Notas: con PyTorch 2.4.x y CUDA sobre lotes con padding superior a 512 tokens, usar `attn_implementation="eager"`. Requiere transformers >=4.48,<5.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Public OOD-3 | FPR codigo/JSON | Latencia CPU @64 tok | Licencia |
|---|---|---|---|---|---|---|
| Tamarillo/gibberish-noise-guard-tiny-en | 32,0M | EN + codigo | 0,862 | 0,0 % | 9,15 ms | Apache-2.0 |
| Tamarillo/gibberish-noise-guard-small-en | 68,4M | EN + codigo | 0,881 | 0,0 % | 25,62 ms | Apache-2.0 |
| Tamarillo/gibberish-noise-guard-small | 140,6M | 15+ idiomas | 0,898 | 0,0 % | 26,33 ms | Apache-2.0 |
| madhurjindal/autonlp-Gibberish-Detector-492513457 | 67,0M | EN | 0,850 | 72,0 % | 18,12 ms | no disponible |
| wajidlinux99/gibberish-text-detector | no disponible | EN | no disponible | no disponible | no disponible | no disponible |

El modelo se posiciona como la opcion mas ligera y rapida de su familia, con el mejor equilibrio entre latencia y FPR sobre codigo, a costa de menor cobertura multilingue y un FPR multi-clean algo superior (9,5 %) que la variante multilingue (2,7 %).

## Limitaciones y advertencias

- El modelo solo esta entrenado para ingles y codigo; su rendimiento en otros idiomas es limitado (ROC-AUC zero-shot de 0,851 en ruso, por debajo de las variantes superiores).
- El FPR sobre texto limpio multilingue es del 9,5 % a umbral 0,5, superior al de la variante multilingue de la familia; en entornos con mucho texto no ingles conviene evaluar esa alternativa.
- Riesgo de falsos negativos en gibberish sutil: el TPR@5%FPR en NLie2 mild es de 0,349, lo que implica que parte del ruido leve pasara el filtro.
- No es un modelo generativo: no puede usarse para razonamiento, codigo, tool calling ni agentes; solo clasifica.
- El umbral recomendado es 0,50, no el 0,97 heredado de llm-guard; usar 0,97 reduce drasticamente la sensibilidad.
- Requiere transformers >=4.48,<5; entornos con versiones antiguas de optimum pueden no cargar los grafos ONNX de ModernBERT, obligando a modo PyTorch.
- Posibles sesgos derivados de los datasets de entrenamiento (Arena, MBPP, competition_math, billsum); no se documenta un analisis de sesgos en la informacion disponible.
- El ROC-AUC de 0,9997 frente a GCG corresponde al conjunto de evaluacion declarado; no garantiza robustez frente a ataques adversariales no vistos.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda validar el comportamiento en el dominio concreto antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Variante small-en: https://huggingface.co/Tamarillo/gibberish-noise-guard-small-en
- Variante multilingue small: https://huggingface.co/Tamarillo/gibberish-noise-guard-small
- Demo WASM en Hugging Face Space: https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Repositorio llm-guard: https://github.com/protectai/llm-guard
- Detector de referencia sustituido: https://huggingface.co/madhurjindal/autonlp-Gibberish-Detector-492513457
- Detector alternativo: https://huggingface.co/wajidlinux99/gibberish-text-detector
- Dataset GCG: https://huggingface.co/datasets/MatanBT/gcg-evaluated-data
- Dataset Arena: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset competition_math: https://huggingface.co/datasets/qwedsacf/competition_math
- Dataset billsum: https://huggingface.co/datasets/FiscalNote/billsum
