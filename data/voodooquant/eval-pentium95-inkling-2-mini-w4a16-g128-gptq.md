# voodooquant/Eval-Pentium95-Inkling-2-Mini-W4A16-g128-gptq

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Thinking Machines Lab. Esta ficha concreta, publicada por el usuario voodooquant bajo el identificador `voodooquant/Eval-Pentium95-Inkling-2-Mini-W4A16-g128-gptq`, es una copia de evaluacion que fija los pesos de la version cuantizada GPTQ publicada por el usuario Pentium95. No se trata de un modelo nuevo, sino de un checkpoint congelado para reproducir experimentos de comparacion (registro PTQR).

El modelo base tiene 26.770.847.232 parametros totales (aproximadamente 26,8 mil millones) y se distribuye en 25 ficheros safetensors que suman 17,2 GB en el repositorio. La cuantizacion es GPTQ asimetrica W4A16 con tamano de grupo 128, aplicada a los expertos enrutados y empaquetada con el formato AWQ. La arquitectura `inkling2_loop` sugiere un transformer con componentes de tipo mixture-of-experts, aunque la model card no detalla la estructura interna.

La relevancia de esta publicacion es de caracter experimental: sirve como referencia reproducible para comparar tecnicas de cuantizacion (PTQR) sobre un modelo multimodal de ~27B. La licencia es Apache 2.0 y se mantienen los nombres de fichero y contenidos del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (transformer multimodal, presumiblemente con expertos enrutados; no detallado en la model card) |
| Parametros totales | 26.770.847.232 (~26,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ asimetrica W4A16, grupo 128, empaquetado AWQ en expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (25 shards) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. El tag `inkling2_loop` y la referencia a "expertos enrutados" (routed experts) indican una arquitectura de mezcla de expertos (MoE) con enrutamiento condicional, aunque no se especifican el numero de expertos, los parametros activos por token ni el mecanismo de atencion. El modelo es multimodal, con pipeline image-text-to-text, por lo que integra un codificador visual junto al decodificador de lenguaje.

Respecto al entrenamiento, la informacion disponible es nula: no se indican el volumen de tokens, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Esta ficha es una copia de evaluacion que preserva los pesos del checkpoint original publicado por Pentium95, que a su vez deriva del modelo de Thinking Machines Lab. La unica innovacion tecnica documentada es la propia cuantizacion GPTQ W4A16 con grupo 128 y empaquetado AWQ aplicada a los expertos enrutados.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (tag `conversational`).
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de comprension visual.
- Inferencia sobre pesos cuantizados a 4 bits con activaciones en 16 bits (W4A16), lo que reduce el requisito de memoria frente al modelo en precision completa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: vision confirmada por el pipeline; thinking y audio no disponibles.

## Casos de uso

- Evaluacion comparativa de cuantizacion: el proposito declarado del repositorio es fijar los pesos para el registro de experimentos PTQR, de modo que investigadores pueden reproducir exactamente las mismas condiciones al comparar tecnicas de cuantizacion sobre un modelo multimodal de ~27B.
- Descripcion de imagenes en produccion: al ser image-text-to-text, puede integrarse en pipelines que reciben una imagen y generan una descripcion textual o responden preguntas sobre ella, con un coste de memoria reducido gracias a la cuantizacion W4A16.
- Asistentes conversacionales multimodales: el tag `conversational` permite usar el modelo en dialogos multi-turno donde el usuario adjunta imagenes, por ejemplo en soporte tecnico con capturas de pantalla.
- Prototipado en hardware limitado: con 17,2 GB de pesos cuantizados, es viable desplegarlo en GPUs de consumo de gama alta (24 GB) para pruebas de concepto, algo inviable con el modelo en precision completa.
- Investigacion sobre robustez de cuantizacion: permite medir la degradacion de calidad al pasar de 16 bits a W4A16 en tareas de vision-lenguaje, comparando contra el checkpoint original sin cuantizar.
- Base para fine-tuning ligero: al estar en safetensors y bajo Apache 2.0, puede servir de punto de partida para adaptaciones con LoRA/QLoRA en dominios verticales, aunque la cuantizacion GPTQ complica el entrenamiento directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados ocupan 17,2 GB en disco; en VRAM se necesita aproximadamente esa cifra mas el overhead de activaciones y cache KV, estimado en 2-6 GB adicionales segun longitud de contexto y batch.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para produccion con contexto largo y batches grandes; RTX 4090 (24 GB) o RTX A6000 (48 GB) para uso individual.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con contexto moderado y batch pequeno; en GPUs de 16 GB probablemente no sin cuantizacion adicional del cache KV.
- Opciones de despliegue: el formato GPTQ con empaquetado AWQ es compatible con motores como vLLM, AutoGPTQ y GPTQModel; llama.cpp/Ollama requeririan conversion a GGUF, no incluida en el repositorio. TGI no soporta GPTQ de forma nativa en todas las versiones.
- Latencia y throughput estimados: no disponibles; dependen del motor, la GPU y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (esta ficha, W4A16 GPTQ) | ~26,8B | no disponible | Apache 2.0 | Si (image-text-to-text) | Hugging Face |
| Inkling-2-Mini (original, Thinking Machines Lab) | ~26,8B | no disponible | Apache 2.0 | Si | Hugging Face |
| Alternativas de ~27B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Es una copia de evaluacion, no una publicacion oficial: el autor (voodooquant) no es el desarrollador original y el repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.
- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad; no hay base para afirmar nada sobre sesgos conocidos.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; no cuantificado en la informacion disponible.
- Limitaciones de contexto e idioma: no documentadas; se desconoce la ventana de contexto y los idiomas soportados.
- La cuantizacion W4A16 puede degradar la calidad respecto al modelo en 16 bits, especialmente en tareas de razonamiento y vision; no se aportan metricas de esa degradacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se aplica ademas la politica de uso aceptable del modelo original de Thinking Machines Lab, que puede imponer condiciones adicionales.
- El formato GPTQ con empaquetado AWQ limita la portabilidad a motores de inferencia especificos; no hay version GGUF en el repositorio.
- Al ser un checkpoint congelado para experimentos, no se garantiza su mantenimiento ni actualizaciones.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/voodooquant/Eval-Pentium95-Inkling-2-Mini-W4A16-g128-gptq
- Modelo base (version de Pentium95): https://huggingface.co/Pentium95/Inkling-2-Mini-W4A16-g128-gptq
- Model card del publicador: https://huggingface.co/Pentium95/Inkling-2-Mini-W4A16-g128-gptq/blob/080d6da31ad3368370e6e87daca9523910fea9a6/README.md
- Ficheros originales (commit 080d6da31a): https://huggingface.co/Pentium95/Inkling-2-Mini-W4A16-g128-gptq/tree/080d6da31ad3368370e6e87daca9523910fea9a6
- Registro de experimentos PTQR: https://github.com/curvedinf/ptqr/tree/main/experiments
- Modelo original (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
