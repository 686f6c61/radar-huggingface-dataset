# Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix

## Resumen

Ling-3.0-tiny-Tenstorrent-Tensix es una version cuantizada del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo emplea una arquitectura hibrida denominada "bailing_hybrid" en la documentacion, combinando atencion lineal (KDA) con atencion multi-cabeza latente (MLA) y capas MLP densas con mezcla de expertos, tal como se deduce de la descripcion del empaquetado de pesos.

La relevancia de esta publicacion reside en que traslada un modelo de lenguaje de la familia Ling a hardware de inferencia especifico de Tenstorrent, mediante cuantizacion en formato block-floating-point bfloat4_b (BFP4) para las capas de atencion KDA y MLA, los MLP densos y los expertos, y el LM head, manteniendo el resto en bf16 o float32. El repositorio ocupa 15,8 GB y el paquete cuantizado empaquetado ocupa 4,794 GB, con una divergencia media de KL de 0,0903 frente al modelo BF16 de referencia sobre 16.276 posiciones de texto en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida "bailing_hybrid" (KDA + MLA + MLP denso y expertos), segun los tags y el paquete de pesos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) para KDA, MLA, MLP denso, expertos y LM head; bf16/float32 para el resto |
| Idiomas soportados | no disponible (la evaluacion de KL cubre ingles y coreano) |
| Licencia | MIT (el codigo de modelado original conserva cabecera Apache-2.0) |
| Formato de pesos | safetensors empaquetados para Tensix (carpeta `bfp4/`) |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.0-tiny, sobre el que Xylolabs aplica una cuantizacion post-entrenamiento en formato block-floating-point bfloat4_b. Segun la model card, las capas cuantizadas en BFP4 son KDA (atencion lineal), MLA (atencion multi-cabeza latente), los MLP densos, los expertos y el LM head; el resto de tensores permanecen en bf16 o float32. El proceso de empaquetado para Tensix incluye excepciones especificas en `q_b_proj` y `kv_a_proj_with_mqa` de las capas 3, 7, 11, 15, 19 y 23, donde se conservan las primeras 128 filas (o 512 filas en `kv_a_proj_with_mqa`) y se reordenan las ultimas 64 filas en indices pares seguidos de impares, permutacion que debe respetarse al construir los pares rotatorios.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La model card no documenta innovaciones adicionales del modelo base mas alla de la propia arquitectura hibrida y del proceso de cuantizacion BFP4 orientado a las NPU Tensix.

## Capacidades

- Generacion de texto en ingles y coreano (idiomas cubiertos por la evaluacion de KL).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base inclusionAI/Ling-3.0-tiny, no detalladas en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a los idiomas evaluados (ingles y coreano); no se detalla la cobertura completa.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en NPU Tenstorrent Blackhole p300c: el modelo esta empaquetado para ejecutarse con tensix-runner sobre TT-QuietBox 2, con un consumo medido de 38,3 W y 2,102 J/token en decodificacion de 512 tokens, lo que lo hace adecuado para despliegues de bajo consumo energetico.
- Servicio de generacion de texto en ingles y coreano: el modelo mantiene una divergencia media de KL de 0,0903 respecto al BF16, suficiente para tareas de generacion conversacional y resumen en esos dos idiomas.
- Prototipado en hardware Tenstorrent Wormhole y Blackhole: util para equipos que evaluan el rendimiento de modelos Ling sobre NPU Tensix antes de escalar a modelos mayores.
- Despliegue en entornos con restricciones de memoria: el paquete BFP4 ocupa 4,794 GB, frente a los 15,8 GB del repositorio completo, lo que permite ejecutar el modelo en chips con memoria limitada.
- Evaluacion de cuantizacion BFP4: el modelo sirve como referencia para medir el impacto de la cuantizacion block-floating-point en modelos hibridos con atencion lineal y MLA.
- Integracion en pipelines de investigacion sobre atencion lineal: al conservar la arquitectura KDA y MLA, permite estudiar el comportamiento de estas capas en hardware especifico.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, limite de 180 W), con tensix-runner `9321318`, ttnn 0.83.0, un usuario, decodificacion sin trazas y media de 3 ejecuciones:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4/` | 1 | 285,93 | 18,04 | 18,25 | 18,22 | 38,3 | 2,102 |

Calidad de cuantizacion:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---:|---:|
| `bfp4/` | BFP4 (bfloat4_b) | 4,794 | 0,0903 |

La KL se calcula sobre 16.276 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un limite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el paquete BFP4 empaquetado ocupa 4,794 GB; el repositorio completo ocupa 15,8 GB.
- GPU/NPU recomendadas: Tenstorrent Blackhole p300c y Wormhole (NPU Tensix); no se documenta soporte para GPU NVIDIA o AMD en esta publicacion.
- Cabe en GPU consumer: no disponible; el modelo esta orientado a NPU Tensix, no a GPU consumer.
- Opciones de despliegue: tensix-runner (repositorio XylolabsInc/tensix-runner) con ttnn 0.83.0; para el codigo original se requiere Transformers 4.57.1, flash-linear-attention 0.4.2 y dependencias CUDA/FLA con `trust_remote_code=True`.
- Latencia y throughput: 285,93 tok/s en prefill pp512 y 18,04 tok/s en decodificacion tg128 d0 en un Blackhole p300c; 38,3 W de potencia y 2,102 J/token en decodificacion de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Tenstorrent-Tensix (BFP4) | no disponible | no disponible | 18,04 tok/s tg128 en Blackhole p300c; KL 0,0903 vs BF16 | MIT | Hugging Face, 51 descargas |
| inclusionAI/Ling-3.0-tiny (BF16) | no disponible | no disponible | Referencia de calidad (KL 0) | no disponible | Hugging Face |
| Referencia Q4_K_M | no disponible | no disponible | Limite de KL media 1,5x la referencia | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria mas alla del modelo base y la referencia Q4_K_M mencionada en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el modelo base puede heredar sesgos de sus datos de entrenamiento, no especificados.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; la cuantizacion BFP4 introduce una divergencia media de KL de 0,0903 frente al BF16, lo que puede afectar a la fidelidad de las respuestas.
- Limitaciones de contexto o idioma: la evaluacion de KL solo cubre ingles y coreano; no se documenta la longitud de contexto soportada.
- Restricciones de licencia: licencia MIT para los pesos; el codigo de modelado original conserva cabecera Apache-2.0 y los scripts de Xylolabs tienen su propia licencia en `LICENSE-CODE`. Es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.
- Caveats para produccion: el modelo esta empaquetado especificamente para NPU Tensix (Wormhole, Blackhole) y requiere tensix-runner y ttnn 0.83.0; el empaquetado impone una permutacion concreta de filas en `q_b_proj` y `kv_a_proj_with_mqa` de las capas 3, 7, 11, 15, 19 y 23 que debe respetarse en cualquier implementacion. El codigo original requiere `trust_remote_code=True` y dependencias CUDA/FLA, lo que limita su portabilidad fuera de Tensix.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
