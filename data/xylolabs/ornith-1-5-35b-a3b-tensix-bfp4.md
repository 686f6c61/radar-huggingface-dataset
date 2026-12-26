# Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4

## Resumen

Ornith 1.5 35B A3B Tensix BFP4 es una cuantizacion del modelo de texto ornith-ai/Ornith-1.5-35B-A3B realizada por Xylolabs para su ejecucion en aceleradores NPU Tensix de Tenstorrent (chips Wormhole y Blackhole). El modelo base es un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, heredero de componentes Qwen3.5 bajo licencia Apache 2.0. Esta variante cuantizada emplea formato de bloque flotante (block-floating-point) propio de Tensix: `bfloat4_b` para los expertos enrutados, `bfloat8_b` para atencion, expertos compartidos y cabeza LM, y BF16 para el resto de tensores.

La relevancia de esta ficha radica en que permite desplegar un modelo MoE de 35B en hardware no-GPU de bajo consumo: los numeros publicados indican hasta 107,85 tok/s sostenidos en decodificacion con 4 chips Blackhole a 185,7 W, lo que supone 1,722 J por token. La cuantizacion mantiene una divergencia KL media frente al BF16 de 0,058 en 8.188 posiciones de texto en ingles y coreano. Es un caso de uso muy especifico: inferencia local o de borde sobre hardware Tenstorrent, no sobre CUDA.

El alcance del recuento de parametros no esta verificado por la plataforma; las cifras de tamano deben tomarse como orientativas segun lo declarado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (heredada de Qwen3.5 segun el autor) |
| Parametros totales | 35B (alcance sin verificar) |
| Parametros activos | 3B (A3B en el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (expertos enrutados), `bfloat8_b` (atencion, expertos compartidos, LM head), BF16 (resto); formato block-floating-point en tiles Tensix |
| Idiomas soportados | Ingles y coreano |
| Licencia | MIT (upstream), con componentes Qwen3.5 bajo Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`text-bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de transformer con mezcla de expertos: una capa de enrutamiento selecciona un subconjunto de expertos por token, lo que permite tener 35B de parametros totales con solo 3B activos en cada paso de inferencia. Los componentes heredados de Qwen3.5 se distribuyen bajo Apache 2.0, mientras que el modelo declarado se publica bajo MIT. El archivo `NOTICE` del repositorio detalla la herencia y los cambios aplicados al modelo original.

La cuantizacion la realiza Xylolabs mediante la herramienta `tensix-bfp-gptq`, que convierte los tensores a formatos de bloque flotante nativos de Tenstorrent: los expertos enrutados se almacenan en `bfloat4_b` de 4 bits y las capas sensibles (atencion, expertos compartidos y cabeza LM) en `bfloat8_b` de 8 bits, dejando el resto en BF16. Los tensores se empaquetan como tiles Tensix para su carga directa por `tensix-runner`. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento y generacion de codigo, por el origen del modelo base.
- Modo decodificacion trazada con coincidencia exacta frente a decodificacion eager en 32/32 tokens greedy, segun los datos del autor.
- Ejecucion distribuida por tensor-parallelism: 1, 2 o 4 chips Blackhole.
- Desempeno de decodificacion de hasta 107,85 tok/s sostenidos en configuracion de 4 chips.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia local en appliances con NPUs Tenstorrent: el modelo se despliega con `tensix-runner` en 1 a 4 chips Blackhole, usando `--chips 4`, para generar texto en estaciones de trabajo sin GPU; el bajo consumo (185,7 W a plena carga) reduce coste energetico por token a 1,722 J.
- Inferencia en entornos de borde o placas industriales: al ejecutarse sobre Blackhole `p300c` de 180 W TDP, encaja en carcasas con presupuesto termico limitado.
- Generacion de texto en lote con prefill rapido: en configuracion de 4 chips el prefill pp512 alcanza 2.837,61 tok/s, adecuado para procesar prompts largos en pipelines de extraccion o clasificacion.
- Aplicaciones multilingues ingles-coreano: el modelo declara ambos idiomas como soportados y la cuantizacion fue validada con texto crudo en ambos (KL media de 0,058).
- Evaluacion comparativa de cuantizacion: el repositorio incluye `BENCHMARKS.md` con comparativas frente a BF16, util para equipos que investiguen tecnicas de cuantizacion en formatos de bloque flotante.
- Integracion como nodo en un cluster heterogeneo: combinando 2 o 4 chips se amortiza el coste del modelo (21,2 GB empaquetado) con throughput de prefills superior a 2.200 tok/s en configuracion de 2 chips.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 1.441,02 | 76,14 | 75,35 | no disponible | no disponible | no disponible |
| 2 | 2.219,78 | 105,12 | 104,16 | no disponible | no disponible | no disponible |
| 4 | 2.837,61 | 95,27 | 93,54 | 107,85 | 185,7 | 1,722 |

Calidad de cuantizacion: KL media de 0,058006 frente a BF16 sobre 8.188 posiciones de texto crudo en ingles y coreano. No se publican resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tensix de Tenstorrent (Blackhole `p300c` y, segun la etiqueta del repositorio, `tensix`). No se ejecuta sobre GPU convencionales CUDA en el formato `text-bfp4-packed/`.
- Tamano empaquetado: 21,242 GB en `text-bfp4-packed/`, repartido en 1, 2 o 4 chips.
- Memoria por chip: no disponible en la informacion proporcionada; el requisito viene determinado por el numero de chips y la partition del modelo que realiza `tensix-runner`.
- Configuraciones evaluadas: 1 chip (TP1), 2 chips (TP2) y 4 chips (TP4, con `FABRIC_1D_RING` en la version de origen de 2026-12-19).
- Despliegue: `tensix-runner` v0.2.0 o posterior; herramienta de descompresion `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`. vLLM, llama.cpp o Ollama no estan soportados para estos pesos porque el empaquetado es especifico de Tensix.
- Potencia y energia: 185,7 W y 1,722 J/tok en configuracion de 4 chips.
- Recomendacion practica: 4 chips maximizan el rendimiento sostenido (107,85 tok/s); 2 chips obtienen el mejor tg128 (105,12 tok/s) con menor complejidad de interconexion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Rendimiento de referencia |
|---|---|---|---|---|---|
| Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4 | 35B totales / 3B activos | no disponible | MIT | Tenstorrent Blackhole/Tensix | 107,85 tok/s sostenido (4 chips) |
| ornith-ai/Ornith-1.5-35B-A3B (BF16) | 35B / 3B | no disponible | MIT | GPU convencionales | Base de referencia (KL 0 frente a si mismo) |
| Ornith 1.5 35B A3B Tenstorrent Tensix (variante mencionada en la tarjeta) | 35B / 3B | no disponible | MIT | Tensix | no disponible |

No se dispone de resultados comparativos de tareas estandar frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos solo son utilizables en NPUs Tenstorrent; no son portables a runtimes CUDA, vLLM, llama.cpp ni Ollama sin descompresion previa a BF16 y reempaquetado.
- Esta variante contiene unicamente el decodificador de texto: el autor indica explicitamente "Text decoder only", por lo que componentes multimodales del modelo base, si existen, no estan incluidos.
- La cuantizacion introduce perdida de calidad medible: KL media de 0,058 en ingles y coreano. El comportamiento fuera de esos dominios idiomaticos no se ha documentado.
- El recuento de parametros no esta verificado por la plataforma; el tamano del repo (21,2 GB) no debe interpretarse como confirmacion de arquitectura o VRAM.
- Riesgo de alucinacion propio de un modelo de lenguaje de 35B/3B activos: no debe usarse en dominios regulados sin validacion humana, aunque no se publican tasas de alucinacion en la informacion disponible.
- La licencia MIT se hereda del upstream; los componentes Qwen3.5 permanecen bajo Apache 2.0 con Copyright 2026 Alibaba Cloud. En produccion conviene revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` para cumplir el requisito de atribucion.
- El proyecto es comunitario e independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; los nombres Tenstorrent, Tensix, Blackhole y Wormhole son marcas de esa compania.
- El repositorio registra muy baja traccion (9 descargas, 0 likes a fecha de la ficha), por lo que no hay evidencia comunitaria amplia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Modelo Zoo run guide: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: ./BENCHMARKS.md (incluido en el repositorio de Hugging Face)
