# Tamarillo/gibberish-noise-guard-small-en

## Resumen
Tamarillo/gibberish-noise-guard-small-en es un clasificador de texto en ingles disenado para detectar gibberish, ruido y corrupcion de texto en entradas y salidas de sistemas LLM. Lo desarrolla el usuario independiente Tamarillo y se presenta como sustituto directo (drop-in) del detector `madhurjindal/autonlp-Gibberish-Detector-492513457`, que es el valor por defecto codificado en los scanners `Gibberish` de entrada y salida de `protectai/llm-guard`, asi como de `wajidlinux99/gibberish-text-detector`.

El modelo resuelve un problema concreto de produccion: los detectores clasicos de gibberish marcan como sospechosos fragmentos legitimos de codigo, JSON, matematicas o llamadas a herramientas, generando falsos positivos muy altos. Este modelo, con 68,4 millones de parametros, mantiene un tamano equivalente al DistilBERT original pero amplia el contexto de entrenamiento a 2.048 tokens (con RoPE nativo hasta 8.192) y reduce el FPR en codigo y JSON del 72,0 % al 0,0 % en su conjunto de evaluacion.

Es relevante ahora porque los pipelines de agentes y de observabilidad LLM necesitan filtros de calidad de entrada baratos y fiables que no bloqueen peticiones validas de desarrolladores. La licencia Apache-2.0 y los formatos ONNX y safetensors facilitan su despliegue en CPU, edge y navegador via transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT/Ettin), clasificacion de secuencias |
| Parametros totales | 68.409.348 (42,6 M en el cuerpo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrenamiento; 8.192 tokens nativos por RoPE |
| Tipos de cuantizacion | FP32 (261,4 MB ONNX) y FP16 (130,9 MB ONNX); no se detallan otras |
| Idiomas soportados | Ingles (mas codigo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
El modelo se construye sobre `jhu-clsp/ettin-encoder-68m`, un encoder de la familia ModernBERT, y anade una cabeza de clasificacion de secuencias con cuatro etiquetas: `clean`, `mild gibberish`, `noise` y `word salad`. El contexto de entrenamiento es de 2.048 tokens, aunque la atencion con RoPE permite extenderlo hasta 8.192 tokens. El cuerpo del modelo aporta 42,6 M de parametros y el total asciende a 68,4 M, practicamente identico al DistilBERT de referencia (67,0 M), lo que permite el intercambio directo sin cambiar la infraestructura.

El entrenamiento combina varios conjuntos de datos: `lmarena-ai/arena-human-preference-140k`, `MatanBT/gcg-evaluated-data` (sufijos adversarios GCG), `google-research-datasets/mbpp` y `qwedsacf/competition_math` (codigo y matematicas), y `FiscalNote/billsum` (texto natural). La model card menciona el uso de label smoothing y una calibracion explicita de las probabilidades softmax de cuatro clases, lo que permite bajar el umbral de decision a 0,50 sin disparar los falsos positivos. Tambien se indica que el modelo es consciente de ataques GCG, es decir, que se entreno para reconocer sufijos adversariales disenados para eludir filtros.

## Capacidades
- Clasificacion de texto en cuatro clases con probabilidades calibradas (clean, mild gibberish, noise, word salad).
- Deteccion de ruido de teclado, texto corrupto y ensalada de palabras.
- Deteccion de sufijos adversarios GCG con ROC-AUC 1,0000 y TPR@1 % FPR de 1,000 en el conjunto de evaluacion del autor.
- Tolerancia a codigo, JSON, matematicas y llamadas a herramientas: 0,0 % de FPR en el conjunto Code/JSON a umbral 0,5.
- Capacidad zero-shot en ruso (AUC 0,903) pese a estar entrenado solo en ingles.
- Integracion directa con `protectai/llm-guard` como sustituto de una linea.
- Exportacion ONNX para CPU y edge, y ejecucion en navegador con transformers.js.
- No soporta tool calling ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso
- Filtro de entrada en asistentes de codigo: se coloca delante del LLM para descartar peticiones corruptas o ruido de teclado sin bloquear fragmentos validos de codigo, gracias al 0,0 % de FPR en Code/JSON.
- Validacion de salidas de agentes: se ejecuta sobre la respuesta del modelo para detectar degeneracion o ensalada de palabras antes de mostrarla al usuario, con 25,62 ms por peticion en CPU.
- Defensa frente a jailbreaks GCG: se aplica al prompt del usuario para detectar sufijos adversariales con TPR@1 % FPR de 1,000 en el conjunto de evaluacion del autor.
- Observabilidad de pipelines LLM: se integra en LiteLLM u Open WebUI como paso de validacion y se registra la puntuacion de riesgo por traza para detectar entradas anomalas.
- Moderacion de formularios y APIs publicas: se usa como primera capa barata que descarta spam y texto basura antes de llamar a un modelo grande, reduciendo coste por token.
- Despliegue en navegador o edge: la version ONNX FP16 de 130,9 MB cabe en un cliente y permite validar texto localmente sin enviar datos al servidor.
- Preprocesado de datasets: se emplea para limpiar corpus de entrenamiento eliminando muestras corruptas o generadas de forma degenerada.

## Benchmarks y rendimiento

| Metrica | gibberish-noise-guard-small-en | madhurjindal (DistilBERT) |
|---|---|---|
| Parametros | 68,4 M | 67,0 M |
| Contexto de entrenamiento | 2.048 tokens | 512 tokens (aprox.) |
| FPR en Code/JSON a umbral 0,5 | 0,0 % (0/600) | 72,0 % |
| Media ROC-AUC OOD publica (3 suites) | 0,881 | 0,850 |
| ROC-AUC en sufijos GCG reales | 1,0000 | no disponible |
| TPR@1 % FPR en GCG | 1,000 | no disponible |
| F1 en GCG | 0,986 | no disponible |
| NLie2 mild gibberish: AUC / TPR@5 % FPR | 0,741 / 0,343 | no disponible |
| Zero-shot ruso: AUC | 0,903 | no disponible |
| FPR en multi-clean a umbral 0,5 | 21,5 % | no disponible |
| Latencia CPU FP32 a 64 tokens | 25,62 ms | no disponible |

Comparativa dentro de la propia familia, segun la model card:

| Modelo | Backbone | Parametros | Idiomas | OOD-3 medio | FPR Code/JSON | Latencia CPU |
|---|---|---|---|---|---|---|
| tiny-en | ettin-encoder-32m | 32,0 M | Ingles + codigo | 0,862 | 0,0 % | 9,15 ms |
| small-en (este) | ettin-encoder-68m | 68,4 M | Ingles + codigo | 0,881 | 0,0 % | 25,62 ms |
| small | mmBERT-small | 140,6 M | 15+ idiomas | 0,898 | 0,0 % | 26,33 ms |

## Requisitos de hardware
- Inferencia en CPU: viable en cualquier maquina moderna; 25,62 ms por peticion de 64 tokens en FP32 ONNX.
- VRAM en GPU: el modelo completo en FP32 ocupa unos 274 MB y en FP16 unos 137 MB, por lo que cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU.
- GPU recomendadas: no requiere GPU dedicada; para lotes grandes se puede usar cualquier A100, H100, RTX 4090 o similar, aunque el cuello de botella sera la CPU de preprocesado.
- Despliegue: transformers (PyTorch), ONNX Runtime, transformers.js, text-embeddings-inference y endpoints compatibles. La model card advierte que ModernBERT/Ettin requiere `transformers>=4.48,<5` y que en PyTorch 2.4.x con CUDA y lotes de mas de 512 tokens hay que pasar `attn_implementation="eager"`.
- Throughput estimado: no disponible de forma agregada; la latencia por peticion de 64 tokens en CPU es de 25,62 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gibberish-noise-guard-small-en (este) | 68,4 M | 2.048 (8.192 nativo) | Gibberish + GCG, ingles y codigo | Apache-2.0 | Hugging Face, ONNX |
| madhurjindal/autonlp-Gibberish-Detector-492513457 | 67,0 M | 512 aprox. | Gibberish clasico, ingles | no disponible | Hugging Face |
| wajidlinux99/gibberish-text-detector | no disponible | no disponible | Gibberish binario | no disponible | Hugging Face |
| Tamarillo/gibberish-noise-guard-small | 140,6 M | 2.048 (8.192 nativo) | Gibberish + GCG, multilingue (15+ idiomas) | Apache-2.0 | Hugging Face, ONNX |

## Limitaciones y advertencias
- Solo ingles y codigo: el rendimiento en otros idiomas no esta garantizado, aunque el zero-shot en ruso alcanza AUC 0,903.
- FPR del 21,5 % en el conjunto multi-clean a umbral 0,5, superior al 2,7 % de la variante multilingue `small`; conviene calibrar el umbral segun el dominio.
- El umbral recomendado de 0,50 difiere del 0,97 por defecto de `llm-guard`; mantener el valor antiguo reduce la sensibilidad a gibberish leve y sufijos GCG.
- Riesgo de alucinacion no aplica (es un clasificador), pero si de falsos negativos en gibberish sutil: el AUC en NLie2 mild es 0,741 y el TPR@5 % FPR solo 0,343.
- Dependencia de versiones: requiere `transformers>=4.48,<5`; entornos con `optimum` antiguo pueden no cargar los grafos ONNX de ModernBERT.
- No es un modelo generativo ni soporta tool calling; su unico uso es la clasificacion de calidad de texto.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrece garantia ni soporte por parte del autor.
- El modelo tiene 54 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-small-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Repositorio llm-guard: https://github.com/protectai/llm-guard
- Detector de referencia: https://huggingface.co/madhurjindal/autonlp-Gibberish-Detector-492513457
- Detector alternativo: https://huggingface.co/wajidlinux99/gibberish-text-detector
- Demo WASM: Hugging Face Space `Tamarillo/gibberish-noise-guard-demo` (referenciado en la model card)
- Conjuntos de datos citados: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k, https://huggingface.co/datasets/MatanBT/gcg-evaluated-data, https://huggingface.co/datasets/google-research-datasets/mbpp, https://huggingface.co/datasets/qwedsacf/competition_math, https://huggingface.co/datasets/FiscalNote/billsum
