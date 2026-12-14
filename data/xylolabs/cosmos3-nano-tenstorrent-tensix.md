# Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix

## Resumen

Cosmos3-Nano-Tenstorrent-Tensix es una cuantizacion del modelo nvidia/Cosmos3-Nano realizada por Xylolabs para su ejecucion en NPUs Tensix de Tenstorrent. El repositorio contiene unicamente la torre de texto del modelo base: se han eliminado el generador, el codificador de vision, el VAE de video y el tokenizador de audio. Los pesos se almacenan como tiles Tensix en formatos de bloque de coma flotante bfloat4_b y bfloat8_b, listos para cargarse con la herramienta tensix-runner.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion especifico para hardware no GPU (Blackhole de Tenstorrent), con metricas de divergencia KL frente a BF16 y cifras de rendimiento medidas en un TT-QuietBox 2. El modelo base Cosmos3-Nano de NVIDIA se inicializa a partir de Qwen3-VL-8B, segun la Tabla 2 del paper Cosmos 3, por lo que hereda la arquitectura transformer de Qwen3-VL y su licencia Apache 2.0 subyacente.

El repositorio ocupa 13,8 GB e incluye dos carpetas empaquetadas: text-bfp4-packed (6,409 GB) y text-bfp8-packed (9,881 GB). La licencia declarada es OpenMDW-1.1, la misma del modelo base, con la licencia Apache 2.0 heredada de Qwen3-VL incluida en el archivo UPSTREAM_QWEN_LICENSE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-VL-8B, inicializacion del modelo base Cosmos3-Nano) |
| Parametros totales | no disponible (el modelo base se inicializa desde Qwen3-VL-8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) en atencion y MLP, resto bf16; bfloat8_b (BFP8) en atencion y MLP, resto bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | openmdw-1.1 (con Apache 2.0 heredada de Qwen3-VL) |
| Formato de pesos | Tiles Tensix empaquetados (tensix_pack.json, quant4.json); descomprimibles a bf16 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del modelo base nvidia/Cosmos3-Nano, que a su vez se inicializa desde Qwen3-VL-8B segun la Tabla 2 del paper Cosmos 3. La arquitectura subyacente es un transformer denso con atencion y capas MLP; en esta version solo se conserva la torre de texto, eliminando el generador, el codificador de vision, el VAE de video y el tokenizador de audio del modelo original.

La cuantizacion aplica formatos de bloque de coma flotante (block floating point) bfloat4_b y bfloat8_b a las capas de atencion y MLP, manteniendo el resto en bf16. Los pesos se almacenan como tiles Tensix nativos. La calidad de la cuantizacion se mide con divergencia KL sobre 16.272 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat: 0,03028 para BFP4 y 0,00078 para BFP8. No se dispone de informacion sobre el proceso de entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation y el modelo responde a prompts de texto plano.
- Razonamiento y conocimiento general: heredado del modelo base Cosmos3-Nano (inicializado desde Qwen3-VL-8B).
- Soporte multilingue: la evaluacion KL incluye ingles y coreano, lo que sugiere cobertura al menos en esos idiomas; no se detalla la lista completa.
- Ejecucion en hardware Tenstorrent: disenado para NPUs Tensix (Blackhole), con carga via tensix-runner.
- Conversion a Transformers: los pesos pueden descomprimirse a bf16 con tensix_bfp.packed para su uso en el ecosistema Hugging Face.
- Capacidades de vision, audio o video: no disponibles en esta version (torres eliminadas).
- Tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de texto en NPUs Tenstorrent: el modelo esta disenado para ejecutarse en Blackhole con tensix-runner, lo que permite desplegar generacion de texto en hardware no GPU con bajo consumo (61,7 W en decode con BFP4).
- Evaluacion de cuantizacion en hardware alternativo: util para investigadores que comparan la calidad de BFP4 y BFP8 frente a BF16 mediante divergencia KL en un modelo de 8B.
- Despliegue en entornos con restricciones energeticas: el consumo medido de 61,7 W (BFP4) y 68,2 W (BFP8) en decode lo hace adecuado para instalaciones donde la potencia es limitada.
- Prototipado de pipelines de texto en Transformers: la opcion de descomprimir a bf16 permite usar el modelo con la libreria Transformers estandar para validacion y comparacion.
- Generacion de texto en ingles y coreano: la evaluacion KL cubre ambos idiomas, por lo que es adecuado para aplicaciones bilingues en esos mercados.
- Benchmarking de latencia en prefill y decode: las metricas publicadas (pp512, tg128, tiempo al primer token) permiten usar el modelo como referencia para comparar configuraciones de hardware Tensix.
- Investigacion sobre formatos de bloque de coma flotante: el repositorio sirve como caso practico de cuantizacion BFP4/BFP8 con metricas de fidelidad publicadas.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip p300c, batch 1, decode trazado, relojes de fabrica, media de 3 ejecuciones con tensix-runner:

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| text-bfp4-packed | 4.734 | 108,2 | 30,9 | 29,0 | 61,7 |
| text-bfp8-packed | 4.542 | 112,7 | 28,0 | 26,4 | 68,2 |

Calidad de cuantizacion (divergencia KL frente a BF16, 16.272 posiciones):

| Carpeta | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---:|---:|
| text-bfp4-packed | 6,409 | 0,03028 |
| text-bfp8-packed | 9,881 | 0,00078 |

En dispositivo, 32 tokens greedy coinciden con Transformers sobre los mismos pesos, y las capas 0, 18 y 35 coinciden con PCC de al menos 0,99998. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo se ejecuta en NPUs Tensix, no en GPU. El tamano empaquetado es de 6,409 GB (BFP4) y 9,881 GB (BFP8).
- GPU recomendadas: no disponible; el modelo esta disenado para Tenstorrent Blackhole (TT-QuietBox 2, placa p300c).
- Compatibilidad con GPU de consumo: no disponible; no se menciona soporte para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: tensix-runner (version e4361257 o posterior) para ejecucion en Tensix; descompresion a bf16 con tensix_bfp.packed de tensix-bfp-gptq para su uso en Transformers.
- Latencia y throughput: prefill pp512 de 4.734 tok/s (BFP4) y 4.542 tok/s (BFP8); decode tg128 de 30,9 tok/s (BFP4) y 28,0 tok/s (BFP8); primer token en 108,2 ms (BFP4) y 112,7 ms (BFP8) con prompt de 512 tokens.
- Consumo: 61,7 W (BFP4) y 68,2 W (BFP8) en decode.
- Requisitos de software: TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix | no disponible (base Qwen3-VL-8B) | no disponible | BFP4, BFP8 | openmdw-1.1 + Apache 2.0 | Tenstorrent Blackhole |
| nvidia/Cosmos3-Nano | no disponible (base Qwen3-VL-8B) | no disponible | bf16 original | openmdw-1.1 | GPU |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | bf16, GPTQ, AWQ | Apache 2.0 | GPU |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no se dispone de datos de rendimiento de los competidores para comparar directamente.

## Limitaciones y advertencias

- Solo torre de texto: se han eliminado el generador, el codificador de vision, el VAE de video y el tokenizador de audio, por lo que no soporta tareas multimodales del modelo base.
- Divergencia de cuantizacion: BFP4 presenta una KL media de 0,03028, notablemente superior a la de BFP8 (0,00078); puede afectar a la calidad en tareas sensibles.
- Dependencia de hardware especifico: requiere NPUs Tensix de Tenstorrent y la herramienta tensix-runner; no es ejecutable directamente en GPU sin descomprimir a bf16.
- Idiomas: la evaluacion solo cubre ingles y coreano; no se detalla la cobertura del resto de idiomas.
- Licencia: OpenMDW-1.1 con Apache 2.0 heredada de Qwen3-VL; es necesario revisar ambas para uso comercial.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Sesgos: no se han documentado sesgos conocidos en la informacion proporcionada.
- Contexto: no se especifica la longitud de contexto soportada.
- Formato de pesos propietario: los tiles Tensix requieren herramientas especificas; la conversion a bf16 es posible pero anade un paso.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Paper Cosmos 3: https://arxiv.org/html/2606.02800v2
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia upstream Qwen: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
- Model card de Qwen3-VL-8B: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
