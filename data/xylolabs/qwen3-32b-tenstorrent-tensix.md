# Xylolabs/Qwen3-32B-Tenstorrent-Tensix

## Resumen

Qwen3-32B-Tenstorrent-Tensix es una distribucion cuantizada de Qwen/Qwen3-32B preparada por Xylolabs para ejecutarse en aceleradores Tenstorrent de arquitectura Tensix, en concreto las NPU Blackhole. El paquete contiene los pesos del modelo de 32.000 millones de parametros convertidos a formato block-floating-point bfloat4_b en el directorio `bfp4-packed/`, con las capas de atencion y MLP en 4 bits y el resto en bf16. El repositorio ocupa 20,678 GB empaquetados, frente a los aproximadamente 64 GB de un checkpoint bf16 equivalente.

El modelo resuelve el problema de servir LLMs de 32B sobre hardware Tenstorrent sin GPU NVIDIA: el autor publica kernels (`tensix-kernels`) y un runtime (`tensix-runner`) para cargar los tiles Tensix directamente y ejecutar decodificacion codiciosa. La ficha es relevante para equipos que evaluan inferencia de modelos abiertos en NPU no convencionales, ya que incluye medidas de prefill y decode por chip (1, 2 y 4 chips) y una evaluacion de degradacion por cuantizacion (KL media de 0,0533 frente a BF16 y top-1 del 90,61 % en 16.240 posiciones de WikiText-2 y Wikipedia coreana).

Los datos disponibles no indican longitud de contexto, numero de tokens de entrenamiento ni idiomas declarados en los metadatos del repositorio; la arquitectura hereda la de Qwen3-32B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-32B (detalles finos no disponibles en la informacion) |
| Parametros totales | 32B (modelo base Qwen3-32B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (block-floating-point 4 bits) en atencion y MLP; bf16 en el resto |
| Idiomas soportados | no disponible (el modelo base Qwen3 cubre multitud de idiomas; no declarado en el repo) |
| Licencia | Apache 2.0 (igual que el modelo base; modificaciones documentadas en `NOTICE`) |
| Formato de pesos | safetensors en tiles Tensix empaquetados (`bfp4-packed/`); desempaquetado a BF16 mediante `tensix-bfp-gptq` |
| Tamano del repositorio | 20,678 GB (empaquetado) |
| Hardware objetivo | Tenstorrent Blackhole (TT-QuietBox 2), stack TT-NN 0.83.0 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No hay entrenamiento propio: se trata de una cuantizacion post-entrenamiento (PTQ) con GPTQ y formato block-floating-point aplicada a los pesos de Qwen/Qwen3-32B. Las capas de atencion y MLP usan el tipo `bfloat4_b`; el resto de pesos permanece en `bf16`. Los tensores se empaquetan como tiles Tensix para evitar reordenamientos en tiempo de ejecucion y se distribuyen en la carpeta `bfp4-packed/`, con una copia de referencia BF16 obtenible con la herramienta `tensix-bfp-gptq`.

La evaluacion de calidad de la cuantizacion cubre 16.240 posiciones de los conjuntos WikiText-2 test y Wikipedia coreana, en modo texto plano y con plantilla de chat: la KL media frente a BF16 es 0,0533 y el top-1 es 90,61 %. En el lado de ejecucion, el runtime `tensix-runner` con `tensix-kernels` realiza decodificacion trazada en modo plain batch 1 con MTP desactivado; el autor reporta coincidencia de generacion greedy de 32 tokens con transformers en 1, 2 y 4 chips (31+1, 30+2 y 31+1 de 32 respectivamente) y un PCC por capa >= 0,999946.

## Capacidades

- Generacion de texto autoregresiva en ingles y multilingual heredada de Qwen3-32B (no declarada explicitamente en el repo).
- Razonamiento y conocimiento general propio de un modelo de 32B, sujeto a la degradacion introducida por la cuantizacion en 4 bits.
- Generacion de codigo y matematicas como capacidades del modelo base (sin benchmarks propios en la informacion disponible).
- Plantillas de chat: la evaluacion de cuantizacion incluye modo chat-templated, lo que indica soporte de formato conversacional.
- Decodificacion greedy reproducible frente a transformers en el runtime de Tenstorrent.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Servicio de generacion de texto sobre TT-QuietBox 2: desplegar Qwen3-32B en 1, 2 o 4 chips Blackhole con 22,9, 37,2 o 42,9 tok/s en decode tg128 y 1.086, 1.867 o 2.393 tok/s en prefill pp512, evitando depender de GPU.
- Prototipado de inferencia en NPU Tenstorrent: usar `tensix-runner` y `tensix-kernels` para validar pipelines TT-NN con un modelo grande cuantizado y medir paridad frente a transformers.
- Investigacion sobre cuantizacion block-floating-point: reutilizar las metricas KL y top-1 publicadas como linea base para comparar esquemas bf16/bfloat4_b en atencion y MLP.
- Evaluacion energetica de despliegues: los datos de potencia (90,4 W a 1 chip, 163,3 W a 2, 271,7 W a 4) y de energia por token (3,879 a 5,984 J/tok) permiten dimensionar coste electrico por peticion.
- Laboratorios con restricciones de suministro de GPU: servir un 32B en un entorno de 20,7 GB de pesos empaquetados en hardware alternativo con licencia Apache 2.0.
- Reproducibilidad y auditoria: gracias a la coincidencia greedy con transformers y a las licencias permisivas, el paquete sirve para validar que una implementacion custom de kernels numericos no altera la salida.

## Benchmarks y rendimiento

Calidad tras cuantizacion (16.240 posiciones, WikiText-2 test + Wikipedia coreana, plano y chat):

| Metrica | Valor |
|---|---:|
| KL media frente a BF16 | 0,0533 |
| Top-1 (%) | 90,61 |

Rendimiento en Blackhole p300c (limite de placa 180 W), batch 1, decode trazado plain, MTP off:

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.085,94 | 22,92 | 21,14 | 23,30 | 90,4 | 3,879 |
| 2 | 1.866,56 | 37,23 | 33,82 | 38,66 | 163,3 | 4,224 |
| 4 | 2.392,81 | 42,90 | 39,28 | 45,40 | 271,7 | 5,984 |

Verificacion numerica: generacion greedy de 32 tokens coincidente con transformers (31+1/32 con 1 chip, 30+2/32 con 2, 31+1/32 con 4); PCC por capa >= 0,999946.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo documentado: Tenstorrent Blackhole en TT-QuietBox 2, con configuraciones de 1, 2 y 4 chips (TP2 y TP4 con `FABRIC_1D_RING` en el caso de 4 chips).
- Software: TT-NN 0.83.0, `tensix-runner` (fuentes del 15, 16 y 17 de diciembre de 2026 para 1c, 2c y 4c) y `tensix-kernels` branch v0.3.0 (fuentes del 14 de diciembre de 2026).
- Espacio en disco: 20,678 GB para `bfp4-packed/`; la copia desempaquetada a BF16 ocupa sustancialmente mas (tamano no disponible).
- VRAM/HBM: no disponible en la informacion; el modelo se ejecuta sobre memoria de las NPU Blackhole, no sobre GPU.
- GPU consumer: no aplica segun la documentacion; no se describe ruta de ejecucion en RTX 4090 ni en GPU NVIDIA.
- Alternativas de despliegue mencionadas: solo `tensix-runner` con `tensix-kernels`; no se documenta vLLM, llama.cpp, Ollama ni TGI para estos pesos empaquetados.
- Latencia y throughput: ver tabla de benchmarks. El escalado de 1 a 4 chips muestra rendimiento sublineal en decode (22,92 a 42,90 tok/s tg128) y un aumento de energia por token de 3,879 a 5,984 J/tok.
- Nota de eficiencia: 4 chips consumen 271,7 W frente a 90,4 W con 1 chip, con rendimiento sostenido de 45,40 frente a 23,30 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|---|
| Qwen3-32B-Tenstorrent-Tensix (este repo) | 32B | no disponible | bfloat4_b + bf16 | Tenstorrent Blackhole | Apache 2.0 | 45,40 tok/s sostenidos y 2.393 tok/s prefill en 4 chips; KL 0,0533 |
| Qwen/Qwen3-32B (modelo base) | 32B | no disponible | bf16 | GPU | Apache 2.0 | no disponible en esta informacion |
| Otras cuantizaciones de Qwen3-32B (GPTQ/GGUF) | 32B | no disponible | no disponible | GPU / CPU | Apache 2.0 | no disponible en esta informacion |

Datos de alternativas y comparativas cruzadas no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva a 4 bits: la KL media de 0,0533 y el top-1 del 90,61 % implican aproximadamente un 9,4 % de discrepancias de prediccion frente a BF16; en tareas sensibles (codigo, matematicas, tool calling) la degradacion puede ser mayor que la medida en WikiText-2 y Wikipedia coreana.
- Evaluacion de calidad limitada a 16.240 posiciones en dos conjuntos; no hay MMLU, HumanEval, GSM8K ni otros benchmarks estandar para este paquete.
- El modo de evaluacion y ejecucion es decodificacion greedy batch 1 con MTP desactivado; el rendimiento con batching dinamico, sampling y mayor concurrencia no esta documentado.
- Dependencia de un stack muy especifico (TT-NN 0.83.0, versiones concretas de `tensix-runner` y `tensix-kernels`); cambios de version pueden romper la reproducibilidad reportada.
- El formato es propietario del ecosistema Tensix (`bfp4-packed/`) y no es directamente consumible por vLLM, llama.cpp, Ollama o TGI; requiere desempaquetado a BF16 para otros runtimes.
- Metadatos del repo sin idiomas declarados; el comportamiento multilingue no esta verificado para este paquete cuantizado.
- Licencia Apache 2.0 con esfera permisiva para uso comercial, pero el autor declara que es un proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.
- Riesgo de alucinacion inherente a LLMs de 32B, agravado por la cuantizacion; no hay evaluacion de bias ni de seguridad en la informacion disponible.
- El repositorio presenta 0 descargas y 0 likes, por lo que no existe evidencia publica de uso en produccion a la fecha de actualizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-32B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-32b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del repo: https://huggingface.co/Xylolabs/Qwen3-32B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-32B-Tenstorrent-Tensix/blob/main/LICENSE
- Aviso de modificaciones: https://huggingface.co/Xylolabs/Qwen3-32B-Tenstorrent-Tensix/blob/main/NOTICE
