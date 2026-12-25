# sarissio/Muse-Glimmer-30B-RAD

## Resumen

Muse-Glimmer-30B-RAD es una build cuantizada en formato `.rad` del modelo Muse-Glimmer-30B de Meta, publicada por el usuario sarissio para su uso con el motor de inferencia Radiance o con el servicio Sarissio. Se trata, por tanto, de un artefacto de despliegue más que de un modelo entrenado desde cero: el autor lo describe explícitamente como una versión cuantizada del modelo base, acompañada de su "drafter" para decodificación especulativa.

El modelo subyacente es un transformer de 30.000 millones de parámetros con una ventana de contexto declarada de 128.000 tokens y licencia Apache-2.0. Su relevancia práctica radica en la combinación de tres elementos: el tamaño de 30B, un contexto muy amplio (128k) y un esquema de decodificación especulativa que puede reducir la latencia de generación al emparejar el modelo principal con un modelo borrador más pequeño.

El repositorio ocupa 38,3 GB, lo que resulta coherente con pesos de 30B almacenados en precisión reducida (del orden de 8-10 bits efectivos por parámetro, más el drafter). La model card es muy escueta: el propio autor indica que todavía no ha probado el modelo, y no hay información sobre idiomas, benchmarks ni detalles de entrenamiento. Creado y actualizado el 24 de diciembre de 2026, el repositorio no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducida del pipeline text-generation; no detallada en la model card) |
| Parametros totales | 30B (segun el nombre del modelo y la descripcion de Meta) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128k tokens |
| Tipos de cuantizacion | Cuantizacion en formato propietario `.rad`; bits exactos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con politica de uso adicional de Meta) |
| Formato de pesos | `.rad` (Radiance); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no proporciona detalles de arquitectura más allá de clasificarlo como modelo de generación de texto de 30B con contexto de 128k. El repositorio incluye, junto a los pesos principales cuantizados en formato `.rad`, un modelo borrador ("drafter") destinado a decodificación especulativa. La decodificación especulativa consiste en usar un modelo pequeño para proponer varios tokens candidatos y verificarlos en paralelo con el modelo grande, lo que en la práctica puede multiplicar el throughput de decodificación cuando la tasa de acierto del borrador es alta.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas del modelo base que no sean la propia ventana de 128k. El autor es explícito al señalar que el modelo "no ha sido probado por nosotros todavía", por lo que ni siquiera hay datos empíricos de la calidad de la cuantización o del rendimiento del esquema especulativo en esta build concreta.

## Capacidades

- Generación de texto autoregresiva sobre ventanas de hasta 128.000 tokens.
- Decodificación especulativa mediante el drafter incluido en el repositorio, orientada a reducir la latencia por token.
- Ejecución cuantizada en el motor Radiance (proyecto alojado en Codeberg) y en el servicio Sarissio (`sarissio pull muse-glimmer-30b`).
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multietapa, visión, audio ni modo de razonamiento explícito.
- No se dispone de información sobre capacidades multilingües ni sobre el conjunto de idiomas evaluados.
- La naturaleza cuantizada de la build implica que las capacidades reales pueden diferir de las del modelo base de Meta, sin que haya métricas publicadas para cuantificar esa diferencia.

## Casos de uso

- **Procesamiento de documentos largos en un solo paso de contexto:** con 128k tokens de ventana, el modelo permite analizar informes, contratos o expedientes técnicos completos sin troceado ni recuperación, lo que simplifica pipelines de resumen y extracción sobre corpus extensos.
- **Generación de texto asistida con baja latencia:** el emparejamiento con el drafter para decodificación especulativa lo hace adecuado para aplicaciones interactivas de chat o autocompletado donde importa el tiempo por token más que el throughput por lote.
- **Despliegue en infraestructura propia con motor Radiance o Sarissio:** al distribuirse en `.rad` y documentarse el comando `sarissio pull`, encaja en entornos que ya utilizan ese ecosistema y no quieren convertir pesos desde safetensors.
- **Servicio de inferencia de producción en servidores con GPU de clase servidor:** el tamaño de 38,3 GB en almacenamiento sugiere un despliegue en GPU con 40-80 GB de VRAM, típico de plataformas de inferencia que sirven un modelo base a varios clientes.
- **Experimentación con decodificación especulativa:** el hecho de que el repositorio incluya el drafter lo convierte en un recurso útil para medir empíricamente el impacto de la decodificación especulativa en latencia y aceptación de tokens sobre un modelo de 30B.
- **Prototipado y evaluación interna:** dado que el autor no ha publicado pruebas, encaja mejor como artefacto a validar en un entorno de staging antes de considerarlo para cargas en producción, especialmente por la falta de datos sobre calidad de la cuantización.
- **Investigación sobre cuantización en formatos propietarios:** permite estudiar cómo afecta el formato `.rad` al desempeño frente a GGUF o cuantizaciones de referencia, siempre que se disponga de la herramienta de conversión y de una baseline del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 38,3 GB, por lo que el espacio en disco debe contemplar ese tamaño más el margen para cachés y el drafter ya incluido en la cifra.
- VRAM estimada: no disponible de forma explícita; por el tamaño de los pesos, un despliegue completo requiere una GPU con al menos 40 GB de memoria, y con margen de trabajo alrededor de 48-80 GB.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, encajan A100 40/80 GB, H100 80 GB o L40S/A6000 de 48 GB. No cabe en GPUs de consumo de 24 GB salvo con técnicas adicionales no documentadas en esta ficha.
- Despliegue: el único soporte documentado es Radiance (`sarissio pull muse-glimmer-30b`) y el servicio Sarissio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato cualitativo es la presencia del drafter, que apunta a una optimización de latencia, pero sin cifras publicadas.

## Comparativa con modelos similares

No hay datos de rendimiento de esta build ni referencias en la información proporcionada que permitan comparar con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-RAD (esta build) | 30B | 128k | Apache-2.0 | `.rad` en Hugging Face | Sin datos publicados |
| Muse-Glimmer-30B (modelo base de Meta) | 30B | 128k | Apache-2.0 | Hugging Face | No disponible en la informacion proporcionada |

No se dispone de información sobre modelos comparables de otros fabricantes en el mismo rango de tamaño y contexto dentro de los datos facilitados.

## Limitaciones y advertencias

- El autor declara explícitamente que no ha probado el modelo, por lo que no existe validación empírica de calidad, coherencia ni de la fidelidad de la cuantización respecto al modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay señales de uso comunitario que permitan juzgar su fiabilidad.
- No hay datos sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El formato `.rad` es propietario del motor Radiance; no se distribuyen safetensors ni GGUF, lo que limita la interoperabilidad con el resto del ecosistema (vLLM, llama.cpp, Ollama, TGI) y aumenta el coste de migración.
- La licencia es Apache-2.0, pero la model card remite además a la política de uso de Meta asociada al modelo base; conviene revisar esa política antes de un uso comercial.
- El autor indica que esta build "no está hecha ni respaldada por sus creadores", por lo que no hay soporte oficial de Meta sobre este artefacto.
- Al ser una cuantización, existe riesgo de degradación en tareas de razonamiento o precisión numérica, sin métricas publicadas que acoten la pérdida.
- La ventana de 128k exige memoria de atención considerable; el consumo real de VRAM con secuencias largas puede superar ampliamente el estimado por el tamaño de los pesos.
- No se documentan mecanismos de seguridad, filtros de contenido ni evaluaciones de riesgo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sarissio/Muse-Glimmer-30B-RAD
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Modelo auxiliar (assistant): https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- Política de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/main/USAGE_POLICY.md
- Plataforma Sarissio: https://sarissio.com
- Motor Radiance (Codeberg): https://codeberg.org/StillDeadcode/radiance
