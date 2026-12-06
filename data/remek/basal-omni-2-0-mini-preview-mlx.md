# Remek/basal-omni-2.0-mini-preview-MLX

## Resumen

basal-omni-2.0-mini-preview-MLX es un port a MLX en cuantizacion de 8 bits del modelo Remek/basal-omni-2.0-mini-preview, un modelo de toma de decisiones tipadas ("typed decisions") construido sobre una base Gemma 4 E4B. Lo desarrolla el autor Remek (organizacion rkinas) y esta pensado para ejecutarse en Apple Silicon mediante el motor de inferencia propio del proyecto, `basal-serve --mode mlx`. El modelo resuelve tareas de clasificacion y eleccion entre opciones con umbrales de calibracion certificados, no generacion de texto libre al uso.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo de decision con 7.463.013.376 parametros y licencia Apache 2.0, que admite calibracion para automatizar decisiones con objetivos de error del 1 % y del 5 %. Por otro, y de forma critica, el propio autor marca este port como **experimental y no recomendado**: el modelo original lee el estado en dos direcciones (bidireccional) y el modo MLX del motor solo lo lee en una direccion (izquierda a derecha), lo que degrada la precision de forma medible.

El contexto de esta publicacion es una preview de noviembre de 2026, con solo 83 descargas y sin likes, orientada a evaluacion temprana. El modelo es solo texto: los codificadores de imagen y audio del modelo original no estan incluidos en esta carpeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4 E4B) con cabecera de decisiones tipadas |
| Parametros totales | 7.463.013.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | pl, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

El modelo se apoya en una base Gemma 4 E4B (aproximadamente 7,46 mil millones de parametros) sobre la que se anade una capa de decisiones tipadas. La innovacion central no esta en la arquitectura del transformer, sino en el paradigma de inferencia: el modelo original lee el estado de entrada en dos direcciones antes de responder, lo que le permite contrastar opciones y producir una decision calibrada. Esta lectura bidireccional es la que sostiene los umbrales de error certificados del modelo principal.

El port MLX, en cambio, solo puede leer en una direccion (izquierda a derecha) porque el modo MLX del motor basal aun no implementa la lectura bidireccional. Segun el autor, la perdida de rendimiento proviene de esa lectura unidireccional, no de la cuantizacion: el port en 8 bits coincide con la lectura unidireccional en bf16 en el 98,9 % de las decisiones sobre 4.280 casos de test. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Toma de decisiones tipadas: seleccion entre opciones con calibracion y umbrales de error certificados (1 % y 5 %).
- Clasificacion de documentos y textos en polaco e ingles.
- Calibracion especifica por port (`CALIBRATION.mlx.json`), ajustada sobre la lectura unidireccional.
- Automatizacion parcial: con la calibracion de este port, el 13,9 % de las decisiones se resuelven de forma automatica al objetivo de error del 1 % (sin errores observados) y el 51,0 % al objetivo del 5 % (4,53 % de error observado).
- Solo texto: sin vision ni audio en esta carpeta.
- Generacion de texto conversacional segun el pipeline declarado (`text-generation`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Triaje de tickets de soporte en polaco: el modelo puede clasificar y priorizar incidencias eligiendo entre categorias predefinidas, con la ventaja de que la calibracion permite fijar un objetivo de error del 5 % y automatizar la mitad de los casos sin revision humana.
- Moderacion de contenido en ingles y polaco: clasificacion binaria o multiclase de textos con umbral de error controlado, adecuada para prefiltrar antes de la revision manual.
- Enrutamiento de documentos en flujos administrativos: dado un documento en polaco, decidir a que departamento o cola corresponde, aprovechando el rendimiento de 0,953 en el conjunto PL-Real de documentos reales.
- Validacion de formularios y respuestas: comprobar si una respuesta cumple criterios definidos y emitir una decision tipada con calibracion, util en pipelines de calidad de datos.
- Clasificacion de intenciones en asistentes conversacionales: elegir entre un conjunto cerrado de intenciones en ingles y polaco, con la ventaja de que el modelo es pequeno (7,46 B) y cabe en un Mac de 24 GB.
- Evaluacion automatica de examenes y pruebas de conocimiento: el modelo muestra 0,758 en pruebas generales de conocimiento en polaco, lo que permite usarlo como clasificador de respuestas correctas o incorrectas en entornos controlados.
- Prototipado local en Apple Silicon: desarrolladores que quieran probar el paradigma de decisiones calibradas sin GPU NVIDIA, aceptando la perdida de precision documentada.

## Benchmarks y rendimiento

Resultados del port MLX medidos en Apple M4 Pro (24 GB) sobre 4.280 decisiones de test (cada 2.a de las 8.560 del test de cobertura del modelo principal):

| Lectura | Precision | Misma respuesta que dos vias (bf16) | Misma respuesta que una via (bf16) |
|---|---|---|---|
| Dos vias, motor basal, bf16 (repo principal) | 0,906 | – | 85,1 % |
| Una via, motor basal, bf16 | 0,810 | 85,1 % | – |
| Una via, MLX 8 bits (este port) | 0,810 | 85,0 % | 98,9 % |

Comparativa de benchmarks entre lectura bidireccional (repo principal) y unidireccional (lectura de este port), motor basal 2.8.0 en una NVIDIA H100:

| Benchmark | Dos vias (repo principal) | Una via (lectura de este port) | Misma respuesta top que dos vias |
|---|---|---|---|
| PL decisions (test held-out, 7.081 items) | 0,951 | 0,843 | 85,5 % |
| PL general (conocimiento, examenes, lectura; 3.079 items) | 0,767 | 0,758 | 84,5 % |
| PL-Real (300 documentos polacos reales) | 0,960 | 0,953 | 96,0 % |
| EN corpus test (1.479 items) | 0,692 | 0,669 | 83,3 % |
| EN external panel (10 tareas publicas de decision en ingles, 3.842 items) | 0,811 | 0,762 | 84,5 % |

## Requisitos de hardware

- VRAM estimada: los pesos del modelo original en bf16 ocupan aproximadamente 16 GB; el port MLX en 8 bits ocupa 8,6 GB en disco.
- GPU recomendadas: Apple Silicon (M-series). El autor verifico el port en un Apple M4 Pro con 24 GB de memoria unificada.
- Cabe en GPU de consumo: si, en Mac con al menos 16-24 GB de memoria unificada. No se documenta soporte para GPU NVIDIA en este port concreto (el modo `mlx` es exclusivo de Apple Silicon).
- Opciones de despliegue: `basal-serve --mode mlx` con el extra `mlx` del motor basal (mlx 0.32.4, mlx-lm 0.32.2, Python 3.11+). El modelo original se sirve con `basal-serve --mode eager --device mps` en Mac o `--mode fast`/`--mode eager` en NVIDIA.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-omni-2.0-mini-preview-MLX (este) | 7,46 B | no disponible | Decisiones tipadas, lectura unidireccional, MLX 8 bits | Apache 2.0 | Hugging Face, experimental |
| basal-omni-2.0-mini-preview (repo principal) | 7,46 B | no disponible | Decisiones tipadas, lectura bidireccional, bf16 | Apache 2.0 | Hugging Face, recomendado |
| basal-omni-2.0-mini-preview-GGUF | 7,46 B | no disponible | Decisiones tipadas, GGUF (lectura bidireccional pendiente de cambio upstream en llama.cpp) | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de clasificacion genericos en la informacion proporcionada.

## Limitaciones y advertencias

- **No recomendado por el propio autor**: el modelo se marca explicitamente como experimental y no recomendado para produccion.
- Perdida de precision por lectura unidireccional: la precision en decisiones PL cae de 0,951 a 0,843 y en el panel externo EN de 0,811 a 0,762.
- La calibracion `CALIBRATION.json` del modelo principal no es valida para este port; solo sirve `CALIBRATION.mlx.json`, ajustada sobre lectura unidireccional.
- La automatizacion con umbral de error es mucho menor que en el modelo original: 13,9 % al 1 % frente a 58,3 %, y 51,0 % al 5 % frente a 87,8 %.
- Solo texto: sin vision ni audio.
- Solo polaco e ingles; sin soporte multilingue adicional documentado.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero al ser un modelo de decision con opciones cerradas el riesgo se limita a elegir la opcion incorrecta.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental desaconseja su uso en produccion sin validacion propia.
- El soporte bidireccional en MLX y GGUF esta pendiente de versiones futuras del motor basal y de un cambio upstream en llama.cpp, sin fecha.

## Enlaces

- Hugging Face (este port): https://huggingface.co/Remek/basal-omni-2.0-mini-preview-MLX
- Modelo base: https://huggingface.co/Remek/basal-omni-2.0-mini-preview
- Version GGUF: https://huggingface.co/Remek/basal-omni-2.0-mini-preview-GGUF
- Repositorio del motor de inferencia: https://github.com/rkinas/basal
- Sitio web del proyecto: https://basal.si5.pl/
