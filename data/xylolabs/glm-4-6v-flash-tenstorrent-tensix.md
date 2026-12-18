# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix es una redistribucion cuantizada y empaquetada en tiles de Tenstorrent Tensix del decodificador de texto del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Xylolabs. No es un modelo nuevo: es un artefacto de despliegue especifico para hardware Tenstorrent (Blackhole y, por extension, la familia Tensix), con pesos preempaquetados en formato block-floating-point (bfloat4_b y bfloat8_b) para ser consumidos por el runtime tensix-runner.

El paquete incluye unicamente el decodificador de texto y la LM head; el codificador de vision del modelo original se omite, por lo que el pipeline declarado (image-text-to-text) no es ejecutable de extremo a extremo con este repositorio. El interes practico esta en que permite ejecutar el decodificador de un modelo GLM-4.6V sobre un chip Blackhole p300c con 9,43 GB de pesos y un consumo medido de 50 W en decodificacion.

El modelo base es de zai-org (Zhipu AI / Z.ai), con licencia MIT, y este derivado conserva esa licencia. El repositorio ocupa 9,4 GB y esta orientado a un publico muy concreto: desarrolladores que trabajan con el stack tt-metal/ttnn/tt-forge de Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (GLM-4.6V) en el modelo base; este repo contiene solo el decodificador de texto y la LM head, empaquetados en tiles Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point: bfloat4_b (atencion y MLP down, con bfloat8_b en capas 0-2), bfloat8_b (MLP gate/up), bf16 en el resto; empaquetado en tiles Tensix |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpeta `bfp4-mix-packed/`), descomprimibles a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-4.6V-Flash es un modelo multimodal de la familia GLM-4.6V orientado a tareas de imagen-texto. Este repositorio no lo reentrena ni lo modifica en su arquitectura: aplica una cuantizacion post-entrenamiento (GPTQ, segun el repositorio tensix-bfp-gptq) con precisiones mixtas en block-floating-point y reempaqueta los pesos en tiles nativos de Tensix para su ejecucion con tensix-runner (commit `fc5416c` o posterior).

La cuantizacion es selectiva: atencion y capa down del MLP en bfloat4_b, con bfloat8_b en las capas 0-2 para preservar las primeras capas; gate y up del MLP en bfloat8_b; y el resto en bf16. El autor reporta una divergencia media de KL de 0,02167 y un Top-1 del 92,8 % medidos sobre 16.256 posiciones en ingles y coreano (WikiText-2 y Wikipedia en coreano). No se documentan datos de entrenamiento del modelo base, ni si hubo RLHF/DPO, ni innovaciones tecnicas adicionales en la model card de este derivado.

## Capacidades

- Generacion de texto en chino e ingles (unico rango de idiomas declarado en el modelo base).
- Razonamiento y generacion de codigo heredados del modelo base GLM-4.6V-Flash, aunque no se detallan en la model card de este derivado.
- Capacidad multimodal de imagen-texto declarada en el pipeline, pero no operativa en este repo: el codificador de vision se omite.
- No se documenta soporte de tool calling, function calling ni agentes en la informacion disponible.
- No se documenta modo de razonamiento explicito ni etiquetas think en este derivado.
- Ejecucion optimizada para hardware Tenstorrent Tensix mediante ttnn 0.83.0 y tensix-runner.

## Casos de uso

- Inferencia de bajo consumo en hardware Tenstorrent: el decodificador se ejecuta en un unico chip Blackhole p300c con 50 W medidos en decodificacion, lo que lo hace adecuado para entornos con restricciones termicas o de energia donde no se dispone de GPU.
- Investigacion y desarrollo sobre el stack tt-metal/ttnn: el paquete sirve como referencia reproducible de cuantizacion bfloat4_b/bfloat8_b en tiles Tensix para validar kernels y operadores.
- Evaluacion de precision de cuantizacion GPTQ en block-floating-point: los datos de KL y Top-1 permiten comparar estrategias de precision mixta en un modelo real.
- Despliegue en edge o en appliances con TT-QuietBox 2: el throughput de 11,57 tok/s en generacion con contexto de 4096 tokens encaja en cargas interactivas de baja concurrencia.
- Generacion de texto en chino e ingles en entornos aislados: al ser un paquete local con licencia MIT y sin dependencias de API, encaja en despliegues on-premise con requisitos de privacidad.
- Banco de pruebas para pipelines de preprocesado y desempaquetado de pesos: la utilidad `tensix_bfp.packed unpack` permite convertir a bf16 y validar contra Transformers en un flujo de CI.

## Benchmarks y rendimiento

El autor publica mediciones en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion eager, ttnn 0.83.0, paridad greedy 32/32 en la ruta de texto):

| Metrica | Valor |
|---|---:|
| Chips | 1 |
| pp512 (tok/s) | 3.934 |
| tg128 d0 (tok/s) | 11,57 |
| tg128 d4096 (tok/s) | 11,58 |
| Potencia (W) | 50,0 |
| Energia (J/tok) | 3,931 |
| KL media | 0,02167 |
| Top-1 (%) | 92,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/peso: 9,43 GB de pesos en `bfp4-mix-packed/`; el repositorio completo ocupa 9,4 GB.
- Hardware objetivo: Tenstorrent Blackhole p300c (medido en TT-QuietBox 2, 180 W TDP). No hay datos para Wormhole ni para GPU convencionales.
- No cabe en GPU consumer en el sentido habitual: el formato de pesos es especifico de Tensix y no es cargable por CUDA sin desempaquetado previo a bf16.
- Despliegue: tensix-runner (commit `fc5416c` o posterior) con ttnn 0.83.0. Para Transformers es necesario desempaquetar a bf16 con `python -m tensix_bfp.packed unpack` del repositorio tensix-bfp-gptq.
- Latencia y throughput: 11,57 tok/s en generacion (d0) y 11,58 tok/s con contexto de 4096 tokens; 3.934 tok/s en prefill de 512 tokens; 3,931 J/tok y 50 W en decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix (este) | no disponible | no disponible | tiles Tensix bfp4/bfloat8 | MIT | Tenstorrent Blackhole/Tensix |
| zai-org/GLM-4.6V-Flash (base) | no disponible | no disponible | safetensors (bf16) | MIT | GPU/CPU, multimodal completo |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | no disponible | no disponible | GGUF / safetensors | MIT | CPU/GPU consumer |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El codificador de vision se omite: el modelo no puede procesar imagenes pese a que el pipeline declarado sea image-text-to-text.
- Solo se soportan chino e ingles; no hay declaracion de otros idiomas.
- Dependencia fuerte de hardware y software: requiere Tenstorrent Tensix, ttnn 0.83.0 y tensix-runner en un commit concreto; no es portable a GPU sin desempaquetado.
- La cuantizacion bfloat4_b en atencion y MLP down introduce perdida de precision (KL 0,02167, Top-1 92,8 %), lo que puede degradar tareas sensibles a precision numerica.
- No hay datos publicados de parametros, contexto ni benchmarks estandar del modelo base en la informacion disponible, lo que dificulta evaluar su calidad frente a alternativas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia MIT se hereda del modelo base; el autor declara cambios en `NOTICE`, pero no se detallan en la model card.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Repositorio con muy baja adopcion (92 descargas, 0 likes) en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion y desempaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks (BENCHMARKS.md): https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
