# Xylolabs/gemma-4-E4B-it-tt-model

## Resumen

`gemma-4-E4B-it-tt-model` es un paquete de despliegue preparado por Xylolabs para ejecutar el modelo instructivo `google/gemma-4-E4B-it` sobre un unico chip Tenstorrent Blackhole. No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion optimizada (bundle `tt-model`) que incluye pesos cuantizados en formato `bfp8-packed` junto con la configuracion y los artefactos necesarios para servirlo mediante `tt-model-manager`.

El objetivo es ofrecer inferencia de chat en hardware dedicado de Tenstorrent con un flujo de trabajo reproducible: `tt-model pull`, `tt-model serve` y `tt-model check`. El paquete fija versiones concretas de TT-NN (0.83.0), SFPI (7.96.0), `tensix-runner` y `tensix-kernels`, de modo que el resultado sea determinista en cuanto a entorno.

Su relevancia radica en que permite servir un modelo de la familia Gemma 4 (variante E4B instruida) completamente en un acelerador que no es GPU, con metricas medidas de rendimiento: 3.533 tok/s de preprocesado de prompt y 57,8 tok/s en decodificacion sobre un Blackhole p300c de un TT-QuietBox 2 con limite de 180 W. La licencia declarada es Apache-2.0 tanto para el codigo del bundle como para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: `google/gemma-4-E4B-it`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; la medicion de decodificacion tras 4.096 tokens sugiere soporte efectivo de al menos 4.096 tokens |
| Tipos de cuantizacion | `bfp8` / `bfp8-packed` (formato nativo de Tensix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | `bfp8-packed` en el bundle `tt-model`; no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

La ficha disponible no documenta la arquitectura interna del modelo base `google/gemma-4-E4B-it` ni los datos de entrenamiento: no se indica tipo de transformer, numero de capas, composicion del dataset, numero de tokens de preentrenamiento ni si hubo fases de RLHF o DPO. Tampoco se detalla si la variante E4B emplea mezcla de expertos.

Lo que si se documenta es la capa de despliegue. Los pesos se empaquetan en `bfp8-packed`, un formato de bloque en coma flotante de 8 bits caracteristico de los nucleos Tensix de Blackhole. El bundle `Xylolabs/gemma-4-E4B-it-tt-model` referencia los pesos de `Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix` en el commit `bf3441b7c57c9be35f4f87e34b40f342d30931e2`. La ejecucion se apoya en `tensix-runner` y `tensix-kernels` (v0.4.0) con la pila TT-NN 0.83.0 y SFPI 7.96.0, instalados por `install.sh`. El punto de servicio aplica la plantilla de chat de Gemma y genera una respuesta cada vez.

## Capacidades

- Generacion de texto conversacional de tipo chat mediante la plantilla de chat de Gemma.
- Razonamiento aritmetico basico mediante la plantilla conversacional, comprobable con `tt-model check --no-tools "What is 17 * 24?"`.
- Soporte de tool calling segun el registro de cambios del 2026-12-30, que indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Soporte de streaming con listas y ocultacion de cadenas de parada, segun el mismo registro de cambios.
- Capacidades que no constan en la informacion disponible por ejemplo, vision, audio, razonamiento profundo o nivel de soporte multilingue, que no esta documentado.

## Casos de uso

- Servicio de chat local en una placa Blackhole: el bundle arranca con `tt-model serve Xylolabs/gemma-4-E4B-it-tt-model --port 20000` y expone un endpoint que acepta mensajes de texto y devuelve una respuesta por peticion, adecuado para laboratorios con hardware Tenstorrent y sin GPU.
- Prototipado de asistentes con tool calling: los cambios del 2026-12-30 garantizan que los argumentos de las llamadas a herramientas mantengan sus tipos, lo que simplifica integrar el modelo en flujos con funciones tipadas.
- Aplicaciones de chat con prompts largos: la medicion de 3.533 tok/s de procesado de un prompt de 512 tokens permite encajar documentos extensos con baja latencia de prefill.
- Evaluacion de hardware alternativo a GPU: el chip consume 65 W de media en una decodificacion de 512 tokens (1,04 J por token), lo que sirve para escenarios con presupuesto energetico restringido.
- Reproductibilidad de inferencia: el bundle fija versiones de TT-NN, SFPI, `tensix-runner` y `tensix-kernels`, de modo que los resultados de evaluacion pueden repetirse con las mismas cifras.
- Integracion en pipelines automatizados de razonamiento aritmetico sencillo, como comprobaciones de respuesta con `tt-model check --no-tools`.
- Despliegue en Linux x86-64 como nodo de generacion unico, dado que el endpoint atiende una respuesta por vez en un solo chip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. Si se incluyen mediciones de rendimiento de inferencia tomadas el 2026-12-28 sobre un chip Blackhole p300c de un TT-QuietBox 2 con limite de 180 W, `tensix-runner` y `tensix-kernels` v0.4.0, `ttnn 0.83.0`, un usuario, decodificacion con trazado y CPU boost desactivado (mediana de tres ejecuciones sobre tres textos en prosa):

| Prueba | tok/s |
|---|---:|
| Prompt, 512 tokens | 3.533 (3.449 a 3.544) |
| Decodificacion, 128 tokens desde el inicio | 57,8 (57,8 a 57,8) |
| Decodificacion, 128 tokens tras 4.096 tokens | 55,5 (55,5 a 55,5) |

Consumo medido: 65 W de media durante una decodificacion de 512 tokens, 1,04 J por token.

## Requisitos de hardware

- Un chip Tenstorrent Blackhole (validado en un Blackhole p300c de un TT-QuietBox 2 con limite de 180 W y en un Blackhole p150 segun las etiquetas del bundle).
- Host Linux x86-64; el codigo de instalacion prepara TT-NN 0.83.0 y SFPI 7.96.0.
- El campo «VRAM» no aplica: la inferencia se ejecuta en memoria on-chip y DRAM de Tensix, en formato `bfp8-packed`. No se publica la huella de memoria exacta.
- No cabe en GPU de consumo; este bundle esta destinado exclusivamente a hardware Tenstorrent.
- Despliegue mediante `tt-model-manager` (`tt-model pull`, `tt-model serve`, `tt-model check`), con `tensix-runner` y `tensix-kernels` como motores.
- Rendimiento estimado: 57,8 tok/s en decodificacion en estado corto y 55,5 tok/s tras un contexto de 4.096 tokens; 3.533 tok/s en prompt de 512 tokens.
- Restriccion de concurrencia: el endpoint genera una respuesta cada vez, sin servidor de batching tipo vLLM.

## Comparativa con modelos similares

No se dispone de datos de calidad (benchmarks) que permitan comparar el modelo base con alternativas. Comparacion por atributos de despliegue:

| Aspecto | `Xylolabs/gemma-4-E4B-it-tt-model` | Ejecucion estandar de `google/gemma-4-E4B-it` en GPU | Otros bundles `tt-model` |
|---|---|---|---|
| Hardware | Blackhole (Tenstorrent) | GPU NVIDIA/AMD | Blackhole / Wormhole |
| Cuantizacion | `bfp8-packed` | safetensors en BF16/FP16 o cuantizacion de terceros | `bfp8` o similar |
| Licencia | Apache-2.0 | la del modelo base | segun bundle |
| Descargas / likes | 0 / 0 | no disponible | no disponible |
| Rendimiento | 57,8 tok/s decode, 3.533 tok/s prompt | no disponible | no disponible |

No se han localizado en la informacion proporcionada datos de benchmarks de modelos comparables.

## Limitaciones y advertencias

- Documentacion tecnica ausente: la ficha no especifica parametros, arquitectura, longitud de contexto, idiomas ni composicion de entrenamiento del modelo base.
- Riesgo de alucinacion no evaluado: no hay resultados de evaluaciones de veracidad o de seguridad.
- Rendimiento medido en condiciones acotadas: un usuario, decodificacion con trazado, CPU boost desactivado y mediana de tres ejecuciones; no hay datos de concurrencia ni de cargas con longitud variable.
- Concurrencia limitada: el endpoint genera una respuesta cada vez, lo que impide escalabilidad vertical sin instancias adicionales.
- La decodificacion cae de 57,8 a 55,5 tok/s tras 4.096 tokens; en consonancia, no se documenta la longitud maxima de contexto admitida.
- El bundle es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- El repositorio acumula 0 descargas y 0 likes a fecha de la ultima actualizacion, lo que indica ausencia de validacion por la comunidad.
- La licencia se declara Apache-2.0 para el codigo y los pesos; los derechos y restricciones del modelo base `google/gemma-4-E4B-it` no se detallan en la informacion disponible y deben verificarse antes de uso comercial.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/gemma-4-E4B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Pesos Tensix de referencia: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-tt-model/
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
