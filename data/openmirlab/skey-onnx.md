# openmirlab/skey-onnx

## Resumen

S-KEY es un modelo de clasificación de tonalidad musical (musical key detection) desarrollado originalmente por Deezer (Kong et al., ICASSP 2025) y exportado a ONNX por OpenMIRLab. Dado un fragmento de audio monofónico a 22050 Hz, el modelo predice una de 24 tonalidades posibles (12 mayores y 12 menores) mediante una capa softmax sobre 24 clases. El grafo ONNX incluye el frontend VQT (Variable-Q Transform) completo, de modo que el consumidor no necesita calcular espectrogramas: basta con pasar la forma de onda.

Esta publicación concreta es una exportación FP32 verificada de extremo a extremo, pensada para ejecución en navegador mediante onnxruntime-web y WASM, así como en ONNX Runtime nativo. El checkpoint original pesa 765.465 bytes y el artefacto ONNX resultante 328.055 bytes, lo que lo convierte en un modelo extremadamente ligero y apto para despliegues en cliente. La verificación se limita a paridad numérica sobre dos extractos de un fixture musical corto, no a una validación de precisión sobre corpus amplios.

La relevancia actual radica en su naturaleza de modelo pequeño, determinista y sin dependencias de framework pesado, útil para aplicaciones de análisis musical en tiempo real en el navegador, bibliotecas de audio y herramientas de DJ. No es un modelo generativo ni de lenguaje: es un clasificador de audio especializado con un contrato de entrada/salida fijo y bien documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional con frontend VQT (Variable-Q Transform) integrado en el grafo; exportacion ONNX opset 17 |
| Parametros totales | no disponible (checkpoint original de 765.465 bytes; artefacto ONNX de 328.055 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio con numero de muestras dinamico, un audio por llamada |
| Tipos de cuantizacion | FP32 (unica version publicada); no se ofrecen variantes cuantizadas |
| Idiomas soportados | no aplica (clasificacion de audio); metadatos en ingles |
| Licencia | MIT |
| Formato de pesos | ONNX (sin sidecars de datos externos); exportado con el exportador legacy de Torch (`dynamo=False`) |

Contrato de tensores:

| Tensor | Tipo y forma | Significado |
|---|---|---|
| `audio` | float32 `[1, samples]` | Forma de onda mono a 22050 Hz; numero de muestras dinamico |
| `probs` | float32 `[1, 24]` | Probabilidades softmax en el orden fijo de 24 tonalidades |

## Arquitectura y entrenamiento

El modelo subyacente es S-KEY de Deezer, presentado en Kong et al. (ICASSP 2025). La arquitectura combina un frontend de transformada VQT (Variable-Q Transform) con una red convolucional que agrega la informacion temporal mediante pooling adaptativo y produce una distribucion sobre 24 clases de tonalidad. La exportacion a ONNX integra el frontend VQT dentro del grafo, de modo que la entrada es directamente la forma de onda y no un espectrograma.

El proceso de exportacion aplico dos reescrituras de identidad en modo evaluacion, sin modificar las clases de inferencia de referencia: (1) catorce operaciones `layer_norm(x, x.shape[1:])` no afines se convirtieron en reducciones explicitas de media/varianza sobre `(1, 2, 3)` con epsilon `1e-5`, para evitar una limitacion del exportador con formas normalizadas dinamicas; (2) tras verificar que el pooling por octava deja 12 bins, `AdaptiveAvgPool2d((12, 1))` se sustituyo por una media sobre el tiempo, sin cambiar el contrato de 12 bins. El ONNX resultante es byte-identico al artefacto de 328.055 bytes previamente suministrado.

No se dispone de informacion sobre el numero de tokens de audio, la composicion del dataset de entrenamiento ni si se aplico RLHF o ajuste fino adicional en la informacion proporcionada. Los datos de entrenamiento corresponden al modelo original de Deezer, no a esta exportacion.

## Capacidades

- Clasificacion de tonalidad musical global: predice una de 24 tonalidades (12 mayores y 12 menores) a partir de un fragmento de audio monofonico.
- Frontend VQT integrado: no requiere calculo externo de espectrograma; el consumidor solo decodifica, mezcla a mono y remuestrea a 22050 Hz.
- Entrada de longitud dinamica: acepta un numero variable de muestras por llamada.
- Ejecucion en navegador: compatible con onnxruntime-web 1.23.2 sobre WASM (verificado en Chromium 150).
- Ejecucion nativa: compatible con ONNX Runtime en CPU (verificado con ONNX Runtime 1.23.2).
- Salida probabilistica calibrada como softmax sobre 24 clases, con orden fijo documentado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un clasificador de audio especializado.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Deteccion de tonalidad en herramientas de DJ: el modelo permite identificar la tonalidad de una pista en el navegador para sugerir mezclas armonicas, gracias a su tamano reducido (328 KB) y a la ejecucion WASM sin backend.
- Analisis musical en aplicaciones web: integracion directa en reproductores o editores de audio que necesiten mostrar la tonalidad de una grabacion sin enviar el audio a un servidor.
- Bibliotecas musicales personales: clasificacion automatica de colecciones por tonalidad para organizar listas de reproduccion o filtrar por compatibilidad armonica, con inferencia local en CPU.
- Herramientas educativas de teoria musical: deteccion de tonalidad en ejercicios o grabaciones de estudiantes para retroalimentacion automatica, aprovechando la entrada de forma de onda directa.
- Preprocesado en pipelines de MIR (Music Information Retrieval): extraccion de la tonalidad como caracteristica para sistemas de recomendacion o analisis de corpus, ejecutable en CPU con ONNX Runtime.
- Aplicaciones de karaoke o afinacion: identificacion de la tonalidad de una grabacion para transponer o ajustar el acompanamiento, con latencia baja al ser un modelo pequeno.
- Prototipado rapido en el navegador: validacion de ideas de producto de analisis musical sin infraestructura de servidor, usando onnxruntime-web y el contrato de tensores documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision sobre corpus en la informacion disponible. La unica verificacion documentada es de paridad numerica entre la exportacion ONNX y el pipeline PyTorch de referencia sobre dos extractos de un fixture musical:

| Fixture musical | Error maximo absoluto de probabilidad en ONNX Runtime nativo | Error en Chromium WASM | Tonalidad igual |
|---|---:|---:|---|
| Primeros 10 segundos | 8,940696716308594e-7 | 2,086162567138672e-6 | Si, indice 6 |
| Primeros 30 segundos | 5,662441253662109e-7 | 1,1622905731201172e-5 | Si, indice 6 |

Advertencia del autor: se trata de dos extractos de una misma grabacion y no establecen precision sobre corpus amplios. Los resultados previos de 15 pistas/GiantSteps no se repitieron para esta publicacion y no se reclaman como verificacion nueva.

Limitacion documentada con tonos puros: acordes generados de 4, 8 y 13 segundos producen errores de probabilidad de aproximadamente 0,000526 / 0,001021 / 0,000293, aunque sus tonalidades siguen coincidiendo. La diferencia proviene de la acumulacion en coma flotante del filtro paso bajo del VQT entre PyTorch y ONNX Runtime, amplificada por logaritmos de baja energia. El grafo ONNX no realiza una comprobacion de paridad en tiempo de ejecucion ni rechaza tonos puros automaticamente.

## Requisitos de hardware

- VRAM estimada: el modelo es un clasificador de audio de 328 KB en FP32; la inferencia puede ejecutarse en CPU sin GPU dedicada. La memoria requerida es minima (del orden de decenas de MB incluyendo el runtime).
- GPU recomendadas: no se requieren; cualquier CPU moderna es suficiente. No se documentan requisitos de GPU en la informacion disponible.
- Cabe en GPU consumer: si, aunque no es necesario; el modelo esta disenado para ejecucion en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime nativo (verificado con 1.23.2, dos hilos de CPU), onnxruntime-web 1.23.2 sobre WASM en navegador (verificado en Chromium 150). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un modelo de 328 KB con frontend VQT integrado, se espera latencia baja en CPU, pero no se aportan medidas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de deteccion de tonalidad (por ejemplo, variantes de S-KEY originales u otros clasificadores de key detection), ni datos de rendimiento que permitan una comparativa rigurosa. Como referencia, el modelo original de Deezer (deezer/skey) es la fuente directa de esta exportacion, pero no se dispone de sus especificaciones completas ni de benchmarks comparativos en la informacion disponible.

## Limitaciones y advertencias

- La verificacion publicada se limita a paridad numerica sobre dos extractos de un unico fixture musical; no establece precision sobre corpus amplios ni sobre generos diversos.
- Limitacion con tonos puros: errores de probabilidad de hasta aproximadamente 0,001 en acordes generados de 4/8/13 segundos, aunque la tonalidad predicha coincide. El grafo ONNX no rechaza estos inputs automaticamente.
- Entrada restringida a audio mono a 22050 Hz; es responsabilidad del consumidor decodificar, mezclar a mono y remuestrear antes de la invocacion.
- Una sola pista por llamada; no soporta lotes en el contrato documentado.
- Modelo especializado en clasificacion de tonalidad; no genera texto, no razona, no soporta tool calling ni agentes.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un clasificador entrenado por Deezer, podria heredar sesgos de su dataset original, no descritos aqui.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo siempre devuelve una distribucion softmax sobre 24 clases, incluso ante entradas no musicales o de baja calidad.
- Restricciones de licencia: MIT, lo que permite uso comercial y modificacion con atribucion; el audio fuente del fixture no se redistribuye en el repositorio por falta de atribucion de interprete/licencia.
- El archivo MP3 fuente del fixture no tiene atribucion especifica de interprete o licencia y no se redistribuye; los hashes y decodificadores estan en `verification.json`.
- Para produccion, conviene validar la precision sobre el dominio concreto de audio antes de confiar en las predicciones, dado el alcance limitado de la verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openmirlab/skey-onnx
- Repositorio upstream de Deezer (S-KEY): https://github.com/deezer/skey/tree/80d9590e150b836a341dfc6dbf05aa20bc81d10b
- Repositorio de inferencia/exportacion de OpenMIRLab: https://github.com/openmirlab/skey-infer/tree/978f6bc72fbe6bf84e486ec91087d5632029ccba
- Pull request de origen: https://github.com/openmirlab/skey-infer/pull/3
- Paper de referencia: Kong et al., ICASSP 2025 (no se proporciona URL directa en la informacion disponible)
