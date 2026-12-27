# Xylolabs/Phi-4-mini-instruct-MLX-8bit

## Resumen

Phi-4-mini-instruct-MLX-8bit es una cuantizacion en 8 bits del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs y empaquetada en el formato MLX para ejecucion sobre Apple Silicon. El modelo base es un transformer decoder-only de la familia Phi-4-mini, disenado para generacion de texto y conversacion con una ventana de contexto de 32K tokens, y esta pensado para ejecutarse en memoria unificada de equipos Mac. Su relevancia actual radica en que permite desplegar localmente un modelo de instrucciones con capacidad de razonamiento y codigo en hardware de consumo de Apple sin depender de GPUs dedicadas. La cuantizacion emplea 8 bits afines con grupo de 64 y mantiene normas, escalas y sesgos en BF16, con un tamano de repositorio de 4,08 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Phi, tag `phi3`; `custom_code` en MLX) |
| Parametros totales | No disponible (los datos de recuento de parametros no estan verificados; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64 (normas, escalas y sesgos en BF16); existe tambien una variante MLX 4-bit con cuantizacion OBS |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX (`safetensors`, libreria `mlx`) |
| Tamano del repositorio | 4,08 GB (8-bit) / 2,55 GB (variante 4-bit) |
| Modelo base | microsoft/Phi-4-mini-instruct (revision `cfbefacb`) |
| Libreria / runtime | mlx, mlx-lm |
| Pipeline | text-generation (conversacional) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base microsoft/Phi-4-mini-instruct, un transformer decoder-only de la familia Phi etiquetado como `phi3` y cargado en MLX con `custom_code`. No se dispone de datos sobre el numero de parametros, el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO en la informacion proporcionada.

La contribucion de esta publicacion es la cuantizacion para Apple Silicon. El esquema utiliza cuantizacion afine de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. Frente a la referencia BF16, la model card reporta una divergencia KL media de 0,077579 y un 86,05% de acuerdo top-1 en WikiText-2, y 0,112911 de KL media con 83,14% de acuerdo top-1 en prosa reservada (held-out). Se publica emparejada con una variante MLX 4-bit (OBS) de 2,55 GB que obtiene 0,106258 de KL y 83,59% top-1 en WikiText-2 y 0,139254 de KL y 81,32% top-1 en held-out.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct.
- Razonamiento y resolucion de problemas de codigo y matematicas (heredados del modelo base Phi-4-mini-instruct; no hay benchmarks publicados en esta publicacion).
- Ventana de contexto de 32K tokens, adecuada para documentos y conversaciones extensas.
- Ejecucion local en Apple Silicon mediante `mlx_lm` (compatible con el flujo de agentes de codigo via prompt de arranque).
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible en la informacion proporcionada para esta cuantizacion.

## Casos de uso

- Asistente conversacional local en portatiles Mac: el modelo cabe en 16 GB de memoria unificada y ofrece 32K de contexto para mantener conversaciones multi-turno sin enviar datos a la nube.
- Generacion y revision de codigo en desarrollo local: ejecuta el modelo via `mlx_lm` para autocompletar y explicar codigo en el editor, aprovechando la ventaja de privacidad y coste cero de inferencia.
- Procesamiento de documentos largos en Mac miniair: con 32K de contexto se pueden resumir contratos, articulos o informes que caben en la ventana, ejecutando todo en local.
- Razonamiento y matematicas en prototipos de investigacion: util para experimentos academicos donde se necesita un modelo de instrucciones ligero sin infraestructura de GPU.
- Automatizacion de tareas de texto en pipelines de datos: generacion de resumenes, clasificacion o reescritura de lotes en Mac Studio con 64 GB o mas, evitando dependencias de APIs.
- Integracion en agentes de codigo: la model card proporciona un prompt de arranque para que agentes de codigo ejecuten el modelo en `mlx_lm`, integrandolo en flujos de desarrollo asistido.
- Comparativas de cuantizacion: como referencia para medir el equilibrio entre calidad (KL, top-1) y tamano frente a la variante 4-bit en entornos de investigacion experimental.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la referencia BF16 (divergencia KL media y acuerdo top-1) en WikiText-2 y prosa reservada, pero no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit (4,08 GB) | MLX 4-bit (2,55 GB) |
|---|---|---|
| WikiText-2 KL media | 0,077579 | 0,10625808759010281 |
| WikiText-2 top-1 | 86,05% | 83,59313725490196% |
| Held-out KL media | 0,112911 | 0,13925416157484752 |
| Held-out top-1 | 83,14% | 81,32352941176471% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada requerida (segun la model card): funciona desde 16 GB en MacBook Air / Mac mini, y en equipos de 24, 36, 48, 64, 128 y 256 GB (MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra).
- Cabe en GPU de consumo Apple: si, en cualquier Mac con Apple Silicon y al menos 16 GB de memoria unificada.
- Gestion de contexto: la tabla de hardware indica soporte de 32K de contexto en todos los perfiles listados, desde 16 GB.
- Opciones de despliegue: `mlx_lm.generate` (MLX / mlx-lm); no esta disenado para vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Variante de menor huella: existe la version MLX 4-bit de 2,55 GB para equipos con menos memoria.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: los datos de parametros y VRAM no deben inferirse del recuento de parametros del repositorio, que no esta verificado.

## Comparativa con modelos similares

| Modelo | Formato / tamano | Contexto | Rendimiento (relativo a BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Phi-4-mini-instruct-MLX-8bit (este) | MLX 8-bit, 4,08 GB | 32K | KL 0,0776 / top-1 86,05% (WikiText-2) | MIT | Hugging Face |
| Xylolabs Phi-4-mini-instruct-MLX-4bit | MLX 4-bit (OBS), 2,55 GB | 32K (segun tabla de hardware) | KL 0,1063 / top-1 83,59% (WikiText-2) | MIT | Hugging Face |
| microsoft/Phi-4-mini-instruct (base) | BF16, safetensors | 32K | Referencia | MIT | Hugging Face |

No se dispone de datos de comparacion con modelos externos a la familia Phi-4-mini en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos especificos en la informacion disponible; al heredar del modelo base Phi-4-mini-instruct, arrastra los sesgos del dataset original, que no se documenta aqui.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de su clase; no se han publicado evaluaciones especificas para esta cuantizacion.
- Perdida de calidad por cuantizacion: frente a BF16 se reporta un acuerdo top-1 del 86,05% en WikiText-2 y del 83,14% en held-out, lo que implica una derivacion mensurable de la salida respecto a la referencia.
- Idiomas: no se especifican idiomas soportados; el rendimiento fuera de ingles no esta verificado.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base microsoft/Phi-4-mini-instruct, cuya licencia tambien es MIT segun los metadatos.
- Compatibilidad: el formato MLX solo es ejecutable sobre Apple Silicon; no es portable a CUDA ni a GPUs NVIDIA sin reconvertir pesos.
- Recuento de parametros no verificado: no se deben usar los datos del repositorio para estimar requisitos de VRAM.
- Caveat de produccion: esta es una cuantizacion comunitaria (Xylolabs), no una publicacion oficial de Microsoft; conviene validar el comportamiento en las tareas concretas antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Variante 4-bit: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
