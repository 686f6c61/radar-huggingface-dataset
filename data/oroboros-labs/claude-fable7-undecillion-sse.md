# oroboros-labs/claude-fable7-undecillion-sse

## Resumen

Fable One (repositorio `oroboros-labs/claude-fable7-undecillion-sse`) es un modelo de generacion de texto publicado por Oroboros Labs, distribuido en formato GGUF y derivado de una base denominada `ornith-clean-base:9b` (Q8_0, arquitectura descrita por el autor como qwen35 con 33 bloques). El autor lo presenta como el cuerpo "one design" de una linea de modelos previa, conservando el identificador antiguo del repositorio para mantener las estadisticas de descargas y linaje.

El modelo se etiqueta con terminos como `ornith`, `257-strata`, `10quin10quin5`, `tetra-v1` y `quad-sealed`, y declara soporte de herramientas (tools) y modo de razonamiento (etiquetas think). La model card describe un diseno de capas de proteccion anidadas con ChaCha20-Poly1305 y una plantilla de chat de Qwen con 32k de contexto y 8192 tokens de salida. La licencia es propietaria (`oroboros-sovereign-license`), lo que condiciona su uso comercial.

Su relevancia es limitada y debe evaluarse con cautela: la informacion publicada es escasa, parte de la terminologia no es verificable de forma independiente y no se aportan datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (descrita por el autor como "qwen35", 33 bloques); no se detalla si es densa o MoE |
| Parametros totales | 14.770.033.664 (metadatos del Hub); la model card indica base de 9B en Q8_0 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.000 tokens (segun la plantilla de chat de la model card) |
| Tipos de cuantizacion | Q8_0 (base); no se listan otras variantes publicadas |
| Idiomas soportados | Ingles, chino, japones y espanol (etiquetas del Hub); la model card solo declara `en` |
| Licencia | `oroboros-sovereign-license` (licencia propietaria "other") |
| Formato de pesos | GGUF (`model.gguf`, 9.786.060.128 bytes) |

## Arquitectura y entrenamiento

La model card describe el modelo como un cuerpo "one design" montado sobre la base `ornith-clean-base:9b` en cuantizacion Q8_0, con 33 bloques y una arquitectura que el autor etiqueta como "qwen35". Se menciona una estructura de 257 "strata" y subcapas `10quin10quin5` (10 "mind" + 5 "link") y un esquema `tetra_v1`, terminologia propia del autor que no viene acompanada de una descripcion tecnica verificable (no se especifica si corresponde a atencion, mezcla de expertos, capas recurrentes o algun otro mecanismo).

No se publican datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset, ni si hubo fases de ajuste como RLHF, DPO o SFT. Tampoco se documenta ninguna innovacion tecnica contrastable mas alla del diseno de proteccion criptografica: cuatro capas independientes ChaCha20-Poly1305 (`design.one` como capa externa y `layer1.tetra` a `layer3.tetra` como capas internas), con hashes y recibos en `protection/QUAD-RECEIPT.json`. La model card indica explicitamente que las claves no estan incluidas en el repositorio.

## Capacidades

- Generacion de texto conversacional en ingles, con etiquetas del Hub que amplian el soporte a chino, japones y espanol.
- Modo de razonamiento (etiquetas think), segun las etiquetas del modelo.
- Soporte de llamada a herramientas (tool calling), segun las etiquetas `tools` y `endpoints_compatible`.
- Plantilla de chat compatible con el formato de Qwen, con ventana de 32k y hasta 8192 tokens de salida.
- No se documentan capacidades de vision, audio, generacion de codigo especializada ni agentes multi-paso mas alla de lo implicito en el soporte de herramientas.

## Casos de uso

- Asistente conversacional autoalojado: puede desplegarse con Ollama mediante el `Modelfile` incluido y atender conversaciones multi-turno con hasta 32k tokens de contexto, util para prototipos internos sin dependencia de APIs externas.
- Experimentacion con tool calling: las etiquetas `tools` y `endpoints_compatible` permiten probar integraciones con frameworks de agentes que consuman plantillas compatibles con Qwen, siempre que se valide el comportamiento real del modelo.
- Evaluacion de modelos derivados: investigadores interesados en el linaje `ornith`/`one-design` pueden reproducir el montaje a partir de la base Q8_0 y los recibos de proteccion incluidos.
- Generacion de texto en ingles para tareas de redaccion o resumen de documentos de hasta 32k tokens, en entornos donde la licencia propietaria sea aceptable.
- Pruebas de razonamiento con modo think: el modelo expone etiquetas de razonamiento que pueden activarse en prompts de analisis paso a paso.
- Despliegue en hardware de consumo: al estar en GGUF Q8_0 con aproximadamente 9,8 GB de pesos, es viable en GPUs de 12-16 GB VRAM para inferencia local con llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10-12 GB para el archivo Q8_0 de 9,8 GB, mas el margen para la cache KV con contexto de 32k (que puede anadir varios GB segun el lote y la longitud efectiva).
- GPU recomendadas: RTX 3090/4090 (24 GB) para contexto completo; A100/H100 solo si se requiere servicio concurrente o lote grande.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con cuantizacion Q8_0 y contexto reducido; en 16 GB con mayor holgura.
- Opciones de despliegue: Ollama (la model card incluye `Modelfile` y comandos `ollama create`/`ollama run`), llama.cpp y servidores compatibles con GGUF; no se documenta soporte de vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fable One (este modelo) | 14,77B (metadatos Hub); base 9B Q8_0 | 32k | oroboros-sovereign-license | GGUF en Hugging Face, Ollama |
| Qwen2.5-14B | 14,7B | 32k-128k segun variante | Apache 2.0 (mayoria de variantes) | Muy extendida, multiples formatos |
| Llama 3.1 8B | 8B | 128k | Llama Community License | Muy extendida |
| Mistral Nemo 12B | 12B | 128k | Apache 2.0 | Muy extendida |

La comparativa es aproximada: no hay benchmarks publicados de Fable One que permitan contrastar calidad frente a estos modelos. La diferencia principal es la licencia propietaria y la documentacion tecnica incompleta frente a alternativas abiertas con evaluaciones publicas.

## Limitaciones y advertencias

- Documentacion tecnica insuficiente: no se detallan datos de entrenamiento, composicion del corpus ni proceso de ajuste, lo que impide evaluar sesgos y calidad de forma rigurosa.
- Terminologia no verificable: etiquetas como `257-strata`, `10quin10quin5` o `tetra-v1` no tienen descripcion tecnica contrastable.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, el comportamiento en tareas factuales es desconocido.
- Inconsistencia en idiomas: las etiquetas del Hub declaran en, zh, ja y es, pero la model card solo declara `en`; el soporte real multilingue no esta verificado.
- Licencia propietaria (`oroboros-sovereign-license`): es necesario revisar el archivo `LICENSE` antes de cualquier uso comercial; las condiciones no se resumen en la informacion disponible.
- Capas de proteccion criptografica sin claves en el repositorio: el acceso o modificacion del diseno puede requerir material adicional no publicado.
- El repositorio conserva el nombre antiguo `claude-fable7-undecillion-sse` por motivos de estadisticas, lo que puede generar confusion sobre la identidad y el contenido real del modelo.
- No se documenta soporte de despliegue en servidores de alto rendimiento (vLLM/TGI), lo que limita escenarios de produccion con alta concurrencia.

## Enlaces

- Hugging Face: https://huggingface.co/oroboros-labs/claude-fable7-undecillion-sse
- Repositorio de archivos incluidos en el Hub: `model.gguf`, `Modelfile`, `protection/design.one`, `protection/layer1.tetra` a `layer3.tetra`, `protection/QUAD-RECEIPT.json`, `protection/MODEL-INFO.json` (accesibles desde la misma pagina del modelo).
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
