# shafire/ZBA-1.7B-GGUF

## Resumen

ZBA-1.7B-GGUF es un ajuste fino de Qwen/Qwen3-1.7B publicado por Shafaet Brady Hussain (TalkToAI Research) el 16 de diciembre de 2026, distribuido unicamente en formato GGUF (cuantizacion Q4_K_M) para inferencia local con llama.cpp. El modelo implementa la llamada "Zero Boundary Algebra" (ZBA): un conjunto de reglas sinteticas y deterministas para aplicar operaciones de mirror y reset sobre estados etiquetados y para predecir etiquetas de routing (STOP, RESET, LOCAL, SYNC) a partir de campos de contexto estructurados.

Se trata, por tanto, de un modelo de investigacion muy especializado: no es un modelo de proposito general, sino una adaptacion que obedece formatos concretos de prompt para ejecutar un algebra de estados de frontera y un enrutado experimental. El autor reporta 120/120 aciertos exactos en prompts de estado y 158/160 en prompts de routing con el formato original, aunque el rendimiento cae a 88/120 y 75/160 cuando se reformula la redaccion, lo que evidencia una fuerte sensibilidad al formato.

Es relevante ahora porque muestra hasta que punto un ajuste LoRA pequeno (8,7 millones de parametros entrenables) sobre un modelo base de 1.7B puede especializarse en una tarea logica cerrada, y porque ofrece un artefacto unico de ~1.1 GB con tokenizer y plantilla de chat integrados, ejecutable en hardware de consumo. Su uso en produccion fuera del dominio ZBA no esta respaldado por evaluaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only heredado de Qwen3-1.7B con ajuste LoRA (rank 16) en proyecciones query, value, salida de atencion y down de MLP en 28 capas |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no especificado en la model card; el autor recomienda arrancar con 2.048 tokens |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano de repo 1,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7B parametros. El ajuste se realizo con LoRA de rango 16 sobre cuatro tipos de proyeccion (query, value, atencion de salida y down de MLP) en las 28 capas, lo que supone 8.716.288 parametros entrenables. El entrenamiento consistio en tres pasadas supervisadas sobre 4.032 ejemplos generados sinteticamente, con 244 prompts de desarrollo separados, en una Tesla T4 de Kaggle. Se entrenó con las etiquetas objetivo originales, motivado por un estudio previo ("SpectraMind Q recursive study", Zenodo 25304887) sobre la conveniencia de conservar todas las respuestas validas.

La especializacion cubre dos tareas: operaciones mirror y reset sobre estados ZBA (mirror intercambia positivo y negativo y deja neutral intacto; reset fija frontera neutral, preserva la profundidad y marca la evidencia como comprobada salvo si fue rechazada, aplicandose las operaciones de izquierda a derecha) y prediccion de etiquetas de routing a partir de campos (evidence, depth, limit, minimum, mode), donde la evidencia rechazada tiene prioridad y produce STOP, alcanzar el limite o no llegar al minimo produce RESET, y los casos elegibles dan LOCAL en offline y SYNC en online. El autor describe la regla de routing como una extension experimental.

## Capacidades

- Generacion de texto en ingles para tareas de algebra de estados ZBA (mirror y reset) y prediccion de etiquetas de routing.
- Seguimiento estricto de formato de salida ("Return only polarity phase depth evidence", "Return only STOP, RESET, LOCAL or SYNC").
- Ejecucion de operaciones encadenadas de izquierda a derecha sobre estados etiquetados.
- Clasificacion de casos de routing segun evidencia, profundidad, limite, minimo y modo (offline/online).
- Inferencia 100% local con llama.cpp y clientes compatibles con plantilla de chat Qwen3, sin conexion de red ni adaptadores externos.
- Plantilla de chat de respuesta directa incluida en el propio archivo GGUF; no se recomienda anadir mensaje de sistema.
- Capacidades multilingues: no disponibles (el modelo esta declarado solo para ingles).
- Tool calling y function calling: no disponible.
- Vision, audio, modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de investigacion sobre especializacion extrema: reproducir los experimentos de la ficha (120 prompts de estado, 160 de routing) con temperatura 0 y limite de 24 tokens para verificar que un LoRA de ~8,7M de parametros puede interiorizar reglas deterministas.
- Prototipado de rutado simbolico en local: usar el modelo como componente de un experimento de enrutado offline/online en el que los campos de contexto los suministra un sistema externo, sin que el modelo inspeccione dispositivos reales.
- Validacion de plantillas de chat: comprobar que el archivo GGUF funciona en clientes Qwen3 con llama.cpp en backends de CPU y GPU, y medir la caida de exactitud al reformular las instrucciones (88/120 y 75/160 reportados).
- Ensenanza y divulgacion de tecnicas LoRA: servir como caso practico reproducible de loRA rank 16 sobre cuatro proyecciones en 28 capas, con ejemplos de prompt y reglas documentadas.
- Desarrollo de software sobre llama.cpp: usar el ejemplo como banco de pruebas para verificar integracion de GGUF con plantilla embebida, limites de salida y plantillas de respuesta directa.
- Distribucion por BitTorrent y verificacion de integridad: replicar la descarga y comprobacion SHA-256 mediante el archivo SHA256SUMS y los torrents publicados, util en entornos sin acceso directo a Hugging Face.
- Evaluacion de robustez de prompts: medir la sensibilidad al fraseo usando los materiales de evaluacion publicados (ZBA-evaluation.zip, 824 prompts con repeticiones de 280 casos).

## Benchmarks y rendimiento

Los unicos datos publicados son evaluaciones internas sinteticas del autor. No hay MMLU, HumanEval ni GSM8K.

| Metrica (Q4_K_M) | Formato original | Formulacion reformulada | Control con Qwen3-1.7B base |
|---|---:|---:|---:|
| Prompts de estado | 120/120 | 88/120 | 13/120 |
| Prompts de routing | 158/160 | 75/160 | 82/160 |
| Prompts de estado (modelo ajustado, control) | 89/120 | no disponible | no disponible |
| Prompts de routing (modelo ajustado, control) | 141/160 | no disponible | no disponible |
| Pares elegibles con ambos modos correctos | 13/13 | 0/13 | no disponible |
| Recall de STOP (52 casos con evidencia rechazada) | 50/52 | 0/52 | no disponible |
| Respuestas validas a preguntas abiertas | 37/40 | no disponible | no disponible |
| Fracciones generadas | 26/60 | no disponible | no disponible |

Nota metodologica: los 824 prompts incluyen repeticiones de frases de 280 casos, por lo que las cifras estan correlacionadas. En el control se proporcionaron instrucciones completas y se restringio la gramatica de salida. El autor advierte que estas puntuaciones miden rendimiento en esos formatos y reglas, y que no se ha establecido ninguna ventaja en razonamiento general, seguridad o "quantum advantage".

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 1107,4 MB; el autor advierte que la memoria en tiempo de ejecucion supera el tamano del archivo. Con 2.048 tokens de contexto el consumo adicional es pequeno, por lo que cabe comodamente en GPUs con 4 GB o mas.
- GPU recomendadas: el autor no publica recomendaciones de GPU. Por tamano, cabe en cualquier GPU de consumo moderna (RTX 3060, 4060, 4070, 4080, 4090) y en GPUs de datacenter (A100, H100) sin problemas, aunque estas ultimas estan sobredimensionadas para 1,7B.
- GPU de consumo: si, cabe en GPUs consumer con 4 GB o mas; tambien se verifico en backends de CPU y GPU en un PC Windows, segun el autor.
- Movil: "Mobile" es solo una etiqueta de objetivo de tamano; el autor indica que la RAM del telefono, la latencia, el consumo energetico y la compatibilidad con apps no se han medido.
- Opciones de despliegue: llama.cpp y cualquier cliente compatible con plantilla Qwen3 (el autor recomienda un cliente actual); no hay versiones para vLLM, TGI u Ollama publicadas en esta ficha.
- Parametros de ejecucion sugeridos: contexto inicial de 2.048 tokens, temperatura 0, conversacion nueva, plantilla embebida sin mensaje de sistema, limite de salida de 24 tokens en los ejemplos de evaluacion.
- Latencia y throughput: no disponibles (no publicados).
- Verificacion: archivo SHA256SUMS y torrents con trackers Academic Torrents, OpenTrackr y Demonii, con web seed de Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento/lanzamiento |
|---|---|---|---|---|---|
| ZBA-1.7B-GGUF | 1,7B | no especificado (recomendado 2.048) | GGUF Q4_K_M | Apache 2.0 | 120/120 estado, 158/160 routing (formato original) |
| Qwen/Qwen3-1.7B (base) | 1,7B | contexto de Qwen3 (consulta en su ficha) | safetensors y GGUF | Apache 2.0 | En control: 13/120 estado, 82/160 routing |
| ZBA-Mobile-0.6B-GGUF | ~0,6B | no disponible | GGUF | no disponible en esta ficha | Modelo hermano citado por el autor |
| Otros fine-tunes GGUF de Qwen3-1.7B | 1,7B | variable | GGUF | variable | no disponible |

La unica comparacion cuantitativa publicada por el autor es frente a Qwen3-1.7B base en el control con instrucciones completas y gramatica restringida. No hay comparaciones con otros modelos de proposito general ni con los benchmarks habituales.

## Limitaciones y advertencias

- Alto riesgo de alucinacion fuera de los formatos ZBA: el modelo solo lee los campos que se le suministran y no puede inspeccionar dispositivos, ejecutar sincronizaciones, aplicar control de acceso ni certificar decisiones.
- Sensibilidad extrema al fraseo: al reformular los prompts, la exactitud cae de 120/120 a 88/120 en estado y de 158/160 a 75/160 en routing; el recall de STOP cae de 50/52 a 0/52.
- Dependencia del formato: los resultados dependen de mantener la plantilla de chat embebida, temperatura 0, conversacion nueva, ausencia de mensaje de sistema y un limite de 24 tokens de salida.
- Evaluacion interna: las cifras provienen de tareas sinteticas con 824 prompts que incluyen repeticiones de frases de 280 casos, por lo que estan correlacionadas y no son comparables con benchmarks estandar.
- Solo ingles: el campo language declara exclusivamente en.
- La regla de routing se describe explicitamente como extension experimental.
- No se ha establecido rendimiento en razonamiento general, seguridad ni "quantum advantage".
- No hay datos de latencia, throughput, consumo energetico ni compatibilidad con apps moviles.
- Licencia Apache 2.0: permite uso comercial, pero el propio autor circunscribe el modelo a investigacion y advierte de que los resultados no respaldan aplicaciones de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafire/ZBA-1.7B-GGUF
- Articulo de trabajo (PDF): https://huggingface.co/shafire/ZBA-1.7B-GGUF/resolve/main/zero-boundary-algebra-small-language-models.pdf
- Materiales de evaluacion (ZBA-evaluation.zip): https://huggingface.co/shafire/ZBA-1.7B-GGUF/resolve/main/ZBA-evaluation.zip
- Modelo hermano ZBA-Mobile-0.6B-GGUF: https://huggingface.co/shafire/ZBA-Mobile-0.6B-GGUF
- Descarga directa GGUF: https://huggingface.co/shafire/ZBA-1.7B-GGUF/resolve/main/ZBA-1.7B-Q4_K_M.gguf?download=true
- Comprobacion SHA-256: https://huggingface.co/shafire/ZBA-1.7B-GGUF/blob/main/SHA256SUMS
- Academic Torrents (Q4_K_M): https://academictorrents.com/details/932b9c3b4e4c9834fb48181ca9abcae4aa4f649e
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- TalkToAI Research: https://talktoai.org/research/
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
- Estudio SpectraMind Q (Zenodo): https://doi.org/10.5281/zenodo.25304887
