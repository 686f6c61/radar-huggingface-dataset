# OpenDeaf/OpenDeaf1-4B

## Resumen

OpenDeaf1-4B es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por OpenDeaf, derivado mediante adaptación LoRA del backbone Qwen/Qwen3.5-4B. Su función principal es actuar como planificador semántico en tiempo real dentro de la familia OpenDeaf1 de modelos fundacionales de lengua de signos en 3D: recibe texto procedente de ASR (reconocimiento automático del habla) o de chat móvil y emite características de la capa 24 junto con un estado discursivo de 128 dimensiones que alimenta al modelo de movimiento OpenDeaf1-Motion-32M-Fast para generar animación HKSL (lengua de signos de Hong Kong) a 30 FPS.

El modelo aborda un problema concreto: la coherencia semántica y gramatical en la traducción de texto a lengua de signos, con especial atención al cantonés (yue) y a la distinción entre estados gramaticales como negación simple y `NOT_YET`. Según la model card, el backbone original Qwen3.5-4B colapsaba a 15/60 en la sonda multilingüe de `NOT_YET`; la adaptación de OpenDeaf1-4B recupera hasta 56/60 con 3.904 filas de entrenamiento balanceadas sin solapamiento.

Es relevante ahora porque propone un pipeline completo de puente en vivo (texto a movimiento 3D) con latencias declaradas de 59 ms de ping, 110 ms de TTFT y 36,5 ms para generación de movimiento en 4 pasos, con un footprint Q4 de aproximadamente 2,5 GB, lo que lo hace apto para despliegue móvil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen/Qwen3.5-4B) con adaptación LoRA |
| Parametros totales | 4B (según denominación del modelo y backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (footprint ~2,5 GB); bfloat16 en uso con Transformers |
| Idiomas soportados | yue (cantonés), zh, en, multilingual (sonda de 60 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers); tamaño del repo 0,1 GB |

## Arquitectura y entrenamiento

OpenDeaf1-4B se construye sobre el backbone Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parámetros, mediante adaptación de bajo rango (LoRA) orientada a tareas de planificación semántica y extracción estructurada de eventos. La model card describe una adaptación MLP de bajo rango "quirúrgica" sobre 3.904 filas balanceadas estrictamente sin solapamiento, que recuperó la clasificación `NOT_YET` de 15/60 a 56/60 y elevó la consistencia en cantonés (variante "Both") de 291 a 353 sobre 360, sin degradar la fluidez del cantonés natural (161 a 162 sobre 178).

El entrenamiento se realizó mediante SFT balanceado. La model card documenta una ablación negativa: mezclar 744 contrafactuales de una sola letra directamente en el SFT diluyó la proporción de entrenamiento de extracción de eventos estructurados del 63,1% al 53,0% y redujo el F1 de habla en 6,0 puntos, por lo que esos contrafactuales se separaron a optimización de preferencias SimPO en otras variantes de la familia (0.8B y 35B-A3B Pro). La versión promovida (v2) es una destilación de 35B.

Como innovación técnica destacable, el modelo no solo genera texto: emite características de la capa 24 y un estado discursivo de 128 dimensiones que condicionan el modelo de movimiento descendente, formando un pipeline texto → features → movimiento 3D → VAE → archivo `.od3m` a 30 FPS.

## Capacidades

- Generación de texto en cantonés (yue), chino (zh) e inglés (en), con soporte multilingüe evaluado en 60 idiomas.
- Clasificación gramatical de 6 vías con consistencia entre formulaciones (orig, cant y ambas).
- Extracción estructurada de eventos dirigidos (directed-event extraction) con F1 estricto de 0,7906 sobre 833 casos.
- Distinción fina de estados gramaticales: `NOT_YET` frente a `NEGATED` simple, con recuperación de 15/60 a 56/60 en la sonda multilingüe.
- Planificación semántica en tiempo real para puentes de voz a lengua de signos (HKSL).
- Emisión de características de capa 24 y estado discursivo de 128 dimensiones como encoder de condicionamiento para modelos de movimiento.
- Soporte de chat template vía `apply_chat_template` en Transformers.
- Capacidad de extracción de roles y estado de cláusulas en HKSL (ejemplo de la model card: "病人畀醫生轉介").
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Puente en vivo de voz a lengua de signos: el modelo actúa como planificador semántico entre el ASR y el generador de movimiento 3D, con latencias declaradas de 110 ms de TTFT y 36,5 ms de generación de movimiento, adecuado para streaming interactivo en móvil.
- Aplicación móvil de acompañamiento para personas sordas: el footprint Q4 de ~2,5 GB permite ejecutar el modelo en dispositivos con recursos limitados y traducir chat de texto a animación HKSL a 30 FPS.
- Extracción estructurada de eventos en textos clínicos o administrativos en cantonés: el F1 estricto de 0,7906 sobre 833 casos lo hace utilizable para poblar bases de datos a partir de informes en texto libre.
- Clasificación gramatical multilingüe: con 0,9083 de precisión en la sonda de 60 idiomas, sirve para etiquetar estados gramaticales (negación, `NOT_YET`) en pipelines de análisis lingüístico.
- Evaluación de consistencia entre variantes de cantonés: las métricas de 0,9861 (orig), 0,9806 (cant) y 0,9694 (ambas) lo hacen apto para normalización y control de calidad de corpus en cantonés.
- Condicionamiento de modelos generativos de movimiento: al emitir características de capa 24 y estado discursivo de 128 dimensiones, se integra como encoder en pipelines de animación 3D (OpenDeaf1-Motion-32M-Fast + OpenDeaf1-VAE-10M).
- Investigación en accesibilidad y lengua de signos: base para experimentos de traducción texto a HKSL y para la evaluación abierta con intérpretes nativos que el autor mantiene en opendeaf.ai/eval/.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false` en el model-index):

| Modelo | Cant. Status Orig /360 | Cant. Status Cant /360 | Cant. Status Both /360 | 60-Lang Status /360 (`NOT_YET`) | Natural /178 | Spoken F1 (107) | Directed-Event F1 (833) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-4B (base) | 308 | 284 | 260 | 310 (57) | 148 | 0,0000 | — |
| Qwen3.5-4B (base) | 323 | 327 | 291 | 275 (15) | 161 | 0,0000 | — |
| OpenDeaf1-4B v1 (SFT balanceado) | 357 | 356 | 353 | 327 (56) | 162 | 0,7356 (1 falso positivo) | 0,7634 (698/833) |
| OpenDeaf1-4B v2 (destilado 35B, promovido) | 355 | 353 | 349 | 327 (54) | 162 | 0,7436 (92/107, 0 falsos positivos) | 0,7906 (720/833, 4 pares erróneos) |

Métricas del model-index oficial:

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---:|
| Clasificación de texto (estado gramatical cantonés 6 vías) | OpenDeaf Frozen Zero-Overlap Cantonese Status (360 x 2) | Accuracy Orig /360 | 0,9861 |
| Clasificación de texto (estado gramatical cantonés 6 vías) | OpenDeaf Frozen Zero-Overlap Cantonese Status (360 x 2) | Accuracy Cant /360 | 0,9806 |
| Clasificación de texto (estado gramatical cantonés 6 vías) | OpenDeaf Frozen Zero-Overlap Cantonese Status (360 x 2) | Accuracy Both Wordings /360 | 0,9694 |
| Clasificación de texto (estado gramatical 60 idiomas) | OpenDeaf 60-Language Status Probe (360) | Accuracy /360 | 0,9083 |
| Extracción estructurada de eventos | OpenDeaf Directed-Event Benchmark (833) | Strict Event F1 | 0,7906 |

Ablación negativa documentada (SFT balanceado frente a mezclar 744 contrafactuales en SFT):

| Estrategia (backbone 4B) | Spoken F1 (107) | Directed-Event F1 (833) | Errores de frase vacía | 60-Lang Status /360 |
|---|---:|---:|---:|---:|
| SFT balanceado solo (OpenDeaf1-4B, publicado) | 0,7356 | 0,7634 | 49 | 327 |
| Mezclar 744 contrafactuales en SFT (ablación rechazada) | 0,6753 (-0,060) | 0,7429 | 20 (-59%) | 317 (-10) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5 GB en cuantización Q4 según la model card; en bfloat16 con Transformers, aproximadamente 8-9 GB (estimación a partir de los 4B parámetros, no declarada por el autor).
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Por tamaño, cabría en GPU de consumo con 8 GB o más en bfloat16 y en GPU con 4 GB o más en Q4.
- Cabe en GPU de consumo: sí, en cuantización Q4 sobre tarjetas con ~4 GB o más de VRAM; en bfloat16 requiere tarjetas de 8 GB o más.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`, `torch_dtype=torch.bfloat16`, `device_map="auto"`) y SDK propio `opendeaf` (`OpenDeafModel.from_pretrained`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput declarados: 59 ms de ping, 110 ms de TTFT y 36,5 ms para generación de movimiento 3D en 4 pasos (este último corresponde al modelo de movimiento descendente, no al LLM). No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenDeaf1-4B | 4B | no disponible | Cant. Both 349/360; 60-Lang 327/360; Event F1 0,7906 | Apache-2.0 | Hugging Face (OpenDeaf/OpenDeaf1-4B) |
| Qwen3.5-4B (base) | 4B | no disponible | Cant. Both 291/360; 60-Lang 275/360 (`NOT_YET` 15/60); Spoken F1 0,0000 | Apache-2.0 | Hugging Face (Qwen/Qwen3.5-4B) |
| Qwen3-4B (base) | 4B | no disponible | Cant. Both 260/360; 60-Lang 310/360 (`NOT_YET` 57/60); Spoken F1 0,0000 | Apache-2.0 | Hugging Face (Qwen/Qwen3-4B) |

La comparativa se limita a los backbones evaluados en la model card; no se dispone de datos de otros modelos de traducción a lengua de signos para comparar.

## Limitaciones y advertencias

- Validación humana pendiente: la model card declara explícitamente `"human_or_deaf_validation": false`. Las métricas automáticas están selladas, pero la evaluación formal con signantes nativos sordos de Hong Kong e intérpretes certificados de HKSL está abierta y no completada.
- Métricas no verificadas: todos los resultados del model-index tienen `verified: false`; proceden del propio autor.
- Riesgo de alucinación en generación libre: el modelo está adaptado para clasificación y extracción estructurada; su uso como generador de texto abierto no está evaluado en la información disponible.
- Limitación idiomática: el entrenamiento y las evaluaciones se centran en cantonés, chino e inglés; el rendimiento en otros idiomas de la sonda de 60 solo se mide en clasificación de estado gramatical, no en generación.
- Dependencia del pipeline: el modelo está diseñado como componente de una cadena (Motion-32M-Fast, VAE-10M, formato `.od3m`); su uso aislado como LLM general no está validado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el backbone Qwen/Qwen3.5-4B también es Apache-2.0 según la model card; conviene revisar los términos del modelo base y del SDK `opendeaf`.
- Advertencia de producción: la latencia declarada (59 ms ping, 110 ms TTFT) corresponde a un entorno de referencia no detallado; no se especifican el hardware ni las condiciones de medición.
- La model card menciona un "mapa de reproducibilidad interno" que aparece truncado en la información disponible; no se puede verificar la reproducibilidad completa del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/OpenDeaf/OpenDeaf1-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo de movimiento relacionado: https://huggingface.co/OpenDeaf/OpenDeaf1-Motion-32M-Fast
- Evaluación abierta con signantes e intérpretes: https://opendeaf.ai/eval/
