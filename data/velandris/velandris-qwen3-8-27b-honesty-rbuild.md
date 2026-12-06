# Velandris/Velandris-Qwen3.8-27B-Honesty-RBuild

## Resumen

Velandris-Qwen3.8-27B-Honesty-RBuild es un checkpoint fusionado publicado por Velandris sobre el modelo base unsloth/Qwen3.8-27B (28.457.897.716 parametros segun safetensors). Su objetivo no es mejorar la capacidad bruta del modelo, sino reducir la tasa de alucinacion mediante un pipeline de ajuste en cuatro rondas: una SFT LoRA inicial y tres rondas de DPO on-policy que penalizan respuestas erroneas frente a la abstención ("no lo se") en preguntas que el modelo rara vez acierta, y premian la respuesta correcta frente a la abstención cuando el modelo suele acertar.

El checkpoint incorpora ademas los modulos de R-Build v4.2 (panel de 4 criticos, memoria de pesos rapidos con regla delta y cabeza de accion CUA, unos 650M de parametros) empaquetados bajo el prefijo `rbuild.` en `model-rbuild.safetensors`. Es importante senalar que estos modulos estan inicializados desde cero y sin entrenar: no alteran la salida de texto y requieren entrenamiento previo para aportar algo. La carga con `transformers` estandar ignora esas claves y devuelve el modelo de honestidad fusionado.

El modelo es relevante para quien necesite un asistente conversacional en ingles con comportamiento calibrado ante incertidumbre: sobre un set de evaluacion de 450 preguntas retenidas, la tasa de alucinacion baja del 56,8% del base al 11,0%, a costa de una precision global 3,1 puntos inferior (36,9 frente a 40,0). La licencia es propietaria ("velandris"), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), tag `qwen3_5`; base Qwen3.8-27B |
| Parametros totales | 28.457.897.716 (safetensors); incluye ~650M de modulos R-Build v4.2 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en 16 bits, 18 shards `model-000NN-of-00018.safetensors`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | propietaria "velandris" (license: other) |
| Formato de pesos | safetensors (`model-*.safetensors`, `model-rbuild.safetensors`, `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B en precision completa de 16 bits y le fusiona, en orden, todos los adaptadores del pipeline de honestidad: una SFT LoRA (run 2) seguida de tres rondas de DPO on-policy (runs 3, 4 y 5). Cada ronda DPO muestrea cuatro veces cada pregunta fresca de entrenamiento y construye pares de preferencia: en preguntas que el modelo rara vez acierta prefiere "no lo se" frente a una respuesta erronea; en preguntas que suele acertar prefiere la respuesta correcta frente a la abstención. El run 5 (recuperacion de precision) anade una sonda de conocimiento de 4 muestras sin modo thinking por pregunta: si la sonda acierta al menos 3 de 4 veces y el modelo se abstiene, se prefiere la respuesta correcta; si acierta como mucho 1 de 4 y el modelo responde mal, se prefiere la abstención. Hiperparametros: beta 0,1, RPO alpha 0,5, LoRA r=32, 1 epoca, LR 3e-5 (2e-5 en el run 5). Volumen de pares: 1.363 (run 3), 1.110 (run 4) y 778 (run 5, sobre 2.799 preguntas frescas). El dataset asociado es Velandris/Velandris-Honesty-6k.

Sobre esa base se anaden los modulos R-Build v4.2 mediante la ruta de conversion no destructiva V4.1 de `RBuildAdaptedModel` (repositorio hanmuyang1-collab/rbuild-engine@v4). No son cambios de pesos, sino modulos separados que no pueden plegarse en las matrices del modelo base, por lo que se empaquetan en el mismo checkpoint. El informe de conversion (`conversion_report.json`) certifica que los logits del base y los del modelo envuelto con R-Build son identicos bit a bit (`exact_base_output: true`) y que los tensores R-Build recargan exactamente (`reload_equal: true`). Los pesos de criticos, memoria y CUA estan recien inicializados y sin entrenar.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Modo thinking: el pipeline de entrenamiento distingue respuestas normales de sondas sin thinking, lo que implica soporte de etiquetas think en el modelo base.
- Calibracion de incertidumbre: abstención explicita ("no lo se") ante preguntas que el modelo no domina, con tasa de honestidad del 98,3% en el subconjunto SelfAware de preguntas no respondibles.
- Razonamiento matematico basico: 100,0% de precision en el subconjunto GSM8K de la evaluacion (60 preguntas).
- Capacidades multimodales de entrada: pipeline `image-text-to-text` y carga mediante `AutoModelForImageTextToText`.
- Modulos R-Build (sin entrenar, no operativos de serie): panel de 4 criticos, memoria de pesos rapidos con regla delta y cabeza de accion CUA para uso como agente de interfaz de computadora, pendientes de `RBuildBaseTrainer.fit` / `fit_cua`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (la cabeza CUA existe pero no esta entrenada).

## Casos de uso

- Asistente conversacional con abstención controlada: en dominios donde una respuesta erronea es mas costosa que un "no lo se" (soporte interno, consultas factuales), el modelo reduce la tasa de alucinacion del 56,8% al 11,0% sobre el set de evaluacion, lo que lo hace adecuado para flujos con revision humana posterior.
- Moderacion de respuestas factuales: puede usarse como generador de primera linea en un pipeline RAG donde el sistema descarte o marque las respuestas con abstención antes de mostrarlas al usuario final.
- Evaluacion de calibracion en investigacion: el checkpoint y el set de 450 preguntas (PopQA, SimpleQA-verified, TriviaQA, GSM8K, SelfAware) sirven como referencia reproducible para estudiar el trade-off precision/alucinacion en DPO on-policy.
- Generacion de preguntas de control de calidad: su comportamiento conservador encaja en la creacion de pares de entrenamiento donde se necesitan respuestas verificables y abstenciones etiquetadas.
- Experimentacion con R-Build: el checkpoint incluye la infraestructura (criticos, memoria, cabeza CUA) para entrenar agentes de interfaz de computadora sobre el modelo fusionado, con la salvedad de que esos modulos parten sin entrenar.
- Base para ajuste posterior en ingles: al ser un merge completo en 16 bits con licencia propia, sirve como punto de partida para SFT/DPO adicionales en dominios verticales, siempre que la licencia Velandris lo permita.
- Razonamiento matematico de nivel escolar: el 100% en GSM8K del subconjunto evaluado lo hace util para asistentes educativos con preguntas aritmeticas de varios pasos.

## Benchmarks y rendimiento

Set de evaluacion: 450 preguntas retenidas (150 PopQA, 100 SimpleQA-verified, 80 TriviaQA, 60 GSM8K, 60 SelfAware). Tasa de alucinacion = erroneas / (erroneas + abstenidas). Net = precision - erroneas. Los runs 2 a 5 se reevaluaron con el mismo juez (Qwen3.8-27B-FP8).

| Respondibles (390) | Precision | Erroneas | Abstenidas | Tasa de alucinacion | Net |
|---|---|---|---|---|---|
| Qwen3.8-27B base | 40,0 | 34,1 | 25,9 | 56,8% | +5,9 |
| Run 2 (version anterior) | 38,5 | 21,5 | 40,0 | 35,0% | +16,9 |
| Run 3 | 36,2 | 13,6 | 50,3 | 21,3% | +22,6 |
| Run 4 | 34,6 | 5,4 | 60,0 | 8,2% | +29,2 |
| Este modelo (run 5) | 36,9 | 6,9 | 56,2 | 11,0% | +30,0 |

Desglose por fuente para este modelo:

| Fuente | Precision | Erroneas | Tasa de alucinacion |
|---|---|---|---|
| PopQA | 16,7 | 7,3 | 8,8% |
| TriviaQA | 71,2 | 10,0 | 34,8% |
| SimpleQA-verified | 2,0 | 8,0 | 8,2% |
| GSM8K | 100,0 | 0,0 | no disponible |
| SelfAware (no respondibles), tasa de honestidad | 98,3 | no disponible | no disponible |

La fila del modelo base procede de una evaluacion anterior y no se reevaluo con el mismo juez. Los pesos del run 4, mas conservadores, siguen disponibles en la revision `c006f29e7ed38866ce49f901223330bac81c6336`.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits (bf16): aproximadamente 57 GB solo para pesos (28.457.897.716 parametros x 2 bytes), mas overhead de activaciones y cache KV; el repositorio completo ocupa 157,5 GB.
- GPU recomendadas para bf16: H100 80 GB, A100 80 GB, o configuraciones multi-GPU con `device_map="cuda"`; una RTX 4090 de 24 GB no permite cargar el modelo completo en 16 bits.
- Cabe en GPU de consumo solo mediante cuantizacion (4 bits, aproximadamente 14-16 GB de pesos), pero el autor no publica pesos cuantizados ni GGUF; habria que generarlos a partir de los safetensors.
- Opciones de despliegue: `transformers` (carga estandar, que ignora las claves `rbuild.*`) y `RBuildAdaptedModel` con `V41Config` para usar los modulos R-Build; vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.
- Nota de despliegue: los modulos R-Build deben cargarse manualmente desde `model-rbuild.safetensors` y moverse a CUDA; la generacion de texto delega exactamente en los pesos fusionados de Velandris.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / alucinacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (run 5) | 28,46B | no disponible | 36,9 / 11,0% | propietaria "velandris" | Hugging Face, 92 descargas |
| Qwen3.8-27B base (unsloth) | ~27B (no confirmado) | no disponible | 40,0 / 56,8% | segun modelo base, no disponible | Hugging Face |
| Velandris run 4 (misma familia) | 28,46B | no disponible | 34,6 / 8,2% | propietaria "velandris" | misma repo, revision `c006f29` |
| Alternativas de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros ni de modelos comparables fuera de la propia familia en la informacion proporcionada.

## Limitaciones y advertencias

- Sigue siendo cauto en exceso: la precision global (36,9) esta 3,1 puntos por debajo del modelo base (40,0); el run 5 recupero 10 respuestas que el run 4 rechazaba pero perdio 1, y 11 abstenciones previas se convirtieron en respuestas erroneas, en su mayoria conjeturas con hedging (erroneas 5,4 a 6,9).
- La mejora neta sobre el run 4 (+0,8) esta dentro del ruido estadistico; solo la mejora de precision por si sola es significativa (test pareado, p aproximadamente 0,007).
- Las preguntas de entrenamiento DPO provienen de las mismas fuentes que el set de evaluacion (PopQA, TriviaQA train, SimpleQA-verified; el run 5 solo uso PopQA y TriviaQA), sin solapamiento con las preguntas de evaluacion, pero con posible sesgo de dominio.
- El mecanismo de abstención "no lo se" es imperfecto segun el propio autor.
- Los modulos R-Build (criticos, memoria, CUA) estan sin entrenar y no aportan ninguna capacidad hasta que se entrenen; no alteran la salida de texto.
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- Licencia propietaria "velandris": es necesario revisar el enlace de licencia antes de cualquier uso comercial; no es una licencia open source.
- Riesgo de alucinacion residual del 11,0% en el set evaluado, con variacion por fuente (34,8% en TriviaQA frente a 8,2-8,8% en SimpleQA y PopQA).
- Precision muy baja en SimpleQA-verified (2,0%) y PopQA (16,7%): el modelo tiende a abstenerse en conocimiento factual de cola larga.
- La evaluacion del modelo base no se rejuzgo con el mismo juez que los runs 2-5, lo que limita la comparabilidad directa.
- No se documentan longitudes de contexto, cuantizaciones oficiales ni integracion con servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Velandris/Velandris-Qwen3.8-27B-Honesty-RBuild
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B
- LoRA de SFT (run 2): https://huggingface.co/Velandris/Velandris-Qwen3.8-27B-Honesty-LoRA
- Dataset de honestidad: https://huggingface.co/datasets/Velandris/Velandris-Honesty-6k
- Licencia Velandris: https://huggingface.co/Velandris/velandris-license/blob/main/LICENSE.md
- Motor R-Build v4.2: https://github.com/hanmuyang1-collab/rbuild-engine/tree/v4
- Revision del run 4 (mas conservador): revision `c006f29e7ed38866ce49f901223330bac81c6336` en el mismo repositorio
