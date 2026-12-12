# shiqianyan/WebNovel-JEV-35B

## Resumen

WebNovel-JEV-35B es un modelo de evaluacion y decision para la continuacion de novelas web chinas (网文), desarrollado por el usuario shiqianyan. No es un modelo generativo de proposito general: esta especializado en juzgar la calidad de borradores de continuacion literaria mediante una unica pasada de inferencia (arquitectura de decision "System-1"). Se construye sobre el modelo base Qwen/Qwen3.5-35B-A3B, un transformer MoE con mezcla de atencion lineal de 35B parametros totales y 3B activos, y sobre autotrust/JEV-35B.

El modelo resuelve tres tareas concretas: la clasificacion en tres niveles de un borrador (pass / revise / reject), la deteccion de borradores degenerados o de relleno (puerta de seguridad `noul`) y la puntuacion de 12 dimensiones literarias en escala 0-5, ademas del ranking por pares de continuaciones candidatas. Su relevancia actual radica en que ofrece un evaluador automatico calibrado para un dominio muy especifico (ficcion serial china) donde los modelos generalistas rinden mal por falta de criterio literario y de conocimiento del genero.

La version publicada es el maestro BF16 independiente y fusionado (unos 67 GB en 14 fragmentos), listo para servir con vLLM sin necesidad de `--enable-lora`. El autor publica ademas versiones cuantizadas NVFP4 (unos 25 GB) y GGUF Q4_K_M (unos 21,7 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal mixta (base Qwen3.5-35B-A3B) |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (maestro), NVFP4 nativo (~25 GB), GGUF Q4_K_M con imatrix (~21,7 GB) |
| Idiomas soportados | chino (principal), ingles (compatible en instrucciones mixtas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 14 fragmentos), GGUF, NVFP4 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-35B-A3B, un MoE con 35B parametros totales y 3B activos por token, que incorpora atencion lineal mixta. Sobre esa base se aplico un entrenamiento en dos etapas (Stage 1 y Stage 2) con supervision "state-grounded": cada muestra combina un extracto de contexto previo, un resumen de estado de personajes y trama, y el borrador a evaluar. La supervision cubre de forma conjunta la decision de tres niveles, la deteccion de degeneracion, las 12 puntuaciones literarias y las comparaciones por pares. Para evitar atajos, se introducen opciones en orden aleatorio, dropout de estado y muestras negativas degeneradas con longitud emparejada.

Tras el entrenamiento se aplica una "Spectral Weight Surgery" que desacopla el subespacio de la puerta de seguridad y la calibracion de las capas sobreajustadas, mejorando el error de las 12 dimensiones, la calibracion (ECE) y el ranking por pares. Despues se realiza un QAT de doble precision (BF16 + STE de 4 bits por bloques de 32) sobre el backbone original sin fusionar, cubriendo 250 capas lineales objetivo y todos los expertos MoE de las 40 capas, con destilacion soft de doble profesor. Finalmente se congelan los LoRA y se recalibra la cabeza de decision de 264 ranuras con borrado ortogonal L1 y validacion cruzada de 5 pliegues. La fusion final aplica W0 + 2BA en FP32 sobre 250 modulos LoRA y sustituye 264 filas de `lm_head`.

## Capacidades

- Decision de tres niveles sobre un borrador de continuacion: pass, revise o reject.
- Puerta de seguridad `noul` para detectar borradores degenerados, repetitivos o de relleno.
- Puntuacion continua en 12 dimensiones literarias (0-5): consistencia de personajes, carisma, distincion de dialogos, coherencia argumental, consistencia de ambientacion, ritmo, gancho de suspense, recompensa emocional, densidad informativa, detalle visual, naturalidad del lenguaje y adecuacion al genero.
- Ranking por pares de continuaciones candidatas (pairwise ranking).
- Seleccion multiple de 2 a 256 opciones mediante el endpoint `/v1/decide`.
- Decision en una sola pasada de inferencia (System-1), sin generacion de texto largo.
- Soporte de instrucciones en chino e ingles mixto.
- No soporta tool calling, agentes multi-paso ni vision.

## Casos de uso

- Filtrado automatico en plataformas de ficcion serial: integrar el endpoint `/v1/decide` en el pipeline de publicacion para clasificar cada borrador generado o enviado por autores como pass, revise o reject antes de la revision humana.
- Deteccion de relleno y degeneracion: usar la puerta `noul` para bloquear capitulos con repeticion, incoherencia o texto de relleno, reduciendo el coste de moderacion manual en catalogos grandes.
- Puntuacion editorial asistida: emplear las 12 dimensiones para generar informes cuantitativos de calidad que guien a editores sobre que aspectos concretos revisar en cada capitulo.
- Seleccion entre multiples continuaciones generadas: cuando un sistema de generacion produce varias propuestas, el ranking por pares elige la mejor antes de mostrarla al usuario.
- Control de calidad en pipelines de datos sinteticos: filtrar continuaciones generadas por otros modelos para entrenar o aumentar datasets de ficcion con solo muestras de alta calidad.
- Investigacion en evaluacion literaria: usar el modelo como juez de referencia en estudios sobre calidad de texto creativo en chino, con calibracion medida (ECE) y protocolo de evaluacion reproducible.
- Moderacion de contenido en comunidades de escritura: clasificar envios de forma automatica y derivar solo los casos dudosos a revision humana.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto ciego de 22 libros no vistos en entrenamiento: 116 muestras individuales (100 continuaciones humanas normales y 16 borradores degenerados) y 21 pares de comparacion.

| Version | Macro-F1 decision | ECE decision | Consistencia de orden | Recall degenerados | Falsos rechazos de normales | MAE 12 dim. | Pearson r 12 dim. | Precision ranking por pares |
|---|---|---|---|---|---|---|---|---|
| Stage 1 baseline (`stage1-best`) | 0,6838 | 0,0871 | 0,9310 | 16/16 | 0/100 | 0,5192 | 0,6132 | 12/21 (57,1%) |
| Stage 2 Pre-QAT (`surgery_best`) | 0,6860 | 0,0441 | 0,9224 | 16/16 | 0/100 | no disponible | no disponible | no disponible |

La model card indica que las metricas de las versiones finales fusionadas y cuantizadas se rellenaran cuando concluya el pipeline de publicacion; en la informacion disponible no constan.

## Requisitos de hardware

- VRAM para BF16: aproximadamente 67 GB de pesos, por lo que se recomienda una GPU de 80 GB o mas (H100, A100 80 GB, RTX PRO 6000 Blackwell de 96 GB).
- NVFP4: unos 25 GB, apto para GPUs con 32 GB o mas; el autor lo recomienda para produccion con vLLM.
- GGUF Q4_K_M: unos 21,7 GB, viable en GPUs de consumo de 24 GB (RTX 3090, 4090) y en CPU con llama.cpp.
- Despliegue: vLLM con los scripts incluidos `serve_decide.py` y `serve.sh` (sin `--enable-lora`); llama.cpp para la version GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entorno de validacion citado: Google Colab G4 con RTX PRO 6000 Blackwell 96 GB, Python 3.13, PyTorch y vLLM.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables de evaluacion literaria en chino en la informacion proporcionada. Como referencia estructural, el modelo comparte base con Qwen3.5-35B-A3B (35B totales, 3B activos, licencia Apache 2.0), pero no se han publicado comparaciones directas con otros jueces o reward models en la model card.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| WebNovel-JEV-35B | 35B (3B activos) | no disponible | Evaluacion de ficcion serial china | Apache 2.0 |
| Qwen3.5-35B-A3B (base) | 35B (3B activos) | no disponible | Generacion general | Apache 2.0 |
| Alternativas de evaluacion literaria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de decision, no de generacion: no debe usarse para chat general, preguntas abiertas, generacion de codigo ni redaccion de informes largos.
- Dominio restringido a ficcion serial china; el rendimiento fuera de ese genero o en otros idiomas no esta validado.
- Riesgo de alucinacion en las puntuaciones si el contexto de estado (personajes y trama) es incompleto o incorrecto.
- Sesgos potenciales derivados del corpus de entrenamiento de novelas web chinas, no documentados en la model card.
- La calibracion (ECE) y las metricas finales de las versiones fusionadas y cuantizadas aun no estan publicadas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar la licencia del modelo base Qwen3.5-35B-A3B.
- El endpoint `/v1/decide` es un servidor propio del autor, no una API estandar de OpenAI; requiere los scripts incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiqianyan/WebNovel-JEV-35B
- Version NVFP4: https://huggingface.co/shiqianyan/WebNovel-JEV-35B-NVFP4
- Version GGUF Q4_K_M: https://huggingface.co/shiqianyan/WebNovel-JEV-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Modelo base secundario: https://huggingface.co/autotrust/JEV-35B
