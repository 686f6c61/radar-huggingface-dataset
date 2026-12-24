# StillDeadcode/qwen4-35b-a3b-iq8r-rtn

## Resumen
Este repositorio contiene una cuantizacion especifica de Qwen4-35B-A3B, un modelo MoE multimodal de Qwen (Alibaba) con 35 mil millones de parametros totales y 3 mil millones activos, distribuida por el usuario StillDeadcode bajo el nombre `qwen4-35b-a3b-iq8r-rtn`. La cuantizacion se ha realizado sin datos de calibracion (data-free) mediante RTN con busqueda de escalas y rotacion de Hadamard (FWHT-128) sobre bloques de 128 a lo largo de la dimension K, lo que permite cuantizar a int8 W8A8 con menor error de activacion.

El artefacto esta empaquetado en un unico contenedor `.rad` de 54,19 GiB para el motor de inferencia **radiance** (version 2.5.0 o superior), disenado para GPUs AMD RDNA4 con ROCm. Ademas, integra el drafter de difusion por bloques DFlash2 de `incoai/Qwen4-35B-A3B-DFlash2`, lo que habilita decodificacion especulativa en el mismo archivo. Es relevante porque ofrece una via de despliegue de un modelo MoE multimodal de contexto muy largo (262.144 tokens, entrenado hasta 1M) sobre hardware AMD de consumo profesional, un nicho historicamente mal cubierto en el ecosistema de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con Hyper-Connections y PLE n-gram table |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | 3B (segun el identificador del modelo base) |
| Longitud de contexto | 262.144+ tokens (entrenado hasta 1M) |
| Tipos de cuantizacion | Trunk y expertos: int8 rotado con Hadamard (W8A8, codigos -127..127, escala bf16 por fila y por 128 de K); Hyper-Connections: FP8 E4M3 con escalas f32; PLE n-gram table: E4M3 con escala bf16 fija; lm_head: int8 sin rotar; vision tower: bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor `.rad` (radiance), archivo `qwen4-35b-a3b-iq8r-df2-1215.rad` de 54,19 GiB |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un Mixture-of-Experts multimodal con 35B parametros totales y 3B activos por token, 256 expertos enrutados, capa de vision en bf16, Hyper-Connections (`hc_down` / `hc_up`) y una PLE n-gram table de 160M x 128. El contexto de 262.144 tokens (con entrenamiento hasta 1M) lo posiciona en la gama de contexto largo.

Esta distribucion concreta no entrena el modelo: parte de los pesos de `Qwen/Qwen4-35B-A3B` y aplica cuantizacion data-free mediante RTN con busqueda de escalas. Cada bloque de 128 a lo largo de K se rota con una transformada de Hadamard no normalizada (FWHT-128) para reducir valores atipicos antes de cuantizar a int8, lo que se conoce habitualmente como cuantizacion rotada o incoherente. Ademas se fusiona el drafter de difusion por bloques de `incoai/Qwen4-35B-A3B-DFlash2` (`block_size=8`, `max_spec=7`) usando `rad-convert --replace-draft`, lo que proporciona decodificacion especulativa integrada en el mismo contenedor.

## Capacidades
- Generacion de texto y razonamiento multilingue (el modelo base; no se detallan idiomas en esta ficha).
- Comprension de imagen y texto (pipeline `image-text-to-text`, vision tower en bf16).
- Generacion y asistencia de codigo, matematicas y tareas de conocimiento general segun el modelo base Qwen4-35B-A3B.
- Decodificacion especulativa mediante el drafter DFlash2 fusionado, con `block_size=8` y hasta 7 tokens especulativos.
- Contexto muy largo: 262.144 tokens servibles (entrenado hasta 1M), util para documentos extensos, analisis de repositorios y conversaciones multi-turno prolongadas.
- Arquitectura MoE: solo se activan 3B parametros por token, lo que reduce coste de computo frente a un modelo denso de 35B.
- Soporte de tool calling / agentes: no disponible en la informacion proporcionada para esta distribucion.

## Casos de uso
- Analisis de documentos extensos: el contexto de 262.144 tokens permite procesar informes, codigo fuente o expedientes completos sin fragmentacion, manteniendo coherencia entre secciones.
- Atencion al cliente multi-turno: la combinacion de contexto largo y solo 3B parametros activos reduce el coste por token en conversaciones prolongadas con historial extenso.
- Asistente multimodal de soporte tecnico: el pipeline image-text-to-text permite adjuntar capturas de pantalla, diagramas o fotos de errores y razonar sobre ellas junto al texto.
- Inferencia local en estaciones AMD RDNA4: el contenedor `.rad` esta pensado para servirse con radiance 2.5.0+ sobre GPUs como Radeon AI PRO R9700 (configuracion `tp: 2` documentada), lo que ofrece una alternativa sobre ROCm frente a stacks CUDA.
- Generacion de codigo en pipelines de desarrollo: con 262K de contexto puede cargar varios ficheros a la vez para tareas de refactorizacion o revision; el tool calling no esta documentado en esta ficha y habria que verificarlo contra el modelo base.
- Prototipado de decodificacion especulativa: al incluir el drafter DFlash2 fusionado, sirve para evaluar tecnicas de `speculative decoding` en entornos RDNA4 sin montar un servidor aparte.
- Despliegues con presupuesto de VRAM contenido: la cuantizacion int8 rotada reduce el peso de 35B a ~54 GiB en un solo contenedor, lo que permite servirlo en dos GPUs con 32 GB o mas cada una frente a los ~70 GB en bf16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el archivo pesa 54,19 GiB; con `kv-cache-dtype: i8`, `max-model-len: 200000` y `max-num-seqs: 16` conviene reservar al menos ~64-70 GiB de VRAM total entre las GPUs.
- Configuracion documentada: 2 x Radeon AI PRO R9700 con `tp: 2`, `max-num-seqs: 16`, `max-model-len: 200000`, `checkpoint-slots: 32`.
- GPUs AMD: RDNA4 con ROCm (radiance 2.5.0+). No hay soporte documentado para NVIDIA en este contenedor.
- Consumer GPU: cabe en dos GPUs AMD de 32 GB o mas; en una sola GPU de consumo (16-24 GB) no cabe este contenedor int8.
- Motores de despliegue: radiance (unico documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.rad`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye datos de rendimiento ni de alternativas comparables para este contenedor.

## Limitaciones y advertencias
- La cuantizacion W8A8 data-free introduce ruido de cuantizacion frente a bf16; sin datos de benchmarks no se puede cuantificar la degradacion exacta.
- Dependencia fuerte de un motor concreto: solo esta documentado el servido con radiance 2.5.0+ sobre ROCm y RDNA4; no hay compatibilidad anunciada con vLLM, llama.cpp u Ollama.
- No se ha validado ni publicado el rendimiento de la decodificacion especulativa DFlash2 fusionada en esta ficha.
- El autor (repositorio de usuario, 0 descargas) no es el desarrollador original del modelo; conviene verificar la fidelidad de la cuantizacion antes de usarla en produccion.
- Los idiomas soportados no estan documentados en esta ficha.
- Licencia apache-2.0 del modelo base y del artefacto; revisar condiciones del drafter DFlash2 por separado antes de uso comercial.
- La vision tower se mantiene en bf16 y la PLE n-gram table en E4M3 con escala fija (`8.72802734375e-3`), lo que puede introducir sesgos en tareas sensibles a precision numerica.

## Enlaces
- Repositorio: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter fusionado: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
