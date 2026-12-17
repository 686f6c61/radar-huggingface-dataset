# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion de los pesos de microsoft/Phi-4-reasoning realizada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No se trata de un modelo nuevo, sino de un empaquetado especifico de los pesos del modelo base en formato de tiles Tensix con cuantizacion en bloque (block floating point) que combina `bfloat4_b` en las capas MLP, `bfloat8_b` en las capas de atencion y `bf16` en el resto de parametros.

El objetivo es permitir la inferencia de un modelo de razonamiento de la familia Phi-4 sobre hardware NPU de Tenstorrent, un nicho de aceleracion alternativa frente a GPU. La cuantizacion reduce el tamano empaquetado a 11,042 GB manteniendo una divergencia media de KL de 0,01581 frente a BF16 sobre 14.528 posiciones de texto en ingles y coreano.

Es relevante para desarrolladores que trabajan con TT-Metal, TT-NN o TT-Forge y necesitan desplegar modelos de razonamiento en Blackhole o Wormhole con un consumo energetico medido de 91,2 W a 2,194 J/token en configuracion de un chip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Phi-4-reasoning de Microsoft; no se detalla en la informacion proporcionada la variante exacta) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP), `bfloat8_b` (atencion), `bf16` (resto) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | MIT |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), safetensors; desempaquetable a BF16 |
| Tamano del repo | 11,0 GB |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Revision base | microsoft/Phi-4-reasoning |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GPTQ) del modelo base microsoft/Phi-4-reasoning. La cuantizacion se aplica de forma diferenciada por tipo de capa: las capas MLP usan `bfloat4_b` (BFP4), las capas de atencion usan `bfloat8_b` (BFP8) y el resto de parametros permanecen en `bf16`. Los pesos se empaquetan como tiles Tensix nativos para su ejecucion directa sobre TT-NN sin conversion en tiempo de carga.

La calidad de la cuantizacion se evalua mediante divergencia KL media frente a BF16, medida sobre 14.528 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), con un valor de 0,01581. La model card indica que la decodificacion greedy de 32 tokens coincide con la salida de transformers (32/32) y que la correlacion de Pearson por capa es >= 0,999992. No se detallan en la informacion proporcionada los datos de entrenamiento del modelo base, el numero de tokens, ni si hubo tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Phi-4-reasoning.
- Inferencia sobre aceleradores Tenstorrent Tensix mediante `tensix-runner` y kernels `tensix-kernels` sobre TT-NN 0.83.0.
- Decodificacion en batch 1 con traza simple (MTP desactivado en las mediciones reportadas).
- Empaquetado y desempaquetado de pesos a BF16 mediante la herramienta `tensix-bfp-gptq`.
- Soporte de multiples chips (1, 2 y 4 chips Blackhole p300c) con escalado medido de throughput.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada para esta cuantizacion.

## Casos de uso

- Despliegue de razonamiento en Blackhole: el modelo empaquetado permite ejecutar Phi-4-reasoning en un TT-QuietBox 2 con un chip a 38,85 tokens/s en decodificacion tg128 y 1.587,08 tokens/s en prefill pp512, con 91,2 W de consumo, adecuado para entornos con restricciones de potencia.
- Escalado horizontal en 2 o 4 chips: con 2 chips se alcanzan 65,48 tokens/s en tg128 y 3.425,86 tokens/s en prefill; con 4 chips, 78,86 tokens/s y 4.198,00 tokens/s, util para servir peticiones concurrentes en un nodo Blackhole.
- Evaluacion de eficiencia energetica: la metrica de 2,194 J/token a un chip permite comparar el coste por token frente a GPU y justificar despliegues en nodos con presupuesto termico limitado.
- Prototipado en Wormhole: la model card indica compatibilidad con Wormhole y Blackhole, lo que permite validar pipelines de razonamiento antes de migrar a Blackhole.
- Integracion en pipelines TT-Forge: el formato de tiles Tensix empaquetados permite cargar los pesos directamente en el grafo de TT-Forge sin pasos de conversion intermedios.
- Investigacion en cuantizacion BFP: el repositorio expone la metodologia de cuantizacion GPTQ en bloque (BFP4/BFP8) y las herramientas de desempaquetado, util para reproducir o adaptar la tecnica a otros modelos Phi-4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible. La model card reporta unicamente metricas de fidelidad de cuantizacion y de rendimiento en hardware Tenstorrent.

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 | 0,01581 (14.528 posiciones, ingles y coreano) |
| Coincidencia greedy-32 con transformers | 32/32 |
| Correlacion Pearson por capa (minima) | >= 0,999992 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, limite de placa 180 W, batch 1, decodificacion trazada simple, MTP desactivado):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.587,08 | 38,85 | 35,96 | 41,60 | 91,2 | 2,194 |
| 2 | 3.425,86 | 65,48 | 58,80 | 70,28 | 165,2 | 2,351 |
| 4 | 4.198,00 | 78,86 | 65,37 | 75,80 | 248,9 | 3,285 |

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo esta empaquetado para memoria de NPU Tensix, no para GPU; el tamano empaquetado del repositorio es de 11,0 GB.
- GPU recomendadas: no aplica. El formato de tiles Tensix no es ejecutable en GPU sin desempaquetar a BF16.
- Cabe en GPU consumer: no en el formato empaquetado. Tras desempaquetar a BF16 con `tensix-bfp-gptq`, el requisito de memoria dependera del tamano real del modelo base, que no esta verificado en la informacion proporcionada.
- Aceleradores objetivo: Tenstorrent Wormhole y Blackhole. Las mediciones se realizaron en Blackhole p300c (limite de placa 180 W) en configuraciones de 1, 2 y 4 chips sobre TT-QuietBox 2.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner, commits `ce67aea` para 1 chip y `f80b900` para 2 y 4 chips) con `tensix-kernels` (commit `02d7470`) sobre TT-NN 0.83.0. Desempaquetado a BF16 con `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks. En un chip, 38,85 tok/s en tg128 y 1.587,08 tok/s en prefill pp512; energia de 2,194 J/token.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas con otras cuantizaciones del mismo modelo base ni con modelos de la misma categoria en hardware Tenstorrent. La model card menciona un archivo `BENCHMARKS.md` con "rivals", pero su contenido no esta incluido en los datos disponibles.

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP | No disponible | No disponible | MIT | Tenstorrent Tensix | Hugging Face, 123 descargas |
| microsoft/Phi-4-reasoning (base) | No disponible | No disponible | MIT | GPU / CPU | Hugging Face |
| Otras cuantizaciones de Phi-4-reasoning | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo esta empaquetado exclusivamente para Tenstorrent Tensix; no es ejecutable en GPU o CPU sin desempaquetar a BF16.
- La cuantizacion BFP4 en MLP introduce una divergencia KL media de 0,01581 frente a BF16; aunque la coincidencia greedy-32 es total, no se han publicado evaluaciones de calidad en tareas de razonamiento (MMLU, GSM8K, HumanEval) que confirmen el impacto en tareas complejas.
- Las mediciones de rendimiento se realizaron en batch 1 con decodificacion trazada simple y MTP desactivado; no se reportan metricas con batching concurrente ni con MTP activado.
- La model card declara soporte de idioma ingles, aunque las mediciones de KL incluyen texto en coreano; no se detalla la calidad en otros idiomas.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo base Phi-4-reasoning puede presentar sesgos y alucinaciones propios de los modelos de lenguaje; no se reportan evaluaciones de seguridad especificas para esta cuantizacion.
- La licencia es MIT, igual que el modelo base, pero las modificaciones se documentan en un archivo `NOTICE` que no se detalla en la informacion proporcionada.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El rendimiento depende de la version de TT-NN (0.83.0) y de los commits concretos de `tensix-runner` y `tensix-kernels`; versiones distintas pueden cambiar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card, no incluido en los datos): https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
