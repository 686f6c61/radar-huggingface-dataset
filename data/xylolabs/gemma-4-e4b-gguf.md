# Xylolabs/gemma-4-E4B-GGUF

## Resumen

`Xylolabs/gemma-4-E4B-GGUF` es una cuantización en formato GGUF del modelo `google/gemma-4-E4B`, desarrollado por Google DeepMind y convertido a llama.cpp por Xylolabs. Se trata de un modelo multimodal de la familia Gemma 4, con arquitectura híbrida de atención (sliding window local intercalada con atención global completa), diseñado para ejecución local en GPUs de consumo y Apple Silicon. El repositorio incluye pesos cuantizados en Q4_K_M y proyectores multimodales en Q8_0 y BF16 para procesar texto e imagen.

El modelo base tiene 7.518.069.290 parámetros (según los metadatos del Hub), soporta hasta 128K tokens de contexto en los modelos pequeños de la familia y mantiene soporte multilingüe declarado en inglés y coreano en esta ficha. La cuantización Q4_K_M ocupa 5.126 GB y permite ejecutar el modelo con contexto de hasta 128K en GPUs de 12 GB o superiores, lo que lo hace relevante para despliegues en local sin infraestructura de servidor.

La licencia es Apache 2.0, lo que facilita el uso comercial y la integración en productos. El modelo es de tipo base (no instruction-tuned), por lo que debe utilizarse con prefijos de texto para continuar, no como asistente conversacional directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de atención (sliding window local + atención global completa), multimodal texto/imagen |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (modelos pequeños de la familia Gemma 4) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (proyector multimodal), BF16 (proyector multimodal) |
| Idiomas soportados | en, ko (declarados en esta ficha); la familia Gemma 4 declara más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B` emplea una arquitectura híbrida de atención que intercala atención de ventana deslizante local con atención global completa, asegurando que la última capa sea siempre global. Este diseño busca combinar la velocidad y el bajo consumo de memoria de un modelo ligero con la capacidad de procesar contexto largo. La familia Gemma 4 incluye variantes densas y Mixture-of-Experts (MoE), con tamaños E2B, E4B, 12B, 26B A4B y 31B; el E4B pertenece a los modelos pequeños optimizados para ejecución en dispositivo.

El modelo es multimodal: procesa texto e imagen con soporte de relación de aspecto y resolución variable, y en los modelos E2B, E4B y 12B también audio de forma nativa. La familia incorpora modos de razonamiento configurables (etiquetas think), soporte nativo del rol `system` y capacidades mejoradas de código y agentes con function calling nativo. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. La cuantización de Xylolabs se realizó con llama.cpp e incluye un archivo `imatrix` (3.95 MB) para la cuantización Q4_K_M.

## Capacidades

- Generación de texto y continuación de prefijos (modelo base, no instruction-tuned).
- Procesamiento multimodal de imagen con resolución y relación de aspecto variable.
- Soporte de audio nativo en el modelo base E4B (según la model card de Gemma 4).
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Soporte nativo de function calling y capacidades agénticas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingües: la familia declara más de 140 idiomas; esta ficha declara en y ko.
- Contexto extendido de hasta 128K tokens en los modelos pequeños de la familia.
- Capacidades de código y razonamiento mejoradas respecto a versiones anteriores de Gemma.

## Casos de uso

- Continuación de texto en local: al ser un modelo base, se usa con `llama-completion` pasando un prefijo de texto para generar continuaciones, útil en tareas de autocompletado y generación de documentos sin necesidad de fine-tuning.
- Procesamiento de imágenes en dispositivo: con el proyector multimodal `mmproj-gemma-4-E4B-Q8_0.gguf` y `llama-mtmd-cli`, se pueden describir imágenes, extraer información de capturas o documentos escaneados en una GPU de 12 GB.
- Atención al cliente o asistentes con contexto largo: los 128K tokens de contexto permiten mantener conversaciones multi-turno extensas o procesar documentos largos completos en una sola pasada.
- Generación de código asistida: el soporte de function calling nativo y las mejoras en benchmarks de código de la familia Gemma 4 permiten integrarlo en pipelines de desarrollo para sugerencias y llamadas a herramientas.
- Agentes autónomos de múltiples pasos: el soporte de function calling y razonamiento con modos de pensamiento configurables lo hace adecuado para flujos agénticos que requieren planificación y ejecución de herramientas.
- Transcripción y comprensión de audio en local: el soporte de audio nativo del E4B permite procesar entradas de audio en dispositivos sin enviar datos a la nube.
- Despliegue en Apple Silicon: el formato GGUF y el tamaño de 5.1 GB de la cuantización Q4_K_M permiten ejecutar el modelo en Macs con memoria unificada, con contexto de hasta 128K.

## Benchmarks y rendimiento

Los datos disponibles son de fidelidad de cuantización frente a los pesos BF16 del propio modelo (WikiText-2 y conjunto held-out), no benchmarks de capacidades como MMLU o HumanEval.

| Cuantización | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M-proj8 | 5.328 GB | 0.018954 | 93.765% | 0.017435 | 94.500% | 7/7 |
| Xylolabs Q4_K_M | 5.126 GB | 0.027166 | 92.505% | 0.024118 | 93.578% | 7/7 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la cuantización Q4_K_M ocupa 5.126 GB y el proyector multimodal Q8_0 0.56 GB; con contexto de 128K se recomienda al menos 12 GB de VRAM o memoria unificada.
- GPUs recomendadas: el autor indica que cabe en GPUs de 12 GB o superiores y en Apple Silicon Macs; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs de 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en Apple Silicon.
- Opciones de despliegue: llama.cpp (build específico indicado en la model card o posterior), `llama-completion` para texto, `llama-mtmd-cli` para multimodal con el flag `--mmproj`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables de la misma categoría (mismo tamaño o misma tarea) para establecer una comparativa cuantitativa. La familia Gemma 4 incluye variantes E2B, 12B, 26B A4B y 31B, pero no se aportan cifras comparativas entre ellas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B (GGUF, Xylolabs) | 7.518.069.290 | 128K | Apache 2.0 | GGUF | Hugging Face |
| gemma-4-E2B | no disponible | 128K | Apache 2.0 | no disponible | Hugging Face (familia Gemma 4) |
| gemma-4-12B | no disponible | 256K | Apache 2.0 | no disponible | Hugging Face (familia Gemma 4) |

## Limitaciones y advertencias

- Es un modelo base, no instruction-tuned: no responde a instrucciones conversacionales de forma directa; requiere prefijos de texto y no debe usarse como asistente sin ajuste o prompting adecuado.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad en la información disponible; como modelo base, la generación puede contener afirmaciones incorrectas.
- Idiomas: esta ficha declara solo en y ko; aunque la familia Gemma 4 declara más de 140 idiomas, el soporte efectivo en otros idiomas no está verificado en esta cuantización.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia original de Gemma 4 en `ai.google.dev/gemma/docs/gemma_4_license` por si existen términos adicionales.
- Requiere un build concreto de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior); versiones anteriores pueden no ser compatibles.
- El contexto de 128K con 12 GB de VRAM puede requerir cuantizaciones más agresivas o reducir el contexto efectivo por el consumo de KV cache.
- Los benchmarks publicados miden fidelidad de cuantización, no capacidades del modelo; no hay evidencia en esta ficha de rendimiento en tareas downstream.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/gemma-4-e4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Build específico de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub Google Gemma: https://github.com/google-gemma
- Launch Blog: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
