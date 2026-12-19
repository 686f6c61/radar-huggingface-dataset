# WaveCut/Qwen4-35B-A3B-MACaQ-R-3bit-NInfer-all

## Resumen

Qwen4-35B-A3B-MACaQ-R-3bit-NInfer-all es un artefacto cuantizado del modelo Qwen4-35B-A3B (mezcla de expertos de 35B parametros totales y unos 3B activos por token) distribuido por WaveCut para el motor de inferencia NInfer-all, un fork de NInfer mantenido por iamwavecut. El modelo original lo desarrolla Huawei Computing Systems Lab a partir de Qwen4-35B-A3B, y esta variante aplica la tecnica MACaQ (mixed-precision quantization) descrita en el paper arXiv:2611.10649 para comprimir los pesos del decoder a 3.00 bits por peso o menos, manteniendo el formato GGUF con bloques por capa y proyeccion.

La relevancia de este artefacto es que consigue un archivo de unos 14 GiB (frente a los 20.15 GiB de una cuantizacion UD-IQ4_XS) con la perplejidad mas baja de las tres variantes publicadas por el mismo autor (6.211 frente a 6.275 y 6.860), lo que permite ejecutar un modelo MoE de 35B con vision y bloques MTP en una RTX 4090. Sin embargo, es un artefacto altamente especifico: solo funciona con NInfer-all (las builds estandar de NInfer lo rechazan) y no incluye drafter DFlash2, por lo que su decodificacion especulativa se limita al primer bloque MTP de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) hibrida: 40 capas (30 Gated DeltaNet + 10 sparse attention QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido, con torre de vision, embedding n-gram (PLE) y bloque MTP |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MACaQ-R 3bit: expertos enrutados IQ2_XS/IQ2_S (gate y up) e IQ2_S/IQ3_XXS/IQ3_S (down); expertos compartidos Q8_0; proyecciones QSA Q6_K con indexador BF16; capas Gated DeltaNet Q5_K/Q6_K/Q8_0; cabeza de salida Q6_K; tabla de tokens IQ4_NL; proyecciones PLE BF16; routers BF16; proyecciones hyper-connection Q8_0; torre de vision BF16 (0.9 GB). Media de 3.00 bits por peso o menos en el decoder |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor NInfer v3, libreria `ninfer`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos de 40 capas: 30 capas Gated DeltaNet (una arquitectura de atencion lineal con estado recurrente) y 10 capas de sparse attention denominadas QSA. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token mas un experto compartido, lo que da unos 3B parametros activos sobre 35B totales. Ademas incorpora un embedding de n-gramas con proyecciones PLE, una torre de vision para entrada imagen-texto y un bloque MTP (multi-token prediction) para decodificacion especulativa.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no hay informacion en la documentacion disponible. La innovacion de esta variante es la cuantizacion MACaQ de Huawei-CSL: asigna a cada capa y proyeccion de expertos su propio tipo ggml (por ejemplo, gate y up en IQ2_XS en 24 capas e IQ2_S en 16; down en IQ2_S en 6 capas, IQ3_XXS en 18 e IQ3_S en 16) y refina pesos seleccionados dentro de esos formatos, logrando una media de 3.00 bits por peso o menos. El artefacto conserva los bloques GGUF y el motor NInfer-all los multiplica in situ. Incluye una cabeza de propuesta de 131.072 filas de la cabeza de salida (los tokens mas frecuentes del corpus de ranking del repositorio NInfer-all) para generar borradores que luego verifica la cabeza completa.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con ~3B parametros activos.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`) mediante torre de vision en BF16.
- Decodificacion especulativa con el primer bloque MTP de Qwen (sin drafter DFlash2).
- Soporte de arquitectura hibrida con capas de atencion lineal (Gated DeltaNet) para eficiencia en secuencias largas.
- Capacidades de codigo, matematicas y tool calling: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del repo esta vacio).
- Modo de razonamiento o thinking: no disponible.

## Casos de uso

- Inferencia local de un MoE de 35B en una RTX 4090: el archivo de ~14 GiB y los 3B parametros activos permiten ejecutar el modelo en una GPU consumer de 24 GB con NInfer-all, algo inviable con cuantizaciones de 4 bits o superiores del mismo modelo.
- Asistentes multimodales de escritorio: la torre de vision integrada permite describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados en un entorno local sin dependencia de la nube.
- Prototipado de agentes con decodificacion especulativa: el bloque MTP incluido acelera la generacion (352 tok/s con dos borradores MTP frente a 253 sin borradores, segun el autor), util en bucles de agente con muchas llamadas cortas.
- Evaluacion de tecnicas de cuantizacion: investigadores que comparen MACaQ frente a GSQ-RCO y QUASAR pueden usar este artefacto como referencia de menor perplejidad (6.211) dentro del mismo motor.
- Procesamiento de documentos con contexto largo: las 30 capas Gated DeltaNet reducen el coste de atencion en secuencias extensas, adecuado para resumen y extraccion sobre textos largos (longitud de contexto exacta no disponible).
- Despliegue en contenedor con GPU: la imagen `ghcr.io/iamwavecut/ninfer-all` permite levantar el modelo en un servidor con GPU unica para tareas de generacion por lotes o servicios internos.
- Experimentacion con modelos Qwen4 sin salida a Internet: la licencia Apache 2.0 y el formato GGUF facilitan el uso en entornos aislados, siempre que se instale NInfer-all.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica datos de perplejidad y velocidad de decodificacion comparando las tres variantes de 3 bits para NInfer-all:

| Variante | Tamano | Perplejidad | Velocidad sin borradores | Velocidad con 2 borradores MTP |
|---|---|---|---|---|
| MACaQ-R 3bit (este artefacto) | ~14 GiB | 6.211 | 253 tok/s | 352 tok/s |
| GSQ-RCO IQ2_S | 13.94 GiB | 6.275 | 285 tok/s | 418 tok/s |
| QUASAR IQ2_S | 13.93 GiB | 6.860 | 285 tok/s | 383 tok/s |
| UD-IQ4_XS (referencia de tamano) | 20.15 GiB | No disponible | No disponible | No disponible |

El autor advierte que la menor perplejidad no demuestra que este artefacto sea el mas cercano al modelo original. Las velocidades se midieron en el entorno de pruebas del autor (GPU no especificada en la informacion disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-15 GB para los pesos (repo de 14.6 GB) mas overhead de contexto y cache KV; el autor lo etiqueta para RTX 4090.
- GPU recomendadas: RTX 4090 (24 GB) segun las etiquetas del repositorio; cabe tambien en RTX 3090 (24 GB) y A6000 (48 GB) por capacidad, aunque solo la 4090 esta validada explicitamente.
- GPU consumer: si, en tarjetas de 24 GB; no cabe en GPUs de 16 GB o menos con el contexto completo.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer), build 2026-12-15.1 o posterior; imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan el archivo porque la familia de modelo y los formatos `gguf_*` solo existen en el fork. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 253 tok/s sin borradores y 352 tok/s con dos borradores MTP, segun mediciones del autor; la GPU y el contexto usados no se detallan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MACaQ-R-3bit-NInfer-all (este) | 35B totales / ~3B activos | No disponible | Perplejidad 6.211; 253-352 tok/s en NInfer-all | Apache 2.0 | Solo NInfer-all |
| Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all | 35B / ~3B | No disponible | Perplejidad 6.275; 285-418 tok/s; 13.94 GiB | Apache 2.0 | Solo NInfer-all |
| Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all | 35B / ~3B | No disponible | Perplejidad 6.860; 285-383 tok/s; 13.93 GiB | Apache 2.0 | Solo NInfer-all |
| Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all | 35B / ~3B | No disponible | No disponible; 20.15 GiB | Apache 2.0 | Solo NInfer-all |
| huawei-csl/Qwen4-35B-A3B-MACaQ-R-3bit-GGUF (modelo base de esta cuantizacion) | 35B / ~3B | No disponible | No disponible | Apache 2.0 | GGUF generico |

Frente a las otras dos variantes de 3 bits del mismo autor, este archivo es el de menor perplejidad pero el mas lento con borradores MTP (352 frente a 418 y 383 tok/s) y usa el bloque MTP original de Qwen en lugar de los drafters DFlash2 mas nuevos. Frente a la version de 4 bits (UD-IQ4_XS) ahorra unos 6 GiB de almacenamiento y de VRAM. No hay datos de benchmarks de calidad (razonamiento, codigo) para ninguna de las variantes.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona con NInfer-all (fork no oficial); las builds estandar de NInfer lo rechazan. Requiere la release 2026-12-15.1 o posterior.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las herramientas de cuantizacion pueden tener condiciones adicionales no detalladas en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones publicadas de fidelidad o tasas de alucinacion para esta cuantizacion.
- La cuantizacion a ~3 bits por peso introduce degradacion respecto al modelo original; el autor indica que la menor perplejidad frente a otras variantes no garantiza mayor fidelidad al modelo de referencia.
- Decodificacion especulativa limitada: incluye solo el primer bloque MTP de Qwen y ningun drafter DFlash2, por lo que es mas lento que las variantes GSQ-RCO y QUASAR con borradores.
- Idiomas soportados no declarados en el repositorio; no se puede confirmar cobertura multilingue.
- Longitud de contexto no documentada; el rendimiento en secuencias muy largas no esta medido.
- Proyecto mantenido por un unico desarrollador que solicita patrocinio para costear las GPU de pruebas; riesgo de continuidad del fork NInfer-all.
- El repositorio tiene 144 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es minimo.
- No se han publicado resultados de benchmarks estandar, por lo que la calidad en tareas concretas (codigo, matematicas, agentes) es desconocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-MACaQ-R-3bit-NInfer-all
- Modelo base de la cuantizacion: https://huggingface.co/huawei-csl/Qwen4-35B-A3B-MACaQ-R-3bit-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all
- Variante QUASAR IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all
- Variante UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Motor NInfer (upstream): https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Release de referencia 2026-12-15.1: https://github.com/iamwavecut/ninfer-all/tree/2026-12-15.1
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Contacto del autor para patrocinio: https://selit.ski/#contact
