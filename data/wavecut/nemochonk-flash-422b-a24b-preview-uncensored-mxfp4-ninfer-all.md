# WaveCut/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MXFP4-NInfer-all

## Resumen

NemoChonk Flash 422B-A24B Preview Uncensored MXFP4 es una conversión cuantizada del modelo multimodal abliterado de mrfakename, derivado a su vez de Mistral 5 Flash Preview. Se trata de un modelo Mixture-of-Experts (MoE) de 422.000 millones de parámetros totales con 24.000 millones activos por token, con capacidad de entrada de imagen y texto. Esta versión concreta, publicada por WaveCut, empaqueta los pesos en el formato propietario NInfer v4 con expertos enrutados cuantizados a MXFP4 y un archivo único de 236,0 GiB.

El modelo es relevante porque demuestra la viabilidad de ejecutar un MoE multimodal de más de 400B en una sola GPU NVIDIA mediante cuantización de precisión mixta y un runtime especializado (NInfer-all). La edición "abliterated" elimina una dirección de rechazo en los bloques 0 a 37, lo que reduce drásticamente las negativas ante peticiones dañinas (de 99/100 a 5-6/100 según el autor), a cambio de un riesgo mayor de respuestas inseguras o inexactas.

El repositorio está marcado como trabajo en progreso: el soporte del motor para la geometría de Flash es nuevo y solo se han realizado comprobaciones breves. No existe todavía una versión sin modificar de Flash publicada para NInfer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con mezcladores GDP y atención dispersa (92 capas: 40 GDP, 12 atención dispersa, 36 MoE, 4 FFN densas) |
| Parametros totales | 422B |
| Parametros activos | 24B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos enrutados (32 códigos de 4 bits + escala E8M0 por bloque); BF16/FP32 en el resto de tensores; bloques densos BF16 de 256 valores a 12 bits por valor |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | NInfer v4 (archivo único `.ninfer`, 236,0 GiB); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE híbrida con dimensiones de Flash, el hermano mayor de NemoChonk Nano: tamaño oculto de 5632 (frente a 3072 en Nano), 92 capas distribuidas en 40 mezcladores GDP, 12 capas de atención dispersa, 36 capas MoE y 4 capas FFN densas. Cada capa MoE dispone de 512 expertos enrutados de ancho 7168, con diez expertos activos por token, 32 cabezas de consulta y un ancho latente de experto de 1536 (frente a 768 en Nano). El archivo incluye el tokenizador Tekken v15, el codificador de imagen Pixtral, un borrador MTP (multi-token prediction) y la plantilla de chat con los formatos de tool calling y respuesta de mistral-common v15.

La cadena de derivación es: Mistral 5 Flash Preview (base) → versión abliterada de mrfakename → conversión MXFP4 de WaveCut para NInfer-all. La edición abliterada modifica 64 tensores (escrituras FFN de los bloques 0 a 37, con una edición más ligera del mezclador en los bloques 19 a 26) que permanecen en BF16; los expertos enrutados, embeddings, normas, routers, cabeza MTP y codificador de visión son idénticos a los originales de Mistral. Según mrfakename, el modelo rechaza 6 de 100 peticiones dañinas retenidas en modo chat y 5 en modo think (frente a 99 y 99 antes de la edición), con una divergencia KL de 0,015 en prompts inocuos. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`): acepta imágenes y texto como entrada.
- Modo "think" con etiquetas think, según la model card (modo de razonamiento extendido).
- Tool calling y function calling con los formatos de mistral-common v15.
- Decodificación especulativa mediante el borrador MTP incluido en el archivo.
- Capacidad de razonamiento multi-paso y uso como agente, implícita en el soporte de tool calling y modo think.
- Comportamiento "uncensored": las negativas ante peticiones dañinas se reducen de forma drástica respecto al modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentos con imágenes: el modelo combina el codificador Pixtral con un MoE de 422B, lo que permite extraer información de capturas, diagramas o formularios junto con texto largo en un único pase.
- Asistentes de código con tool calling: los formatos v15 de mistral-common permiten integrar el modelo en pipelines que invocan herramientas externas (compiladores, linters, APIs) dentro de flujos de CI/CD.
- Investigación sobre alineación y seguridad: la versión abliterada sirve como referencia para estudiar direcciones de rechazo en modelos MoE grandes y medir el impacto de editar los bloques 0 a 37.
- Evaluación de cuantización MXFP4 en producción: útil para comparar la calidad de expertos en 4 bits frente a BF16 en tareas de razonamiento y visión.
- Despliegue en una sola GPU con el runtime NInfer-all: el formato `.ninfer` y la colocación de expertos documentada permiten servir un modelo de 422B en un único acelerador NVIDIA, algo inviable con pesos BF16 completos.
- Generación aumentada por recuperación (RAG) multimodal: el contexto de imagen y texto permite indexar y consultar corpus con figuras o tablas.
- Agentes autónomos con razonamiento extendido: el modo think y el borrador MTP facilitan cadenas de decisión multi-paso con menor latencia por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 236,0 GiB, por lo que se requiere una GPU con al menos esa capacidad más margen para KV cache y activaciones.
- GPU recomendadas: no disponible en la información proporcionada; el formato está diseñado para ejecutarse en una sola GPU NVIDIA, lo que apunta a aceleradores de gama alta con memoria HBM amplia (H100/H200 o superiores), aunque la model card no especifica modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; 236 GiB excede la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-18.17 o posterior (Linux, Windows o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk Flash 422B-A24B Uncensored MXFP4 (este) | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Solo NInfer-all, work in progress |
| NemoChonk Nano 95B-A7B Preview MXFP4 | 95B totales / 7B activos | no disponible | no disponible | NInfer-all (mismo autor) |
| Mistral 5 Flash Preview (base) | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Pesos originales de Mistral |
| NemoChonk Flash 422B-A24B Preview abliterated (mrfakename) | 422B totales / 24B activos | no disponible | no disponible | Pesos BF16 en Hugging Face |

La diferencia clave frente a las alternativas es el formato: este repositorio solo funciona con NInfer-all, mientras que el checkpoint de mrfakename y el original de Mistral se distribuyen en formatos estándar.

## Limitaciones y advertencias

- Estado de trabajo en progreso: el soporte del motor para la geometría de Flash es nuevo y solo se han ejecutado comprobaciones breves; se esperan cambios en el archivo y en la model card.
- Riesgo de contenido inseguro: la edición abliterada reduce los rechazos de 99/100 a 5-6/100; el modelo puede producir respuestas dañinas o inexactas y no debe desplegarse sin filtros de salida en entornos públicos.
- Riesgo de alucinación: no hay benchmarks publicados que cuantifiquen la degradación de calidad tras la abliteración más allá de la divergencia KL de 0,015 en prompts inocuos.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license ("other") debe revisarse antes de cualquier uso comercial; no se detallan aquí sus términos.
- Dependencia de runtime: el formato `.ninfer` solo se ejecuta en NInfer-all, lo que limita la portabilidad y ata el despliegue a un proyecto mantenido por un único autor que solicita patrocinio para costear las GPU.
- Idiomas y longitud de contexto: no disponibles en la información proporcionada.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MXFP4-NInfer-all
- Modelo base abliterado: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated
- Checkpoint fuente (revisión concreta): https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated/tree/a15acae23211a041e8084b8cfbb49a59a8e3b33c
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Archivo NInfer v4 (236,0 GiB): https://huggingface.co/WaveCut/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MXFP4-NInfer-all/blob/main/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MXFP4-ninferall-v4.ninfer
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all (2026-12-18.17): https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-18.17
- Guía de Mistral 5 para NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/mistral5.html
- Hermano menor NemoChonk Nano: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- Contacto de patrocinio del autor: https://selit.ski/#contact
