# Xylolabs/gemma-4-E4B-GGUF

## Resumen

Gemma 4 E4B es un modelo multimodal de Google DeepMind perteneciente a la familia Gemma 4, publicada bajo licencia Apache 2.0. La variante E4B está disenada para ejecución local en dispositivos de gama media (portátiles, móviles y GPUs de consumo) y procesa texto, imagen, vídeo y audio como entrada, generando texto como salida. Forma parte de una familia de cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B) que combina arquitecturas densas y Mixture-of-Experts.

Esta ficha corresponde a la cuantización GGUF publicada por Xylolabs a partir de los pesos originales de `google/gemma-4-E4B`. El repositorio incluye pesos cuantizados para `llama.cpp` (formato Q4_K_M) junto con proyectores multimodales en Q8_0 y BF16, lo que permite ejecutar el modelo con capacidades de visión y audio en GPUs de 12 GB o superiores y en Apple Silicon. El modelo base declara 7.518.069.290 parámetros totales y una ventana de contexto de 128K tokens en los modelos pequenos de la familia.

Su relevancia actual radica en que ofrece razonamiento configurable (modo thinking), soporte nativo de function calling y agentes, y multimodalidad ampliada en un tamano que cabe en hardware de consumo, todo bajo una licencia permisiva (Apache 2.0) que facilita su uso comercial y su integración en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4; variante densa E4B) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no es MoE en la variante E4B) |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia Gemma 4) |
| Tipos de cuantizacion | Q4_K_M, Q4_K_M-proj8, Q8_0 (proyector multimodal), BF16 (proyector) |
| Idiomas soportados | en, ko (metadatos del repo); la familia Gemma 4 declara soporte en más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La variante E4B emplea una arquitectura transformer densa con capacidades multimodales nativas: acepta texto, imagen con soporte de relación de aspecto y resolución variable, vídeo y audio (el audio está soportado nativamente en E2B, E4B y 12B). El modelo incorpora razonamiento con modos de pensamiento configurables (etiquetas think), soporte nativo del rol `system` en el prompt y function calling nativo orientado a agentes autónomos.

No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card upstream menciona que la familia se publica en variantes pre-entrenadas y ajustadas por instrucciones, y que los modelos pequenos están optimizados para ejecución local en portátiles y dispositivos móviles. La cuantización de Xylolabs se realizó con una importance matrix (imatrix) y, en la revisión Q4_K_M-proj8, con embeddings por capa en F32.

## Capacidades

- Generación de texto con razonamiento configurable (modo thinking).
- Procesamiento multimodal de entrada: texto, imagen, vídeo y audio (audio nativo en E2B, E4B y 12B).
- Generación de código y matemáticas, con mejoras notables en benchmarks de programación según la model card upstream.
- Soporte nativo de function calling y tool calling.
- Soporte de agentes y razonamiento multi-paso.
- Soporte multilingüe: la familia declara más de 140 idiomas; el repo etiqueta en y ko.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Ejecución local en dispositivos de consumo mediante `llama.cpp`.

## Casos de uso

- Asistente local en portátil o móvil: el modelo cabe en GPUs de 12 GB o superiores y en Apple Silicon, con contexto de hasta 128K tokens, lo que permite mantener conversaciones largas y documentos extensos sin depender de la nube.
- Atención al cliente automatizada: con 128K de contexto y soporte del rol `system`, puede gestionar conversaciones multi-turno con historial extenso y políticas de empresa inyectadas en el prompt.
- Generación de código en producción: el function calling nativo y las mejoras en benchmarks de programación permiten integrarlo en pipelines de CI/CD para revisión, generación de tests o asistencia en refactorizaciones.
- Agentes autónomos multi-paso: el razonamiento configurable y el tool calling nativo lo hacen adecuado para orquestar llamadas a APIs y tareas encadenadas en entornos locales.
- Análisis de documentos con imagen y audio: el proyector multimodal Q8_0 permite procesar capturas, diagramas o clips de audio junto con texto en una sola sesión.
- Prototipado e investigación sin coste de API: la licencia Apache 2.0 y el formato GGUF facilitan experimentación reproducible en laboratorio con hardware modesto.
- Transcripción y resumen de reuniones: la entrada de audio nativa en E4B permite alimentar grabaciones y generar resúmenes estructurados localmente.

## Benchmarks y rendimiento

La model card del repo GGUF publica métricas de fidelidad de cuantización frente a los pesos BF16 en WikiText-2:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M-proj8 | 5.328 GB | 0.018954 | 93.765% | 0.017435 | 94.500% | 7/7 |
| Xylolabs Q4_K_M | 5.126 GB | 0.027166 | 92.505% | 0.024118 | 93.578% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5,1 GB para `gemma-4-E4B-Q4_K_M.gguf` más 0,56 GB para `mmproj-gemma-4-E4B-Q8_0.gguf` (aproximadamente 5,7 GB en total).
- GPU recomendadas: GPUs de 12 GB o superiores; también Apple Silicon Macs.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más de VRAM.
- Opciones de despliegue: `llama.cpp` (build `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), `llama-completion` para texto y `llama-mtmd-cli` para multimodal; el repo es compatible con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B (esta cuantización) | 7.518.069.290 | 128K | Texto, imagen, vídeo, audio | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 E2B | no disponible | 128K | Texto, imagen, vídeo, audio | Apache 2.0 | Familia Gemma 4 |
| Gemma 4 12B | no disponible | 128K | Texto, imagen, vídeo, audio | Apache 2.0 | Familia Gemma 4 |
| Gemma 4 26B A4B | no disponible (MoE) | 256K | Texto, imagen, vídeo | Apache 2.0 | Familia Gemma 4 |
| Gemma 4 31B | no disponible | 256K | Texto, imagen, vídeo | Apache 2.0 | Familia Gemma 4 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan tasas específicas.
- Limitaciones de contexto o idioma: el repo etiqueta únicamente en y ko, aunque la familia declara más de 140 idiomas; la ventana de contexto es de 128K en modelos pequenos frente a 256K en los medianos.
- Restricciones de licencia: Apache 2.0 permite uso comercial; la cuantización hereda la licencia del modelo original.
- Caveats para producción: la cuantización Q4_K_M introduce una divergencia KL de 0,027166 frente a BF16 (top-1 del 92,505%), por lo que tareas sensibles a precisión pueden requerir precisiones mayores. El modelo es una variante base (no instruction-tuned) según las etiquetas del repo, lo que exige prompting cuidadoso y plantilla de chat adecuada (`--jinja` con plantilla específica para el modelo base). Requiere un build concreto de `llama.cpp` o posterior para el soporte multimodal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Model card upstream (commit): https://huggingface.co/google/gemma-4-E4B/blob/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd/README.md
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Build recomendado de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
