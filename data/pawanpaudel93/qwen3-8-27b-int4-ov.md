# pawanpaudel93/Qwen3.8-27B-int4-ov

## Resumen

Qwen3.8-27B-int4-ov es una conversión a formato OpenVINO IR del modelo de lenguaje Qwen/Qwen3.8-27B, publicada por el usuario pawanpaudel93. No se trata de un modelo entrenado desde cero, sino de una cuantización de pesos a int4 (con respaldo int8) realizada con NNCF y optimum-intel, pensada para ejecutar inferencia en CPU y en GPU mediante el runtime de OpenVINO. El resultado es un artefacto de 17,9 GB en el repositorio que contiene únicamente la torre de texto del checkpoint multimodal original; la torre de visión y los pesos MTP no están incluidos.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de compresión de un modelo de 27.000 millones de parámetros hasta un peso de aproximadamente 9 GiB en int4, lo que lo hace viable en hardware de consumo con suficiente memoria. Por otro, ilustra las peculiaridades de exportar arquitecturas híbridas: el proceso de cuantización comprimió accidentalmente los pesos `conv1d` de las 48 capas Gated DeltaNet y las frecuencias rotatorias, que el autor tuvo que restaurar manualmente a f32.

El modelo base pertenece a la familia Qwen 3.5/3.8, con arquitectura híbrida que combina atención con Gated DeltaNet, y se distribuye bajo licencia Apache-2.0. La información pública disponible sobre esta conversión concreta es escasa: cero descargas, cero likes y una model card centrada casi exclusivamente en la receta de cuantización, sin datos de benchmarks ni de rendimiento medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y Gated DeltaNet (clase `Qwen3_5ForCausalLM`) |
| Parametros totales | 27.000 millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 simétrico (group_size 64, ratio 0,8) con respaldo int8 simétrico; caché KV en f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` + `.bin`), tokenizer y detokenizer OpenVINO |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de la familia Qwen 3.5, identificado en la model card como `qwen3_5_text` y con la clase `Qwen3_5ForCausalLM`. La arquitectura incorpora 48 capas con Gated DeltaNet, un mecanismo de atención lineal que convive con capas de atención convencional, y dispone de una torre de visión en el checkpoint original (no incluida en esta conversión). El checkpoint de origen es multimodal (imagen y texto); esta exportación conserva solo la parte de lenguaje.

No se proporcionan datos sobre el entrenamiento del modelo base: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. La model card de esta conversión se limita a documentar la receta de cuantización: compresión de pesos sin datos de calibración (data-free) mediante NNCF, con modo `int4_sym`, tamaño de grupo 64 y ratio 0,8, de modo que aproximadamente el 80 % de los pesos comprimibles quedan en int4 y el resto en int8 según el error de cuantización. Las capas de embedding y la cabeza de salida se mantienen en int8. No se aplicaron AWQ, GPTQ, estimación de escala ni corrección LoRA. La exportación se hizo en dos pasos (exportación fp16 con optimum-intel y posterior compresión con `nncf.compress_weights`) para ajustarse a la memoria disponible, y el autor restauró manualmente a f32 las frecuencias rotatorias y los pesos `conv1d` de las 48 capas Gated DeltaNet, que la compresión había degradado a int8.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y código: capacidades heredadas del modelo base Qwen3.8-27B, aunque no se documentan explícitamente en esta model card.
- Procesamiento exclusivamente de texto: la torre de visión del checkpoint original no está incluida, por lo que no hay soporte de imagen.
- Ejecución en CPU mediante OpenVINO GenAI y en GPU de navegador mediante el plugin OpenVINO VULKAN.
- Compatibilidad con caché KV en f16, configurada en el `rt_info` del IR.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en CPU sin GPU dedicada: el formato OpenVINO IR con compresión int4 permite ejecutar un modelo de 27.000 millones de parámetros en servidores sin acelerador, usando `ov_genai.LLMPipeline(path, "CPU")` con un consumo de pesos de unos 9 GiB en int4.
- Despliegue en portátiles y estaciones de trabajo con memoria unificada: al reducir el peso de los pesos a aproximadamente 9 GiB, el modelo cabe en equipos con 16 GB de RAM o más, algo inviable con el checkpoint en fp16.
- Prototipado rápido de asistentes conversacionales: la API de OpenVINO GenAI permite cargar el pipeline y generar respuestas con pocas líneas de código, adecuado para validar ideas antes de invertir en infraestructura GPU.
- Ejecución en el navegador: el autor documenta su uso en el Cascadia Web Playground mediante el plugin OpenVINO VULKAN, lo que habilita demos interactivas sin backend.
- Evaluación de arquitecturas híbridas: útil para investigadores que quieran medir el comportamiento de las capas Gated DeltaNet en un entorno cuantizado a int4 sin necesidad de GPU de datacenter.
- Pruebas de cuantización y validación de recetas NNCF: sirve como referencia para reproducir el flujo de exportación en dos pasos y detectar los problemas de compresión de pesos no lineales (`conv1d`, frecuencias rotatorias).
- Generación de texto por lotes en entornos con restricciones de memoria: el menor tamaño de pesos facilita el despliegue en contenedores con límites estrictos de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Peso de los pesos en disco: 9,03 GiB en int4 y 6,99 GiB en int8; repositorio completo de 17,9 GB.
- VRAM/RAM estimada para inferencia: alrededor de 10-12 GiB en int4, más la caché KV en f16, cuyo tamaño depende de la longitud de contexto (no documentada).
- GPU recomendadas: no se especifican; el autor valida la ejecución en CPU y en GPU de navegador vía VULKAN. Para GPU de escritorio se puede usar el plugin GPU de OpenVINO, pero no hay cifras publicadas.
- ¿Cabe en GPU de consumo? Con 12 GiB o más de VRAM es plausible en int4, aunque no hay confirmación oficial en la model card.
- Opciones de despliegue: OpenVINO GenAI (`openvino-genai==2026.4.1`), plugin OpenVINO VULKAN para navegador. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es OpenVINO IR y no GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-int4-ov | 27.000 M | no disponible | OpenVINO IR int4 | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (base) | 27.000 M | no disponible | safetensors fp16 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones int4 del mismo base (GGUF, AWQ, GPTQ) | 27.000 M | no disponible | GGUF / safetensors | Apache-2.0 | no disponible en la información proporcionada |

No se dispone de datos de rendimiento comparado entre estas variantes.

## Limitaciones y advertencias

- Modelo solo de texto: la torre de visión y los pesos MTP del checkpoint original no están incluidos, por lo que no puede procesar imágenes ni aprovechar la decodificación especulativa multi-token.
- Cuantización sin calibración: la compresión es data-free, sin AWQ, GPTQ ni estimación de escala, lo que puede degradar la calidad frente al modelo base en tareas sensibles.
- Correcciones manuales: el autor tuvo que restaurar a f32 las frecuencias rotatorias y los pesos `conv1d` de las 48 capas Gated DeltaNet; otros pesos no lineales podrían haber sufrido compresión no deseada.
- Sin benchmarks publicados: no hay evidencia medida de la pérdida de calidad respecto al modelo base.
- Sin datos de sesgos, alucinación ni comportamiento multilingüe en la información proporcionada.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin consultar la model card del modelo base.
- Licencia Apache-2.0 heredada del modelo base; el autor indica que la carpeta de exportación no incluye ficheros LICENSE ni NOTICE propios, por lo que conviene revisar el repositorio original antes de uso comercial.
- Repositorio con cero descargas y cero likes: sin validación comunitaria ni reportes de uso en producción.
- Dependencia de versiones concretas del toolchain (OpenVINO 2026.4.1, NNCF 3.3.0, optimum-intel 2.3.0, transformers 5.15.1), lo que puede complicar la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pawanpaudel93/Qwen3.8-27B-int4-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Plugin OpenVINO VULKAN: https://github.com/pawanpaudel93/openvino-vulkan-plugin
- Repositorio del autor en Hugging Face: https://huggingface.co/pawanpaudel93
