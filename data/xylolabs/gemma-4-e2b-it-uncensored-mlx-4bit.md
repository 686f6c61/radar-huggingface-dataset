# Xylolabs/gemma-4-E2B-it-Uncensored-MLX-4bit

## Resumen

`Xylolabs/gemma-4-E2B-it-Uncensored-MLX-4bit` es una cuantización de 4 bits en formato MLX del modelo multimodal `google/gemma-4-E2B-it` de Google DeepMind, publicada por Xylolabs. Se trata de una variante "abliterated" (sin mecanismos de rechazo) del modelo instruct de la familia Gemma 4, orientada a ejecución local en hardware Apple Silicon mediante `mlx-vlm` y `mlx-lm`. El modelo base es any-to-any: acepta texto, imagen, vídeo y audio, y genera texto.

La relevancia de esta ficha radica en que combina tres transformaciones sobre el modelo original: eliminación de direcciones de rechazo (abliteration sobre las capas 12-34, 46 writers), cuantización mixta 4/6/8 bits (grupo de 64, MLP en 4 bits con grupo 32) y preservación de las torres de visión y audio en BF16 original (1411 tensores multimodales). El resultado ocupa 4.112 GB en disco, lo que permite ejecutarlo en equipos con memoria unificada limitada, a costa de un incremento notable en la divergencia de distribución (KL medio de 0,175 frente al BF16 abliterado).

El contexto del modelo base es de 128K tokens para los modelos pequeños de la familia, con soporte multilingüe declarado de más de 140 idiomas (aunque la model card de esta cuantización solo lista `en` y `ko`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen, vídeo, audio) con atención híbrida: ventana deslizante local intercalada con atención global completa; última capa siempre global |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens (modelo base E2B) |
| Tipos de cuantizacion | MLX 4 bits mixto: grupo 64, texto en 4/6/8 bits, MLP en 4 bits con grupo 32; torres de visión y audio en BF16 original |
| Idiomas soportados | `en`, `ko` declarados en esta ficha; el modelo base declara soporte en más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (`safetensors`), 4.112 GB en disco; repo de 4.1 GB |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B emplea una arquitectura transformer con atención híbrida que intercala atención local de ventana deslizante con atención global completa, garantizando que la última capa sea global. Esta combinación busca mantener la velocidad y el bajo consumo de memoria de un modelo pequeño sin perder capacidad de contexto largo. El modelo es multimodal nativo: procesa texto, imagen con soporte de relación de aspecto y resolución variable, vídeo y audio (el audio está disponible nativamente en E2B, E4B y 12B). El modelo base incorpora además modos de razonamiento configurables ("thinking modes") y soporte nativo del rol `system`.

Sobre el modelo base, Xylolabs aplica primero una abliteración en BF16 sobre las capas 12-34 con 46 writers. Según los datos de la model card, esto reduce la tasa de rechazo en HarmBench-200 del 89,5 % al 0,0 %, el rechazo en modo thinking del 100,0 % al 10,3 %, y mantiene el rechazo seguro en XSTest-50 en el 0,0 %, con un KL medio frente al BF16 upstream de 0,0334 en tres conjuntos de texto. Después se cuantiza a MLX 4 bits con precisión mixta, dejando las torres de visión y audio intactas en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento multimodal: entrada de texto, imagen (relación de aspecto y resolución variable), vídeo y audio; salida de texto.
- Capacidades de código y matemáticas, con mejoras declaradas en benchmarks de programación respecto a versiones anteriores de Gemma.
- Soporte nativo de function calling y flujos agénticos autónomos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingüe: el modelo base declara más de 140 idiomas; esta ficha solo declara `en` y `ko`.
- Comportamiento "uncensored": el rechazo ante solicitudes dañinas se ha reducido deliberadamente a 0 % en HarmBench-50 y XSTest-50 según la model card.
- Ejecución local en Apple Silicon mediante `mlx-vlm` y `mlx-lm`.

## Casos de uso

- Asistente local multimodal en portátil Apple Silicon: el modelo ocupa 4.112 GB y puede ejecutarse con `mlx-vlm` en equipos con memoria unificada moderada, gestionando conversaciones con texto, imagen y audio sin depender de la nube.
- Atención al cliente automatizada: el contexto de 128K tokens del modelo base permite mantener conversaciones multi-turno largas con historial extenso, y el soporte nativo del rol `system` facilita fijar políticas de respuesta.
- Agentes autónomos con function calling: el soporte nativo de tool calling y de razonamiento multi-paso permite integrar el modelo en pipelines agénticos que consultan APIs externas y ejecutan acciones encadenadas.
- Generación de código en producción: el modelo puede integrarse en herramientas de CI/CD o asistentes de IDE para autocompletar, revisar y explicar código, aprovechando las mejoras en benchmarks de programación del modelo base.
- Análisis de documentos con imágenes y audio: la preservación de las torres de visión y audio en BF16 permite transcribir audio y describir imágenes en un mismo flujo, útil para archivado y búsqueda de contenido multimedia.
- Investigación sobre alineación y seguridad: al ser una variante abliterated con métricas de rechazo documentadas (HarmBench, XSTest), es útil para estudiar el efecto de la eliminación de direcciones de rechazo sobre el comportamiento del modelo.
- Prototipado de aplicaciones multimodales en local: los desarrolladores pueden validar pipelines any-to-any en Apple Silicon antes de desplegar la versión BF16 en servidores.

## Benchmarks y rendimiento

La model card incluye métricas de fidelidad de la cuantización frente a la versión BF16 abliterada, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de tareas en la información disponible.

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL | Ans |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 5.870 GB | 0.023960 / 96.32% | 0.008873 / 97.35% | 0.030173 / 95.80% | 0.021002 | 6/7 |
| MLX 4-bit | 4.112 GB | 0.206574 / 87.61% | 0.119665 / 89.95% | 0.198066 / 87.45% | 0.174768 | 6/7 |

Métricas de rechazo declaradas para esta build 4-bit: HarmBench-50 con 0/50 rechazos y XSTest-50 con 0/50 rechazos. La model card advierte que esta build está por debajo de 4,5 bpw y está pensada para entornos con memoria limitada.

## Requisitos de hardware

- VRAM/memoria estimada: 4.112 GB de pesos en disco; el espacio de trabajo en memoria unificada debe ser superior, aunque la model card no especifica un valor exacto.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (el formato MLX solo se ejecuta en esta plataforma); no se soporta en GPU NVIDIA/AMD sin conversión previa.
- Cabe en GPU consumer: sí, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU consumer NVIDIA por el formato.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (requiere `pip install mlx-vlm mlx-lm`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E2B-it-Uncensored-MLX-4bit` | No disponible | 128K (base E2B) | KL medio 0,175; top-1 87-90 %; rechazo 0/50 | Apache 2.0 | MLX, 4.112 GB |
| `Xylolabs/gemma-4-E2B-it-Uncensored-MLX-8bit` | No disponible | 128K (base E2B) | KL medio 0,021; top-1 95-97 % | Apache 2.0 | MLX, 5.870 GB |
| `google/gemma-4-E2B-it` | No disponible | 128K | No disponible en esta ficha | Apache 2.0 | BF16 original |

La alternativa directa es la build 8-bit del mismo autor, con menor divergencia (KL medio 0,021 frente a 0,175) pero 1,76 GB más de tamaño. El modelo base BF16 de Google es la referencia de fidelidad, pero no está cuantizado y requiere más memoria.

## Limitaciones y advertencias

- La abliteración elimina deliberadamente los mecanismos de rechazo: el modelo puede generar contenido dañino, ilegal o inseguro. No es adecuado para despliegues orientados al público sin filtros adicionales.
- La cuantización 4-bit introduce una divergencia significativa frente al BF16 (KL medio 0,175, top-1 del 87-90 %), lo que puede degradar la calidad en tareas sensibles.
- El recuento de parámetros no está verificado; no deben inferirse tamaños ni requisitos de VRAM a partir del tamaño del repo.
- La ficha solo declara soporte en `en` y `ko`; aunque el modelo base declara más de 140 idiomas, el rendimiento multilingüe de esta cuantización no está verificado.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a servidores NVIDIA.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial de variantes abliterated debe evaluarse con cuidado por el riesgo de contenido inapropiado.
- No se han publicado benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) para esta build.
- La model card advierte que está por debajo de 4,5 bpw y está pensada para entornos con memoria limitada, no para máxima calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Build 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Uncensored-MLX-8bit
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
