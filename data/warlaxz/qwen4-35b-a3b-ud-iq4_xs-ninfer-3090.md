# WarlaxZ/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-3090

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. Esta ficha concreta no es el checkpoint original, sino una conversión cuantizada realizada por el usuario WarlaxZ a partir del GGUF dinámico `UD-IQ4_XS` publicado por Unsloth, reempaquetado en el contenedor propietario `.ninfer` para el motor NInfer en su fork específico para RTX 3090 (`ashalliants/ninfer-3090`). El objetivo es claro: hacer que los 256 expertos enrutados del modelo (8 activos por token) quepan íntegramente en los 24 GB de VRAM de una RTX 3090, evitando lecturas de expertos desde RAM del sistema durante la decodificación.

El modelo base tiene 40 capas y una arquitectura MoE con 256 expertos enrutados, de los cuales 8 se activan por token. La conversión preserva los bloques GGML originales byte a byte para los pesos de texto (expertos en IQ4_XS para gate y up, Q4_K para down), con la excepción de 302 tensores de texto y 15 del drafter que se redondean a BF16. Incluye además el drafter MTP (Multi-Token Prediction) del propio modelo y una tabla n-gram por capa ("engram") de 160 millones de filas IQ4_NL almacenada en un volumen separado de 11,7 GB.

La relevancia de esta ficha es acotada pero técnica: demuestra una ruta de despliegue de un MoE de 35B parámetros en hardware de consumo con velocidades reportadas de 269,3 tok/s usando decodificación especulativa combinada (DFlash2 + MTP). No es un checkpoint estándar de Transformers ni un GGUF utilizable con llama.cpp; requiere los ejecutables del fork NInfer posteriores a v0.24.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), 40 capas, 256 expertos enrutados, 8 activos por token |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 8 de 256 expertos enrutados por token (A3B, aproximadamente 3B activos) |
| Longitud de contexto | 32.768 tokens (segun la configuracion de KV cache INT8 documentada) |
| Tipos de cuantizacion | IQ4_XS (gate/up de expertos), Q4_K (down de expertos), Q8_0/Q6_K/Q5_K (proyecciones densas y expertos compartidos), Q5_K (embedding), Q6_K (cabeza de salida), IQ4_NL (tabla n-gram), BF16 (302 tensores de texto y 15 del drafter redondeados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario del motor NInfer), derivado de GGUF; no es safetensors ni GGUF directo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con capas MoE de 256 expertos enrutados y 8 activos por token, distribuidas en 40 capas. Esta conversión concreta no aporta información sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO); esos datos corresponden a la model card del checkpoint original de Qwen, no incluida en la información disponible.

La innovación técnica de esta ficha reside en el proceso de conversión y el motor de inferencia. Cada capa agrupa sus 256 expertos en un "banco" con formato `ggml_expert_record_v1`, donde cada registro contiene los bloques gate, up y down del experto sin modificar, de modo que un experto se mueve entre RAM y GPU como un único rango de bytes. El motor NInfer calcula los productos escalares de cuantización K en aritmética entera exacta, tanto en GPU como en CPU. Se incluye el bloque NextN (capa 40) como drafter MTP con sus expertos en un banco adicional (Q5_K). La tabla n-gram ("engram") de 160.003.584 filas IQ4_NL se lee en cada prompt desde un archivo separado de 11,7 GB. No se incluye torre de visión (sin `mmproj`), por lo que el modelo es solo texto.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen4-35B-A3B.
- Decodificación especulativa con drafter MTP integrado y compatibilidad con el drafter externo DFlash2 de RadixArk.
- Razonamiento multi-paso con modo "thinking" activado (la model card menciona decodificación greedy con thinking on).
- Procesamiento de contexto largo de hasta 32.768 tokens con KV cache INT8.
- Solo texto: esta conversión se ejecutó sin torre de visión, por lo que no procesa imágenes.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE de 35B en una única RTX 3090: el caso de uso central de esta ficha. Con 20,9 GB de pesos y todos los expertos residentes en VRAM (10.239 frames con MTP), permite servir un modelo de gran tamaño en hardware de consumo sin lectura de expertos desde RAM del sistema.
- Generación de texto de alta velocidad en local: los 269,3 tok/s reportados con decodificación especulativa combinada (DFlash2 + MTP) lo hacen adecuado para aplicaciones interactivas de escritura, resumen o chat donde la latencia percibida importa.
- Prototipado e investigación en hardware de consumo: permite a investigadores evaluar el comportamiento de un MoE de 35B con 8 expertos activos en una sola GPU de 24 GB, sin acceso a clústeres.
- Procesamiento de documentos de hasta 32.000 tokens: la ventana de contexto con KV cache INT8 admite tareas de resumen, extracción de información o análisis de contratos y artículos largos en una sola pasada.
- Benchmarking de motores de inferencia: sirve como artefacto de referencia para comparar NInfer frente a otras alternativas (llama.cpp, vLLM) en el mismo hardware, dado que la model card documenta metodología A B B A con medianas de tres ejecuciones.
- Experimentación con decodificación especulativa: la inclusión del drafter MTP y la compatibilidad con DFlash2 permiten estudiar el impacto de distintas estrategias de draft sobre el throughput en una RTX 3090.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks académicos (MMLU, HumanEval, GSM8K). Sí se documentan mediciones de velocidad de inferencia en una RTX 3090 (315 W, WSL2 Ubuntu, una petición a la vez, contexto de 32.768 tokens, KV INT8, `--partial-ram-residency`, greedy con thinking, 600 tokens generados, prompt corto):

| Configuracion | Tokens por segundo |
|---|---|
| DFlash2 + MTP (media de cinco prompts) | 269,3 |
| DFlash2 + MTP (media de seis prompts) | 276,6 |
| Solo MTP | 248,6 |
| Sin drafters | 171,4 |

La metodología empleada fue orden A B B A con dos arranques de servidor por brazo, mediana de tres ejecuciones por celda y media de las dos pasadas. La model card indica que la salida de los tres modos es idéntica y que no se observó throttling térmico, solo el límite de potencia por software.

## Requisitos de hardware

- GPU: RTX 3090 (24 GB) como plataforma objetivo y validada.
- VRAM: 20,9 GB para los pesos del modelo; con KV cache INT8 de 32.768 tokens y 3,21 GiB de pesos densos, la caché de expertos retuvo 10.239 frames con MTP (9.974 junto al drafter DFlash2, equivalente al 97,4% de los 10.240 expertos enrutados, 15,8 GiB).
- RAM: caché de prefijo de 4 GiB y unos 2 GiB de slots de expertos fijados (`--partial-ram-residency`); probado en una máquina de 32 GB con 25,7 GiB libres.
- Memoria bloqueada: el servidor fija esa RAM; es necesario elevar `ulimit -l` (por defecto 64 MB es insuficiente) o configurar `LimitMEMLOCK=infinity` en el servicio.
- Disco: 32,6 GB en total (modelo de 20,9 GB más volumen n-gram de 11,7 GB); se recomienda SSD para el volumen n-gram, que se lee en cada prompt.
- Motor de despliegue: exclusivamente el fork `ashalliants/ninfer-3090` de NInfer, con ejecutables compilados después de v0.24.0 (PR #742). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 269,3 tok/s con DFlash2 + MTP, 248,6 tok/s solo con MTP y 171,4 tok/s sin drafters, en las condiciones descritas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B UD-IQ4_XS NInfer (esta ficha) | 35B totales, ~3B activos | 32.768 tokens | Apache 2.0 | `.ninfer` | Requiere fork NInfer-3090 |
| Qwen4-35B-A3B UD-Q4_K_XL NInfer-3090 (WarlaxZ) | 35B totales, ~3B activos | no disponible | Apache 2.0 | `.ninfer` | Requiere fork NInfer-3090; mayor precisión pero solo 73% residente en VRAM |
| Qwen4-35B-A3B GGUF UD-IQ4_XS (Unsloth) | 35B totales, ~3B activos | no disponible | Apache 2.0 | GGUF | Compatible con llama.cpp y derivados; no garantiza residencia total de expertos en 24 GB |
| Qwen4-35B-A3B original (Qwen) | 35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors | Checkpoint de referencia para Transformers |

## Limitaciones y advertencias

- No es un checkpoint estándar: no funciona con Transformers, llama.cpp, Ollama, vLLM ni TGI. Requiere los ejecutables del fork `ashalliants/ninfer-3090` compilados después de v0.24.0.
- El artefacto está vinculado al identificador del volumen n-gram (`b5488024212e41089b95943e7a0db7c1`); el servidor rechaza cualquier otro volumen, lo que limita la portabilidad.
- Sin torre de visión: esta conversión se ejecutó sin `mmproj` y solo acepta texto.
- El redondeo a BF16 de 302 tensores de texto y 15 del drafter introduce un error relativo de hasta 2^-8 por valor; la model card reconoce que el efecto sobre la salida no se midió.
- El volumen n-gram de 11,7 GB se lee en cada prompt, lo que añade latencia de E/S y exige almacenamiento SSD.
- La configuración de memoria bloqueada (`ulimit -l`) es un requisito de despliegue que puede fallar silenciosamente si no se eleva; el servidor lo indica al arrancar.
- Sesgos conocidos, riesgo de alucinación y limitaciones idiomáticas: no disponible en la información proporcionada; dependen del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del motor NInfer y su fork específico debe evaluarse para producción.
- Cero descargas y cero likes en el momento de la consulta: artefacto recién publicado, sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-3090
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Build hermano UD-Q4_K_XL: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-UD-Q4_K_XL-NInfer-3090
- Repositorio del motor NInfer-3090: https://github.com/ashalliants/ninfer-3090
- Documentación de rendimiento y comparativa: https://github.com/ashalliants/ninfer-3090/blob/master/docs/performance.md#qwen4-35b-a3b-against-other-engines-reported-rtx-3090-figures-2026-12-06
