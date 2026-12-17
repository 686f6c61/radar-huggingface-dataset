# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B es un modelo de lenguaje entrenado desde cero por NVIDIA, diseñado como un modelo unificado para tareas de razonamiento y no razonamiento. Emplea una arquitectura híbrida Mixture-of-Experts (MoE) que combina 23 capas Mamba-2/MoE con 6 capas de atención, con 128 expertos más 1 experto compartido por capa y 6 expertos activados por token. El modelo tiene 30B parámetros totales y 3,5B parámetros activos, lo que permite un despliegue eficiente en hardware moderado.

La versión publicada por Xylolabs es una cuantización GGUF Q4_K_M (22,4 GB) del modelo BF16 original de NVIDIA, destinada a `llama.cpp` y compatible con el tokenizador y la plantilla de chat originales. Incluye un fichero `imatrix.gguf` de 55,3 MB para mejorar la cuantización. El modelo soporta inglés y coreano según los metadatos del Hub, y la model card original menciona además alemán, español, francés, italiano y japonés.

Su relevancia radica en combinar una arquitectura híbrida Mamba-2/MoE con un tamaño activo reducido (3,5B), lo que facilita la inferencia local con contextos de hasta 32K tokens en GPU de 24-32 GB, manteniendo una calidad cercana al modelo BF16 original (KL de 0,009271 y 95,534% de coincidencia top-1 en WikiText-2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + MoE + Attention (23 capas Mamba-2/MoE + 6 capas de atención) |
| Parametros totales | 31.577.940.288 (~30B) |
| Parametros activos | 3,5B (6 de 128 expertos + 1 compartido por token) |
| Longitud de contexto | 32K tokens (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base está en BF16 |
| Idiomas soportados | Inglés, coreano (metadatos Hub); la model card original añade alemán, español, francés, italiano y japonés |
| Licencia | Other (NVIDIA Nemotron Open Model License) |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que combina capas Mamba-2 (state space models) con capas de atención y capas MoE. En concreto, consta de 23 capas Mamba-2/MoE y 6 capas de atención. Cada capa MoE contiene 128 expertos más 1 experto compartido, con 6 expertos activados por token, lo que resulta en 3,5B parámetros activos sobre un total de 30B. Esta combinación busca reducir el coste computacional de la atención cuadrática mediante Mamba-2 mientras mantiene la capacidad expresiva de los expertos.

El modelo fue entrenado desde cero por NVIDIA entre septiembre y diciembre de 2025. Los datos de preentrenamiento tienen fecha de corte del 25 de junio de 2025 y los de postentrenamiento del 28 de noviembre de 2025. La model card original indica que el modelo genera primero una traza de razonamiento y después una respuesta final, y que este comportamiento se puede configurar mediante un flag en la plantilla de chat; desactivar el razonamiento reduce ligeramente la precisión en prompts difíciles. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni si se empleó RLHF o DPO.

La cuantización Q4_K_M de Xylolabs se generó con `llama.cpp` (commit cd959ba o posterior) e incluye un fichero `imatrix.gguf` para calibración. Según las métricas publicadas, la cuantización mantiene una divergencia KL de 0,009271 y un 95,534% de coincidencia top-1 frente a los pesos BF16 en WikiText-2, y una KL de 0,011444 con 95,363% top-1 en datos held-out.

## Capacidades

- Generación de texto y razonamiento en un modelo unificado: puede operar en modo razonamiento (generando traza intermedia) o en modo directo, configurable mediante la plantilla de chat.
- Razonamiento multi-paso y resolución de tareas complejas gracias a la traza de razonamiento configurable.
- Capacidades multilingües: inglés y coreano según los metadatos; la model card original menciona además alemán, español, francés, italiano y japonés.
- Soporte de conversación multi-turno mediante plantilla de chat incluida.
- Compatibilidad con `llama.cpp` y ecosistema GGUF (llama-cli, servidores compatibles con endpoints).
- No se dispone de información sobre soporte de tool calling, function calling, agentes, visión, audio ni otras capacidades especiales en la información proporcionada.

## Casos de uso

- Inferencia local en estación de trabajo con GPU de 24-32 GB: el modelo Q4_K_M (22,4 GB) cabe en una GPU de 32 GB con contexto de 32K, o en una de 24 GB con offload parcial, lo que permite ejecutar un modelo de 30B en hardware consumer de gama alta.
- Asistente de razonamiento configurable: para consultas técnicas complejas se activa el modo razonamiento (traza intermedia) y para consultas simples se desactiva, reduciendo latencia y coste de tokens.
- Procesamiento de documentos largos: con 32K tokens de contexto se pueden analizar informes, contratos o documentación técnica en una sola pasada sin fragmentación agresiva.
- Generación de código y explicaciones técnicas: el modelo está orientado a tareas de razonamiento y generación, adecuado para asistentes de programación en local con plantilla de chat.
- Atención al cliente multilingüe: soporta inglés y coreano (y otros idiomas según la model card original), con conversaciones multi-turno gestionadas por la plantilla de chat.
- Despliegue en pipelines de CI/CD o entornos sin conexión: al ser GGUF y funcionar con `llama.cpp`, se puede integrar en entornos aislados sin dependencia de APIs externas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL y top-1 frente a BF16, útil para decidir el equilibrio entre tamaño y precisión en producción.

## Benchmarks y rendimiento

Los únicos datos de benchmarks disponibles en la información proporcionada son las métricas de fidelidad de la cuantización frente al modelo BF16 original en WikiText-2:

| Metrica | Valor |
|---|---|
| Tamano del fichero Q4_K_M | 22,422 GB |
| WikiText-2 KL | 0,009271 |
| WikiText-2 top-1 | 95,534% |
| Held-out KL | 0,011444 |
| Held-out top-1 | 95,363% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,4 GB para el fichero Q4_K_M con contexto de 32K; con offload parcial cabe en 24 GB.
- GPU recomendadas: según la tabla de hardware de la model card, 32 GB para el fichero completo con 32K de contexto; 24 GB con offload.
- Cabe en GPU consumer de gama alta (24-32 GB, como RTX 3090/4090 con 24 GB mediante offload, o GPUs de 32 GB).
- Opciones de despliegue: `llama.cpp` (commit cd959ba o posterior), con `llama-cli -m NVIDIA-Nemotron-3-Nano-30B-A3B-Q4_K_M.gguf --jinja -c 8192 -ngl 99`. Compatible con endpoints según los tags del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la información proporcionada. Como referencia estructural, el modelo se sitúa en la categoría de MoE de ~30B totales con ~3,5B activos y contexto de 32K, pero no hay resultados de benchmarks ni comparativas publicadas en la información disponible para establecer una tabla frente a alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM, requiere validación en producción.
- Limitaciones de contexto o idioma: el contexto es de 32K tokens; los idiomas confirmados en los metadatos del Hub son inglés y coreano, aunque la model card original menciona más idiomas.
- Restricciones de licencia: licencia "other" (NVIDIA Nemotron Open Model License); es necesario revisar los términos del fichero LICENSE y la página de la licencia de NVIDIA antes de uso comercial.
- Caveats para producción: la cuantización Q4_K_M introduce una divergencia KL de ~0,009 frente a BF16, aceptable pero no nula; el modo razonamiento aumenta la latencia y el consumo de tokens; se requiere `llama.cpp` en commit cd959ba o posterior para el soporte correcto.
- El repositorio tiene 0 likes y 1.836 descargas en el momento de la consulta, lo que indica una adopción limitada de esta cuantización concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Paper (arXiv): https://arxiv.org/abs/2512.20848
- Paper adicional (arXiv): https://arxiv.org/abs/2512.20856
- Página de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Chat en NVIDIA Build: https://build.nvidia.com/nvidia/nemotron-3-nano-30b-a3b
- `llama.cpp` (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Colección de datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Colección de datasets de postentrenamiento: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
