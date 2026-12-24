# Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix es una version cuantizada de Qwen/Qwen3-VL-2B-Instruct, un modelo vision-lenguaje de 2.000 millones de parametros desarrollado por Alibaba Qwen, empaquetado especificamente para las NPU Tensix de Tenstorrent (Blackhole y Wormhole) mediante el stack tt-metal/ttnn. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y distribuye los pesos como tiles Tensix empaquetados con una precision por carpeta, conservando el vision tower completo en bf16.

El problema que resuelve es el despliegue de un VLM sobre hardware no-GPU: en lugar de pesos en safetensors convencionales, ofrece dos variantes listas para el runtime tensix-runner, BFP4 (atencion bfloat8_b, MLP bfloat4_b) y BFP8 (atencion y MLP bfloat8_b), con tamanos empaquetados de 2,251 GB y 2,743 GB respectivamente. La variante BFP4 alcanza un KL medio de 0,05116 y un 88,70% de Top-1 frente al BF16, mientras que BFP8 baja a KL 0,00153 y 97,56% de Top-1, lo que permite elegir entre fidelidad y huella de memoria.

Es relevante ahora porque el modelo base Qwen3-VL-2B-Instruct introduce contexto nativo de 256.000 tokens ampliable a 1M, OCR en 32 idiomas, grounding 2D/3D y capacidades de agente visual; esta version demuestra que esas capacidades pueden ejecutarse en aceleradores Tensix con potencias medidas de entre 62,9 W y 193,9 W segun el numero de chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL: ViT + LLM denso, con Interleaved-MRoPE y DeepStack); pesos empaquetados como tiles Tensix |
| Parametros totales | 2.000 millones (2B, segun el modelo base) |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 256.000 tokens nativos, ampliable a 1M (segun la model card del base) |
| Tipos de cuantizacion | Block-floating-point: bfloat4_b y bfloat8_b (BFP4 y BFP8); vision tower, embeddings, norms y head en bf16 |
| Idiomas soportados | no disponible en la informacion proporcionada para el modelo cuantizado; el base declara OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (carpetas bfp4-packed/ y bfp8-packed/), no GGUF ni safetensors estandar para inferencia; el repo incluye safetensors en sus tags |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-2B-Instruct es un VLM de arquitectura densa que combina un vision transformer con un LLM de 2B parametros. Su model card destaca tres innovaciones: Interleaved-MRoPE, que reparte la asignacion de frecuencias entre tiempo, anchura y altura para mejorar el razonamiento sobre video de largo horizonte; DeepStack, que fusiona caracteristicas ViT de multiples niveles para afinar el alineamiento imagen-texto; y Text-Timestamp Alignment, que sustituye a T-RoPE para localizar eventos con marcas temporales precisas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

Sobre esa base, Xylolabs aplica cuantizacion block-floating-point por carpeta sobre las capas de atencion y MLP, manteniendo bf16 en el vision tower, embeddings, norms y cabeza de salida. La validacion se hizo con 8.188 posiciones sobre WikiText-2 test y Wikipedia en coreano con plantilla de chat: KL medio de 0,05116 y Top-1 del 88,70% en BFP4; KL 0,00153 y Top-1 del 97,56% en BFP8. En la prueba de decodificacion greedy-32 sobre Blackhole, la salida coincide 32/32 con transformers y la PCC minima por capa es >= 0,999969.

## Capacidades

- Generacion de texto y comprension de imagen en una unica pila multimodal (pipeline image-text-to-text).
- Razonamiento visual: percepcion espacial avanzada, juicio de posiciones, puntos de vista y oclusiones; grounding 2D y 3D para IA encarnada.
- Comprension de video de larga duracion con indexacion a nivel de segundo, segun la model card del base.
- OCR en 32 idiomas, robusto en baja luz, desenfoque e inclinacion, con mejor manejo de caracteres raros o antiguos y de estructura de documentos largos.
- Generacion de codigo visual: Draw.io, HTML, CSS y JS a partir de imagenes o videos.
- Agente visual: reconoce elementos de GUI de PC y movil, comprende su funcion e invoca herramientas.
- Razonamiento STEM y matematico con analisis causal y respuestas basadas en evidencia.
- Capacidades de agente y razonamiento multi-paso (edicion Instruct; existe tambien una edicion Thinking en la familia base, no en este paquete).
- Soporte de tool calling: no se detalla de forma explicita en la informacion disponible para este paquete.

## Casos de uso

- Automatizacion de escritorio y movil: el modelo reconoce elementos de interfaz, comprende su funcion e invoca herramientas, por lo que puede integrarse en agentes que operen GUIs de PC o telefono.
- Digitalizacion de documentos con OCR multilingue: con 32 idiomas y mejor parsing de estructura, es adecuado para extraer texto de facturas, formularios y documentos historicos con caracteres raros, aunque el contexto de 256K ayuda en documentos largos.
- Analisis de video de vigilancia o grabaciones largas: el contexto nativo de 256K y la indexacion a nivel de segundo permiten localizar eventos concretos sin trocear el video.
- Generacion de interfaces a partir de capturas: convierte imagenes o videos en ficheros Draw.io, HTML, CSS y JS, util para prototipado rapido de front-end.
- Asistente visual de campo en el borde: al ejecutarse en Tensix con 62,9 W en un solo chip Blackhole (BFP4), encaja en despliegues empotrados con restricciones de potencia para tareas de reconocimiento de flora, fauna, productos o monumentos.
- Robótica e IA encarnada: el grounding 2D/3D y el juicio de oclusiones proporcionan la base espacial necesaria para planificacion de manipulacion, especialmente en configuraciones de 1 a 4 chips.
- Enrutado de consultas multimodal en backend de bajo coste: con 196,56 tok/s de decodificacion a 4 chips y 162,50 tok/s en contexto de 4K, sirve como primer nivel de un pipeline antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Rendimiento del paquete Tensix sobre Tenstorrent Blackhole (TT-QuietBox 2, p300c, 180 W TDP, batch 1, decodificacion de texto trazada sin MTP, TT-NN 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 10.139,75 | 196,78 | 148,33 | 219,28 | 62,9 | 0,287 |
| bfp4-packed/ | 2 | 10.392,73 | 176,32 | 150,84 | 183,84 | 104,4 | 0,568 |
| bfp4-packed/ | 4 | 9.581,42 | 196,56 | 162,50 | 213,34 | 185,2 | 0,868 |
| bfp8-packed/ | 1 | 9.268,71 | 142,41 | 117,73 | 156,58 | 70,5 | 0,451 |
| bfp8-packed/ | 2 | 9.811,86 | 163,10 | 141,92 | 181,16 | 114,1 | 0,630 |
| bfp8-packed/ | 4 | 10.619,58 | 194,04 | 164,46 | 213,93 | 193,9 | 0,906 |

Fidelidad frente a BF16 (8.188 posiciones, WikiText-2 test y Wikipedia coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL medio | Top-1 |
|---|---|---:|---:|---:|
| bfp4-packed/ | Atencion bfloat8_b, MLP bfloat4_b, resto bf16 | 2,251 | 0,05116 | 88,70% |
| bfp8-packed/ | Atencion y MLP bfloat8_b, resto bf16 | 2,743 | 0,00153 | 97,56% |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM propia: no aplica, el paquete esta disenado para NPU Tensix, no para GPU. Tamanos empaquetados de 2,251 GB (BFP4) y 2,743 GB (BFP8), mas el vision tower y los modulos en bf16.
- Hardware objetivo: Tenstorrent Blackhole (probado en TT-QuietBox 2, p300c de 180 W TDP) y Wormhole, segun la model card; se usaron 1, 2 o 4 chips en las mediciones.
- No cabe en GPU consumer: los pesos no estan en GGUF ni safetensors de inferencia convencional, por lo que no se ejecutan con llama.cpp, Ollama, vLLM o TGI.
- Despliegue: tensix-runner de Xylolabs con las librerias tensix-kernels sobre TT-NN 0.83.0; descarga con hf download filtrando por carpeta (--include "bfp4-packed/*").
- Consumo: de 62,9 W (1 chip, BFP4) a 193,9 W (4 chips, BFP8); energia por token de 0,287 J/tok (1 chip BFP4) a 0,906 J/tok (4 chips BFP8).
- Throughput: prefill pp512 entre 9.268 y 10.619 tok/s; decodificacion tg128 entre 142,41 y 196,78 tok/s; sostenido entre 156,58 y 219,28 tok/s.
- Latencia: no disponible de forma explicita; puede inferirse de los tok/s publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Plataforma | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix (BFP4) | 2B | 256K (base) | bfloat4_b / bfloat8_b + bf16 | Tensix (Blackhole/Wormhole) | Apache 2.0 | 219,28 tok/s sostenido, 0,287 J/tok, Top-1 88,70% vs BF16 |
| Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix (BFP8) | 2B | 256K (base) | bfloat8_b + bf16 | Tensix (Blackhole/Wormhole) | Apache 2.0 | 213,93 tok/s sostenido a 4 chips, Top-1 97,56% vs BF16 |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | 256K, ampliable a 1M | bf16 | GPU, CPU y otros via transformers | Apache 2.0 | no disponible en la informacion proporcionada |
| Qwen3-VL en variantes MoE (familia base) | 2B denso | 256K | bf16 | GPU/cloud | Apache 2.0 | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y sus variantes de familia; no hay datos de modeloscompetidores de terceros en la informacion disponible.

## Limitaciones y advertencias

- El paquete es especifico de hardware Tensix: no es ejecutable en GPU con los runtimes habituales (vLLM, llama.cpp, Ollama, TGI).
- La cuantizacion BFP4 degrada notablemente la fidelidad: Top-1 del 88,70% y KL 0,05116 frente a un 97,56% en BFP8; para tareas sensibles conviene BFP8 o BF16.
- El vision tower, los embeddings, las norms y la cabeza permanecen en bf16, de modo que el ahorro de memoria se concentra en atencion y MLP.
- Riesgo de alucinacion: es un modelo de 2B parametros; en tareas de razonamiento y OCR complejo puede inventar contenido, por lo que se recomienda validacion en produccion.
- Sesgos conocidos: no se documentan en la informacion disponible; al ser un VLM entrenado con datos web, se presume que puede heredar sesgos del dataset base.
- Idiomas soportados: no disponibles para el paquete cuantizado; el base declara OCR en 32 idiomas, sin detalle de cobertura en castellano.
- Licencia Apache 2.0 con ficheros LICENSE y NOTICE que notifican modificaciones (Copyright (c) 2026 Jiyong Youn y Xylolabs Inc.); permite uso comercial con atribucion.
- Proyecto comunitario independiente; no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Blackhole, Wormhole y Tensix son marcas de Tenstorrent.
- Las mediciones corresponden a versiones concretas de tensix-runner (2026-12-16 a 2026-12-21), tensix-kernels (2026-12-14 a 2026-12-17) y TT-NN 0.83.0, con batch 1 y sin MTP, por lo que pueden variar en otras configuraciones.
- El MTP estaba desactivado en las pruebas; con MTP activo el rendimiento podria cambiar y no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Guia del Model Zoo (run guide): https://modelzoo.xylolabs.com/m/qwen3-vl-2b-instruct-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Demo de Qwen3-VL-2B-Instruct en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Qwen3-VL-2B-Instruct
- Diagrama de arquitectura Qwen3-VL: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_arc.jpg
- Papers referenciados en los tags del repo: arXiv:2505.09388, arXiv:2502.13923, arXiv:2409.12191, arXiv:2308.12966
