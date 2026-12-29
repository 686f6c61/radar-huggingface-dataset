# WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-all

## Resumen

Ternary Bonsai 2.5 27B PTQ1_0 NInfer-all es un artefacto de inferencia cuantizado en formato ternario que redistribuye WaveCut a partir del modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF, un modelo multimodal de 27B de parametros construido sobre la familia Qwen 3.8 (etiquetado como "qwen3.8" en el propio repositorio). El formato PTQ1_0 comprime los bloques de pesos ternarios a 1,75 bits por peso, lo que reduce el total del repositorio a 6,6 GB, y se empaqueta en un unico fichero `.ninfer` de 6,17 GiB pensado para ejecutarse exclusivamente con el motor NInfer-all, un fork de NInfer mantenido por el propio autor.

El modelo resuelve el problema de ejecutar un 27B multimodal en hardware de consumo y estaciones de trabajo con VRAM limitada: la publicacion del autor cita la RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 como tarjetas objetivo. Incluye una torre de vision heredada de Qwen3.8-27B, soporte de decodificacion especulativa mediante una cabeza MTP, y controles GDN en BF16/FP32 que conservan la precision de los parametros criticos.

Es relevante en el momento de la consulta (diciembre de 2026) porque muestra una via de empaquetado de pesos ternarios que sacrifica calidad marginal (perplejidad 6,667 frente a 5,631 de Ternary Bonsai 2 27B segun el autor) a cambio de velocidad en decodificacion sin drafter, y porque depende de un fork no oficial: la build estandar de NInfer rechaza estos ficheros, lo que conviene tener en cuenta antes de integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), 64 capas de proyecciones de texto con atencion GDN; procedencia Qwen 3.8, etiquetado "qwen3.8" en el repo |
| Parametros totales | 27B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el autor menciona que PTQ1_0 "deja sitio para las ventanas mas largas" y que la cabeza MTP propone sobre los 131.072 tokens mas frecuentes del ranking de NInfer |
| Tipos de cuantizacion | PTQ1_0 (bloques ternarios de 128 valores en 28 bytes, 1,75 bits por peso, con escala binary16 y rotacion Hadamard); MTP en Q4_0; torre de vision en Q4/Q5/Q6/Q8 |
| Idiomas soportados | no disponibles en los metadatos del repo |
| Licencia | apache-2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v3, 6.625.487.872 bytes, 6,17 GiB); modelo base de partida en GGUF |

Notas adicionales de empaquetado: controles GDN (A/B), normalizaciones, convolucion, `A_log` y `dt_bias` en BF16 y FP32; cabeza MTP copiada byte a byte del bloque 64 del GGUF `-mtp` original; plantilla de chat `qwen3_8.jinja` fijada por NInfer (el release original trae la plantilla de Qwen3.8-27B). El repositorio pesa 6,6 GB.

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base prism-ml/Ternary-Bonsai-2.5-27B-GGUF: un transformer de 64 capas con proyecciones de texto, tabla de tokens y cabeza de salida representadas mediante bloques ternarios PTQ1_0. Cada bloque almacena 128 valores ternarios en 28 bytes (cinco digitos en base 3 por byte) acompanados de una unica escala binary16. Los pesos se guardan rotados con la transformada de Hadamard tal como los almacena PrismML; cada proyeccion lleva el vector de signos correspondiente a la anchura de su entrada y el motor reconstruye cada fila de token con los signos de la dimension oculta.

Sobre el tronco se anaden dos piezas de decodificacion especulativa: una cabeza MTP (multi-token prediction) de una sola capa con matrices en Q4_0, afinada por PrismML a partir de la cabeza de Bonsai 2, y una cabeza de propuesta adicional formada por las filas de la propia cabeza de salida correspondientes a los 131.072 tokens mas frecuentes del ranking de NInfer (salvo que se active `--full-draft-head`). El modelo es multimodal: incorpora el `mmproj` de Qwen3.8-27B como torre de vision en formatos de grupo Q4/Q5/Q6/Q8.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO; el proceso descrito por el autor es exclusivamente de cuantizacion y conversion (receta `bonsai2_27b_ternary` del conversor de NInfer-all). El autor tambien indica que Bonsai 2.5 no dispone de adaptador DFlash2.

## Capacidades

- Generacion de texto en el formato del base Qwen 3.8, con plantilla de chat `qwen3_8.jinja` fijada por el motor.
- Entrada imagen + texto (`image-text-to-text`) mediante la torre de vision Qwen3.8-27B en Q4/Q5/Q6/Q8.
- Decodificacion especulativa por MTP y, opcionalmente, con cabeza de propuesta derivada de la cabeza de salida.
- Razonamiento y codigo: el propio autor reporta mediciones en "a coding request" (petitcion de codigo) sobre cuatro tarjetas.
- Capacidad multilingue: no disponible en los metadatos; heredada del base sin documentar.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido, etiquetas think, audio o agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un 27B multimodal en tarjetas de consumo: con 1,75 bits por peso, el fichero de 6,17 GiB permite cargar el modelo completo en RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000, segun los propios tags del repositorio, sin repartir pesos entre GPU y CPU.
- Desarrollo y prototipado de cuantizacion ternaria: es un artefacto de referencia para estudiar el impacto de PTQ1_0 frente a PQ2_0 o a un GGUF no ternario, comparando perplejidad (6,667 frente a 5,631 de Ternary Bonsai 2 27B) y velocidad.
- Analisis de imagenes con descripcion textual: al incluir torre de vision de Qwen3.8-27B, sirve para OCR, catalogacion de imagenes o respuesta visual a preguntas en un despliegue de una sola tarjeta.
- Generacion de codigo asistida con decodificacion especulativa: la cabeza MTP permite acelerar peticiones de codigo; el autor reporta velocidades del orden de cientos de tokens por segundo en el modelo hermano con drafter DFlash2.
- Evaluacion comparativa de motores: util para verificar diferencias entre builds de NInfer y NInfer-all, ya que el fichero solo carga en el fork y rechaza en las builds oficiales.
- Documentos largos y ventanas extendidas: el autor senala que PTQ1_0 "deja sitio para las ventanas mas largas" frente a PQ2_0, lo que favorece casos de lectura de contextos extensos.
- Servicio de chat multimodal en estacion de trabajo (RTX PRO 6000): combinacion de vision y texto en un unico proceso, con un fichero unico y gestion sencilla del despliegue.

## Benchmarks y rendimiento

El autor publica un unico indicador de calidad, la perplejidad, para la familia Ternary Bonsai:

| Modelo | Perplejidad | Notas |
|---|---|---|
| Ternary Bonsai 2 27B | 5,631 | 8,87 GiB; dispone de drafter DFlash2 |
| Ternary Bonsai 2.5 27B PQ2_0 | 6,665 | Forma alternativa de la misma release |
| Ternary Bonsai 2.5 27B PTQ1_0 (esta) | 6,667 | Fichero .ninfer de 6,17 GiB; sin adheretor DFlash2 |

Tambien se reportan valores de velocidad, aunque corresponden a Ternary Bonsai 2 27B con drafter DFlash2 y no a este artefacto:

| Tarjeta | Tokens/s (Ternary Bonsai 2 27B con DFlash2, peticion de codigo, 28 dic 2026) |
|---|---|
| RTX 3090 | 276 |
| RTX 4090 | 293 |
| RTX 5090 | 435 |
| RTX PRO 6000 | 488 |

El autor indica que PTQ1_0 decodifica mas rapido sin drafter en todas las tarjetas medidas que PQ2_0, mientras que PQ2_0 supera a PTQ1_0 con MTP, con varias peticiones simultaneas y en el procesado de prompts. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el unico fichero pesa 6,17 GiB (6.625.487.872 bytes), mas los estados de KV, la torre de vision y los buffers de trabajo del motor; no se documenta un valor concreto de VRAM pico.
- GPU recomendadas segun el propio repositorio: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000, todas en la familia consumer o de estacion de trabajo.
- Cabe en GPU de consumo: el autor lo disena explicitamente para 3090, 4090 y 5090, por lo que si es viable en hardware domestico de gama alta.
- Motores de despliegue: unicamente NInfer-all (fork de iamwavecut/ninfer, rama master). Upstream NInfer no soporta el formato `gguf_ptq1_0` ni el Use auxiliar `hadamard_signs`. Opciones de ejecucion disponibles: binarios de GitHub Releases o imagenes Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `cuda12.9` para Pascal y Volta.
- Formatos alternativos: no aplica vLLM, llama.cpp, Ollama ni TGI sobre este fichero; para esos motores habria que partir del GGUF base prism-ml/Ternary-Bonsai-2.5-27B-GGUF o del formato PQ2_0 de la misma release.
- Latencia y throughput: no disponible para este artefacto concreto. El autor describe cualitativamente que PTQ1_0 decodifica un unico request mas rapido sin drafter y que PQ2_0 es mejor con MTP, con varios requests simultaneos y en prompts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad | Licencia | Disponibilidad / motor |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B PTQ1_0 NInfer-all (esta) | 27B | no disponible | 6,667 | apache-2.0 | Solo NInfer-all; 6,17 GiB |
| Ternary Bonsai 2.5 27B PQ2_0 NInfer-all | 27B | no disponible | 6,665 | apache-2.0 | Solo NInfer-all; recomendado con MTP y batching |
| Ternary Bonsai 2 27B NInfer-all | 27B | no disponible | 5,631 | no disponible | NInfer-all; 8,87 GiB; admite drafter DFlash2 |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (base) | 27B | no disponible | no disponible | no disponible | GGUF estandar; cargable en motores compatibles con GGUF |

Diferencias clave: PTQ1_0 y PQ2_0 de la misma release comparten valores ternarios pero difieren en empaquetado (1,75 bits por peso frente al bloque P2 de PQ2), con pautas de rendimiento opuestas segun haya o no drafter y batching. El modelo de la generacion anterior es mejor en perplejidad (5,631 frente a 6,667) y algo mas grande (8,87 GiB) pero tiene drafter disponible.

## Limitaciones y advertencias

- Dependencia de un fork: las builds oficiales de NInfer rechazan este fichero; solo los binarios o la imagen de NInfer-all (rama master) pueden cargarlo. Todo el soporte descendente depende de un proyecto mantenido por un unico autor, que solicita patrocinio para pagar las GPU de pruebas.
- Perdida de calidad medible: la perplejidad empeora de 5,631 (Ternary Bonsai 2 27B) a 6,667 (PTQ1_0), aproximadamente un 18,4 % peor en el indicador publicado.
- Sin benchmarks estandar: no hay datos de MMLU, HumanEval, GSM8K ni equivalentes; las cifras publicadas son perplejidad y valores de tokens por segundo parciales.
- Riesgo de alucinacion: no se documenta frecuencias de alucinacion para esta cuantizacion; la cuantizacion ternaria agresiva puede amplificarlo respecto al modelo de mayor precision.
- Idiomas y contexto: los idiomas soportados no estan declarados en los metadatos y la longitud de contexto efectiva no se especifica, solo se afirma de forma cualitativa que PTQ1_0 deja espacio para ventanas largas.
- Torres de vision cuantizada en Q4/Q5/Q6/Q8: reduce precision en el procesado de imagenes respecto a formatos de mayor bit depth.
- Sin adaptador DFlash2 en Bonsai 2.5: la decodificacion especulativa disponible en este formato se limita a la cabeza MTP.
- Licencia Apache 2.0 heredada del repo, aunque la base original tiene fusión e impone sus propias condiciones sobre el modelo de origen; conviene verificar la licencia del modelo base prism-ml antes de uso comercial.
- Plantilla de chat fijada por el motor (`qwen3_8.jinja`), distinta de la del release original: puede cambiar el formato exacto de los prompts respecto a otras implementaciones.
- Repositorio de terceros y creado el 24 y actualizado el 28 de diciembre de 2026, con apenas 3 likes: madurez y soporte comunitario reducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PTQ1_0-NInfer-all
- Modelo base (GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Variante PQ2_0 de la misma release: https://huggingface.co/WaveCut/Ternary-Bonsai-2.5-27B-PQ2_0-NInfer-all
- Ternary Bonsai 2 27B (generacion anterior, con drafter DFlash2): https://huggingface.co/WaveCut/Ternary-Bonsai-2-27B-NInfer-all
- Fork del motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de referencia de los resultados publicados: https://github.com/iamwavecut/ninfer-all/commit/312a964da666fbc9b4ea9c5fbdcb488116c4fe3e
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto para patrocinio (autor del repo): https://selit.ski/#contact
