# Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix

## Resumen

MedGemma 2 E4B (it) es la variante compacta multimodal de la coleccion MedGemma 2 de Google, construida sobre la arquitectura Gemma 4 sin modificaciones en el backbone base. Con un tamano efectivo de 4.000 millones de parametros, esta disenada para despliegues en el borde (edge), moviles y entornos locales, con una ventana de contexto de hasta 128.000 tokens y capacidad de procesar texto, imagen y audio en un pipeline "any-to-any".

Esta ficha concreta corresponde a una cuantizacion comunitaria de Xylolabs orientada a aceleradores Tenstorrent Tensix (Wormhole y Blackhole). Los pesos se empaquetan en tiles Tensix con cuantizacion block-floating-point (`bfloat4_b` y `bfloat8_b`), incluyendo encoders de vision y audio calibrados. El paquete se ofrece en dos variantes: `bfp4-packed` (10,176 GB) y `bfp8-packed` (11,954 GB).

Su relevancia radica en que permite ejecutar un modelo medico multimodal sobre hardware NPU no-GPU con metricas de rendimiento y consumo energetico publicadas (hasta 88,93 tok/s sostenidos en Blackhole con 2 chips y 111,9 W), abriendo la puerta a inferencia medica privada en entornos con restricciones de energia o sin GPUs NVIDIA/AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4), cuantizado en block-floating-point para Tensix |
| Parametros totales | 4B efectivos (variante E4B); no se detalla el desglose por componente |
| Parametros activos | No aplica (no es MoE en esta variante) |
| Longitud de contexto | Hasta 128.000 tokens |
| Tipos de cuantizacion | `bfloat4_b`, `bfloat8_b` (block-floating-point), `bf16` para capas residuales |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | Safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |
| Tamano del repo | 22,1 GB |
| Modelo base | `google/medgemma-2-E4B-it` |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Pipeline | any-to-any (texto, imagen, audio) |

## Arquitectura y entrenamiento

El modelo base es MedGemma 2 4B (E4B), una variante de Gemma 4 entrenada por Google para comprension de texto e imagen de dominio medico. La arquitectura es de transformer multimodal con encoders de vision y audio, sin modificaciones sobre la arquitectura Gemma 4 de referencia. La model card del paquete cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde a la model card original de Google, no incluida en la informacion disponible.

La innovacion de este paquete es la cuantizacion block-floating-point (BFP) especifica para Tensix, con calibracion independiente de los encoders de vision y audio. En `bfp4-packed`, las capas MLP del LM usan `bfloat4_b`, mientras que la atencion, PLE, vision y audio usan `bfloat8_b` y el resto permanece en `bf16`. En `bfp8-packed`, todas esas capas usan `bfloat8_b`. El soporte de ejecucion se realiza mediante `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0.

## Capacidades

- Generacion de texto y razonamiento en dominio clinico y medico.
- Procesamiento multimodal: texto, imagen y audio en un mismo pipeline (`--image`, `--audio` en `tensix-runner`).
- Comprension de imagenes medicas (radiologia, dermatologia, histologia, etc.) segun el proposito del modelo base.
- Razonamiento multi-paso orientado a flujos clinicos.
- Contexto largo de hasta 128.000 tokens, adecuado para historiales clinicos extensos.
- Inferencia en hardware Tensix (Wormhole y Blackhole) con decodificacion trazada (`traced decode`).
- Soporte de cuantizacion selectiva por capa para reducir huella de memoria.
- Capacidad de ejecucion en configuraciones de 1, 2 y 4 chips con paralelismo tensorial (TP2, TP4).

## Casos de uso

- Asistencia clinica en el borde: el modelo puede ejecutarse en un TT-QuietBox 2 (Blackhole) para resumir historiales clinicos de hasta 128.000 tokens sin salida a la nube, manteniendo la privacidad de datos de pacientes.
- Triaje de imagenes medicas en entornos con restricciones energeticas: con 61,9 W por chip en `bfp4-packed` y 85,97% de Top-1 en WikiText-2, es viable en clinicas con presupuesto electrico limitado.
- Analisis multimodal de informes: combinar texto (notas clinicas), imagen (radiografias) y audio (dictados) en un unico flujo mediante el pipeline any-to-any.
- Despliegue en hospitales con hardware no-GPU: la cuantizacion para Tensix permite aprovechar aceleradores Wormhole/Blackhole sin depender de CUDA.
- Investigacion medica reproducible: el paquete incluye configuracion de kernels y runner versionados, lo que facilita reproducir resultados en laboratorio.
- Prototipado de asistentes medicos en movil/edge: con 4B efectivos y 10,176 GB empaquetados en `bfp4-packed`, encaja en dispositivos con memoria moderada.
- Evaluacion comparativa de cuantizacion: las dos variantes (`bfp4-packed` y `bfp8-packed`) permiten medir el compromiso entre precision (KL 0,13159 vs 0,01657 en WikiText-2) y rendimiento (75,34 vs 62,26 tok/s sostenidos en 1 chip).

## Benchmarks y rendimiento

Calidad de cuantizacion (WikiText-2 y conjunto held-out):

| Carpeta | Formato | Tamano (GB) | WikiText-2 KL | Top-1 (%) | Held-out KL | Top-1 (%) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | LM MLP `bfloat4_b`; attn/PLE/vision/audio `bfloat8_b`; resto `bf16` | 10,176 | 0,13159 | 85,97 | 0,15811 | 84,78 |
| `bfp8-packed/` | LM MLP/attn/PLE/vision/audio `bfloat8_b`; resto `bf16` | 11,954 | 0,01657 | 96,01 | 0,01606 | 95,90 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, batch 1, decodificacion trazada, MTP off):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.884,22 | 60,98 | 59,75 | 75,34 | 61,9 | 0,822 |
| `bfp4-packed/` | 2 | 4.287,56 | 77,84 | 75,98 | 88,93 | 111,9 | 1,258 |
| `bfp4-packed/` | 4 | 3.912,37 | 76,20 | 74,17 | 88,77 | 190,2 | 2,143 |
| `bfp8-packed/` | 1 | 3.128,87 | 50,86 | 49,62 | 62,26 | 69,0 | 1,108 |

Verificacion de fidelidad: 1 chip y 2 chips con greedy-32 igualan a `transformers` (32/32); 4 chips con `eager == traced` (32/32) y PCC por capa >= 0,999968.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MedQA, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM requerida: 10,176 GB (`bfp4-packed`) o 11,954 GB (`bfp8-packed`) en pesos empaquetados; el repo completo ocupa 22,1 GB.
- GPU recomendadas: no aplica; el paquete esta orientado a NPUs Tenstorrent Tensix (Wormhole, Blackhole). No se documenta ejecucion en NVIDIA/AMD.
- Configuracion de referencia: TT-QuietBox 2 con 1, 2 o 4 chips Blackhole p300c (limite de placa 180 W).
- Consumo: 61,9 W (1 chip, `bfp4`), 111,9 W (2 chips), 190,2 W (4 chips), 69,0 W (1 chip, `bfp8`).
- Eficiencia energetica: 0,822 J/tok (1 chip `bfp4`), 1,258 J/tok (2 chips), 2,143 J/tok (4 chips), 1,108 J/tok (1 chip `bfp8`).
- Despliegue: `tensix-runner` (commit `ce67aea` para 1 chip, `f80b900` para TP2/TP4) con `tensix-kernels` `02d7470` sobre TT-NN 0.83.0.
- Soporte multimodal en Blackhole: imagen y audio con `tensix-runner` `75a66da` o superior.
- Latencia: no disponible de forma explicita; el throughput de prefill (pp512) oscila entre 2.884 y 4.287 tok/s segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B (este, cuantizado Tensix) | 4B efectivos | 128K | Tenstorrent Wormhole/Blackhole | HAI-DEF | Hugging Face (Xylolabs) |
| MedGemma 2 26B MoE (A4B) | 26B totales, ~4B activos | 256K | Servidores on-premise y nube privada | HAI-DEF | Hugging Face (Google) |
| MedGemma 1.5 | No disponible | No disponible | GPU convencional | HAI-DEF | Hugging Face (Google) |
| MedGemma 1 | No disponible | No disponible | GPU convencional | HAI-DEF | Hugging Face (Google) |

El paquete cuantizado de Xylolabs se distingue por su soporte nativo para Tensix y sus metricas de energia; las variantes de Google se orientan a GPU y servidores. No se dispone de datos de benchmarks comparativos entre MedGemma 2 y otros modelos medicos (Med-PaLM, BioMistral, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia HAI-DEF: restringe usos comerciales y exige cumplir los terminos de Google; no es una licencia open source generica. Las modificaciones deben documentarse en `NOTICE`.
- Hardware especifico: los pesos estan empaquetados como tiles Tensix; no son directamente utilizables en GPUs sin reconversion.
- Cuantizacion `bfloat4_b`: la variante `bfp4-packed` pierde precision (Top-1 85,97% frente a 96,01% de `bfp8-packed`); para tareas clinicas sensibles conviene evaluar `bfp8-packed`.
- Riesgo de alucinacion: como todo LLM medico, puede generar contenido clinico incorrecto; no sustituye juicio profesional.
- Idiomas: no se especifican los idiomas soportados; el modelo base esta orientado a ingles, por lo que el rendimiento en castellano no esta garantizado.
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas.
- Dependencias de version: requiere commits concretos de `tensix-runner` y `tensix-kernels`; versiones distintas pueden romper la reproducibilidad.
- Modelo medico: no apto para diagnostico autonomo; debe usarse como apoyo a profesionales sanitarios.
- Descargas y likes a cero en el momento de la consulta: ecosistema comunitario poco validado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
