# openmodelkit/Ternary-Bonsai-2.5-27B-PQ2_0-prism-OMK

## Resumen

Ternary-Bonsai-2.5-27B-PQ2_0-prism-OMK es un paquete de distribucion (un "Open Model Kit") publicado por openmodelkit que empaqueta los pesos cuantizados del modelo prism-ml/Ternary-Bonsai-2.5-27B-GGUF junto con el motor de inferencia exacto con el que fue validado: un fork de llama.cpp mantenido por Prism ML (build `prism-b12368-cefef7c`). El modelo subyacente, desarrollado por Prism ML y derivado de Qwen3.8-27B de Alibaba Qwen, emplea una cuantizacion ternaria (PQ2_0) que reduce los pesos a unos 7,3 GB, mas un proyector de vision de 931,1 MB, lo que permite ejecutarlo en equipos de consumo con 16 GB o mas de memoria unificada.

El interes de esta ficha radica en que no se trata de un modelo nuevo, sino de una receta reproducible: pesos, motor, parametros de muestreo y mediciones de rendimiento reales sobre hardware concreto (Apple M2 Pro de 32 GB). Para desarrolladores e investigadores, esto elimina la incertidumbre habitual al desplegar cuantizaciones agresivas, ya que el kit fija la version del motor y los argumentos de ejecucion (`-ngl 99 -fa on`) con los que se obtuvieron los numeros publicados.

El modelo cubre vision, uso de herramientas y razonamiento, con una ventana de contexto configurada en 16384 tokens segun la receta del kit. Su licencia Apache 2.0 facilita el uso comercial, aunque las capacidades multilingues no estan documentadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen3.8-27B; transformer presumiblemente, sin confirmar en la informacion) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16384 tokens (segun receta del kit) |
| Tipos de cuantizacion | PQ2_0 (cuantizacion ternaria de Prism ML); pesos de 7,3 GB + proyector de vision de 931,1 MB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo); la del motor esta dentro del archivo de su release |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su origen: Prism ML lo construye a partir de Qwen3.8-27B de Alibaba Qwen. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se confirma si se trata de un transformer denso o de una variante con mezcla de expertos; los parametros totales (~26,9 mil millones) son el unico dato estructural disponible.

La innovacion tecnica destacable es la cuantizacion ternaria PQ2_0 aplicada por Prism ML, que comprime un modelo de ~27B hasta 7,3 GB de pesos manteniendo, segun las mediciones del kit, velocidades de generacion de entre 16 y 19,4 tok/s en un Apple M2 Pro. El kit incluye ademas un proyector de vision separado (931,1 MB) y fija el motor fork de llama.cpp con soporte de atencion flash (`-fa on`) y offload completo a GPU (`-ngl 99`). Los parametros de muestreo recomendados son temperature 1, top_k 20, top_p 0.95, min_p 0, presence_penalty 0 y repeat_penalty 1, con niveles de razonamiento medium (por defecto), none y xhigh.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Vision: el kit incluye un proyector de vision de 931,1 MB, lo que habilita entrada de imagenes.
- Uso de herramientas (tools / function calling), segun la seccion "Capabilities" del kit.
- Razonamiento con niveles configurables: medium (por defecto), none y xhigh.
- Razonamiento multi-paso orientado a agentes, derivado de la capacidad de tools y de los niveles de razonamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatiles Apple Silicon: con 9,7 GB de memoria pico medida en un M2 Pro de 32 GB, el modelo cabe en equipos de 16 GB o mas, lo que permite desplegar un chatbot privado sin conexion a la nube.
- Procesamiento de documentos con imagenes: el proyector de vision permite extraer informacion de capturas, formularios o diagramas dentro de un flujo de digitalizacion en local.
- Agentes con llamada a herramientas: la capacidad de tools habilita integrar el modelo en automatizaciones que consulten APIs o bases de datos, con el motor llama.cpp fijado por el kit para garantizar reproducibilidad.
- Razonamiento asistido por niveles: el modo xhigh resulta adecuado para tareas de analisis que requieren cadenas de razonamiento largas, mientras que el modo none reduce latencia en tareas simples.
- Prototipado e investigacion en cuantizacion ternaria: el kit sirve como referencia reproducible para estudiar el impacto de PQ2_0 en calidad y velocidad, al incluir motor, argumentos y mediciones exactas.
- Despliegue en entornos con restricciones de hardware: los 7,3 GB de pesos permiten ejecutar un modelo de ~27B en estaciones de trabajo sin GPU dedicada de gran VRAM, usando memoria unificada o CPU con offload parcial.
- Evaluacion comparativa de motores: al fijar la build `prism-b12368-cefef7c`, el kit facilita medir regresiones entre versiones de llama.cpp sobre el mismo modelo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento son mediciones de velocidad y memoria del kit:

| Maquina | Motor | Prompt 130 / 4K / 14K tokens (tok/s) | Generacion (tok/s) | Memoria pico | Fecha |
|---|---|---|---|---|---|
| Apple M2 Pro, 32 GB | `prism-b12368-cefef7c` | 59,4 / 82,2 / 78 | 19,4 / 18,1 / 16 | 9,7 GB | 2026-12-12 |

Medido con `omk test`: tres prompts, reinicio del motor entre cada uno y 512 tokens de salida.

## Requisitos de hardware

- Memoria: 16 GB o mas segun el kit; memoria pico medida de 9,7 GB en Apple M2 Pro de 32 GB.
- Almacenamiento: 8,2 GB para el kit completo (7,3 GB de pesos + 931,1 MB de proyector de vision).
- Plataforma validada: Apple Silicon con macOS 14 o superior.
- GPU dedicadas (A100, H100, RTX 4090): no se han publicado mediciones en la informacion disponible.
- Cabe en GPU de consumo: no confirmado con datos; el kit esta orientado a memoria unificada de Apple Silicon.
- Opciones de despliegue: llama.cpp (fork PrismML, build `prism-b12368-cefef7c`) mediante la CLI `omk run`; otros motores no estan documentados en la informacion.
- Throughput: 19,4 tok/s de generacion con prompt de 130 tokens, 18,1 tok/s con 4K y 16 tok/s con 14K; prefill de 59,4 a 82,2 tok/s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo base declarado es Qwen3.8-27B de Alibaba Qwen, del que este kit es una cuantizacion ternaria; no se han publicado en la informacion comparaciones de calidad frente a dicho modelo original ni frente a otras cuantizaciones (por ejemplo, GGUF de 4 o 8 bits).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-PQ2_0 (este kit) | ~26,9B | 16384 | Apache 2.0 | GGUF + motor fork en el kit |
| Qwen3.8-27B (base declarado) | no disponible | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion ternaria PQ2_0 puede degradar la calidad respecto al modelo original; no se han publicado evaluaciones que cuantifiquen esa perdida.
- No hay datos de benchmarks de calidad, por lo que no es posible estimar la tasa de alucinacion ni el rendimiento en tareas especificas.
- El contexto esta limitado a 16384 tokens segun la receta; no se documenta soporte de ventanas mayores.
- Los idiomas soportados no estan documentados; no se puede garantizar un rendimiento adecuado en castellano.
- Solo se ha validado en Apple M2 Pro con 32 GB; el comportamiento en otras plataformas (CUDA, ROCm) no esta medido en la informacion disponible.
- El kit fija una build concreta del fork de llama.cpp; actualizar el motor puede alterar el comportamiento y las mediciones.
- La licencia Apache 2.0 del modelo permite uso comercial, pero la licencia del motor debe consultarse dentro del archivo de su release antes de redistribuirlo.
- El repositorio registra 0 likes y 1446 descargas en la fecha de actualizacion, lo que sugiere una adopcion limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face del kit: https://huggingface.co/openmodelkit/Ternary-Bonsai-2.5-27B-PQ2_0-prism-OMK
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Revision concreta del modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/tree/28a7093cc25bc151cc2b284c5570f12ce343fdcf
- Repositorio de Open Model Kit: https://github.com/openmodelkit/openmodelkit
- Release del motor llama.cpp (fork PrismML): https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12368-cefef7c
