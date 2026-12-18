# peasantsmith/Qwen4-35B-A3B-FITQ

## Resumen

Qwen4-35B-A3B-FITQ es una cuantizacion en formato FITQ 1.0 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario peasantsmith. Se trata de un modelo de arquitectura MoE (mixture of experts) con 34.0B parametros de texto y aproximadamente 3B activos por token, orientado a tareas conversacionales y de imagen-texto (pipeline image-text-to-text). El repositorio incluye tanto el modelo cuantizado a 4.0 bits por peso como un drafter DFlash2 opcional a 6.00 bpw para decodificacion especulativa.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de 34B puede servirse en una unica GPU de 24 GB (RTX 3090) con contexto de 128K y cache KV de 8 bits, gracias a una cuantizacion selectiva por capas y expertos enrutados basada en sensibilidad medida. El formato FITQ 1.0, el conversor y el decoder de referencia son mantenidos por Morrowmake en GitHub.

El modelo conserva el 95.47% de coincidencia top-1 con los pesos BF16 originales y un incremento de perplejidad del 2.16%, con un coste en disco de 30.17 GB (de los cuales 10.56 GB corresponden a una tabla n-gram que se mantiene en RAM del sistema, nunca en VRAM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con Gated DeltaNet, hyper-connection mixers, MTP draft head y vision tower) |
| Parametros totales | 34.0B (parametros de texto) |
| Parametros activos | aproximadamente 3B (segun el sufijo A3B del modelo base) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | FITQ 1.0: trellis t3 a t6 por capa y experto enrutado (4.16 bits/peso efectivos), 8 bpw (plain8), int8row, t4 packedrow; activaciones INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (fichero unico `model.fitq`; drafter en `drafter.fitq`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con proyecciones de atencion y Gated DeltaNet, mezcladores hyper-connection, expertos compartidos y un cabezal de prediccion multi-token (MTP). La cuantizacion FITQ 1.0 aplica codigos trellis de t3 a t6 elegidos por capa y por experto enrutado segun la sensibilidad medida, logrando 4.16 bits por peso sobre los 34.0B parametros de texto. Las proyecciones de atencion y Gated DeltaNet usan trellis t4 a t6 y 8 bpw; los expertos compartidos, mezcladores, proyecciones PLE, routers y normas se mantienen en BF16 exacto. El cabezal de salida y el token embedding se cuantizan a 8 bpw, la torre de vision a 8 bpw (int8row) y el cabezal de borrador MTP a 4 bpw (t4). La tabla de embeddings n-grama se cuantiza a 4 bpw (t4 packedrow) y ocupa 10.56 GB que residen en RAM del sistema.

Los datos de calibracion consisten en 632 filas de 2.048 tokens (1.29M tokens) en formato chat de Qwen4, con prompts de datasets publicos respondidos por el propio modelo BF16 original (675K tokens de sus propias respuestas), cubriendo chat, codigo, llamadas a herramientas, tareas agenticas, razonamiento, multilingue, salida estructurada y contexto largo, con modo de pensamiento activado y desactivado. El drafter DFlash2 es una red de 5 capas GQA causales (hidden 2.048, 16 cabezales de consulta, 2 de KV) con bloque de 8 (1 ancla + 7 propuestas) que toma taps de las capas 19, 23, 27, 31 y 35 del modelo objetivo y comparte su embedding, cabezal de salida y tokenizador.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Razonamiento y modo de pensamiento (etiquetas think) activable o desactivable.
- Generacion de codigo y tareas de programacion.
- Llamadas a herramientas (tool calling) y function calling.
- Tareas agenticas y razonamiento multi-paso.
- Comprension de imagen y texto (pipeline image-text-to-text, torre de vision cuantizada a 8 bpw).
- Capacidades multilingues (el modelo base las soporta; la lista concreta de idiomas no esta disponible).
- Salida estructurada.
- Decodificacion especulativa mediante cabezal MTP integrado o drafter DFlash2 opcional, con verificacion de cada token por el modelo objetivo.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 128K tokens de contexto, lo que permite mantener historiales largos de cliente sin truncar. En una RTX 3090 cabe con cache KV de 8 bits y unos 19.6 GiB de VRAM.
- Generacion de codigo en produccion: soporta tool calling y modo de pensamiento, y puede integrarse en pipelines de CI/CD o asistentes de IDE. La decodificacion especulativa con DFlash2 alcanza 246.5 tok/s en generacion de codigo sobre una RTX 3090.
- Agentes autonomos multi-paso: las capacidades agenticas y de llamada a herramientas permiten construir flujos que consultan APIs, ejecutan comandos y razonan sobre resultados intermedios.
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text, puede extraer informacion de capturas, diagramas o documentos escaneados combinados con texto largo.
- Procesamiento de contexto largo: con 128K tokens y velocidades de lectura de prompt de 4.615 a 5.212 tok/s (DFlash2) o 4.297 a 4.886 tok/s (MTP), es adecuado para resumir o consultar repositorios, contratos o informes extensos.
- Despliegue en hardware de consumo: al caber en una RTX 3090 de 24 GB con cuantizacion 4.0 bpw, sirve para prototipado, investigacion y entornos de desarrollo sin acceso a GPUs de datacenter.
- Salida estructurada para extraccion de datos: el modelo fue calibrado incluyendo tareas de salida estructurada, lo que lo hace adecuado para generar JSON validado en pipelines de ingestion.

## Benchmarks y rendimiento

Los unicos datos publicados son la comparacion de fidelidad frente a BF16 en un conjunto de chat reservado (164 filas de 4.096 tokens, 135.985 posiciones puntuadas) y las velocidades de decodificacion en una RTX 3090.

| Metrica | FITQ 4.0 bpw | BF16 batch size 2 (suelo de ruido) |
|---|---|---|
| Coincidencia top-1 con BF16 | 95.47% | 97.61% |
| KLD media | 0.0372 | 0.0116 |
| KLD percentil 95 | 0.161 | 0.055 |
| KLD percentil 99 | 0.629 | 0.210 |
| Perplejidad (BF16: 1.3266) | 1.3552 (+2.16%) | +0.03% |

| Velocidad en RTX 3090 (contexto 128K) | DFlash2 | Cabezal MTP |
|---|---|---|
| Decodificacion, codigo | 246.5 tok/s | 226.4 tok/s |
| Decodificacion, prosa | 188.7 tok/s | 177.8 tok/s |
| Decodificacion, lista | 155.0 tok/s | 174.4 tok/s |
| Lectura de prompt, 100K tokens | 4.615 a 5.212 tok/s | 4.297 a 4.886 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19.6 GiB en una RTX 3090 con contexto de 128K y cache KV de 8 bits, segun el autor. La tabla n-gram de 10.56 GB se mantiene en RAM del sistema y no ocupa VRAM.
- GPU recomendadas: RTX 3090 (24 GB) es la unica configuracion con datos medidos. Por tamano de pesos (unos 19.6 GB en disco sin la tabla n-gram), deberia caber tambien en GPUs de 24 GB o superiores como RTX 4090, A5000, A6000, A100 o H100, aunque no hay mediciones publicadas para estas.
- Cabe en GPU de consumo: si, en RTX 3090 con 24 GB.
- Opciones de despliegue: el autor documenta TensorFold (`tensorfold-native serve`), con soporte de `--context 131072` y `--drafter` para DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: decodificacion de 155 a 246.5 tok/s y lectura de prompt de 4.297 a 5.212 tok/s en RTX 3090 con contexto 128K (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 34.0B totales, ~3B activos | no disponible | Apache 2.0 | Hugging Face | Modelo base sin cuantizar; requiere mucha mas VRAM |
| Qwen4-35B-A3B-FITQ (este) | 34.0B totales, ~3B activos | 131.072 tokens | Apache 2.0 | Hugging Face | Cuantizado a 4.0 bpw, cabe en 24 GB |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter de 5 capas GQA | no aplica | no disponible | Hugging Face | Drafter original en BF16 (790.3 MB) que esta ficha cuantiza a 6.00 bpw (455.7 MB) |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible de fidelidad: 95.47% de coincidencia top-1 frente a BF16 y un aumento de perplejidad del 2.16%, con KLD en el percentil 99 de 0.629.
- El modelo requiere un build de TensorFold que soporte los ficheros FITQ de Qwen4-35B-A3B (familia Flash Next a los anchos de Qwen4); no es directamente compatible con otros motores de inferencia.
- El drafter DFlash2 no es un modelo autonomo: solo funciona emparejado con el modelo objetivo y verificado por este.
- La tabla n-gram de 10.56 GB debe residir en RAM del sistema, lo que exige al menos 32 GB de RAM en la maquina de despliegue.
- La lista de idiomas soportados no esta disponible en la informacion publicada.
- El modelo tiene 0 descargas y 5 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.
- Riesgo de alucinacion y sesgos: no hay informacion especifica publicada para esta cuantizacion; deben asumirse los del modelo base Qwen4-35B-A3B.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el formato FITQ deben verificarse por separado en sus respectivos repositorios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peasantsmith/Qwen4-35B-A3B-FITQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del formato FITQ (conversor y decoder de referencia): https://github.com/Morrowmake/fitq
- Drafter DFlash2 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
