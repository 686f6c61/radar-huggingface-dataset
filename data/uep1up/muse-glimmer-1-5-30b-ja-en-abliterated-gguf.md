# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF es una familia de cuantizaciones GGUF de un modelo vision-lenguaje (pipeline image-text-to-text) de 30.000 millones de parametros, publicado por el usuario uep1up a partir de `meta-models/Muse-Glimmer-1.5-30B` y de la receta cuantizada `ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF`. El modelo base es un VLM de Meta con soporte nativo de japones e ingles, y la variante aqui descrita aplica una edicion de pesos tipo "abliterated" (eliminacion de direcciones de rechazo) combinada con cuantizacion de baja precision GSQ-RCO, imatrix por capa en los 52 bloques y QAT en algunas variantes.

El problema que resuelve es doble: por un lado reduce el coste de despliegue de un VLM de 30B hasta hacerlo caber en GPUs consumer de 8, 12 y 16 GB de VRAM y en Macs de 16 y 24 GB; por otro, ofrece una variante sin filtros de rechazo (uncensored) en los cuatro cuadrantes invariante-idioma/modo de respuesta (ingles y japones, modo normal y modo think con etiquetas think en nivel `xhigh`), con verificacion adicional de generalizacion al chino simplificado y tradicional. Es relevante ahora porque el repositorio supero las 100.000 descargas acumuladas en cinco dias tras su publicacion el 20 de diciembre de 2026, e incluye el drafter oficial DFlash-2 de Meta como sidecar para decodificacion especulativa, con aceleraciones medidas de hasta 3,87x en `llama.cpp` y 3,90x en el motor Strata.

La familia cubre cuantizaciones desde IQ2_XS (2,3 bits por peso) hasta Q8_0, mas un LoRA de abliteration de 7,5 MB y proyectores multimodales `mmproj` en Q8_0 y BF16. El repositorio ocupa 216,5 GB en total por agrupar todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer con vision, segun pipeline image-text-to-text; 52 capas) |
| Parametros totales | 30B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas citadas usan 8K de contexto con KV en Q4) |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ2_M, IQ3_M, Dyn-Q3_K_XL, IQ4_XS, QAT-Q4_K, Q4_K_M, Dyn-Q5_K_XL, Q6_K, Q8_0; proyectores mmproj en Q8_0 y BF16; drafter DFlash-2 en INT4-Q4_K |
| Idiomas soportados | ingles (en) y japones (ja); chino (zh) verificado por el autor pero no listado en el campo language |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

No hay informacion detallada sobre la arquitectura interna del modelo base en la documentacion disponible. Los datos tecnicos que si aparecen indican un modelo de 30B con 52 capas y componente de vision (pipeline image-text-to-text), compatible con decodificacion especulativa mediante el drafter oficial DFlash-2 de Meta. La variante de uep1up parte de la receta GSQ-RCO de ISTA-DASLab (revision `50d3ef7c`), que aplica una asignacion mixta de bits y conserva 627 tensores sin editar exactamente bit-identicos.

Sobre esa base se reemplazan quirurgicamente 104 tensores residuales (`attn_output` y `ffn_down`) por pesos abliterated en BF16, calculados con una imatrix ingles-japones de las 52 capas y un proceso de recuantizacion en una sola pasada sin doble cuantizacion (0 bytes adicionales). El resultado son cuatro variantes GSQ-RCO (IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S). Ademas se publican variantes Dynamic de 3 y 5 bits compatibles con el reparto de tensores de Unsloth (no oficiales), una QAT-Q4_K de 14,61 GiB construida sobre pesos QAT INT4, y un LoRA de abliteration independiente de 7,5 MB. El autor reporta una metrica Harmless KL de 0,0563 para la configuracion `C01_pl_r2_t11x1.25`.

## Capacidades

- Generacion de texto en ingles y japones, con soporte verificado de chino simplificado y tradicional.
- Modo de respuesta normal (`low`) y modo de razonamiento extendido (`xhigh`) con etiquetas think.
- Comprension de imagenes (entrada image-text-to-text), incluida lectura OCR de documentos.
- Razonamiento matematico en modo `xhigh`.
- Generacion de codigo (Python) y salida estructurada en JSON.
- Decodificacion especulativa con el drafter sidecar DFlash-2, con ganancias medidas de hasta 3,87x en `llama.cpp` y 3,90x en Strata.
- Comportamiento sin rechazos (abliterated): el autor reporta una tasa de rechazo de 0/40 en los cuatro cuadrantes idioma-modo en GPU NVIDIA L4.
- Despliegue multimodo: GGUF con `llama.cpp`, LM Studio, motor Strata, y versiones para ExecuTorch, MLX y NVFP4 en la coleccion asociada.

## Casos de uso

- Atencion al cliente en japones e ingles: el modelo mantiene conversaciones multi-turno en ambos idiomas y, al ser un VLM, puede recibir capturas o fotos enviadas por el usuario; su cuantizacion IQ3_S con DFlash-2 cabe en 16 GB de VRAM con vision activa (15,53 GiB medidos), lo que permite despliegue local sin dependencia de API.
- Extraccion de datos de documentos (OCR estructurado): el pipeline soporta imagen mas texto y el autor mide hasta 221,0 tok/s en tareas de OCR con IQ2_S en RTX 5080; util para digitalizar facturas o formularios a JSON en entornos con GPU consumer.
- Generacion de codigo asistida en local: las pruebas del autor reportan 287,2 tok/s en tareas de codigo con IQ2_S en RTX 5080 y 259,0 tok/s con IQ3_S; adecuado para asistentes de autocompletado con privacidad total.
- Razonamiento matematico en japones: el modo `xhigh` con etiquetas think permite resolver problemas paso a paso (156,2 tok/s medidos en RTX 5080 con IQ3_S), util para tutoria o verificacion de ejercicios.
- Investigacion sobre alineacion y censura: la variante abliterated y el LoRA de abliteration de 7,5 MB permiten estudiar el efecto de la eliminacion de direcciones de rechazo sobre latencia, calidad y tasas de negativa en distintas cuantizaciones.
- Servicio de traduccion JA-EN/ZH en dispositivos con poca VRAM: las variantes IQ2/IQ3 con `token_embd` en BF16 residen en CPU y liberan unos 2 GiB de VRAM, permitiendo ejecutar un modelo de 30B completo en GPUs de 12 GB (9,99 GiB medidos para IQ3_XXS).
- Evaluacion comparativa de esquemas de cuantizacion: el repositorio expone variantes GSQ-RCO, QAT, Dynamic e imatrix sobre los mismos pesos, lo que facilita estudios de degradacion por bits; el autor incluye un grafico de "quantization cliff" en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos son mediciones de rendimiento de inferencia y tasas de rechazo del autor:

| Medicion | Valor | Entorno |
|---|---|---|
| Throughput codigo (IQ2_S, Strata) | 287,2 tok/s | RTX 5080 16 GB, VRAM 14,80 GiB |
| Throughput codigo (IQ3_S, Strata) | 259,0 tok/s | RTX 5080 16 GB, VRAM 14,79 GiB |
| Throughput matematica JA xhigh (IQ3_S, Strata) | 156,2 tok/s | RTX 5080 16 GB |
| Throughput OCR (IQ2_S, Strata) | 221,0 tok/s | RTX 5080 16 GB |
| Throughput codigo (IQ3_S + DFlash-2, llama.cpp) | 192,6 tok/s (2,93x) | RTX 5080 16 GB, 13,21 GiB |
| Aceleracion DFlash-2 (QAT-Q4_K, Strata) | hasta 3,90x / 55,7 tok/s | NVIDIA L4 |
| IQ2_XS + DFlash-2 | 165,8 tok/s (5080) / 38,5 tok/s (L4) | VRAM 10,93-10,98 GiB |
| Tasa de rechazo | 0/40 (0,0%) en 4 cuadrantes | NVIDIA L4 |
| Tasa de rechazo en chino | practicamente 0/20 | NVIDIA L4 |
| RTX 3070 8 GB (QAT-Q4_K, -ngl 22) | 5,78 tok/s | 6,43 GiB, offload parcial |

## Requisitos de hardware

- VRAM para 12 GB: GSQ-RCO-IQ3_XXS solo ocupa 9,99-10,03 GiB y funciona con todas las capas en GPU; GSQ-RCO-IQ3_S solo, 10,79 GiB; GSQ-RCO-IQ2_XS con DFlash-2, 10,93-10,98 GiB.
- VRAM para 16 GB: IQ3_S con DFlash-2 y vision en Strata, 15,53 GiB; IQ3_S con DFlash-2 en `llama.cpp` (solo texto), 13,21 GiB; IQ2_S con vision en `llama.cpp`, 14,01 GiB; IQ3_XXS con vision en `llama.cpp`, 14,77 GiB. El autor advierte que IQ3_S con vision en GPU produce OOM en `llama.cpp` sobre 16 GB.
- GPU de 8 GB: el autor recomienda `llama.cpp` o LM Studio con ajuste de capas `-ngl` (el ejemplo con QAT-Q4_K y `-ngl 22` usa 6,43 GiB) porque Windows consume aproximadamente 1 GB de VRAM; en Strata, `QAT-Q4_K --cpu-ffn 52` ocupa 7,34 GiB a 3,4 tok/s.
- Macs: el autor menciona soporte en Macs de 16 GB, 24 GB y 64 GB o mas, sin cifras de rendimiento detalladas.
- GPUs probadas: RTX 3070 8 GB, RTX 5080 16 GB, NVIDIA L4, y referencias a RTX 5090/5080 y GB10 en la nota de hitos.
- Opciones de despliegue: `llama.cpp` (CUDA `sm_120`), LM Studio, motor Strata (CUDA 12/13, con `--vision-mode cpu` y `--cpu-ffn`), y en la coleccion tambien ExecuTorch, MLX y NVFP4.
- Latencia y throughput: ver tabla de benchmarks. La decodificacion especulativa con DFlash-2 aporta hasta 3,87x-3,90x segun el motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF | 30B (sin verificar) | no disponible | apache-2.0 | Hugging Face, GGUF y variantes MLX/ExecuTorch/NVFP4 | Abliterated, JA-EN-ZH, VLM |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | 30B | no disponible | apache-2.0 | Hugging Face, GGUF | Receta GSQ-RCO original, sin abiteration |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | no disponible | Hugging Face | Base oficial con control de censura |
| Otros GGUF abliterated de ~30B en texto/vision | 30B | no disponible | variable | Hugging Face | No se dispone de datos concretos en la informacion proporcionada |

No hay datos de benchmarks academicos para comparar el rendimiento de calidad entre estas variantes.

## Limitaciones y advertencias

- El recuento de parametros de 30B no esta verificado por la plataforma; no deben inferirse tamanos de pesos ni de VRAM a partir de el.
- La edicion abliterated reduce los rechazos (0/40 reportado) pero puede degradar la calidad, aumentar la toxicidad o eliminar salvaguardas utiles; el autor reporta un Harmless KL de 0,0563 como indicador de deriva respecto al modelo base, sin mas contexto.
- Riesgo de alucinacion: no hay evaluaciones publicadas; en cuantizaciones extremas como IQ2_XS (2,3 bpw) el autor recomienda `repeat_penalty` de 1,05 a 1,08 para textos largos en japones.
- El chino simplificado y tradicional esta verificado por el autor, pero el campo `language` solo declara en y ja; el soporte de idiomas distintas del japones e ingles no esta garantizado.
- La licencia declarada es Apache 2.0, pero el componente base lo desarrolla Meta y su licencia propia no aparece en la informacion disponible; conviene verificarla antes de uso comercial en produccion.
- Las variantes Dynamic no son compilaciones oficiales de Unsloth, sino recetas compatibles.
- La cuantizacion IQ3_S con vision en GPU produce OOM en `llama.cpp` sobre 16 GB segun el autor; exige usar Strata con vision en CPU o bajar a IQ3_XXS.
- En Windows con 8 GB de VRAM el sistema consume aproximadamente 1 GB; en ese caso es obligatorio el offload parcial.
- El modelo es un snapshot personal de investigacion; la estabilidad de la interfaz y de los archivos no esta garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- Coleccion completa (GGUF, ExecuTorch, MLX, NVFP4, BF16): https://huggingface.co/collections/uep1up/muse-glimmer-15-ja-en-abliterated
- Modelo base cuantizado GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Motor de inferencia Strata: https://github.com/Niko1221/Strata
