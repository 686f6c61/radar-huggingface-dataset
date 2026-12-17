# Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix

## Resumen

Este repositorio contiene un port del modelo de conduccion "Chestnut" (codenamed Mountain Dew) de comma.ai, originalmente publicado en ONNX FP16, para el runtime TT-NN de los aceleradores Tenstorrent Tensix. El port, desarrollado por Xylolabs, proporciona pesos empaquetados en formato BF16x2, codigo fuente del interprete y de los kernels, una referencia ONNX en FP32 y casos sinteticos de paridad. No es un modelo de lenguaje generativo, sino un modelo de percepcion y planificacion para conduccion autonoma integrado en openpilot v0.11.2.

La relevancia de este artefacto es que permite ejecutar el modelo de conduccion de comma.ai sobre hardware Tenstorrent (Blackhole y Wormhole) en lugar de depender exclusivamente de GPUs o del hardware nativo de comma. El repositorio ocupa 3,5 GB y los pesos BF16x2 suman 1.856.802.368 bytes. El formato BF16x2 almacena cada peso de matriz como dos tiles BF16 (valor alto y residual), lo que reduce el error frente a la referencia FP32 ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de conduccion de comma.ai; no se especifica en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16x2 (dos tiles BF16 por peso: alto y residual); referencia ONNX en FP32 |
| Idiomas soportados | no disponible (modelo de conduccion, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | pesos empaquetados para TT-NN (BF16x2); referencia ONNX FP32; el ONNX FP16 original no se incluye |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo Chestnut en la documentacion proporcionada. Se trata del modelo de conduccion de comma.ai denominado internamente "Mountain Dew", asociado a openpilot v0.11.2 (commit 6f4c0faf1f85132734e94aa39c67143f823b9324 del 2026-10-14). El modelo original se publica como ONNX FP16; este port lo adapta a TT-NN para Tenstorrent Tensix.

La innovacion tecnica principal del port es el esquema de pesos BF16x2: cada peso de matriz se descompone en dos tiles BF16 (alto y residual), lo que reduce el error de cuantizacion. Segun la tabla del autor, con TT-Sim v1.17.0 y tt-metal v0.83.0 frente a la referencia FP32 ONNX, el port alcanza un PCC minimo de 0,999999967562, un nRMSE maximo de 0,000655936045264 y un error absoluto maximo de 0,0188369750977 por cabeza. No se indica si el modelo original recibio entrenamiento con RLHF, DPO u otras tecnicas, ni el numero de tokens o la composicion del dataset.

## Capacidades

- Percepcion y planificacion para conduccion autonoma dentro de openpilot v0.11.2.
- Inferencia sobre aceleradores Tenstorrent Tensix mediante el runtime TT-NN.
- Ejecucion con pesos empaquetados BF16x2 con paridad numerica verificada frente a la referencia FP32 ONNX.
- Incluye codigo fuente del interprete y de los kernels, referencia ONNX FP32 y casos sinteticos de paridad.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingue.

## Casos de uso

- Ejecucion de openpilot sobre hardware Tenstorrent: permite desplegar el modelo de conduccion Chestnut en aceleradores Blackhole o Wormhole usando TT-NN en lugar de GPUs, aprovechando el runtime nativo del fabricante.
- Validacion de paridad numerica: los casos sinteticos incluidos y la referencia ONNX FP32 permiten verificar que el port BF16x2 reproduce el comportamiento del modelo original antes de llevarlo a produccion.
- Investigacion en cuantizacion BF16x2: el esquema de dos tiles BF16 (alto y residual) sirve como caso de estudio para reducir el error de cuantizacion en modelos de percepcion.
- Desarrollo de kernels TT-NN: el codigo fuente del interprete y de los kernels puede reutilizarse como base para portar otros modelos ONNX a Tenstorrent.
- Simulacion previa al hardware: con TT-Sim v1.17.0 se puede evaluar el modelo sin disponer fisicamente de un acelerador Tensix.
- Integracion en pipelines de conduccion asistida: el modelo puede integrarse en flujos de openpilot v0.11.2 para investigacion y prototipado de funciones de conduccion, siempre que se disponga del runtime de openpilot (no incluido en el repositorio).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de paridad numerica frente a la referencia FP32 ONNX:

| Metrica | Valor |
|---|---|
| PCC minimo | 0,999999967562 |
| nRMSE maximo | 0,000655936045264 |
| Error absoluto maximo | 0,0188369750977 |
| Tamaño de pesos BF16x2 | 1.856.802.368 bytes |

Medido con TT-Sim v1.17.0 y tt-metal v0.83.0, por cabeza.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 3,5 GB y los pesos BF16x2 suman 1.856.802.368 bytes.
- GPU recomendadas: no aplica; el modelo esta pensado para aceleradores Tenstorrent Tensix (Blackhole, Wormhole).
- Compatibilidad con GPU consumer: no disponible; el formato de pesos es especifico de TT-NN.
- Opciones de despliegue: runtime TT-NN con tt-metal v0.83.0; simulador TT-Sim v1.17.0 para evaluacion sin hardware; descarga via `hf download Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix --include "bf16x2/*" --local-dir openpilot-Chestnut-Tenstorrent-Tensix`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs openpilot-Chestnut-Tenstorrent-Tensix | Pesos BF16x2 para TT-NN + ONNX FP32 de referencia | Tenstorrent Tensix | MIT | Hugging Face |
| comma.ai openpilot Chestnut (original) | ONNX FP16 | GPU / hardware comma | MIT (segun el port) | Hugging Face (commaai/openpilot_driving_models) |
| Otros ports de openpilot a aceleradores alternativos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento ni capacidades multilingues.
- El repositorio omite el modelo ONNX FP16 original y el runtime de openpilot; para ejecutarlo en produccion hay que obtenerlos por separado.
- Los pesos estan empaquetados para TT-NN y no son directamente utilizables en GPUs convencionales ni en runtimes como vLLM, llama.cpp u Ollama.
- Las metricas de paridad se han medido con TT-Sim v1.17.0 y tt-metal v0.83.0; cambios de version pueden alterar los resultados.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto porque el modelo no es generativo.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El uso en conduccion real requiere validacion adicional y el cumplimiento de las condiciones de uso de openpilot y de comma.ai.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix
- Guia de formato BF16x2: https://huggingface.co/Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix/blob/main/bf16x2/README.md
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo ONNX FP16 original de comma.ai: https://huggingface.co/commaai/openpilot_driving_models/blob/ea306f534159ac9a3caab0ac3bd4a5f82f9cd805/8d736683-fed4-4e48-96fd-eae5d9d5bc56/12864/big_driving_supercombo.onnx
- openpilot v0.11.2: https://github.com/commaai/openpilot/tree/6939d172e85e3b91f16d90cc8de72e8f938cc196
- Commit del modelo Mountain Dew: https://github.com/commaai/openpilot/commit/6f4c0faf1f85132734e94aa39c67143f823b9324
- Commit de la release v0.11.2: https://github.com/commaai/openpilot/commit/3273b97113edfb8272ee34390f562d0a71900d9d
