# Xylolabs/gemma-4-E4B-GGUF

## Resumen

Xylolabs/gemma-4-E4B-GGUF es una cuantización en formato GGUF del modelo google/gemma-4-E4B, un modelo multimodal (texto, imagen y audio) de la familia Gemma 4 desarrollada por Google DeepMind. El repositorio, mantenido por Xylolabs, publica los pesos convertidos a GGUF para su uso con llama.cpp, junto con proyectores multimodales cuantizados (Q8_0 y BF16) y una matriz de importancia (imatrix) para las cuantizaciones K-quant.

El modelo base E4B es la variante pequeña de la familia, orientada a ejecución local en portátiles, dispositivos móviles y GPUs de consumo, con una ventana de contexto de 128K tokens (frente a los 256K de las variantes medianas). Con 7.518.069.290 parámetros totales y licencia Apache 2.0, es relevante para desarrolladores que necesitan un modelo multimodal de razonamiento y código ejecutable en hardware modesto (12 GB de VRAM o Apple Silicon).

Se trata de un modelo base (no instruction-tuned): requiere un prefijo de texto para continuar, y no incluye plantilla de chat ni formato de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local de ventana deslizante intercalada con atención global completa (última capa siempre global); multimodal texto/imagen/audio |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (la variante E4B no se declara como MoE; la familia tiene variantes MoE como 26B A4B) |
| Longitud de contexto | 128K tokens (modelos pequeños de la familia Gemma 4) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q4_K_M-proj8, Q8_0 (proyectores multimodales), BF16 (proyectores) |
| Idiomas soportados | en, ko (declarados en el repo); el modelo base soporta más de 140 idiomas según Google DeepMind |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores multimodales en Q8_0 y BF16 |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B emplea una arquitectura transformer con un mecanismo de atención híbrido que intercala atención local de ventana deslizante con atención global completa, garantizando que la capa final sea siempre global. Esta combinación busca reducir el coste computacional de la atención en contextos largos manteniendo la capacidad de recuperación global. La familia Gemma 4 incluye variantes densas y MoE, con tamaños E2B, E4B, 12B, 26B A4B y 31B; E4B es una variante densa pequeña.

El modelo es multimodal nativo: procesa texto e imagen en todos los tamaños, y además audio en E2B, E4B y 12B. Incorpora modos de razonamiento configurables (etiquetas think), soporte nativo del rol `system` y function calling. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la variante base. La cuantización de Xylolabs añade una matriz de importancia (imatrix, 3.95 MB) y, en la variante Q4_K_M-proj8, embeddings por capa en F32.

## Capacidades

- Generación de texto y continuación de secuencias (modelo base, sin plantilla de chat).
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Generación de código y capacidades agénticas mejoradas según la documentación de Gemma 4.
- Function calling / tool calling nativo.
- Comprensión de imagen con soporte de relación de aspecto y resolución variables.
- Comprensión de audio (nativo en E2B, E4B y 12B).
- Soporte de vídeo (según la documentación de la familia Gemma 4).
- Multilingüe: más de 140 idiomas en el modelo base; el repo declara en y ko.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Contexto de 128K tokens.

## Casos de uso

- **Continuación de texto y autocompletado de documentos**: al ser un modelo base, se le pasa un prefijo y continúa; útil para generación de borradores técnicos o completado de plantillas con contexto de hasta 128K tokens.
- **Procesamiento local de documentos con imagen**: usando `llama-mtmd-cli` con el proyector `mmproj-gemma-4-E4B-Q8_0.gguf`, se pueden extraer y resumir contenidos de capturas, formularios o páginas escaneadas sin salir del equipo.
- **Transcripción y análisis de audio en local**: la variante E4B soporta audio de forma nativa, lo que permite resumir reuniones o notas de voz en portátiles y móviles.
- **Asistentes de código en el IDE**: con 7.5B parámetros y cuantización Q4_K_M (5.1 GB), cabe en GPUs de 12 GB y puede integrarse en extensiones locales para autocompletado y explicación de código.
- **Agentes con function calling**: el soporte nativo de tool calling y el rol `system` permiten construir agentes multi-paso que invocan APIs locales o remotas.
- **Atención al cliente multilingüe**: con más de 140 idiomas en el modelo base y contexto de 128K, puede gestionar conversaciones largas con historial extenso, aunque al ser base requiere ajuste o few-shot para seguir instrucciones.
- **Prototipado en Apple Silicon**: el modelo cabe en Macs con Apple Silicon a contexto de hasta 128K (5.1 GB + 0.56 GB del proyector), ideal para demos y pruebas de concepto sin GPU dedicada.

## Benchmarks y rendimiento

La model card de Xylolabs publica métricas de fidelidad de la cuantización frente a los pesos BF16 del GGUF (WikiText-2):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M-proj8 | 5.328 GB | 0.018954 | 93.765% | 0.017435 | 94.500% | 7/7 |
| Xylolabs Q4_K_M | 5.126 GB | 0.027166 | 92.505% | 0.024118 | 93.578% | 7/7 |

No se han publicado en la información disponible resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) para el modelo base E4B ni comparativas con modelos rivales.

## Requisitos de hardware

- **VRAM estimada**: Q4_K_M ocupa 5.126 GB; Q4_K_M-proj8, 5.328 GB; el proyector multimodal Q8_0 añade 0.56 GB. En total, alrededor de 5.7–5.9 GB para uso multimodal.
- **GPU recomendadas**: la model card indica que cabe en GPUs de 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en Apple Silicon Macs.
- **Consumer GPU**: sí, en cualquier GPU con 12 GB o más de VRAM; con 8 GB sería ajustado para contexto corto.
- **Contexto**: soporta hasta 128K tokens en hardware de 12 GB+ según el autor.
- **Despliegue**: llama.cpp (build concreto indicado en la model card, commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), `llama-completion` para texto y `llama-mtmd-cli` para multimodal. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-GGUF | 7.52B | 128K | Texto, imagen, audio | Apache 2.0 | GGUF |
| google/gemma-4-E4B (base) | 7.52B | 128K | Texto, imagen, audio | Apache 2.0 | Safetensors (no confirmado en la información) |
| Gemma 4 E2B | no disponible | 128K | Texto, imagen, audio | Apache 2.0 | no disponible |
| Gemma 4 12B | no disponible | 256K | Texto, imagen, audio | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- **Modelo base, no instruction-tuned**: no sigue instrucciones de forma fiable sin ajuste o few-shot; requiere prefijo de texto para continuar. No incluye plantilla de chat.
- **Riesgo de alucinación**: como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente en tareas factuales.
- **Idiomas declarados en el repo**: solo en y ko aparecen en los metadatos del repositorio, aunque el modelo base declara más de 140 idiomas; conviene validar el rendimiento en castellano antes de usarlo en producción.
- **Licencia**: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base original y sus términos asociados.
- **Cuantización**: Q4_K_M introduce pérdida de precisión (KL ~0.027 frente a BF16); para tareas sensibles a la precisión, considerar Q8_0 o BF16.
- **Contexto**: 128K es la mitad que en las variantes medianas (256K) de la familia.
- **Dependencia de build de llama.cpp**: la model card exige un commit concreto o posterior; versiones antiguas pueden no cargar los proyectores o el formato GGUF de Gemma 4.
- **Sin datos de benchmarks de capacidad**: no hay evidencia publicada en la información disponible sobre MMLU, HumanEval o GSM8K para esta variante.
- **Sesgos**: no se documentan sesgos específicos en la información disponible; los modelos entrenados con datos web suelen heredar sesgos de género, etnia y cultura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Model card upstream (commit): https://huggingface.co/google/gemma-4-E4B/blob/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd/README.md
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-e4b-gguf/
- llama.cpp (build recomendado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
