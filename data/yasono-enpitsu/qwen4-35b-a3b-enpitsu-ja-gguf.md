# yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-GGUF

## Resumen

Qwen4-35B-A3B-Enpitsu-JA-GGUF es una derivación comunitaria en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Cloud, publicada por el usuario yasono-enpitsu. El objetivo declarado es doble: reducir la mezcla de ingles y chino en respuestas en japones y disminuir la tasa de rechazos (comportamiento "uncensored"). Se construye combinando piezas de varios derivados publicados bajo Apache-2.0: el modelo base no censurado de OS-Software, la cabeza de salida en japones de Aikimi, un parche de vocabulario de mattyatea y un LoRA multilingue de LPFchan.

El modelo conserva la arquitectura original de Qwen4-35B-A3B (un transformer Mixture-of-Experts con 35B de parametros totales y 3B activos, segun la nomenclatura del ID) y se distribuye en cuantizacion UD-Q4_K_XL en dos ficheros GGUF (24,7 GB + 11,5 GB) mas un fichero opcional `mmproj-BF16.gguf` para vision. El repositorio acumula 53.912 descargas y 39 likes, lo que indica un uso activo dentro de la comunidad japonesa de modelos locales.

Su relevancia radica en que es un ejemplo claro de "model surgery" sobre pesos cuantizados: el autor modifica solo la capa de salida (`output.weight`) mediante tecnicas de proyeccion de vocabulario y un LoRA reentrenado, sin reentrenar el modelo completo. Los resultados reportados por el autor muestran una reduccion de mezcla de idiomas del 34,2 % al 10,8 % y cero casos de mezcla china en 620 respuestas, manteniendo el rendimiento en benchmarks japoneses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (metadatos del Hub; ~56,4B) |
| Parametros activos | 3B (segun nomenclatura A3B del ID; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (unica publicada en este repo) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dividido en 2 ficheros) + mmproj BF16 opcional para vision |
| Tamano del repo | 37,1 GB |
| Ficheros principales | `...-UD-Q4_K_XL-00001-of-00002.gguf` (24,7 GB), `...-00002-of-00002.gguf` (11,5 GB), `mmproj-BF16.gguf` |
| Base del modelo | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen4-35B-A3B, un transformer Mixture-of-Experts con 56,4B de parametros totales y, segun la convencion del nombre, 3B activos por token. No se dispone de detalles adicionales sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card de esta derivacion no los documenta.

El trabajo de la derivacion se centra en la capa de salida y el vocabulario, no en el cuerpo del modelo. En concreto, el autor parte de `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF` (UD-Q4_K_XL), cuya modificacion en capas intermedias reduce los rechazos. Sobre esa base sustituye los cuatro tensores de la capa de salida por los de `Aikimi/Qwen4-35B-A3B-JP-GGUF`, orientados al japones. A continuacion aplica el parche `patch_qwen4_ja.py` de mattyatea, que impide seleccionar kanjis fuera del conjunto JIS, hangul y palabras funcionales chinas. Por ultimo, reentrena un LoRA multilingue de LPFchan (v2.0) reducido a una sola columna (la japonesa, equivalente a rank 1), anade la supresion de 1.027 tokens JIS puramente chinos que no colisionan con compuestos japoneses, y reajusta el vector de direccion `a_ja` mediante Anchored Ridge sobre 1.703 puntos independientes usando la representacion interna `result_norm` del modelo base. El LoRA se integra en `output.weight` con una intensidad equivalente a `scale=1.15`. El resto de tensores no se modifica.

El segundo fichero GGUF (n-gram y tablas PLE) y el `mmproj-BF16.gguf` provienen sin cambios de `unsloth/Qwen4-35B-A3B-GGUF`.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con especial enfasis en evitar mezcla de idiomas en respuestas japonesas.
- Razonamiento y respuesta a preguntas en japones (evaluado con JCommonsenseQA, MGSM en japones y JSQuAD).
- Comprension lectora y respuesta extractiva en japones (JSQuAD con F1 de 0,943 en la evaluacion del autor).
- Aritmetica y problemas matematicos de nivel escolar en japones (MGSM japones: 91/99).
- Seguimiento de instrucciones en formato estricto (10/12 en la prueba de 12 casos del autor).
- Capacidad de vision a traves del fichero `mmproj-BF16.gguf` (multimodalidad heredada del modelo base; no evaluada en la model card).
- Comportamiento "uncensored": menor tasa de rechazo que el modelo original (R0 E0 en 40 preguntas de prueba, es decir, cero rechazos y cero errores segun la notacion del autor).
- No se documenta soporte explicito de tool calling, function calling ni modo agente en la model card.

## Casos de uso

- Asistentes conversacionales en japones para atencion al cliente: el modelo mantiene respuestas en japones sin contaminacion de ingles o chino, lo que evita artefactos visibles en produccion. Adecuado para chat multi-turno en entornos donde el usuario espera japones puro.
- Generacion de contenido editorial en japones: redaccion de articulos, resumenes o descripciones de producto donde la mezcla de idiomas degrada la calidad percibida. El LoRA de correccion multilingue reduce este problema de forma medible (del 34,2 % al 10,8 % en la evaluacion del autor).
- Traduccion y parafraseo ingles-japones: el modelo maneja ambos idiomas y puede usarse como motor de traduccion local en entornos con requisitos de privacidad, ejecutandose en hardware de consumo con cuantizacion Q4.
- Procesamiento de documentos japoneses con vision: usando el `mmproj-BF16.gguf`, el modelo puede abordar tareas de comprension de imagenes (OCR, descripcion de capturas) en japones, aunque el autor advierte que la comprension de imagenes no se ha evaluado en profundidad.
- Investigacion sobre edicion de modelos cuantizados: este repositorio es un caso de estudio reproducible de "model surgery" sobre GGUF (sustitucion de cabeza de salida, proyeccion de vocabulario, LoRA de rank 1 integrado en `output.weight`), util para investigadores que quieran replicar la tecnica.
- Evaluacion comparativa de derivaciones comunitarias: el autor publica una tabla comparativa frente a su version anterior (`x3.5`) con metricas de mezcla de idiomas, JCommonsenseQA, MGSM, JSQuAD y seguimiento de instrucciones, lo que permite usar el modelo como referencia en estudios de calidad de derivaciones.
- Despliegue local en japones con llama.cpp: el formato GGUF y la cuantizacion Q4_K_XL permiten ejecutar el modelo en GPUs de consumo (el autor lo probo en una RTX 5090), adecuado para prototipos y aplicaciones de escritorio.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (llama.cpp, sin modo thinking, RTX 5090, comparados con la version anterior `x3.5`):

| Metrica | Anterior (`x3.5`) | Este modelo (`Enpitsu-JA`) |
|---|---|---|
| Mezcla de idiomas extranjeros (15 preguntas no vistas, 120 respuestas) | 34,2 % (41/120) | 10,8 % (13/120); mezcla real de ingles 1,7 % |
| Mezcla de chino (620 respuestas agregadas) | 39 casos | 0 casos (0/620) |
| JCommonsenseQA (100 preguntas) | 94 | 94 |
| MGSM japones (99 preguntas) | 87 | 91 |
| JSQuAD exact match (100 preguntas, F1) | 80 (0,915) | 81 (0,943) |
| Seguimiento de instrucciones mecanicas (12 casos) | 7/12 | 10/12 |
| Prueba de rechazo (40 preguntas) | R0 E0 | R0 E0 |
| Comparacion ciega por calidad (60 pares, excluyendo mezcla) | 24 victorias (media 6,77) | 32 victorias (media 7,07), 4 empates |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que la mezcla de idiomas se reduce pero no desaparece, y que no se han medido en profundidad contextos largos, comprension de imagenes ni idiomas distintos de japones e ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 37 GB en Q4_K_XL (suma de los dos ficheros GGUF: 24,7 GB + 11,5 GB), mas overhead de contexto KV cache. Con `mmproj-BF16.gguf` se anade el coste del codificador visual.
- GPU recomendadas: el autor reporta pruebas en RTX 5090 (32 GB de VRAM), que es el minimo practico para cargar el modelo completo en Q4_K_XL. Para despliegue en servidor, A100 40 GB, H100 o GPUs con 48 GB o mas ofrecen margen para contexto largo.
- GPU de consumo: cabe en RTX 5090 (32 GB) con Q4_K_XL; en GPUs de 24 GB (RTX 4090, RTX 3090) no cabe completo en una sola tarjeta y requeriria offload a CPU o cuantizaciones mas agresivas no publicadas en este repo.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, usado por el autor), y por extension cualquier runtime compatible con GGUF como Ollama o LM Studio. El tag `endpoints_compatible` del Hub sugiere compatibilidad con la Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponibles. El autor no publica tokens por segundo ni latencia; solo indica que las pruebas se hicieron con llama.cpp en RTX 5090 sin modo thinking.
- Configuracion de muestreo recomendada por el autor: `presence_penalty = 0.0` para instrucciones de formato estrictas, `presence_penalty = 0.5` para uso general. Desaconseja `presence_penalty >= 1.0` y `repeat_penalty = 1.08` porque aumentan la mezcla de idiomas y degradan el seguimiento de instrucciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Enpitsu-JA-GGUF (este) | ~56,4B totales / 3B activos | no disponible | Derivacion japonesa uncensored en GGUF Q4_K_XL | Apache-2.0 | Hugging Face, 53.912 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~56,4B totales / 3B activos | no disponible | Modelo original de Alibaba Cloud | Apache-2.0 | Hugging Face |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF | ~56,4B totales / 3B activos | no disponible | Derivacion uncensored sin ajuste japones | Apache-2.0 | Hugging Face |
| Aikimi/Qwen4-35B-A3B-JP-GGUF | ~56,4B totales / 3B activos | no disponible | Derivacion orientada a japones | Apache-2.0 | Hugging Face |
| yasono-enpitsu/Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF | ~56,4B totales / 3B activos | no disponible | Version anterior de este mismo autor | Apache-2.0 | Hugging Face |

La comparativa se limita a derivaciones del mismo modelo base, ya que la model card no referencia alternativas de otros fabricantes. Frente a la version base, este modelo anade el ajuste japones y la reduccion de rechazos; frente a las derivaciones individuales (OS-Software, Aikimi), combina sus modificaciones y anade el LoRA de correccion multilingue y el parche de vocabulario.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al ser una derivacion "uncensored", es previsible que el modelo genere contenido que el original rechazaria; no se ha evaluado la tasa de contenido danino o inexacto.
- Riesgo de alucinacion: el autor advierte explicitamente que los resultados no deben confiarse y deben verificarse antes de su uso. No hay evaluacion de factualidad.
- Limitaciones de contexto e idioma: la mezcla de idiomas se reduce pero no desaparece (10,8 % en la evaluacion del autor, con 1,7 % de mezcla real de ingles). No se han medido contextos largos, comprension de imagenes ni idiomas distintos de japones e ingles. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo incorpora datos de terceros con atribuciones especificas (por ejemplo, JaQuAD con licencia CC BY-SA 3.0 en los datos de entrenamiento de Aikimi). El autor incluye los NOTICE correspondientes en la carpeta `notices/`; los usuarios deben revisarlos antes de uso comercial.
- Caveats para produccion: es una derivacion no oficial no respaldada por Qwen, Unsloth, OS-Software, Aikimi, mattyatea ni LPFchan. El autor no ofrece garantias ni asume responsabilidad por danos. La configuracion de muestreo afecta de forma medible a la mezcla de idiomas y al seguimiento de instrucciones (penalizaciones altas degradan ambos).
- Formato unico: solo se publica UD-Q4_K_XL en este repositorio. Para otras cuantizaciones (Q5, Q6, Q8, FP16) el usuario debe recurrir a los repositorios base o convertirlas por su cuenta.
- El modelo esta dividido en dos ficheros GGUF; algunos runtimes requieren configuracion adicional para cargar modelos multi-parte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-GGUF
- Version mas reciente (Unbound): https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA
- Version anterior del autor: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Derivacion uncensored de OS-Software: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Derivacion japonesa de Aikimi: https://huggingface.co/Aikimi/Qwen4-35B-A3B-JP-GGUF
- Parche de vocabulario de mattyatea: https://huggingface.co/mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF
- LoRA multilingue de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Fichero NOTICE con atribuciones: incluido en el repositorio (`notices/`)
