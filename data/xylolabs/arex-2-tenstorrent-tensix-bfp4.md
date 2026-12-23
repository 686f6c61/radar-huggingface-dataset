# Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4

## Resumen

AREX-2-Tenstorrent-Tensix-BFP4 es una distribucion cuantizada de BAAI/AREX-2, un fine-tune orientado a agentes derivado de Qwen/Qwen3.8-27B, empaquetada por Xylolabs especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo se distribuye como tiles Tensix empaquetados con una precision por carpeta, empleando formatos de coma flotante por bloques (bfloat4_b y bfloat8_b) para reducir la huella de memoria en aceleradores Tenstorrent.

La variante BFP4 empaqueta atencion, DeltaNet y MLP en bfloat4_b, mantiene la LM head en bfloat8_b y el resto en bf16, ocupando 18,572 GB empaquetados. Segun el autor, la divergencia media medida como KL frente a BF16 es de 0,03640 sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano, en modo plano y con plantilla de chat. Es relevante porque demuestra un flujo de cuantizacion de bajo bit para NPU no-GPU con verificacion numerica y metricas de rendimiento publicadas sobre Blackhole.

El pipeline declarado es image-text-to-text, por lo que el modelo base incorpora capacidad multimodal de imagen y texto. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas DeltaNet (derivado de Qwen/Qwen3.8-27B, fine-tune de agentes BAAI/AREX-2) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en formato block floating point; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL incluye WikiText-2 en ingles y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (bfp4-packed/, bfp8-packed/); desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de BAAI/AREX-2, que a su vez es un fine-tune de agentes de Qwen/Qwen3.8-27B. La arquitectura combina capas de atencion con capas DeltaNet, un mecanismo de atencion lineal recurrente, junto con bloques MLP estandar. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta distribucion es el empaquetado en tiles Tensix con precisiones block floating point por capa: atencion, DeltaNet y MLP en bfloat4_b o bfloat8_b, LM head en bfloat8_b y el resto en bf16. El autor reporta una divergencia KL media de 0,03640 para BFP4 y 0,00082 para BFP8 frente a BF16, medida sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat. La coincidencia greedy-32 con transformers es de 32/32 en todas las filas medidas, con PCC por capa >= 0,999972.

## Capacidades

- Generacion de texto y razonamiento en el modelo base (Qwen3.8-27B fine-tuneado para agentes).
- Procesamiento de imagen y texto (pipeline image-text-to-text); el soporte de imagen en Blackhole requiere tensix-runner v0.2.0 o superior con la opcion --image.
- Capacidades de agente y razonamiento multi-paso heredadas del fine-tune de agentes BAAI/AREX-2.
- Soporte multilingue: no disponible como lista cerrada; la evaluacion incluye ingles y coreano.
- Ejecucion nativa en NPU Tenstorrent Wormhole y Blackhole mediante tensix-runner y tensix-kernels sobre TT-NN 0.83.0.
- Desempaquetado a BF16 para inspeccion o reutilizacion con tensix-bfp-gptq.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en NPU Tenstorrent Blackhole: despliegue de un modelo de ~27B en TT-QuietBox 2 con 1, 2 o 4 chips, usando bfp4-packed para maximizar throughput (hasta 45,73 tok/s en tg128 con 4 chips) o bfp8-packed cuando se prioriza fidelidad numerica (KL 0,00082).
- Servicio de agentes en entornos con restriccion energetica: con 77,9 W y 3,529 J/tok en 1 chip Blackhole en BFP4, el modelo es adecuado para cargas de agentes donde el consumo por token es un criterio de seleccion.
- Asistentes multimodales imagen-texto: el pipeline image-text-to-text permite consultas sobre imagenes acompanadas de texto en Blackhole con tensix-runner >= v0.2.0.
- Evaluacion de cuantizacion de bajo bit: el par BFP4/BFP8 con metricas KL publicadas sirve como referencia para estudiar el impacto de bfloat4_b en capas de atencion, DeltaNet y MLP.
- Prototipado de pipelines de razonamiento multi-paso: el fine-tune de agentes de AREX-2 permite tareas de planificacion y ejecucion de pasos encadenados sobre la NPU.
- Investigacion en atencion lineal: las capas DeltaNet del modelo base permiten estudiar el comportamiento de mecanismos recurrentes bajo cuantizacion block floating point.
- Desempaquetado y reutilizacion de pesos: el flujo tensix-bfp-gptq unpack permite obtener pesos BF16 para analisis, fine-tuning o conversion a otros formatos.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 1.008,12 | 21,45 | 20,99 | 22,08 | 77,9 | 3,529 |
| bfp4-packed/ | 2 | 1.599,82 | 31,85 | 31,36 | 33,58 | 143,4 | 4,270 |
| bfp4-packed/ | 4 | 1.785,25 | 45,73 | 45,41 | 52,70 | 264,6 | 5,020 |
| bfp8-packed/ | 2 | 1.348,05 | 23,17 | 22,89 | 24,03 | 148,3 | 6,171 |
| bfp8-packed/ | 4 | 2.017,04 | 37,83 | 36,58 | 40,35 | 277,1 | 6,869 |

Fidelidad frente a BF16:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| bfp4-packed/ | Atencion, DeltaNet y MLP en bfloat4_b; LM head en bfloat8_b; resto bf16 | 18,572 | 0,03640 |
| bfp8-packed/ | Atencion, DeltaNet y MLP en bfloat8_b; resto bf16 | 31,927 | 0,00082 |

La KL se mide sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta empaquetado para NPU Tenstorrent (Wormhole y Blackhole), no para GPU. El tamano empaquetado es de 18,572 GB en bfp4-packed y 31,927 GB en bfp8-packed.
- GPU recomendadas: no disponible; el despliegue declarado es exclusivamente sobre NPU Tensix.
- Consumer GPU: no disponible; no se documenta ejecucion en GPU consumer.
- Opciones de despliegue: tensix-runner (v0.2.0 o superior para imagen), tensix-kernels, TT-NN 0.83.0, tt-metal, tt-forge; desempaquetado a BF16 con tensix-bfp-gptq.
- Throughput y latencia: en Blackhole p300c con 1 chip BFP4, pp512 de 1.008,12 y tg128 de 21,45 tok/s; con 4 chips, pp512 de 1.785,25 y tg128 de 45,73 tok/s. En BFP8 con 4 chips, pp512 de 2.017,04 y tg128 de 37,83 tok/s.
- Consumo: 77,9 W (1 chip BFP4) hasta 277,1 W (4 chips BFP8); 3,529 J/tok en el caso mas eficiente y 6,869 J/tok en el menos eficiente.
- Coincidencia numerica: greedy-32 coincide 32/32 con transformers en todas las filas, con PCC por capa >= 0,999972.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Plataforma | Licencia |
|---|---|---|---|---|---|
| AREX-2-Tenstorrent-Tensix-BFP4 (este) | no disponible (base Qwen3.8-27B) | no disponible | bfloat4_b / bfloat8_b / bf16 | NPU Tenstorrent Wormhole y Blackhole | Apache 2.0 |
| BAAI/AREX-2 | no disponible | no disponible | BF16 (modelo base) | GPU/CPU | Apache 2.0 |
| Qwen/Qwen3.8-27B | 27B (segun nombre) | no disponible | no disponible | GPU/CPU | no disponible en la informacion |

No se dispone de datos de benchmarks academicos ni de contexto para comparar rendimiento entre estas variantes. La comparativa se limita a plataforma de ejecucion, formato de pesos y licencia.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,03640 frente a BF16, ordenes de magnitud mayor que la de BFP8 (0,00082); para tareas sensibles a la fidelidad numerica conviene usar bfp8-packed.
- El modelo esta empaquetado para NPU Tenstorrent; no se documenta soporte en GPU ni en CPU, por lo que no es directamente desplegable en infraestructura convencional sin desempaquetar a BF16.
- El soporte de imagen en Blackhole requiere tensix-runner v0.2.0 o superior; versiones anteriores no cubren la entrada multimodal.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse en el fichero NOTICE.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo a partir de el.
- Las metricas de rendimiento corresponden a builds concretos de tensix-runner (2026-12-15 a 2026-12-18), tensix-kernels (2026-12-14 a 2026-12-17) y TT-NN 0.83.0; pueden variar con otras versiones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo Qwen de referencia: https://huggingface.co/Qwen/Qwen3.8-27B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/arex-2-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
