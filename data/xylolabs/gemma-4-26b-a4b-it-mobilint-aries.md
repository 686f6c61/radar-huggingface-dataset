# Xylolabs/gemma-4-26B-A4B-it-Mobilint-ARIES

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-Mobilint-ARIES` es un empaquetado cuantizado del modelo de texto `google/gemma-4-26B-A4B-it`, distribuido por Xylolabs Inc. en formato `.mxqpack` para su ejecución sobre la NPU Mobilint ARIES (MLA100). No es un modelo entrenado desde cero, sino una conversión del modelo base de Google (commit `4d7ae4984b`) a un formato propietario de la NPU, con expertos en 4 y 6 bits, atención en 6 bits y activaciones en 16 bits.

El modelo base es un transformer de mezcla de expertos (MoE) con 26B parámetros totales y aproximadamente 4B activos por token, según la nomenclatura `26B-A4B` de Google, orientado a generación de texto y conversación (`-it`). El pack ocupa 17,98 GB y está pensado para despliegues *edge* o en estaciones de trabajo con la NPU MLA100, donde ofrece 9,42 tokens/s de decodificación y 19,2 W de consumo en decodificación.

Su relevancia radica en que demuestra la viabilidad de ejecutar un MoE de 26B parámetros en hardware NPU de baja potencia mediante cuantización mixta, con una divergencia medida frente al modelo FP32 original (KL de 0,5023 en WikiText-2 y 0,3203 en chat sobre 256 tokens). La licencia declarada es Apache 2.0 y el proyecto es una iniciativa comunitaria independiente no afiliada a Mobilint, Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 26B (según denominación del modelo base) |
| Parametros activos | Aproximadamente 4B (denominación A4B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Expertos en 4 y 6 bits, atención en 6 bits, activaciones en 16 bits (formato `.mxqpack`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (pack de Mobilint ARIES / MLA100) |

## Arquitectura y entrenamiento

El pack encapsula el modelo de texto de `google/gemma-4-26B-A4B-it`, una arquitectura de mezcla de expertos con 26B parámetros totales y unos 4B activos por token. La model card no detalla la composición del dataset de entrenamiento del modelo base, el número de tokens vistos ni si hubo etapas de RLHF o DPO; esa información corresponde a la ficha del modelo original de Google y no está incluida en esta conversión.

La innovación técnica de este artefacto es la cuantización heterogénea por componente: los expertos del MoE se empaquetan en 4 y 6 bits, la atención en 6 bits y las activaciones se mantienen en 16 bits, todo dentro del formato `.mxqpack` que consume el runtime `aries-rt`. El autor reporta la fidelidad frente al original en FP32 mediante divergencia KL sobre 256 tokens: 0,5023 en WikiText-2 y 0,3203 en un dataset de chat, junto con precisión Top-1 del 77,7 % y 87,5 % respectivamente. El modelo expone un modo de razonamiento (etiquetas think) que se activa o desactiva con el flag `--thought-stub false` del runtime; por defecto responde de forma directa.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, variante `-it`).
- Modo de razonamiento opcional mediante etiquetas think, controlable por flag del runtime.
- Ejecución en NPU Mobilint ARIES (MLA100) a través del runtime `aries-rt` de `mblt-open-runtime` v0.8.0 o superior.
- Interfaz de chat por línea de comandos (`aries-rt pack-llm ... --chat --prompt ... --max-tokens ...`).
- Soporte de lectura de prompt token a token y generación con límite de tokens configurable.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni function calling para este pack.

## Casos de uso

- Inferencia local en estaciones de trabajo con NPU MLA100: el pack de 17,98 GB y 15,79 GiB de DRAM en NPU permite ejecutar un MoE de 26B parámetros en un perfil de consumo de 19,2 W en decodificación, adecuado para escritorios o entornos de laboratorio con hardware Mobilint.
- Asistentes conversacionales de baja potencia: la variante `-it` y la interfaz de chat del runtime permiten desplegar un asistente de texto en un equipo con NPU ARIES sin GPU dedicada, con 9,42 tokens/s de decodificación.
- Entornos con restricciones energéticas o térmicas: el consumo medido de 19,2 W en decodificación hace viable su uso en equipos compactos, dispositivos conectados por dock USB4 o despliegues en el borde donde una GPU no es opción.
- Evaluación de cuantización para NPU: los datos de KL frente al FP32 original (0,5023 en WikiText-2 y 0,3203 en chat) permiten comparar la pérdida de fidelidad del esquema de 4/6 bits frente a alternativas y decidir si es aceptable para una aplicación concreta.
- Prototipado de agentes de código sobre NPU: la model card incluye un flujo de arranque rápido orientado a agentes de programación que ejecutan el modelo mediante `mblt-open-runtime`, útil para automatizar pruebas de integración con el stack de Xylolabs.
- Investigación en cuantización mixta de MoE: el empaquetado con expertos en 4 y 6 bits y atención en 6 bits sirve como referencia reproducible para estudiar el impacto de asignar distinta precisión a cada componente del modelo.
- Validación de pipelines de despliegue en Linux x86-64: el script de instalación del runtime y el comando `hf download` permiten reproducir el entorno completo, útil para equipos que evalúan la NPU MLA100 antes de adquirir hardware.

## Benchmarks y rendimiento

Datos publicados en la model card para el pack `gemma-4-26b-a4b-it-mla100.mxqpack`:

| Metrica | Valor |
|---|---|
| Tamaño del fichero | 17,98 GB |
| DRAM de la NPU | 15,79 GiB |
| KL vs. FP32 original (WikiText-2) | 0,5023 |
| KL vs. FP32 original (chat) | 0,3203 |
| Top-1 (WikiText-2) | 77,7 % |
| Top-1 (chat) | 87,5 % |
| Velocidad de decodificación | 9,42 tokens/s |
| Tiempo hasta el primer token | 12,3 s |
| Consumo en decodificación | 19,2 W |

Condiciones de medida: KL calculada frente al original en FP32 sobre 256 tokens (menor es mejor); velocidad medida para 512 tokens generados tras un prompt de 128 tokens, con la tarjeta en un dock USB4; el consumo cubre solo la decodificación; el prompt se lee token a token. El autor enlaza `BENCHMARKS.md`, `accuracy-by-size.csv` y `MANIFEST` con el detalle.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- NPU: Mobilint ARIES (MLA100), con 15,79 GiB de DRAM ocupados por el pack de 17,98 GB.
- Controlador: `aries-open-driver` v0.2.0 o superior.
- Runtime: `aries-rt` de `mblt-open-runtime` v0.8.0 o superior, instalable en Linux x86-64 mediante script de instalación precompilado.
- Almacenamiento: al menos 18 GB libres para descargar el `.mxqpack`.
- No es ejecutable en GPU convencional (A100, H100, RTX 4090) ni en GPU de consumo: el formato está ligado a la NPU MLA100 y al runtime `aries-rt`. Tampoco se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Rendimiento medido: 9,42 tokens/s en decodificación y 12,3 s hasta el primer token, con el dispositivo conectado por un dock USB4 y una ventana de generación de 512 tokens tras un prompt de 128 tokens.
- Consumo: 19,2 W durante la decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-26B-A4B-it-Mobilint-ARIES` | 26B totales, ~4B activos | No disponible | Apache 2.0 | `.mxqpack` / NPU Mobilint ARIES (MLA100) | 17,98 GB; 9,42 tok/s; 19,2 W en decodificación |
| `google/gemma-4-26B-A4B-it` (modelo base) | 26B totales, ~4B activos | No disponible | No disponible en la información | Pesos originales (safetensors, presumiblemente) | Sin cuantizar a `.mxqpack`; sin datos de velocidad en esta ficha |
| Otras conversiones cuantizadas del mismo base | 26B totales, ~4B activos | No disponible | No disponible | GGUF u otros formatos para GPU/CPU | No se han encontrado en la información disponible |

La única comparación directamente sustentada por los datos proporcionados es frente al modelo base en FP32, respecto al cual el pack presenta los valores de KL y Top-1 ya indicados. No hay datos de benchmarks frente a modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Dependencia total del hardware y software propietario: el pack solo funciona en NPU Mobilint ARIES (MLA100) con `aries-open-driver` v0.2.0+ y `mblt-open-runtime` v0.8.0+ en Linux x86-64, lo que impide su uso en GPU, CPU o en otros sistemas operativos.
- Divergencia respecto al original en FP32: la KL medida (0,5023 en WikiText-2 y 0,3203 en chat) y el Top-1 del 77,7 % en WikiText-2 indican pérdida de fidelidad por la cuantización de 4/6 bits; conviene validar el impacto en la tarea concreta antes de producción.
- Latencia alta hasta el primer token: 12,3 s medidos con prompt de 128 tokens y lectura token a token, lo que desaconseja su uso en aplicaciones interactivas sensibles a la latencia.
- Rendimiento moderado: 9,42 tokens/s en decodificación lo hace apto para prototipos y aplicaciones no críticas, no para servicios de alto rendimiento.
- Riesgo de alucinación inherente a los modelos generativos de la familia, agravado por el error de cuantización; no se documentan mitigaciones específicas en la model card.
- Idiomas soportados no especificados en esta ficha; debe consultarse la model card del modelo base para el detalle multilingüe.
- Longitud de contexto no disponible en la información proporcionada.
- Licencia declarada Apache 2.0 para este pack, con aviso de que se trata de un proyecto comunitario independiente no afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint, Inc., por lo que deben respetarse las restricciones de uso de marca.
- No se documentan capacidades de tool calling, function calling ni agentes más allá del flujo de arranque con `mblt-open-runtime`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Runtime `mblt-open-runtime`: https://github.com/XylolabsInc/mblt-open-runtime
- Driver `aries-open-driver`: https://github.com/XylolabsInc/aries-open-driver
- Script de instalación del runtime: https://raw.githubusercontent.com/XylolabsInc/mblt-open-runtime/v0.8.0/scripts/install.sh
- Repositorio de referencia `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks (enlazada en la model card): `BENCHMARKS.md`
- CSV de precisión por tamaño (enlazado en la model card): `accuracy-by-size.csv`
- Manifiesto del pack (enlazado en la model card): `MANIFEST`
- Licencia y avisos del reparto (enlazados en la model card): `LICENSE`, `NOTICE`
