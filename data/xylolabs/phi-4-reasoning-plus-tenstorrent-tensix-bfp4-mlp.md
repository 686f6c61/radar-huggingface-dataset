# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP es una version cuantizada del modelo de razonamiento Phi-4-reasoning-plus de Microsoft, adaptada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole). El paquete redistribuye los pesos originales en formato de tiles Tensix empaquetados, con el bloque MLP cuantizado a `bfloat4_b` (block floating point de 4 bits) y la atencion a `bfloat8_b`, manteniendo el resto en `bf16`.

El modelo resuelve un problema de despliegue concreto: llevar un modelo de razonamiento de gran tamano a hardware NPU de bajo consumo energetico (85,5 W por chip en Blackhole p300c) con una degradacion de calidad medida de 0,02118 de KL medio frente a BF16 sobre 14.528 posiciones de texto de referencia en ingles y coreano. El repositorio ocupa 11,0 GB empaquetado.

Es relevante porque demuestra una ruta de cuantizacion especifica para hardware Tensix (no es un GGUF ni un formato de GPU convencional), con metricas de rendimiento y energia publicadas por chip y por configuracion de paralelismo (TP2, TP4). La licencia es MIT, heredada del modelo base de Microsoft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Phi-4-reasoning-plus, con pesos empaquetados en tiles Tensix (MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto en `bf16`) |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado y el autor no lo declara) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP), `bfloat8_b` (atencion), `bf16` (resto) |
| Idiomas soportados | Ingles (etiqueta `en`); las metricas de KL se evaluaron tambien sobre texto coreano de referencia |
| Licencia | MIT |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`); desempaquetable a BF16 con `tensix-bfp-gptq`. El repo usa safetensors como formato de almacenamiento |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del modelo base `microsoft/Phi-4-reasoning-plus`. No se ha reentrenado: Xylolabs aplica un esquema de cuantizacion basado en block floating point (BFP) disenado para los tiles Tensix de Tenstorrent, donde el bloque MLP usa `bfloat4_b` y la atencion `bfloat8_b`, dejando el resto de capas en `bf16`. La herramienta asociada es `tensix-bfp-gptq`, que permite desempaquetar los tiles a BF16.

La innovacion tecnica destacable es la propia representacion: pesos empaquetados en tiles Tensix que se ejecutan directamente sobre TT-NN (version 0.83.0 en las mediciones) mediante `tensix-runner` y `tensix-kernels`. La fidelidad numerica frente a la ejecucion en transformers se verifico con greedy-32 (coincidencia 32/32) y un PCC por capa >= 0,999993. No se dispone de datos sobre el dataset de entrenamiento original de Phi-4-reasoning-plus en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento (el modelo base es un modelo de razonamiento; la model card no detalla capacidades adicionales del modelo cuantizado).
- Razonamiento multi-paso y cadenas de pensamiento, heredadas del modelo base Phi-4-reasoning-plus.
- Codigo y matematicas: capacidades del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Ejecucion en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante `tensix-runner`.
- Decodificacion greedy verificada numericamente frente a transformers (32/32 coincidencias).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de razonamiento en NPU Tenstorrent: desplegar un modelo de razonamiento en Blackhole p300c (limite de placa de 180 W) con un consumo medido de 85,5 W por chip a 1 chip, adecuado para entornos con restricciones energeticas.
- Servicio de generacion de texto en ingles de baja latencia: con 1 chip se obtienen 2.360,40 tok/s en prefill pp512 y 41,10 tok/s en decode tg128, suficiente para aplicaciones interactivas de un solo usuario o baja concurrencia.
- Escalado horizontal con TP2/TP4: con 2 chips se alcanzan 3.514,14 tok/s en prefill y 68,55 tok/s en decode tg128; con 4 chips, 4.210,72 tok/s y 79,44 tok/s respectivamente, util para aumentar throughput en produccion.
- Evaluacion de cuantizacion BFP4 en pipelines de investigacion: usar el modelo como referencia para medir el impacto de `bfloat4_b`/`bfloat8_b` frente a BF16 (KL medio de 0,02118 sobre 14.528 posiciones).
- Prototipado en hardware abierto: al ser un proyecto comunitario con licencia MIT, permite integrar el modelo en flujos de trabajo con `tensix-runner` y `tensix-kernels` sin restricciones comerciales.
- Conversion y desempaquetado a BF16: usar `tensix-bfp-gptq` para obtener pesos BF16 y comparar comportamientos o migrar a otras plataformas.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), Blackhole p300c (limite de placa 180 W), batch 1, decodificacion trazada sin MTP:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.360,40 | 41,10 | 38,03 | 43,80 | 85,5 | 1,951 |
| `bfp4-packed/` | 2 | 3.514,14 | 68,55 | 61,74 | 71,73 | 167,2 | 2,331 |
| `bfp4-packed/` | 4 | 4.210,72 | 79,44 | 65,80 | 84,38 | 263,4 | 3,122 |

Calidad de cuantizacion:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---:|---:|
| Xylolabs BFP4 `bfp4-packed/` | MLP `bfloat4_b`; atencion `bfloat8_b`; resto `bf16` | 11,042 | 0,02118 |

La KL se calcula sobre 14.528 posiciones de texto de referencia en ingles y coreano. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix de las generaciones Wormhole y Blackhole (por ejemplo, TT-QuietBox 2 con Blackhole p300c).
- VRAM: no aplica; el modelo se ejecuta sobre memoria de los chips Tensix. El repositorio empaquetado ocupa 11,0 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c con limite de placa de 180 W.
- No cabe en GPU consumer convencional (RTX 4090, etc.) en este formato: los pesos estan empaquetados como tiles Tensix y requieren el runtime `tensix-runner`.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga via `hf download`. Desempaquetado a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks (41,10 tok/s decode tg128 con 1 chip; 79,44 tok/s con 4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP (este) | No disponible | No disponible | Tiles Tensix BFP4/BFP8 | MIT | Hugging Face (46 descargas) |
| microsoft/Phi-4-reasoning-plus (base) | No disponible en la informacion | No disponible | Safetensors BF16 | MIT | Hugging Face |
| Otras cuantizaciones de Phi-4-reasoning-plus (GGUF, etc.) | No disponible | No disponible | GGUF y otros | MIT | No verificado en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta de idioma, aunque las metricas de KL incluyen texto coreano de referencia.
- La cuantizacion BFP4 introduce una degradacion medible: KL medio de 0,02118 frente a BF16; no se han publicado evaluaciones de tareas downstream (razonamiento, codigo, matematicas) para esta version.
- El formato de pesos es especifico de Tenstorrent Tensix; no es directamente ejecutable en GPU o CPU sin desempaquetar a BF16.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las mediciones de rendimiento corresponden a versiones concretas de software (tensix-runner de diciembre de 2026, tensix-kernels de diciembre de 2026, TT-NN 0.83.0) y pueden variar con otras versiones.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto especificas de esta cuantizacion.
- La licencia MIT permite uso comercial, pero se recomienda citar `microsoft/Phi-4-reasoning-plus` y revisar el archivo `NOTICE` por las modificaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
