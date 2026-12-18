# staccs/DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF es una cuantizacion GGUF del modelo base `pqhaz/DeepSeek-V4.1-Flash-1017-heretic`, una variante "abliterated" (sin mecanismos de rechazo) del supuesto DeepSeek-V4.1-Flash. Lo publica el usuario `staccs` como parte de un proyecto de empaquetado denominado "open bake", orientado a ejecutar un modelo MoE de gran tamano en hardware de escritorio con memoria unificada (concretamente un AMD Radeon 8060S, gfx1151, con 128 GB de memoria unificada y ROCm 7.2 en Windows).

El modelo se distribuye como un unico fichero GGUF de 103,43 GB (96,3 GiB) con cuantizacion propia llamada `lecore-vq11cal` (vector quantization), y requiere un motor de inferencia especifico (`ds4-server` de `staccs/ds4-winhip` o la rama TensorFold con HIP), no siendo compatible con llama.cpp estandar. Segun la model card, el checkpoint completo de 99,2 GB cabe en un pool HIP de 115,8 GB con las 40/40 capas residentes en GPU, con una velocidad medida de ~0,34 s/token en decodificacion y ~0,32 s/pos en prefill.

Es relevante ahora porque ejemplifica una tendencia de cuantizacion agresiva y motores especializados que permiten servir modelos de cientos de miles de millones de parametros en equipos de consumo de gama alta con memoria unificada, aunque con ventanas de contexto muy reducidas (512 posiciones en el servidor de referencia) y un ecosistema de ejecucion muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; 40 capas segun la model card |
| Parametros totales | 106.804.403.562 (metadatos del Hub); la model card indica 763B en el titulo, dato inconsistente con los metadatos |
| Parametros activos | no disponible |
| Longitud de contexto | 512 posiciones en el servidor de referencia; evaluacion realizada a 2k y 16k |
| Tipos de cuantizacion | lecore-vq11cal (lecore VQ, vector quantization) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero unico de 103,43 GB) |

## Arquitectura y entrenamiento

La model card describe el modelo como un MoE de DeepSeek (etiqueta `moe`, titulo "763B-parameter MoE") con 40 capas, pero no detalla el numero de expertos, la dimension oculta, el mecanismo de atencion ni la composicion del dataset de entrenamiento. El modelo base es `pqhaz/DeepSeek-V4.1-Flash-1017-heretic`, una variante "abliterated" (modificacion de pesos para eliminar comportamientos de rechazo) del modelo original; el autor indica que la ablacion la realizo pqhaz. No se especifica si hubo RLHF, DPO ni el numero de tokens de entrenamiento.

La innovacion tecnica principal de esta ficha es la cuantizacion `lecore-vq11cal` (vector quantization con calibracion), que comprime el checkpoint a 96,32 GiB de pesos. La evaluacion compara el modelo cuantizado contra el modelo fuente sin cuantizar como "teacher" en WikiText-2: perplexity 2,762 a 2k de contexto y 2,902 a 16k; KL media frente al fuente de 0,591 (2k) y 0,588 (16k); acuerdo top-1 del 80,9% (2k) y 79,0% (16k); masa residual en tokens reservados del tokenizer del orden de 1,5e-07 a 2,4e-07. La model card menciona tambien una build previa con esqueleto q4_K (PPL 2,78 a 2k, 0/15 rechazos) y una cuantizacion anterior `lecore-vq10sh12` con PPL 3,615. No se documentan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto en ingles con razonamiento basico; la model card cita comprobaciones como `12+31` -> "43" y "capital of France" -> "Paris".
- Modo thinking/reasoning configurable; la model card recomienda desactivarlo para uso con agentes.
- Compatibilidad con API OpenAI (`:8008`, modelo `local-ds41`) mediante el servidor `ds4-server`.
- Uso en multiples peticiones desde una sola carga del modelo.
- Capacidad multilingue: solo ingles declarado; no hay evidencia de soporte de otros idiomas.
- Tool calling y agentes: la model card menciona el uso con frameworks de agentes y advierte de bucles deterministas en turnos largos con decodificacion greedy, pero no documenta soporte formal de function calling.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Servicio local de generacion de texto en un equipo con memoria unificada de 128 GB (por ejemplo, un Strix Halo con Radeon 8060S): el checkpoint completo de 99,2 GB cabe en el pool HIP de 115,8 GB, permitiendo servir un MoE grande sin GPU de centro de datos, a cambio de una ventana de 512 posiciones.
- Experimentacion con cuantizacion vectorial y calibracion: la model card publica metricas de KL, acuerdo top-1 y perplexity frente al modelo fuente, lo que sirve como referencia para investigar el impacto de la VQ en la fidelidad de la distribucion.
- Evaluacion de modelos "abliterated" en entornos de investigacion: el modelo elimina rechazos (0/15 en la build q4_K) y puede usarse para estudiar comportamiento sin censura, siempre con las advertencias de seguridad correspondientes.
- Integracion en pipelines con interfaz OpenAI-compatible: el servidor `ds4-server` expone `/v1` en el puerto 8008, lo que permite conectar clientes que hablan el protocolo de OpenAI para tareas de generacion corta y pruebas de integracion.
- Pruebas de agentes con contexto corto: con 512 posiciones y el modo thinking desactivado, es adecuado para prototipos de agentes con prompts muy breves y multiples peticiones, no para tareas de contexto largo.
- Reproduccion de resultados de cuantizacion: las metricas de WikiText-2 a 2k y 16k permiten validar la cuantizacion `lecore-vq11cal` frente a builds anteriores (`lecore-vq10sh12`) en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion frente al modelo fuente en WikiText-2:

| Metrica | 2k contexto | 16k contexto |
|---|---:|---:|
| Perplexity | 2,762 | 2,902 |
| KL media vs fuente | 0,591 | 0,588 |
| KL mediana vs fuente | 0,042 | 0,089 |
| Acuerdo top-1 con fuente | 80,9% | 79,0% |
| Masa residual en ids reservados (media) | 1,51e-07 | 2,43e-07 |
| Masa residual en ids reservados (max) | 5,58e-05 | 9,95e-05 |
| Masa de escape fuera del top-50 fuente | 0,0341 | 0,0314 |
| Jaccard top-p 0,95 vs fuente | 0,688 | 0,625 |

Referencia de la build anterior `lecore-vq10sh12`: PPL 3,615, KL media 0,797 / mediana 0,195, top-1 74,5% a 2k.

## Requisitos de hardware

- VRAM/memoria: 96,95 GiB totales para `lecore-vq11cal`; la model card indica que no cabe en 24 GB ni en 36 GB, y que si cabe en 128 GB Strix Halo (memoria unificada).
- GPU recomendadas: Radeon 8060S (gfx1151) con ROCm 7.2 en Windows, medido con el checkpoint residente al 40/40 de capas en un pool HIP de 115,8 GB (16,5 GB libres). No se documenta soporte en A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en GPUs de consumo con 24 GB o 36 GB; solo en equipos con 128 GB de memoria unificada.
- Opciones de despliegue: `ds4-server` de `staccs/ds4-winhip` o la rama TensorFold con HIP (`staccDOTsol/TensorFold@ds41-vq-serve-loop`). No es compatible con llama.cpp estandar; MLX/MPS pendiente. Se requieren ademas ~203 GB de shards Engram.
- Latencia y throughput: decodificacion ~0,34 s/token en caliente (~0,27 s/token con boost frio); prefill ~0,32 s/posicion; ventana de 512 posiciones en el servidor de referencia.
- Muestreo recomendado: temperature 0,6, top_p 0,95, min_p 0,05; greedy tambien funciona, aunque la model card advierte de bucles deterministas en turnos largos de herramientas.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. La unica comparacion interna es con la build previa `lecore-vq10sh12` del mismo modelo (PPL 3,615 frente a 2,762 a 2k). No hay informacion de parametros activos, contexto ni benchmarks estandar que permitan comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Inconsistencia en el tamano: los metadatos del Hub indican 106.804.403.562 parametros, mientras que la model card afirma 763B en el titulo; no se aclara cual es el dato correcto.
- Ventana de contexto muy limitada en el servidor de referencia (512 posiciones), aunque la evaluacion se realizo a 2k y 16k.
- Solo ingles declarado; no hay evidencia de soporte multilingue.
- Modelo "abliterated": se han eliminado los mecanismos de rechazo, lo que implica riesgo de generar contenido inapropiado o danino sin filtros; debe usarse con cautela en produccion.
- Riesgo de alucinacion y de degradacion con prompts largos: la model card advierte de "word salad" a partir de 14k posiciones con temperature 1,0 sin truncar.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero el modelo base y la cadena de derivaciones pueden tener condiciones adicionales no detalladas.
- Ecosistema de ejecucion muy restringido: no funciona con llama.cpp estandar, requiere motores especificos (`ds4-server`, TensorFold), ~203 GB adicionales de shards Engram y una configuracion concreta de Windows/ROCm.
- Estado del proyecto "open bake": la model card indica que el "circuit" no esta probado en los pesos y que falta el manifiesto `qwencoin-circuits.json`; el fichero `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto.
- Repositorio de 319,8 GB, con un unico fichero de pesos de 103,43 GB; la descarga y el almacenamiento son costosos.
- La model card incluye contenido promocional (radio en streaming) ajeno al modelo, lo que reduce la claridad de la documentacion tecnica.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF
- Modelo base: https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- Motor y recibos: https://huggingface.co/staccs/ds41-tensorfold-amd
- Motor de servicio: https://huggingface.co/staccs/ds4-winhip
- Rama TensorFold: https://github.com/staccDOTsol/TensorFold/tree/ds41-vq-serve-loop
- Build anterior: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF
- Radio promocional del autor (sin relacion tecnica): https://fullstacc.fun
