# Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-instruct-Tensix-BFP4-MLP es una cuantizacion del modelo Phi-4-mini-instruct de Microsoft, adaptada especificamente para aceleradores Tenstorrent Tensix (arquitecturas Blackhole y Wormhole). El trabajo lo publica Xylolabs, un proyecto comunitario independiente sin afiliacion con Tenstorrent Inc., y redistribuye los pesos del modelo base en formato de tiles Tensix con cuantizacion block floating point (BFP), usando `bfloat4_b` para las capas MLP y `bfloat8_b` para la atencion.

El modelo base, Phi-4-mini-instruct, es un transformer decoder-only de la familia Phi-4 de Microsoft, disenado para tareas de generacion de texto, razonamiento y codigo en un tamano compacto apto para despliegue en hardware de borde y aceleradores dedicados. Esta version cuantizada reduce el espacio de almacenamiento a 4,689 GB en formato empaquetado y mantiene una divergencia KL media de 0,050273 frente a BF16 sobre 16.312 posiciones de evaluacion en ingles y coreano.

La relevancia de esta ficha radica en que ejemplifica el ecosistema emergente de pesos cuantizados para NPU y aceleradores no-GPU, con metricas de rendimiento medidas sobre hardware real (Blackhole p300c) y verificacion de fidelidad numerica (PCC >= 0,999988 en las capas 0, 16 y 31, coincidencia greedy en 32/32 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-4-mini-instruct), con tiles Tensix y cuantizacion block floating point |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (MLP), `bfloat8_b` (atencion), resto de tensores en BF16; formato block floating point empaquetado |
| Idiomas soportados | Ingles (declarado en la model card); la evaluacion KL incluye tambien coreano |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | Tiles Tensix empaquetados en safetensors (`bfp4-packed/`), descomprimibles a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `microsoft/Phi-4-mini-instruct`, un transformer decoder-only de la familia Phi-4. Sobre ese modelo, Xylolabs aplica una cuantizacion post-entrenamiento a formato block floating point orientada a los tiles nativos de Tensix: las capas MLP se cuantizan a `bfloat4_b` (4 bits con exponente compartido por bloque) y las capas de atencion a `bfloat8_b` (8 bits), mientras que el resto de tensores permanecen en BF16. Los pesos resultantes se almacenan como tiles Tensix empaquetados en `bfp4-packed/`.

No se proporcionan detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card de Microsoft y no aparece en la documentacion de esta cuantizacion. La innovacion tecnica destacable de esta version es la propia metodologia de cuantizacion BFP para Tensix, con verificacion de fidelidad numerica: las capas 0, 16 y 31 alcanzan un PCC >= 0,999988 y la decodificacion greedy coincide con Transformers en 32 de 32 tokens. La divergencia KL media frente a BF16 es de 0,050273 sobre 16.312 posiciones en ingles y coreano.

## Capacidades

- Generacion de texto en ingles, con las capacidades heredadas de Phi-4-mini-instruct (razonamiento, matematicas y codigo segun el modelo base).
- Inferencia optimizada para aceleradores Tenstorrent Tensix mediante `tensix-runner` y la libreria `ttnn`.
- Decodificacion trazada (traced decode) con soporte de batch 1 en las mediciones publicadas.
- Desempeno medido en prefill (pp512) y generacion (tg128) con distintas profundidades de contexto (d=0 y d=4096).
- Compatibilidad con el ecosistema `tt-metal` y `ttnn` version 0.83.0.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) para esta version cuantizada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent Blackhole (TT-QuietBox 2): el modelo esta empaquetado en tiles Tensix y se ejecuta directamente con `tensix-runner`, lo que permite servir generacion de texto en hardware no-GPU con consumo medido de 75,6 W a 1 chip y 202,8 W a 4 chips.
- Inferencia de bajo consumo energetico: con 0,629 J/token a 1 chip y decodificacion sostenida de 120,48 tok/s, es adecuado para entornos con restricciones termicas o de potencia, como estaciones de borde o laboratorios con presupuesto electrico limitado.
- Evaluacion de tecnicas de cuantizacion BFP: investigadores que estudian block floating point pueden usar este checkpoint como referencia reproducible, con metricas KL y PCC publicadas frente a BF16.
- Prototipado de pipelines de generacion de texto en ingles: el modelo base Phi-4-mini-instruct cubre tareas de resumen, respuesta a preguntas y generacion asistida, y esta version mantiene la coincidencia greedy con Transformers en las pruebas publicadas.
- Escalado multi-chip: las mediciones a 2 y 4 chips (hasta 9.339,22 tok/s en pp512 y 158,71 tok/s en decodificacion sostenida) permiten planificar despliegues con requisitos de throughput crecientes.
- Integracion en flujos de investigacion sobre hardware abierto: al ser un proyecto comunitario con licencia MIT y herramientas publicas (`tensix-runner`, `tensix-bfp-gptq`), es util para equipos que quieren experimentar con inferencia en Tensix sin depender de stacks propietarios.
- Conversion y reempaquetado de pesos: el comando `python -m tensix_bfp.packed unpack` permite recuperar los tensores en BF16 para analisis, comparacion o reutilizacion en otros pipelines.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, traced decode, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.399,67 | 114,34 | 95,85 | 120,48 | 75,6 | 0,629 |
| `bfp4-packed/` | 2 | 7.505,50 | 148,35 | 121,82 | 154,63 | 123,0 | 0,796 |
| `bfp4-packed/` | 4 | 9.339,22 | 153,60 | 132,57 | 158,71 | 202,8 | 1,278 |

Metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,050273 |
| Posiciones evaluadas | 16.312 (ingles y coreano) |
| PCC en capas 0, 16 y 31 | >= 0,999988 |
| Coincidencia greedy con Transformers | 32/32 tokens |
| Tamano empaquetado | 4,689 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para GPU; el checkpoint esta disenado para tiles Tensix, no para CUDA. El tamano empaquetado es de 4,689 GB, pero no se infiere VRAM a partir de el.
- GPU recomendadas: no aplica; el modelo se ejecuta en aceleradores Tenstorrent Tensix (Blackhole p300c en las mediciones publicadas, con menciones a Wormhole en las marcas registradas).
- Cabe en consumer GPU: no disponible; el formato de pesos (tiles Tensix empaquetados) no es directamente compatible con GPUs convencionales sin desempaquetar a BF16.
- Opciones de despliegue: `tensix-runner` (commit `ce67aea` o posterior) sobre `ttnn` 0.83.0 y `tt-metal`; `tensix-bfp-gptq` para desempaquetar tiles a BF16.
- Latencia y throughput: medidos en Blackhole p300c con 1, 2 y 4 chips (ver tabla de benchmarks). A 1 chip: 5.399,67 tok/s en pp512 y 120,48 tok/s en decodificacion sostenida con 75,6 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tensix-BFP4-MLP (este) | No disponible | No disponible | KL 0,050273 vs BF16; 120,48 tok/s sostenidos a 1 chip Blackhole | MIT | Hugging Face, 136 descargas |
| microsoft/Phi-4-mini-instruct (base) | No disponible en la informacion | No disponible en la informacion | Referencia BF16 de la comparacion KL | MIT | Hugging Face (modelo base) |
| Otras cuantizaciones de Phi-4-mini-instruct (GGUF, AWQ, GPTQ) | No disponible | No disponible | No disponible | MIT (heredada) | No disponible en la informacion |

La comparativa con alternativas de la misma categoria (cuantizaciones para GPU o CPU de Phi-4-mini-instruct) no esta disponible en la informacion proporcionada. La diferencia principal de esta version es su destino: tiles Tensix para aceleradores Tenstorrent en lugar de formatos GGUF o safetensors para CUDA/CPU.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al heredar el modelo base, arrastra los sesgos de Phi-4-mini-instruct.
- Riesgo de alucinacion: no se cuantifica en la model card; la cuantizacion a 4 bits en MLP introduce una divergencia KL media de 0,050273 frente a BF16, que puede afectar a tareas sensibles a la precision numerica.
- Limitaciones de contexto o idioma: el idioma declarado es ingles; la evaluacion KL incluye coreano, pero no se documenta soporte multilingue amplio. La longitud de contexto no esta disponible.
- Restricciones de licencia: licencia MIT heredada del modelo base; se debe citar `microsoft/Phi-4-mini-instruct` y respetar los archivos `LICENSE`, `NOTICE` y `CODE_LICENSE`.
- Caveat de produccion: el modelo requiere hardware Tenstorrent Tensix y el stack `ttnn`/`tt-metal`; no es ejecutable directamente en GPUs CUDA sin desempaquetar a BF16. Las mediciones publicadas son con batch 1 y MTP desactivado, por lo que el throughput en otros regimenes no esta verificado.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
- Resultado de busqueda web no relacionado con el modelo (manual de reloj Seiko Cal. 7T62): https://www.seikowatches.com/us-en/-/media/Files/Common/Seiko/instructions/English/7/7T62/7T62.pdf
