# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix es una cuantización del modelo microsoft/Phi-4-reasoning, publicada por Xylolabs, específicamente empaquetada para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base es un transformer de razonamiento de la familia Phi-4, y esta variante lo adapta al formato de tiles Tensix con cuantización block floating point (BFP4 para las capas MLP, BFP8 para atención y BF16 para el resto), reduciendo el peso del repositorio a 11,0 GB.

La propuesta resulta relevante para desarrolladores que despliegan modelos de razonamiento en hardware NPU de Tenstorrent en lugar de GPU convencionales. La model card reporta métricas de fidelidad (KL medio de 0,01581 frente a BF16 sobre 14.528 posiciones) y de rendimiento en Blackhole TT-QuietBox 2, con tasas de prefill de hasta 4.198 tok/s y decode de 78,86 tok/s en configuraciones de 4 chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Phi-4-reasoning); pesos empaquetados en tiles Tensix con block floating point |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP, `bfloat4_b`), BFP8 (atencion, `bfloat8_b`), BF16 (resto); empaquetado en `bfp4-packed/` |
| Idiomas soportados | Ingles (etiqueta `language: en`); la evaluacion KL incluye texto en ingles y coreano |
| Licencia | MIT |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), safetensors; desempaquetable a BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del base microsoft/Phi-4-reasoning, orientada a NPUs Tenstorrent Tensix (Wormhole, Blackhole). La cuantizacion emplea block floating point: las capas MLP usan `bfloat4_b`, las capas de atencion usan `bfloat8_b` y el resto de pesos permanece en `bf16`. Los pesos se presentan como tiles Tensix empaquetados en el directorio `bfp4-packed/`, con un tamano empaquetado de 11,042 GB.

La fidelidad de la cuantizacion se mide con KL medio de 0,01581 frente a BF16, calculado sobre 14.528 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). La model card indica que el decode greedy-32 coincide con transformers en 32/32 casos, con PCC por capa >= 0,999992. No se detallan en la informacion proporcionada los datos de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento (el modelo base es Phi-4-reasoning).
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0.
- Inferencia con prefill y decode trazados (plain traced decode, MTP desactivado segun la model card).
- Desempaquetado a BF16 mediante `tensix-bfp-gptq` para uso fuera del formato empaquetado.
- Soporte de tool calling, function calling, agentes y vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: la etiqueta oficial es solo ingles; la evaluacion KL incluye coreano, pero no se declara soporte multilingue.

## Casos de uso

- Despliegue de razonamiento en NPUs Tenstorrent: el modelo esta empaquetado en tiles Tensix y se ejecuta con `tensix-runner`, lo que permite servir Phi-4-reasoning en Wormhole o Blackhole sin GPU.
- Inferencia de bajo consumo energetico: la model card reporta 2,194 J/tok en 1 chip Blackhole y 2,351 J/tok en 2 chips, adecuado para entornos con restricciones de potencia.
- Servicio en configuracion multi-chip: con 4 chips Blackhole se alcanzan 4.198 tok/s de prefill y 78,86 tok/s de decode, util para cargas de generacion concurrente en un TT-QuietBox 2.
- Evaluacion de cuantizacion BFP4/BFP8: el repositorio incluye metricas KL frente a BF16, por lo que sirve como referencia para estudiar el impacto de block floating point en modelos de razonamiento.
- Prototipado en hardware abierto: al ser un proyecto comunitario con licencia MIT, se puede integrar en pipelines de investigacion sobre aceleradores Tensix.
- Conversion y reempaquetado: el flujo `tensix-bfp-gptq` permite desempaquetar a BF16 y reutilizar los pesos en otros entornos.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decode trazado sin MTP):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1.587,08 | 38,85 | 35,96 | 41,60 | 91,2 | 2,194 |
| 2 | 3.425,86 | 65,48 | 58,80 | 70,28 | 165,2 | 2,351 |
| 4 | 4.198,00 | 78,86 | 65,37 | 75,80 | 248,9 | 3,285 |

Fidelidad de la cuantizacion:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atencion `bfloat8_b`; resto `bf16` | 11,042 | 0,01581 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole (probado en Blackhole p300c / TT-QuietBox 2).
- VRAM: no aplica; el modelo se ejecuta en memoria de los chips Tensix. El repositorio ocupa 11,0 GB empaquetado.
- Configuraciones probadas: 1, 2 y 4 chips Blackhole, con limite de placa de 180 W por chip.
- GPU consumer: no disponible; el formato empaquetado esta pensado para Tensix, no para CUDA.
- Despliegue: `tensix-runner` (commits `ce67aea` para 1 chip y `f80b900` para 2/4 chips) con `tensix-kernels` (`02d7470`) sobre TT-NN 0.83.0; descarga con `hf download`.
- Throughput y latencia: ver tabla de benchmarks (prefill 1.587-4.198 tok/s; decode 35,96-78,86 tok/s segun configuracion y longitud).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-reasoning-Tenstorrent-Tensix (este) | No disponible | No disponible | Tenstorrent Tensix (Wormhole, Blackhole) | MIT | Hugging Face, 123 descargas |
| microsoft/Phi-4-reasoning (base) | No disponible | No disponible | GPU/CPU convencionales | MIT (segun la model card) | Hugging Face |
| Otras cuantizaciones de Phi-4-reasoning (GGUF, etc.) | No disponible | No disponible | GPU consumer / CPU | MIT (segun la model card) | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento frente a otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: KL medio de 0,01581 frente a BF16, medido solo sobre texto en ingles y coreano.
- El modelo esta empaquetado para Tensix; no es directamente utilizable en GPU o CPU sin desempaquetar a BF16.
- Idioma declarado: solo ingles. El soporte multilingue no esta garantizado.
- Riesgo de alucinacion del modelo base: no evaluado en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT, pero se debe citar microsoft/Phi-4-reasoning y respetar el `NOTICE` de modificaciones.
- Proyecto comunitario independiente: no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El rendimiento reportado corresponde a versiones concretas de `tensix-runner`, `tensix-kernels` y TT-NN 0.83.0; cambios de version pueden alterar los resultados.
- Contexto maximo y requisitos de memoria por chip no estan detallados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
