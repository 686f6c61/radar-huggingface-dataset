# pawanpaudel93/Qwen3-8B-int4-ov

## Resumen

Qwen3-8B-int4-ov es una conversión a OpenVINO IR del modelo Qwen3-8B de Alibaba Qwen, publicada por el usuario pawanpaudel93. No se trata de un modelo nuevo, sino de una versión cuantizada a int4 del checkpoint original, empaquetada en el formato intermedio de OpenVINO (`.xml`/`.bin`) con tokenizador y detokenizador integrados, pensada para inferencia en CPU y en GPU mediante el plugin VULKAN en el navegador.

El modelo hereda la arquitectura y las capacidades del Qwen3-8B original: un transformer denso de aproximadamente 8.200 millones de parámetros, con ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante YaRN), soporte de modo de razonamiento con etiquetas think, tool calling y más de 100 idiomas. El interés de esta ficha radica en la receta de cuantización y en el formato de despliegue, no en cambios de arquitectura.

La relevancia actual es práctica: permite ejecutar un modelo de 8B con calidad cercana al original en hardware sin GPU dedicada, con un peso total de 5,6 GB en el repositorio y un `.bin` que combina pesos int4 (2,58 GiB) e int8 (2,47 GiB). Es una opción para entornos de borde, portátiles y demostraciones web sin backend de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), exportado a OpenVINO IR |
| Parametros totales | 8.200 millones (aprox., modelo base Qwen3-8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN (según modelo base) |
| Tipos de cuantizacion | int4_sym (grupo 64, ratio 0,8) con respaldo int8_sym; sin AWQ, GPTQ ni scale estimation |
| Idiomas soportados | no disponible en la model card (el modelo base Qwen3 soporta más de 100 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` / `.bin`) con tokenizador y detokenizador OpenVINO |
| Tamano del repositorio | 5,6 GB |
| Version del modelo base | Qwen/Qwen3-8B, revision `b968826d9c46dd6066d109eabc6255188de91218` |
| Herramientas de exportacion | OpenVINO 2026.4.1, NNCF 3.3.0, optimum-intel 2.3.0, transformers 5.15.1, PyTorch 2.15.0+cpu |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B original: un transformer decoder-only denso con atención completa, normalización RMSNorm y embeddings rotatorios, entrenado por Alibaba Qwen. Esta ficha no aporta información sobre el corpus de entrenamiento, el número de tokens vistos ni las fases de alineación (RLHF/DPO) del modelo base; esos datos deben consultarse en la model card de Qwen/Qwen3-8B.

La contribución técnica de esta publicación es exclusivamente la compresión y el empaquetado. Se aplicó compresión de pesos sin datos de calibración mediante NNCF (`int4_sym`, tamaño de grupo 64, ratio 0,8), de modo que aproximadamente el 80 % de los pesos comprimibles quedan en int4 y el resto en int8 simétrico, seleccionado por error de cuantización. Las capas de embedding y la cabeza de salida se mantienen en int8 (`all_layers: False`). No se aplicaron AWQ, GPTQ, estimación de escalas ni corrección LoRA, lo que implica una pérdida de calidad algo mayor que en cuantizaciones con calibración. El resultado se exporta con `optimum-cli` a IR con soporte de caché KV (`text-generation-with-past`).

## Capacidades

- Generación de texto conversacional multi-turno en el pipeline `text-generation`.
- Razonamiento explícito mediante modo thinking con etiquetas think, heredado de Qwen3.
- Generación de código y resolución de problemas matemáticos, según las capacidades del modelo base.
- Tool calling y function calling, integrable en flujos de agentes.
- Razonamiento multi-paso y planificación de tareas.
- Capacidades multilingües amplias (el modelo base declara más de 100 idiomas; la model card de esta conversión no las enumera).
- Inferencia en CPU mediante OpenVINO GenAI y en GPU de navegador mediante el plugin VULKAN.
- No incluye visión ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Asistente conversacional en portátiles sin GPU: el pipeline `ov_genai.LLMPipeline(path, "CPU")` permite ejecutar el modelo con 5,6 GB en disco y sin CUDA, adecuado para prototipos y demos locales.
- Demostraciones web sin backend de inferencia: el playground Cascadia ejecuta el modelo en la GPU del navegador a través del plugin OpenVINO VULKAN, lo que habilita asistentes que corren íntegramente en el cliente.
- Procesamiento de documentos largos en el borde: con 32.768 tokens de contexto nativo puede resumir contratos, informes o hilos de correo en equipos de oficina sin infraestructura cloud.
- Generación de código en estaciones de desarrollo: el soporte de tool calling y el modo de razonamiento permiten integrarlo en asistentes de IDE que funcionan en local, sin enviar código a terceros.
- Atención al cliente en entornos con requisitos de privacidad: al ejecutarse en CPU on-premise, los datos conversacionales no salen de la organización, lo que encaja en sectores regulados.
- Extracción de información estructurada por lotes: tareas de clasificación, etiquetado y parsing de texto ejecutadas en servidores sin GPU, aprovechando el bajo coste por token del int4 en CPU.
- Enseñanza e investigación: permite estudiar el efecto de la cuantización int4 sin calibración comparando esta versión con el checkpoint original en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones de perplejidad frente al modelo base, y no se deben inferir valores a partir del Qwen3-8B original sin medirlos.

## Requisitos de hardware

- VRAM/RAM estimada: el `.bin` ocupa unos 5,05 GiB (2,58 GiB en int4 más 2,47 GiB en int8); se recomienda al menos 8 GB de RAM libre para la inferencia en CPU, más margen para la caché KV según la longitud de contexto.
- GPU recomendadas: no se especifican en la model card; el caso principal documentado es CPU mediante OpenVINO GenAI.
- GPU de consumo: no hay datos publicados; el plugin VULKAN permite su uso en GPU de navegador, pero no se documentan modelos concretos ni requisitos mínimos.
- Opciones de despliegue: OpenVINO GenAI (`openvino-genai==2026.4.1`), OpenVINO Runtime con el plugin VULKAN para navegador. No se proporcionan artefactos GGUF, por lo que llama.cpp y Ollama no son compatibles directamente sin reconversión.
- Latencia y throughput: no disponibles; no se han publicado mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-int4-ov (esta ficha) | 8,2B | 32.768 (131.072 con YaRN) | OpenVINO IR int4/int8 | Apache-2.0 | Cuantización sin calibración; orientado a CPU y navegador |
| Qwen/Qwen3-8B (original) | 8,2B | 32.768 (131.072 con YaRN) | safetensors BF16 | Apache-2.0 | Referencia de calidad; requiere GPU para uso cómodo |
| Qwen3-8B en GGUF (p. ej. Q4_K_M) | 8,2B | 32.768 | GGUF | Apache-2.0 | Compatible con llama.cpp y Ollama; cuantización con calibración típica |
| Llama 3.1 8B Instruct | 8,0B | 131.072 | safetensors, GGUF | Llama 3.1 Community License | Alternativa de tamaño similar; licencia con restricciones de uso |

No se dispone de datos de rendimiento comparado para esta conversión concreta, por lo que la comparativa se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- La cuantización int4 sin calibración (sin AWQ, GPTQ ni estimación de escalas) puede degradar la calidad respecto al modelo base, especialmente en tareas de razonamiento y matemáticas; no se han publicado mediciones de esa pérdida.
- Riesgo de alucinación inherente al modelo base, no mitigado por la conversión.
- Sesgos heredados del corpus de entrenamiento de Qwen3, no evaluados en esta publicación.
- La model card no enumera los idiomas soportados ni incluye evaluaciones multilingües de esta versión cuantizada.
- El repositorio no incluye archivo LICENSE ni NOTICE propio; la licencia Apache-2.0 se hereda del modelo base y conviene verificar los términos en el repositorio de Qwen.
- El formato OpenVINO IR limita la portabilidad: no es directamente utilizable con vLLM, TGI, llama.cpp ni Ollama.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de su funcionamiento ni de su fidelidad respecto al original.
- El tamaño del contexto en la práctica dependerá de la memoria disponible para la caché KV en CPU; no se documentan límites operativos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pawanpaudel93/Qwen3-8B-int4-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Plugin OpenVINO VULKAN: https://github.com/pawanpaudel93/openvino-vulkan-plugin
- Documentación de OpenVINO GenAI: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
