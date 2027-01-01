# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix es una version cuantizada de microsoft/Phi-4-reasoning-plus, un modelo de lenguaje de 14.700 millones de parametros centrado en razonamiento, empaquetado especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., bajo licencia MIT.

El problema que resuelve es la ejecucion eficiente de un modelo de razonamiento de 14B sin GPU convencional: los pesos se almacenan como tiles Tensix empaquetados en formato block floating point (`bfloat4_b` en MLP, `bfloat8_b` en atencion y `bf16` en el resto), con un tamaño empaquetado de 11,04 GB y una divergencia media KL de 0,02118 frente a BF16.

Es relevante ahora porque demuestra que modelos de razonamiento de la familia Phi-4 pueden desplegarse en hardware de Tenstorrent con decodificacion trazada y metricas publicadas de throughput, consumo y energia por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Phi-4-reasoning-plus; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 14B (nombre corto en oTensix: `phi4-reasoning-plus:14b`; conteo exacto no disponible) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16`; incluye utilidad de desempaquetado a BF16 |
| Idiomas soportados | Ingles (campo `language: [en]`) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados como tiles Tensix en `bfp4-packed/`; desempaquetado a BF16 en `bfp4-bf16` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del base microsoft/Phi-4-reasoning-plus, realizada por Xylolabs con su herramienta tensix-bfp-gptq. La arquitectura subyacente corresponde a la del modelo original de Microsoft (familia Phi-4, 14B, orientada a razonamiento); la informacion proporcionada no detalla capas, atencion ni datos de entrenamiento del modelo base.

La innovacion tecnica del paquete es el formato block floating point nativo de Tensix: los pesos se organizan como tiles compatibles con tt-metal/ttnn, de modo que se cargan directamente en las NPU Wormhole y Blackhole sin conversion previa. Un tensor de referencia de 14.528 posiciones en ingles y coreano mide una KL media de 0,02118 frente a BF16. La decodificacion trazada (plain traced decode, con MTP desactivado en las mediciones publicadas) muestra una coincidencia greedy-32 identica a la de `transformers` (32/32) con un PCC por capa igual o superior a 0,999993.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento heredado de Phi-4-reasoning-plus.
- Respuesta a instrucciones en conversacion de un solo turno o multi-turno, segun la plantilla del modelo base (no detallada en la informacion proporcionada).
- Ejecucion en NPU Tenstorrent mediante tensix-runner y las librerias tt-metal/ttnn.
- Empaquetado y desempaquetado de pesos (de BFP4 a BF16) con tensix-bfp-gptq.
- Integracion con el entorno oTensix mediante el alias `phi4-reasoning-plus:14b`.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun el campo `language`.

## Casos de uso

- Inferencia local sobre hardware Tenstorrent: desplegar un modelo de razonamiento de 14B en una placa Blackhole p300c (limite de 180 W) sin GPU; el paquete bfp4-packed se ejecuta directamente con tensix-runner tras compilar los kernels.
- Servicio de razonamiento con presupuesto de energia acotado: en TT-QuietBox 2 (2 chips) se miden 68,55 tok/s en decode tg128 con 167,2 W y 2,331 J/tok, lo que permite estimar coste energetico por consulta en despliegues sostenidos.
- Prototipado e investigacion en arquitecturas no GPU: validar kernels, cuantizacion block floating point y esquemas de tensor parallelism (1, 2 y 4 chips) sobre un modelo real de 14B.
- Evaluacion de fidelidad de cuantizacion: comparar salidas BF16 frente a BFP4 usando la referencia de traduccion greedy-32 y la KL media publicada antes de adoptar el paquete en un pipeline.
- Laboratorios y aulas con hardware Tenstorrent: usar el flujo "Slowstart" (descarga de `bfp4-packed/*`, clonado de tensix-kernels v0.4.0 y ejecucion con `tensix-runner run`) para practicas de inferencia en NPU.
- Desempaquetado a BF16 como paso intermedio: con `python -m tensix_bfp.packed unpack`, obtener los pesos en BF16 para analisis, verificacion o portabilidad a otros runtimes.

## Benchmarks y rendimiento

Rendimiento publicado en Tenstorrent Blackhole (TT-QuietBox 2, p300c, limite de placa 180 W, batch 1, decode trazado sin MTP):

| Configuracion | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.360,40 | 41,10 | 38,03 | 43,80 | 85,5 | 1,951 |
| `bfp4-packed/` | 2 | 3.514,14 | 68,55 | 61,74 | 71,73 | 167,2 | 2,331 |
| `bfp4-packed/` | 4 | 4.210,72 | 79,44 | 65,80 | 84,38 | 263,4 | 3,122 |

Calidad de cuantizacion: KL media de 0,02118 frente a BF16 sobre 14.528 posiciones en ingles y coreano; coincidencia greedy-32 con `transformers` de 32/32 y PCC por capa >= 0,999993. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- NPU Tensix de Tenstorrent: Wormhole y Blackhole (documentados); las mediciones publicadas usan Blackhole p300c con limite de 180 W por placa y TT-QuietBox 2.
- Tamano empaquetado: 11,04 GB en `bfp4-packed/` (formato safetensors con tiles BFP4/BFP8/BF16).
- Memoria para desempaquetado a BF16: no disponible en la informacion proporcionada (previsiblemente mayor que 11,04 GB).
- No cabe en GPU consumer en este formato: los pesos son tiles Tensix y requieren tt-metal/ttnn; no hay ruta documentada para RTX 4090 ni similares.
- Despliegue: tensix-runner (tag/rama v0.4.0 de tensix-kernels), tt-metal/ttnn 0.83.0, oTensix (alias `phi4-reasoning-plus:14b`). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: ver tabla de benchmarks (41,10 a 79,44 tok/s en decode segun numero de chips; prefill pp512 de 2.360,40 a 4.210,72 tok/s).
- La primera ejecucion compila los kernels y tarda mas.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / formato | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Phi-4-reasoning-plus-Tenstorrent-Tensix | 14B | BFP4/BFP8/BF16 empaquetado Tensix (11,04 GB) | No disponible | NPU Tenstorrent Wormhole/Blackhole | MIT | Hugging Face, 23 descargas, 0 likes |
| microsoft/Phi-4-reasoning-plus | 14B | Pesos originales (BF16 y otros) | No disponible | GPU convencional | MIT | Hugging Face (modelo base) |
| Otras cuantizaciones de Phi-4-reasoning-plus para GPU | No disponible en la informacion proporcionada | No disponible | No disponible | GPU | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de rivales en tareas (MMLU, GSM8K, etc.) para comparar directamente; la model card remite a un BENCHMARKS.md del repositorio para detalles y rivales.

## Limitaciones y advertencias

- Solo ingles: el campo `language` lista unicamente `en`.
- La longitud de contexto no esta documentada en la informacion proporcionada; no debe asumirse al planificar aplicaciones de contexto largo.
- Alucinacion: como cualquier modelo de razonamiento de 14B, puede producir contenido plausible pero incorrecto; con cuantizacion BFP4 en el MLP hay un riesgo adicional de deriva (KL media de 0,02118 frente a BF16).
- Restriccion de hardware: el paquete solo funciona en NPU Tenstorrent con tt-metal/ttnn 0.83.0 y las versiones concretas de tensix-runner y tensix-kernels citadas; no hay ruta de ejecucion documentada en GPU, CPU ni Apple Silicon.
- Encaje de versiones: los resultados publicados dependen de builds concretas (tensix-runner de 2026-12-15/16, tensix-kernels de 2026-12-14, TT-NN 0.83.0); otras versiones pueden alterar los resultados.
- Licencia MIT, igual que el modelo original; las modificaciones quedan anotadas en `NOTICE` y se debe citar microsoft/Phi-4-reasoning-plus.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Adopcion muy baja (23 descargas, 0 likes, creado el 2026-11-13), por lo que la madurez para produccion no esta contrastada.
- En las mediciones publicadas la decodificacion es trazada y sin MTP; el comportamiento con MTP activado no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels (rama v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Entorno oTensix: https://github.com/XylolabsInc/oTensix
- Detalles de benchmarks: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
