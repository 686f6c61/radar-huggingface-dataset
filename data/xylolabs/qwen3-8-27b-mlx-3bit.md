# Xylolabs/Qwen3.8-27B-MLX-3bit

## Resumen

Qwen3.8-27B-MLX-3bit es una conversión cuantizada a 3 bits del modelo Qwen3.8-27B de Alibaba Qwen, publicada por Xylolabs para su uso con la librería MLX en hardware Apple Silicon. El modelo base es un transformer causal denso de 27B parámetros con codificador de visión nativo, orientado a tareas de codigo, trabajo profesional, investigación y agentes de largo horizonte. Esta variante elimina la torre de visión y la capa MTP del original, por lo que es exclusivamente de texto.

La conversión aplica cuantización de 3 bits (3,99 bits por peso) mediante técnicas de OBS y reconstrucción por bloques, logrando un tamaño de 13,4 GB que permite ejecutar un modelo de 27B en Macs con 24 GB de memoria unificada. Según la model card, mantiene un 88,8% de acuerdo top-1 con BF16 en WikiText-2 y responde correctamente 6 de 7 ítems de una prueba de respuestas, con un KL de 0,071 frente a BF16.

Es relevante porque democratiza el despliegue local de un modelo de 27B en hardware de consumo Apple, a costa de una degradación medible pero acotada en calidad. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de visión (torre de visión omitida en esta conversión) |
| Parametros totales | 27B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens en esta variante de 3 bits (hasta 256K en la variante de 8 bits según la tabla de hardware) |
| Tipos de cuantizacion | 3 bits (3,99 bpw) con OBS y reconstrucción por bloques; existen variantes 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer causal denso con codificador de visión, construido sobre la base arquitectónica de Qwen3.5. Incorpora control flexible de razonamiento: el modo thinking está activado por defecto, puede desactivarse por petición, la profundidad de razonamiento se ajusta con `reasoning_effort` y el contexto de razonamiento histórico se conserva mediante `preserve_thinking`. El modelo original soporta comprensión nativa de imágenes y vídeos, pero esta conversión MLX omite la torre de visión y la capa MTP, quedando como modelo solo de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en la información proporcionada. La cuantización fue realizada por Xylolabs con técnicas de OBS (Optimal Brain Surgeon) y reconstrucción por bloques, según indica la model card. El proceso de conversión y cuantización está documentado en el repositorio `XylolabsInc/tensix-bfp-gptq`.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking activado por defecto y controlable por petición.
- Codificación y tareas de programación, con mejoras declaradas por el autor en tareas de código y trabajo profesional.
- Ejecución de agentes autónomos: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Comprensión de imágenes y vídeos en el modelo base, no disponible en esta conversión MLX (torre de visión omitida).
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades multilingües: no disponible la lista concreta de idiomas.
- Ajuste de esfuerzo de razonamiento mediante `reasoning_effort` y preservación de contexto de razonamiento con `preserve_thinking`.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo puede generar y revisar código en un Mac de 24 GB de memoria unificada, sin depender de la nube, gracias a sus 13,4 GB de pesos cuantizados y 32K de contexto.
- Agentes autónomos de larga duración: su capacidad de planificación y manejo de retroalimentación del entorno lo hace adecuado para pipelines de agentes que ejecutan tareas multi-paso en local, con el modo thinking activado para razonamiento profundo.
- Análisis de documentos y research asistido: con 32K de contexto puede procesar documentos extensos y generar resúmenes o extracciones estructuradas en un portátil Apple Silicon.
- Automatización de tareas profesionales: generación de informes, borradores y análisis en un entorno local con licencia Apache 2.0, apto para uso comercial sin restricciones de licencia.
- Prototipado e investigación en MLX: sirve como banco de pruebas para experimentar con modelos de 27B cuantizados en el ecosistema MLX (`mlx-lm`), evaluando el equilibrio calidad/memoria.
- Chat conversacional multi-turno en local: mediante `mlx_lm.chat`, con control del modo thinking para respuestas directas o razonadas según la necesidad.
- Integración en herramientas de desarrollo: el modelo base declara compatibilidad con harnesses y herramientas populares, lo que facilita su integración en flujos existentes (aunque en esta variante MLX las herramientas deben gestionarse desde el cliente).

## Benchmarks y rendimiento

Resultados de la model card, medidos en NVIDIA H200 con `mlx-lm` frente a BF16:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 28,580 GB | 0,000384 | 99,186% | 0,001776 | 99,294% | 0,000244 | 99,078% | 7/7 |
| MLX 6-bit | 21,856 GB | 0,001938 | 97,304% | 0,005080 | 97,804% | 0,003460 | 97,755% | 7/7 |
| MLX 4-bit | 15,133 GB | 0,024419 | 92,245% | 0,033275 | 93,908% | 0,044713 | 92,137% | 7/7 |
| **MLX 3-bit** | 13,401 GB | 0,071032 | 88,755% | 0,134871 | 88,892% | 0,124342 | 88,147% | 6/7 |
| Q4_K_M (GGUF ref) | 16,564 GB | 0,007451 | 96,123% | 0,014151 | 96,510% | 0,018714 | 95,804% | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,4 GB de pesos; la model card indica que cabe en Macs con 24 GB de memoria unificada.
- Hardware recomendado: Apple Silicon Mac con 24 GB de memoria unificada como mínimo; la tabla del autor asigna esta variante a Macs de 24 GB con contexto de 32K.
- GPU: no está pensada para GPU NVIDIA/AMD; requiere el framework MLX (Apple Silicon). Los benchmarks se midieron en H200 solo para comparación de calidad, no como plataforma de despliegue.
- Cabe en GPU de consumo: no aplica directamente, al ser un formato MLX para Apple Silicon.
- Opciones de despliegue: `mlx-lm==0.32.2` mediante `mlx_lm.generate` y `mlx_lm.chat`. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad relativa | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs Qwen3.8-27B MLX 3-bit | 27B | 32K | 88,8% top-1 vs BF16; 6/7 respuestas | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs Qwen3.8-27B MLX 4-bit | 27B | 64K-147K | 92,2% top-1; 7/7 respuestas | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs Qwen3.8-27B MLX 8-bit | 27B | 256K | 99,2% top-1; 7/7 respuestas | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs Qwen3.8-27B GGUF Q4_K_M | 27B | no disponible | 96,1% top-1; 7/7 respuestas | Apache 2.0 | llama.cpp |

La variante de 3 bits es la que menor calidad relativa ofrece, pero también la que menor huella de memoria requiere (13,4 GB frente a 15,1 GB en 4 bits y 16,6 GB en GGUF Q4_K_M). La comparación con modelos de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Degradación medible de calidad: 88,8% de acuerdo top-1 con BF16 y un ítem fallado de 7 en la prueba de respuestas; el KL de WikiText-2 (0,071) es aproximadamente 10 veces mayor que el de la variante de 4 bits.
- Contexto reducido a 32K en esta variante, frente a 64K-256K en las variantes de mayor precisión.
- Sin capacidades de visión: la torre de visión y la capa MTP fueron omitidas en la conversión, por lo que no procesa imágenes ni vídeos.
- Solo texto y solo MLX: no es compatible con vLLM, llama.cpp, Ollama ni TGI; requiere Apple Silicon y `mlx-lm`.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización agresiva puede incrementarlo en tareas de razonamiento complejo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio por las condiciones de la conversión.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- [Xylolabs/Qwen3.8-27B-MLX-3bit en Hugging Face](https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit)
- [Modelo base Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Variante MLX 4-bit](https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit)
- [Variante MLX 6-bit](https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit)
- [Variante MLX 8-bit](https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit)
- [Variante GGUF](https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [MLX](https://github.com/ml-explore/mlx)
- [Qwen Cloud - overview de Qwen3.8-27B](https://www.qwencloud.com/models/qwen3.8-27b)
