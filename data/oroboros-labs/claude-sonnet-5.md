# oroboros-labs/claude-sonnet-5

## Resumen

Sonnet One (publicado en el repositorio `oroboros-labs/claude-sonnet-5`) es un modelo de generacion de texto de 9.197.093.888 parametros desarrollado por Oroboros Labs. Segun la model card, se trata de un "one-design body" construido sobre una base limpia denominada Ornith 1.5 9B en cuantizacion Q8_0, con arquitectura descrita como "qwen35" y 33 bloques. El modelo se distribuye en formato GGUF y esta orientado a conversacion, uso de herramientas (tools) y modo de razonamiento (thinking).

El modelo se presenta bajo una nomenclatura propia del autor ("ornith", "one-design", "257-strata", "10quin10quin5", "tetra-v1", "quad-sealed") que no corresponde a estandares tecnicos reconocibles, y emplea el nombre "claude-sonnet-5" como identificador de repositorio heredado de una linea anterior. La model card indica que el repositorio se llamo previamente `claude-sonnet-5` y que el cuerpo "one" es el reemplazo, manteniendo las etiquetas antiguas por estadisticas. No hay vinculacion verificable con Anthropic mas alla de la etiqueta `anthropic` y el nombre del repositorio.

Su relevancia practica es limitada y debe evaluarse con cautela: la informacion tecnica disponible es escasa, contiene terminologia no estandar y no se aportan datos de entrenamiento, benchmarks ni detalles verificables de arquitectura. Se distribuye con licencia Apache 2.0 y un total de 1159 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Descrita como "qwen35" con 33 bloques; no se detalla el tipo (transformer, MoE, etc.) |
| Parametros totales | 9.197.093.888 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k (segun el Modelfile citado en la model card); 8192 tokens de salida |
| Tipos de cuantizacion | Q8_0 (base); formato GGUF |
| Idiomas soportados | Ingles (etiqueta `en` en la model card); no disponibles otros |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`model.gguf`, 9.786.060.128 bytes / 9.11 GiB) |

## Arquitectura y entrenamiento

La model card describe la base como "ornith-clean-base:9b · Q8_0 · qwen35 · 33 blocks", con un contenedor base `ornith-clean-base.q8_0.ptc` y un hash SHA-256 concreto (`223034fb...4fc64a15`). No se especifica si la arquitectura es transformer denso, MoE o hibrida, ni se detalla el mecanismo de atencion. El termino "qwen35" sugiere una inspiracion en la familia Qwen, pero no se aporta documentacion que lo confirme.

No hay informacion sobre datos de entrenamiento: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineamiento. La model card menciona elementos propietarios como "257 strata", "10quin10quin5 (10 mind + 5 link)", "tetra_v1" y un "quad seal" de cuatro capas ChaCha20-Poly1305 con una capa final sobre todo el diseno; estos terminos no corresponden a componentes tecnicos estandar y no se explican. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Soporte de uso de herramientas / function calling (etiquetas `tools`).
- Modo de razonamiento (etiqueta `thinking`; la model card menciona etiquetas think).
- Plantilla de chat de Qwen (segun el Modelfile).
- Capacidad multilingue: solo se declara ingles (`en`); no hay evidencia de otros idiomas.
- No se documentan capacidades de vision, audio, codigo especializado ni matematicas mas alla de lo implicito en un modelo de texto general.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse con Ollama mediante `ollama create sonnet-one:latest -f Modelfile` y `ollama run sonnet-one:latest`, con una ventana de 32k tokens y hasta 8192 tokens de salida, adecuado para chat multi-turno en maquina local.
- Integracion con herramientas en flujos agenticos: la etiqueta `tools` y el soporte de function calling permiten conectar el modelo a APIs o funciones externas en pipelines de automatizacion, siempre que se valide su fiabilidad dado que no hay benchmarks publicados.
- Razonamiento paso a paso en tareas de analisis: el modo thinking puede emplearse para descomponer problemas en varios pasos antes de responder, aunque la ausencia de evaluaciones impide garantizar su calidad.
- Prototipado rapido de aplicaciones de texto en ingles: al ser un GGUF de ~9 GiB, puede servir para pruebas de concepto en entornos con recursos moderados.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificacion, lo que facilita su adopcion en productos propietarios.
- Experimentacion con cuantizacion y formatos GGUF: el modelo puede cargarse en llama.cpp u Ollama para estudiar el rendimiento de la cuantizacion Q8_0 en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `model.gguf` ocupa 9.11 GiB en Q8_0; se requiere al menos ese espacio mas overhead de contexto (aproximadamente 10-12 GiB en funcion de la ventana usada).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encaja en GPUs con 12-16 GB o mas (por ejemplo, RTX 4080/4090, A10, L4) y en A100/H100 con holgura.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas de VRAM en Q8_0; con cuantizaciones menores (no documentadas) cabria en GPUs de 8 GB.
- Opciones de despliegue: Ollama (documentado en la model card con `Modelfile`); al ser GGUF, es compatible con llama.cpp y potencialmente con otros runners GGUF, aunque no se confirman en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- Nomenclatura y terminologia no estandar ("ornith", "257 strata", "10quin10quin5", "tetra_v1", "quad seal") sin explicacion tecnica verificable, lo que dificulta evaluar su arquitectura real.
- El nombre del repositorio (`claude-sonnet-5`) y la etiqueta `anthropic` no implican vinculacion con Anthropic; la model card indica que es un identificador heredado.
- Ausencia total de datos de entrenamiento, benchmarks y evaluaciones independientes; el riesgo de alucinacion no puede cuantificarse.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La model card menciona capas de cifrado ChaCha20-Poly1305 y claves que "no estan en este repositorio"; el impacto de este "quad seal" en el uso y la reproducibilidad no se explica.
- La licencia Apache 2.0 permite uso comercial, pero la falta de documentacion tecnica y de evaluaciones supone un riesgo importante para produccion.
- El contexto de 32k y los 8192 tokens de salida provienen del `Modelfile` citado, no de especificaciones oficiales verificadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oroboros-labs/claude-sonnet-5
