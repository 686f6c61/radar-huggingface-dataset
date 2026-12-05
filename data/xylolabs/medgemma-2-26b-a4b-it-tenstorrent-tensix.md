# Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google, construido sobre la arquitectura Gemma 4 en su variante Mixture-of-Experts (MoE) con aproximadamente 26 mil millones de parametros totales y unos 4 mil millones activos por token. Esta entrenado especificamente para comprension de texto e imagen en el ambito medico, y forma parte de la coleccion MedGemma, pensada para que desarrolladores e investigadores construyan aplicaciones de IA sanitaria. El checkpoint que nos ocupa no es el modelo original, sino una cuantizacion realizada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole), con encoders multimodales calibrados.

La relevancia de esta publicacion radica en que traslada un modelo medico de gran tamano a hardware de inferencia alternativo a las GPU de NVIDIA, mediante formatos de bloque flotante (bfloat4_b y bfloat8_b) propios del stack tt-metal/ttnn de Tenstorrent. El modelo base soporta una ventana de contexto de hasta 256K tokens, lo que lo hace apto para historiales clinicos extensos y documentacion medica de gran longitud.

La cuantizacion se distribuye en dos carpetas independientes (bfp4 y bfp8), cada una de unos 53 GB en safetensors, y esta sujeta a los terminos de uso Health AI Developer Foundations (HAI-DEF) de Google, que restringen el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), Mixture-of-Experts (A4B) |
| Parametros totales | 26B (aproximado) |
| Parametros activos | ~4B por token |
| Longitud de contexto | Hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8); router, embeddings, LM head, norms y escalares en bf16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (bloques alineados a la rejilla ttnn bfloat4_b / bfloat8_b) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 sin modificaciones estructurales: un transformer decoder-only con diseno Mixture-of-Experts en el que cada token activa aproximadamente 4B de los 26B parametros totales. Incluye un encoder de vision calibrado para tareas de image-text-to-text, lo que permite entrada multimodal (imagen y texto) y salida de texto. La variante E4B (4B efectivos) es la version densa compacta, mientras que la A4B aqui descrita es la MoE orientada a servidores on-premise y nube privada.

Sobre el entrenamiento del modelo base, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card indica que MedGemma 2 esta disenado para pasar de la respuesta pasiva a un razonamiento capaz orientado a flujos clinicos reales, pero no aporta cifras de entrenamiento. La innovacion tecnica destacable de esta publicacion es la cuantizacion de bloque flotante (block-floating-point) calibrada para las NPU Tensix: las proyecciones de expertos enrutados, la atencion densa, el MLP compartido y el encoder de vision se almacenan en bfloat4_b o bfloat8_b, mientras que router, embeddings, LM head, norms y escalares permanecen en bf16. El encoder de vision en bfloat8_b alcanza un PCC minimo de 0,995019 y un PCC medio de 0,998762 respecto al original.

## Capacidades

- Generacion de texto y razonamiento clinico sobre contenido medico.
- Comprension de imagen medica (image-text-to-text) mediante encoder de vision calibrado.
- Razonamiento multi-paso orientado a flujos de trabajo clinicos (la model card describe el paso a modelos "reasoning-capable").
- Procesamiento de contexto largo: hasta 256K tokens en el modelo base, adecuado para historiales y documentacion extensa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de informes radiologicos: el modelo puede recibir una imagen y texto asociado y generar una descripcion estructurada, aprovechando el encoder de vision calibrado en bfloat8_b.
- Resumen de historiales clinicos largos: con hasta 256K tokens de contexto en el modelo base, permite condensar notas de evolucion, analiticas y antecedentes en un unico pase.
- Asistencia a la codificacion clinica: extraccion de entidades y terminologia medica de documentacion para apoyar tareas administrativas, apoyandose en el razonamiento multi-paso.
- Despliegue en servidores hospitalarios on-premise: la variante A4B esta pensada para servidores privados, y esta cuantizacion permite ejecutarla sobre NPU Tenstorrent Wormhole o Blackhole sin GPU NVIDIA.
- Investigacion en IA sanitaria: uso como base para experimentos academicos sobre comprension multimodal medica, con formatos BFP4 y BFP8 que reducen el coste de almacenamiento (53 GB por carpeta).
- Prototipado en entornos con hardware Tenstorrent: integracion en pipelines tt-metal/ttnn/tt-forge para evaluar latencia y throughput en aceleradores Tensix.
- Educacion medica asistida: generacion de explicaciones a partir de casos e imagenes, siempre con supervision humana dada la naturaleza del dominio.

## Benchmarks y rendimiento

La model card de la cuantizacion aporta metricas de fidelidad de cuantizacion (no benchmarks de tareas medicas):

| Carpeta | Formato | Tamano (GB) | WikiText-2 KL | WikiText-2 Top-1 (%) | Held-out KL | Held-out Top-1 (%) |
|---|---|---:|---:|---:|---:|---:|
| bfp4 | BFP4 / BFP8 vision | 53,09 | 0,25566 | 79,22 | 0,24526 | 81,72 |
| bfp8 | BFP8 | 53,09 | 0,09816 | 88,05 | 0,08545 | 90,23 |

| Modulo | Precisión | Min PCC | Mean PCC | Mean rel L2 |
|---|---|---:|---:|---:|
| Vision encoder | bfloat8_b (191/191 OBS+CD) | 0,995019 | 0,998762 | 0,04786 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole), no GPU convencionales.
- VRAM: no aplica; el modelo se ejecuta sobre memoria de las NPU Tensix. El peso por carpeta es de 53,09 GB en safetensors.
- GPU recomendadas: no disponible; esta cuantizacion esta pensada para aceleradores Tenstorrent, no para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el formato esta alineado a la rejilla ttnn, no a CUDA.
- Opciones de despliegue: stack tt-metal / ttnn / tt-forge, cargando los safetensors con `ttnn.from_torch(..., dtype=ttnn.bfloat4_b)` o `ttnn.bfloat8_b`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (original) | 26B | ~4B | 256K | HAI-DEF | GPU / nube |
| MedGemma 2 4B (E4B) | 4B efectivos | denso | 128K | HAI-DEF | Edge / movil |
| Esta cuantizacion (Xylolabs) | 26B | ~4B | 256K (base) | HAI-DEF | Tenstorrent Tensix |

No se dispone de datos de rendimiento de tareas que permitan comparar cuantitativamente con alternativas; la informacion proporcionada solo incluye metricas de fidelidad de cuantizacion.

## Limitaciones y advertencias

- Uso clinico: es un modelo de apoyo; no sustituye el juicio de un profesional sanitario y requiere supervision humana.
- Licencia HAI-DEF: los terminos de Health AI Developer Foundations restringen el uso, incluido el comercial; es necesario revisarlos antes de produccion.
- Idiomas soportados no documentados en la informacion disponible; el comportamiento multilingue no esta garantizado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente critico en dominio medico.
- La cuantizacion BFP4 introduce perdida de fidelidad medible (WikiText-2 Top-1 del 79,22 % frente al 88,05 % de BFP8); para tareas sensibles conviene usar bfp8.
- Dependencia de hardware Tenstorrent: no es ejecutable directamente en GPU CUDA sin reconversion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- No se documentan capacidades de tool calling ni de agentes, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
