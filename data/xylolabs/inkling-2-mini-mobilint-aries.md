# Xylolabs/Inkling-2-Mini-Mobilint-ARIES

## Resumen

Inkling-2-Mini-Mobilint-ARIES es un empaquetado cuantizado del modelo de texto `thinkingmachines/Inkling-2-Mini` en formato `.mxqpack`, preparado por Xylolabs para ejecutarse sobre el acelerador NPU Mobilint ARIES (MLA100). El modelo base es una arquitectura MoE de tipo transformer, mientras que esta variante emplea expertos de 4 y 6 bits, atención de 8 bits y activaciones de 16 bits, con un tamaño de repositorio de 17,1 GB.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una adaptación de inferencia para hardware especializado (NPU), lo que permite ejecutar un MoE de gran tamaño en un acelerador de bajo consumo (17,5 W en decodificación) en lugar de GPUs de datacenter. Está pensada para desarrolladores que despliegan el modelo en placas ARIES/MLA100 mediante el runtime `mblt-open-runtime` y el driver `aries-open-driver`.

Se distribuye con licencia Apache 2.0, el modelo base se identifica como `thinkingmachines/Inkling-2-Mini`, y la tarjeta original enlaza una política de uso aceptable que conviene revisar antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según etiquetas del modelo; el modelo base es `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE según tags) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos 4-bit y 6-bit, atención 8-bit, activaciones 16-bit (formato `.mxqpack`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (formato propietario para Mobilint ARIES / MLA100) |

## Arquitectura y entrenamiento

El paquete contiene la parte textual del modelo base `thinkingmachines/Inkling-2-Mini` (commit `5703cc202c`), que según las etiquetas corresponde a una arquitectura MoE. Xylolabs no ha vuelto a entrenar el modelo: ha realizado una cuantización específica para la NPU MLA100, con expertos de 4 y 6 bits, atención de 8 bits y activaciones de 16 bits, empaquetada en un archivo `.mxqpack`. No se aportan en la información disponible detalles sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas del modelo base.

La model card indica que el modelo "piensa antes de responder" y permite ajustar el esfuerzo de razonamiento mediante el parámetro `--thought-stub true`, que fija el esfuerzo de thinking a 0 en lugar de 0,9. Este comportamiento sugiere que el modelo base dispone de un modo de razonamiento con etiquetas think, pero no se detalla más en la información disponible.

## Capacidades

- Generación de texto en inglés (el prompt de ejemplo y la evaluación se realizan en inglés; idiomas oficiales no disponibles).
- Modo de razonamiento (thinking) configurable: esfuerzo 0,9 por defecto y 0 con `--thought-stub true`.
- Generación conversacional mediante el modo `--chat` del runtime `aries-rt`.
- Ejecución sobre NPU Mobilint ARIES (MLA100) a través de `mblt-open-runtime` `v0.10.0` o superior y `aries-open-driver` `v0.2.0` o superior en Linux x86-64.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en NPU de bajo consumo: el paquete permite ejecutar el MoE en una placa ARIES (MLA100) con un consumo de decodificación de 17,5 W, adecuado para entornos con presupuesto energético reducido o hardware sin GPU.
- Despliegue en estaciones con dock USB4: la model card reporta los benchmarks con la tarjeta en un dock USB4, por lo que el paquete es apto para PCs con acelerador externo.
- Experimentación con cuantización MoE mixta (4-bit/6-bit): útil para desarrolladores que evalúan la degradación de calidad de expertos de precisión mixta sobre NPU.
- Integración en pipelines con `aries-rt pack-llm`: el comando documentado permite lanzar prompts con `--chat` y `--max-tokens`, integrable en scripts automatizados.
- Control de esfuerzo de razonamiento: con `--thought-stub true` se reduce el esfuerzo de thinking a 0, útil para respuestas rápidas o de baja latencia cuando no se requiere razonamiento extendido.
- Evaluación comparativa de fidelidad tras cuantización: los ficheros `BENCHMARKS.md`, `accuracy-by-size.csv` y `MANIFEST` permiten a un equipo comprobar KL y top-1 frente al original antes de sustituir la inferencia en GPU.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad y velocidad del paquete `inkling-2-mini-mla100.mxqpack`:

| Metrica | Valor |
|---|---|
| Tamaño del fichero | 17,15 GB |
| DRAM de la NPU | 15,11 GiB |
| KL frente al original (WikiText-2 / chat, 256 tokens) | 0,0098 / 0,2589 |
| Top-1 (WikiText-2 / chat) | 93,8% / 84,8% |
| KL sobre respuestas propias (8 preguntas, 2.523 tokens) | 0,0065 |
| Top-1 sobre respuestas propias | 97,5% |
| Decode | 4,88 tok/s |
| Primer token (first token) | 23,0 s |
| Consumo en decode | 17,5 W |

Condiciones declaradas: KL más bajo es mejor; la velocidad corresponde a 512 tokens generados tras un prompt de 128 tokens, con la tarjeta en un dock USB4; el consumo cubre solo decodificación; durante las pruebas otro acelerador del mismo PC estaba activo; el prompt se lee token a token. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Palabra clave del paquete: NPU Mobilint ARIES (MLA100), con 15,11 GiB de DRAM de NPU ocupados por el modelo.
- No está pensado para ejecutarse en GPUs convencionales (A100, H100, RTX 4090): el formato `.mxqpack` y el runtime `aries-rt` son específicos de la NPU MLA100.
- Software requerido: `aries-open-driver` `v0.2.0` o superior y `aries-rt` de `mblt-open-runtime` `v0.10.0` o superior, en Linux x86-64.
- Instalación documentada: script `install.sh --prebuilt --version v0.10.0` y descarga con `hf download`.
- Rendimiento reportado: 4,88 tok/s en decodificación y 23,0 s hasta el primer token (prompt de 128 tokens, 512 tokens generados, tarjeta en dock USB4).
- Consumo en decodificación: 17,5 W.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato; el despliegue documentado es exclusivamente con `mblt-open-runtime`.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-Mobilint-ARIES | `.mxqpack` cuantizado (expertos 4/6-bit) | NPU Mobilint ARIES (MLA100), 15,11 GiB DRAM | Apache 2.0 | Paquete cuantizado para NPU, KL 0,0098/0,2589, 4,88 tok/s |
| thinkingmachines/Inkling-2-Mini (original) | Pesos del modelo base | GPU u otro hardware compatible | Apache 2.0 (según base) | Referencia de fidelidad; el paquete reporta KL y top-1 frente a él |
| Otros modelos MoE de texto de tamaño similar | no disponible | no disponible | no disponible | No se dispone de información en la model card |

No se han proporcionado modelos comparables adicionales en la información disponible.

## Limitaciones y advertencias

- El paquete está ligado a un formato propietario (`.mxqpack`) y a hardware específico (Mobilint ARIES / MLA100); no es portable a GPUs sin reconversión.
- La cuantización introduce degradación medible: KL de 0,2589 y top-1 de 84,8% en texto de chat web (WikiText-2 / chat), frente a KL de 0,0065 y top-1 de 97,5% en respuestas propias. La model card atribuye el KL alto en chat a que el redondeo cambia qué expertos se activan.
- La latencia hasta el primer token es de 23,0 s en las condiciones medidas, elevada para aplicaciones interactivas; además, el prompt se procesa token a token.
- Los benchmarks se midieron con la tarjeta en un dock USB4 y con otro acelerador activo en el mismo PC, por lo que los valores pueden variar en otros entornos.
- Idioma: no se especifican idiomas soportados; el ejemplo y la evaluación son en inglés.
- Licencia Apache 2.0, pero la tarjeta del modelo original enlaza una Model Acceptable Use Policy que debe revisarse antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni respaldado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint, Inc.
- Número de descargas (0) y likes (0) en el momento de la consulta; el repo se creó y actualizó el 2026-12-29, sin histórico de adopción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-Mobilint-ARIES
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- `aries-open-driver`: https://github.com/XylolabsInc/aries-open-driver
- `mblt-open-runtime`: https://github.com/XylolabsInc/mblt-open-runtime
- Script de instalación: https://raw.githubusercontent.com/XylolabsInc/mblt-open-runtime/v0.10.0/scripts/install.sh
- Repositorio Tensix BFP GPTQ (logo/activos): https://github.com/XylolabsInc/tensix-bfp-gptq
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Ficheros de benchmark citados en la card: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `LICENSE`, `NOTICE` (en el repositorio de Hugging Face)
