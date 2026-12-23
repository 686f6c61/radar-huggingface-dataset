# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4 es una cuantizacion de los pesos de microsoft/Phi-4-reasoning-plus realizada por Xylolabs, empaquetada como tiles Tensix en formato block floating point (BFP) para su ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El objetivo es habilitar la inferencia del modelo de razonamiento Phi-4-reasoning-plus sobre hardware NPU de Tenstorrent, con pesos cuantizados a `bfloat4_b` en las capas MLP y `bfloat8_b` en la atencion, manteniendo el resto en `bf16`.

El repositorio ocupa 11,0 GB en su variante empaquetada y declara una divergencia media de KL de 0,02118 frente a BF16 medida sobre 14.528 posiciones de texto de referencia en ingles y coreano. La ficha del modelo base indica que Phi-4-reasoning-plus es un modelo de la familia Phi-4 orientado a razonamiento, con licencia MIT, aunque los detalles de arquitectura y tamano del modelo original no se proporcionan en la informacion disponible de esta ficha.

Es relevante ahora porque muestra una via concreta de despliegue de modelos de razonamiento en hardware no-GPU de bajo consumo: en Blackhole p300c con un solo chip se miden 41,10 tok/s en decodificacion (tg128) con 85,5 W de consumo, y con cuatro chips en TP4 se alcanzan 79,44 tok/s. El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: microsoft/Phi-4-reasoning-plus; pesos empaquetados como tiles Tensix) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4: MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto en `bf16` (block floating point, packed Tensix tiles) |
| Idiomas soportados | en (la evaluacion de KL incluye texto de referencia en ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en `bfp4-packed/` (tiles Tensix); desempaquetables a BF16 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base en la informacion proporcionada. Lo que si se detalla es el proceso de cuantizacion: los pesos de microsoft/Phi-4-reasoning-plus se transforman mediante block floating point con precision `bfloat4_b` en las capas MLP y `bfloat8_b` en las capas de atencion, dejando el resto de tensores en `bf16`. Los pesos resultantes se empaquetan como tiles Tensix para su ejecucion directa en NPU Wormhole y Blackhole mediante `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0.

La fidelidad de la cuantizacion se reporta como una divergencia media de KL de 0,02118 frente a la referencia BF16, medida sobre 14.528 posiciones de texto de referencia en ingles y coreano. Ademas, la decodificacion greedy de 32 tokens coincide con la implementacion de transformers (32/32) y la PCC por capa es igual o superior a 0,999993. La decodificacion empleada en las mediciones es traced decode simple, con MTP desactivado.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Phi-4-reasoning-plus.
- Razonamiento de multiples pasos, segun la orientacion del modelo base (Phi-4-reasoning-plus).
- Inferencia en hardware Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner`.
- Ejecucion con paralelismo de tensor (TP2 y TP4) sobre varios chips Blackhole.
- Desempaquetado a BF16 para inspeccion o ejecucion alternativa con `tensix-bfp-gptq`.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en borde con NPU Tenstorrent: ejecutar un modelo de razonamiento en TT-QuietBox 2 (Blackhole) con un solo chip a 41,10 tok/s y 85,5 W, util en entornos con restricciones de potencia y sin GPU.
- Servicio de razonamiento de bajo consumo energetico: con el perfil medido de 1,951 J/token en un chip, es adecuado para cargas donde el coste energetico por token es critico, como inferencia en planta o en dispositivos remotos.
- Escalado horizontal con TP: usar TP2 (68,55 tok/s) o TP4 (79,44 tok/s) para aumentar el throughput en atencion a usuarios concurrentes sobre un mismo nodo Blackhole.
- Evaluacion de fidelidad de cuantizacion: emplear la variante BFP4 como referencia para comparar la degradacion (KL 0,02118) frente a BF16 en pipelines de investigacion sobre cuantizacion block floating point.
- Integracion en pipelines de generacion de texto en ingles: el modelo base esta orientado a razonamiento y el paquete mantiene coincidencia greedy 32/32 con transformers, lo que facilita validar salidas frente a la implementacion de referencia.
- Prototipado en Wormhole y Blackhole: usar `tensix-runner` y `tensix-kernels` para desarrollar y depurar kernels propios de atencion y MLP cuantizados sobre TT-NN 0.83.0.
- Desempaquetado a BF16 para analisis: convertir `bfp4-packed/` a BF16 con `tensix-bfp-gptq` para inspeccionar pesos, medir perplejidad o ejecutar en otra infraestructura.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, traced decode simple (MTP off), p300c con limite de placa de 180 W:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.360,40 | 41,10 | 38,03 | 43,80 | 85,5 | 1,951 |
| `bfp4-packed/` | 2 | 3.514,14 | 68,55 | 61,74 | 71,73 | 167,2 | 2,331 |
| `bfp4-packed/` | 4 | 4.210,72 | 79,44 | 65,80 | 84,38 | 263,4 | 3,122 |

Fidelidad de cuantizacion:

| Metrica | Valor |
|---|---:|
| KL medio frente a BF16 | 0,02118 |
| Posiciones evaluadas | 14.528 (ingles y coreano) |
| Coincidencia greedy-32 con transformers | 32/32 |
| PCC por capa (minimo) | >= 0,999993 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole (probado en Blackhole p300c, TT-QuietBox 2).
- Tamano del repositorio: 11,0 GB en formato empaquetado `bfp4-packed/`; el desempaquetado a BF16 ocupa mas espacio (no se indica cifra exacta).
- Configuraciones medidas: 1 chip (41,10 tok/s tg128), 2 chips TP2 (68,55 tok/s) y 4 chips TP4 (79,44 tok/s).
- Consumo medido: 85,5 W con 1 chip, 167,2 W con 2 y 263,4 W con 4, con limite de placa de 180 W en p300c.
- Software: `tensix-runner` (fuente de 2026-12-15 para 1 chip y 2026-12-16 para TP2/TP4), `tensix-kernels` (fuente de 2026-12-14) y TT-NN 0.83.0.
- Compatibilidad con GPU consumer (RTX 4090, etc.), vLLM, llama.cpp, Ollama o TGI: no disponible; el paquete esta orientado a NPU Tensix.
- Latencia y throughput en otras plataformas: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4 | no disponible | no disponible | 41,10 tok/s tg128 en 1 chip Blackhole; KL 0,02118 frente a BF16 | MIT | Hugging Face (46 descargas) |
| microsoft/Phi-4-reasoning-plus | no disponible | no disponible | no disponible | MIT (segun esta ficha) | Hugging Face |
| Otras cuantizaciones de Phi-4-reasoning-plus | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad del modelo base ni de otras cuantizaciones en la informacion proporcionada, por lo que la comparativa se limita a la disponibilidad y licencia.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce degradacion medible: KL medio de 0,02118 frente a BF16 sobre 14.528 posiciones; no se reportan evaluaciones de calidad en tareas de razonamiento.
- El paquete esta orientado exclusivamente a hardware Tenstorrent Tensix; no se documenta ejecucion directa en GPU ni en CPU.
- El idioma declarado es ingles; aunque la evaluacion de KL incluye coreano, no se garantiza calidad multilingue.
- No se dispone de informacion sobre longitud de contexto, sesgos, riesgo de alucinacion ni comportamiento en tool calling o agentes.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Las mediciones de rendimiento corresponden a versiones concretas de `tensix-runner`, `tensix-kernels` y TT-NN 0.83.0, con batch 1 y MTP desactivado; pueden variar con otras versiones o configuraciones.
- La licencia MIT se hereda del modelo base; las modificaciones se documentan en `NOTICE`, pero conviene revisar los terminos del modelo original antes de uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
