# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen/Qwen2.5-7B-Instruct publicada por Xylolabs, empaquetada en tiles Tensix con precisiones block floating point (BFP) para su ejecucion en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). No es un modelo nuevo, sino una conversion de pesos pensada para la pila de software tt-metal/ttnn/tt-forge de Tenstorrent, en lugar de GPUs convencionales.

El repositorio distribuye dos variantes principales por precision: BFP4 (MLP en bfloat4_b, atencion en bfloat8_b y el resto en bf16, 6,269 GB empaquetados) y BFP8 (atencion y MLP en bfloat8_b y el resto en bf16, 9,121 GB). La variante BFP4 reduce el tamano un 31 % frente a BFP8 con un coste medido de KL 0,0470 frente al modelo en BF16, mientras que BFP8 alcanza KL 0,00158.

Es relevante ahora para desarrolladores que trabajan con hardware alternativo a NVIDIA y quieren ejecutar un instructivo de 7B con contexto largo en NPUs Tenstorrent, con metricas publicadas de throughput, potencia y energia por token en Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct), pesos cuantizados en tiles Tensix con block floating point |
| Parametros totales | 7B (heredados del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 128K tokens) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP, bfloat8_b en atencion, bf16 en el resto); BFP8 (bfloat8_b en atencion y MLP, bf16 en el resto) |
| Idiomas soportados | en (etiqueta del repo); las pruebas de KL incluyen texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix packed tiles (safetensors; carpetas bfp4-packed y bfp8-packed), con opcion de desempaquetado a BF16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del instructivo Qwen2.5-7B-Instruct, un transformer decoder-only. Xylolabs aplica cuantizacion block floating point (BFP) siguiendo la representacion nativa de Tenstorrent: los pesos se reorganizan en tiles Tensix con un exponente compartido por bloque y mantisa de 4 u 8 bits segun la variante. La capa de atencion se mantiene en bfloat8_b incluso en la variante BFP4, mientras que las MLP bajan a bfloat4_b; el resto de componentes permanece en bf16.

No se ha publicado informacion sobre el proceso de cuantizacion (calibracion, dataset, metodo GPTQ concreto) ni sobre datos de entrenamiento del modelo base en la informacion proporcionada. La variante BFP4 presenta un KL medio de 0,0470 frente al modelo en BF16 y la BFP8 de 0,00158, medidos sobre 16.104 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia coreana).

## Capacidades

- Generacion de texto en ingles, heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, matematicas y generacion de codigo (capacidades del modelo base).
- Soporte de tool calling y function calling (heredado de Qwen2.5-Instruct).
- Ejecucion en aceleradores Tenstorrent Wormhole y Blackhole mediante tt-metal, ttnn y tt-forge.
- Prefill y decode con kernels optimizados Tensix y decodificacion trazada (MTP desactivado en las mediciones).
- Desempaquetado de pesos a BF16 para comparacion o uso en marcos estandar.

## Casos de uso

- Inferencia en servidores Tenstorrent: despliegue de un instructivo de 7B en TT-QuietBox 2 o Blackhole p300c sin GPU NVIDIA, usando tensix-runner y tensix-kernels; adecuado por el soporte nativo de tiles BFP y las metricas publicadas de throughput y energia.
- Atencion al cliente automatizada en ingles: conversaciones multi-turno con el modelo base Qwen2.5-7B-Instruct, aprovechando el contexto largo del modelo original (hasta 128K tokens) para mantener historial y documentos de referencia.
- Generacion de codigo en pipelines de CI/CD: integracion como servicio de texto mediante tensix-runner en entornos con NPUs Tenstorrent, con function calling para invocar herramientas de analisis o repositorios.
- Asistentes de documentacion tecnica: redaccion y resumen de manuales en ingles usando la variante BFP8 cuando la fidelidad respecto a BF16 es prioritaria (KL 0,00158).
- Evaluacion de hardware Tenstorrent: banco de pruebas para comparar BFP4 frente a BFP8 en 1, 2 o 4 chips, con metricas de prefill pp512, decode tg128, potencia y julios por token.
- Prototipos de agentes multi-paso: razonamiento encadenado y uso de herramientas sobre el modelo base, ejecutado en NPUs para escenarios de bajo consumo energetico.
- Educacion e investigacion: estudio de cuantizacion block floating point y su impacto en calidad frente a BF16 usando la metrica KL proporcionada.

## Benchmarks y rendimiento

Mediciones proporcionadas por el autor en Blackhole p300c (180 W TDP), batch 1, decodificacion trazada sin MTP:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| bfp4-packed | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| bfp4-packed | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| bfp8-packed | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| bfp8-packed | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| bfp8-packed | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

Fidelidad: KL medio a BF16 de 0,0470 (BFP4) y 0,00158 (BFP8) sobre 16.104 posiciones. Coincidencia greedy-32 con transformers: 31+1/32 en BFP4 (1, 2 y 4 chips) y 32/32 en BFP8 (1, 2 y 4 chips), con PCC minimo por capa superior a 0,999813. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: NPUs Tenstorrent Wormhole o Blackhole; no esta pensado para GPUs NVIDIA/AMD en su formato empaquetado.
- Memoria: la variante BFP4 ocupa 6,269 GB empaquetada y la BFP8 9,121 GB; el repo completo mide 13,2 GB.
- GPUs recomendadas: no aplica; el hardware de referencia son TT-QuietBox 2 (Blackhole, 180 W TDP por chip).
- GPU consumer: no es compatible con GPUs consumer en formato empaquetado; podria usarse el modelo base Qwen2.5-7B-Instruct en BF16 o GGUF si se opta por otra via.
- Despliegue: tensix-runner (v0.3.0 o posterior con tensix-kernels), tt-metal/ttnn 0.83.0 y tt-forge; desempaquetado a BF16 con tensix-bfp-gptq.
- Latencia y throughput: segun las tablas anteriores (por ejemplo, 57,32 tok/s de decode en 1 chip Blackhole con BFP4 y 99,10 tok/s con 4 chips).
- Escalado: 1, 2 o 4 chips, con aumento de prefill y decode a costa de mayor potencia total (75,6 W a 214,9 W en BFP4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Alternativa |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4 | 7B | no disponible (base: 128K) | Apache 2.0 | Tenstorrent Wormhole/Blackhole | Tramo de calidad BFP4 (KL 0,0470) |
| Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP8 | 7B | no disponible (base: 128K) | Apache 2.0 | Tenstorrent Wormhole/Blackhole | Mayor fidelidad (KL 0,00158), 9,121 GB |
| Qwen/Qwen2.5-7B-Instruct (BF16) | 7B | 128K | Apache 2.0 | GPU/NPU | Referencia sin cuantizar, mayor consumo de memoria |
| Qwen2.5-7B-Instruct-GPTQ-Int4 (terceros) | 7B | 128K | Apache 2.0 / segun autor | GPU | Cuantizacion 4 bits orientada a GPUs, no a tiles Tensix |

No se dispone de benchmarks comparativos directos (MMLU, HumanEval) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce degradacion medible: KL 0,0470 frente a BF16, con coincidencia greedy-32 de 31/32 en algunos casos; para tareas sensibles a la fidelidad se recomienda BFP8.
- La etiqueta de idioma del repo es solo "en", aunque se han medido KL sobre texto en coreano; no se garantiza un rendimiento multilingue equivalente al modelo base.
- El modelo hereda los sesgos y riesgos de alucinacion de Qwen2.5-7B-Instruct; no se han publicado evaluaciones de seguridad adicionales.
- Dependencia fuerte de la pila software Tenstorrent (tt-metal, ttnn, tt-forge) y de versiones concretas para reproducir las metricas (TT-NN 0.83.0, tensix-kernels de diciembre de 2026).
- No es un modelo oficial de Tenstorrent: proyecto comunitario sin afiliacion ni respaldo de Tenstorrent Inc.
- Las licencias Apache 2.0 coinciden con el modelo base; no hay restricciones comerciales adicionales declaradas, pero deben respetarse las notas de modificaciones del aviso NOTICE.
- El recuento de parametros del repo no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- Las mediciones publicadas son con batch 1 y decodificacion trazada; el rendimiento real puede variar con batch, contexto y versiones de software.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks internos del repo: BENCHMARKS.md (https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md)
- Licencia: LICENSE y NOTICE dentro del repositorio
