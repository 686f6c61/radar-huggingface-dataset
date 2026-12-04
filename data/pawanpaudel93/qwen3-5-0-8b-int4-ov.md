# pawanpaudel93/Qwen3.5-0.8B-int4-ov

## Resumen

Qwen3.5-0.8B-int4-ov es una conversión a formato OpenVINO IR del modelo Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros desarrollado por Alibaba Qwen. La conversión la publica el usuario pawanpaudel93 y aplica compresión de pesos a int4 simétrico mediante NNCF en modo data-free, sin dataset de calibración. El resultado es un artefacto de inferencia optimizado para CPU y para el plugin Vulkan de OpenVINO en navegador, no un modelo nuevo.

El interés práctico reside en el empaquetado: el repositorio ocupa 0,6 GB, con pesos int4 de 0,18 GiB e int8 de 0,33 GiB, lo que permite ejecutar un modelo conversacional en hardware modesto sin GPU dedicada. Incluye tokenizador y detokenizador como modelos OpenVINO, de modo que el pipeline es autocontenido.

Se trata únicamente de la torre de texto del checkpoint multimodal original (`qwen3_5_text`, `Qwen3_5ForCausalLM`): no incluye la torre de visión ni los pesos MTP. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, clase `Qwen3_5ForCausalLM`); solo torre de texto |
| Parametros totales | 0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 simetrico (`int4_sym`, group_size 64, ratio 0,8) con respaldo int8 simetrico (`int8_sym`) en embedding y cabeza de salida |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` / `.bin`), tokenizador y detokenizador OpenVINO |
| Tamano del repositorio | 0,6 GB (int4: 0,18 GiB; int8: 0,33 GiB) |
| Revision del modelo base | `2fc06364715b967f1860aea9cf38778875588b17` |
| Herramientas de exportacion | OpenVINO 2026.4.1, NNCF 3.3.0, optimum-intel 2.3.0, transformers 5.15.1, PyTorch 2.15.0+cpu |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Qwen3.5 con 0,8 mil millones de parámetros. El checkpoint original es multimodal (imagen y texto), pero esta conversión extrae exclusivamente el submodelo de lenguaje; la torre de visión y los pesos MTP quedan fuera del artefacto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF, DPO) del modelo base en la documentación proporcionada.

La innovación técnica de esta ficha está en la compresión: NNCF aplica cuantización de pesos data-free con modo `int4_sym`, grupo de 64 y ratio 0,8, de forma que aproximadamente el 80 % de los pesos comprimibles se almacenan en int4 y el resto en la precisión de respaldo int8, seleccionado según el error de cuantización por peso (`weight_quantization_error`). Las capas de embedding y la cabeza de salida se mantienen en int8 (`all_layers: False`). No se aplicaron AWQ, estimación de escalas, GPTQ ni corrección LoRA, al no emplearse dataset de calibración. La exportación se realizó en un solo paso con optimum-intel, aunque el comando exacto no quedó registrado.

## Capacidades

- Generación de texto y conversación multi-turno mediante el pipeline `text-generation`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.5-0.8B (sin datos verificables en esta ficha).
- Inferencia en CPU a través de OpenVINO GenAI (`ov_genai.LLMPipeline`).
- Ejecución en GPU del navegador mediante el plugin OpenVINO VULKAN (proyecto `openvino-vulkan-plugin`), usado en el Cascadia Web Playground.
- Tokenización y detokenización integradas como modelos OpenVINO, sin dependencia de tokenizadores externos.
- Capacidades multimodales: no disponibles en este artefacto (la torre de visión no está incluida).
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Prototipado local en CPU: cargar el IR con `ov_genai.LLMPipeline(path, "CPU")` permite validar prompts y flujos conversacionales en portátiles sin GPU, gracias a los 0,6 GB del repositorio y a los pesos int4 de 0,18 GiB.
- Demos en navegador: el Cascadia Web Playground ejecuta este modelo en la GPU del cliente vía el plugin Vulkan de OpenVINO, lo que habilita asistentes de texto sin backend de inferencia.
- Asistentes embebidos en aplicaciones de escritorio: al no requerir CUDA ni calibración, el artefacto se distribuye como carpeta autocontenida y se integra en instaladores de tamaño reducido.
- Generación de texto en entornos con restricciones de memoria: la combinación int4/int8 mantiene la huella por debajo de 1 GB, adecuada para dispositivos edge con CPU x86.
- Filtrado y clasificación de texto por lotes: el pipeline de OpenVINO permite procesar colas de documentos en CPU con latencia predecible, útil para preprocesado en pipelines de datos.
- Base para experimentos de cuantización: al documentar los parámetros de NNCF en `rt_info`, sirve como referencia para comparar recetas data-free frente a métodos con calibración (AWQ, GPTQ) sobre el mismo modelo base.
- Evaluación de la familia Qwen3.5 en hardware de consumo: permite medir calidad conversacional de un modelo de 0,8B antes de escalar a variantes mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, los pesos int4 ocupan 0,18 GiB y los int8 0,33 GiB, por lo que la huella de pesos ronda los 0,5 GB más overhead de activaciones y KV cache.
- GPU recomendadas: no se especifican; el artefacto está orientado a CPU y al plugin Vulkan de OpenVINO, no a CUDA.
- GPU de consumo: cabe en cualquier GPU integrada o dedicada con soporte Vulkan; no requiere A100 ni H100.
- Despliegue: OpenVINO GenAI (`openvino-genai==2026.4.1`) con `LLMPipeline`; también a través del plugin `openvino-vulkan-plugin` para navegador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-int4-ov (este) | 0,8B | no disponible | OpenVINO IR int4/int8 | Apache-2.0 | Solo texto; optimizado para CPU y Vulkan |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | safetensors | Apache-2.0 | Checkpoint multimodal completo, sin cuantizar |
| Alternativas de 0,5-1B en formato GGUF | no disponible | no disponible | GGUF | variable | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Es un artefacto de cuantización, no un modelo entrenado: su calidad está acotada por el modelo base Qwen3.5-0.8B y por la pérdida introducida por int4 sin calibración.
- La cuantización es data-free (sin AWQ, GPTQ ni estimación de escalas), lo que puede degradar la precisión en tareas sensibles respecto a recetas con dataset de calibración.
- No incluye la torre de visión ni los pesos MTP: no puede procesar imágenes ni aprovechar decodificación multi-token especulativa.
- Riesgo de alucinación inherente a un modelo de 0,8B; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no especificados; no se garantiza un rendimiento multilingüe concreto.
- Longitud de contexto: no disponible; conviene verificarla empíricamente antes de usarla en producción.
- Licencia Apache-2.0 permite uso comercial, pero el repositorio de exportación no incluye archivos LICENSE ni NOTICE propios; debe consultarse el repositorio del modelo base.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación.
- Dependencia de versiones concretas de OpenVINO (2026.4.1) y NNCF (3.3.0); incompatibilidades con otras versiones pueden impedir la carga del IR.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pawanpaudel93/Qwen3.5-0.8B-int4-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Plugin OpenVINO Vulkan: https://github.com/pawanpaudel93/openvino-vulkan-plugin
