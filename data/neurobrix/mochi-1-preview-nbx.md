# Neurobrix/mochi-1-preview-nbx

## Resumen

Mochi-1-preview-nbx es una conversión del modelo text-to-video Mochi 1 Preview de Genmo al formato y runtime de Neurobrix (etiqueta `nbx`), una librería de inferencia local construida sobre kernels Triton. Neurobrix actúa como autor de este repositorio, mientras que el modelo base es `genmo/mochi-1-preview`, un generador de vídeo de tipo DiT (diffusion transformer) presentado por Genmo como modelo abierto de alta fidelidad de movimiento.

El objetivo de esta variante es permitir la ejecución local del pipeline text-to-video en GPUs de consumo mediante kernels Triton optimizados, eliminando la dependencia de stacks propietarios. El repositorio ocupa 204,1 GB, coherente con un modelo de difusión de gran tamaño en precisión completa/bf16, y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face.

Es relevante ahora porque consolida el ecosistema de inferencia local de vídeo generativo: la combinación de un modelo abierto respaldado por Genmo con una capa de runtime alternativa (Neurobrix/Triton) ofrece una vía para experimentar con generación de vídeo en hardware propio sin depender de servicios en la nube. Los datos de arquitectura interna, número de parámetros y licencia específica del modelo base no se detallan en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base: genmo/mochi-1-preview, difusión text-to-video) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de difusión; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (repositorio Neurobrix); licencia del modelo base no disponible en la información proporcionada |
| Formato de pesos | Formato nbx de Neurobrix (runtime Triton); tamaño del repo 204,1 GB |
| Pipeline | text-to-video |
| Libreria | neurobrix |
| Acceso | Restringido (gated) en Hugging Face |
| Descargas / likes | 732 descargas, 0 likes |
| Creado / actualizado | 2026-11-13 / 2026-12-24 |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la información proporcionada más allá de que el modelo base es `genmo/mochi-1-preview` y de que esta variante emplea kernels Triton a través del runtime Neurobrix para inferencia local. Mochi 1 Preview de Genmo es un modelo de difusión para generación de vídeo a partir de texto; los parámetros concretos (número de bloques, dimensiones de atención, resolución nativa, duración de clips) no están disponibles en los datos suministrados.

Tampoco se dispone de información sobre el conjunto de entrenamiento (número de tokens o pares texto-vídeo, composición del dataset) ni sobre técnicas de alineación como RLHF o DPO. La innovación destacable de esta publicación es de infraestructura: la reimplementación del pipeline de inferencia sobre Triton orientada a ejecución local, no cambios en el entrenamiento del modelo base.

## Capacidades

- Generación de vídeo a partir de texto (pipeline text-to-video).
- Ejecución local mediante el runtime Neurobrix con kernels Triton, sin depender de APIs en la nube.
- Integración con el ecosistema Hugging Face a través de la librería `neurobrix`.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, function calling y uso como agente: no disponible (modelo de difusión, no orientado a texto conversacional).
- Capacidades de visión, audio o modo de razonamiento explícito: no disponible.

## Casos de uso

- Prototipado de vídeo generativo en local: investigadores pueden generar clips a partir de prompts de texto en su propio hardware usando el runtime Neurobrix, sin costes de API ni envío de datos a terceros.
- Evaluación comparativa de runtimes de inferencia: al ser una conversión con kernels Triton, sirve para medir rendimiento y consumo de VRAM frente a otras implementaciones del mismo modelo base (por ejemplo, el repo original de Genmo).
- Creación de material de previsualización para producción audiovisual: generación de clips cortos de prueba para guiones, storyboards o animáticas antes de rodar.
- Investigación en difusión de vídeo: base para fine-tuning o experimentos de destilación sobre un checkpoint abierto con licencia Apache 2.0 en este repositorio.
- Integración en pipelines de contenido automatizado: generación de vídeos de apoyo para redes sociales o demos de producto en flujos batch sobre GPUs propias.
- Educación y divulgación técnica: demostraciones de modelos de difusión text-to-video en entornos con GPU local, con acceso controlado mediante el sistema gated de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio ocupa 204,1 GB, lo que sugiere pesos en bf16/fp16 de gran tamaño, pero no se detalla la huella en inferencia ni opciones de cuantización.
- GPU recomendadas: no disponibles; el modelo base Mochi 1 Preview está orientado a GPUs de centro de datos, pero no hay datos específicos de esta conversión.
- Cabeza en GPU de consumo: no confirmado en la información proporcionada; la existencia de kernels Triton y la etiqueta `local-inference` sugieren que el proyecto persigue ese objetivo, pero no se aportan cifras de VRAM.
- Opciones de despliegue: librería `neurobrix` (runtime propio sobre Triton). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables o no disponibles para este pipeline).
- Latencia y throughput: no disponibles.
- Nota: el acceso es gated, por lo que es necesario aceptar las condiciones del repositorio en Hugging Face antes de descargar los 204,1 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Neurobrix/mochi-1-preview-nbx | Text-to-video (conversión de Mochi 1 Preview) | Prompt de texto; longitud no disponible | Apache 2.0 (repo); base no disponible | Gated en HF; runtime neurobrix/Triton | 204,1 GB; 732 descargas |
| genmo/mochi-1-preview | Text-to-video (original) | Prompt de texto; parámetros no disponibles | No disponible en la información proporcionada | HF (modelo base referenciado) | Modelo original de Genmo; detalles técnicos no incluidos en la información |
| Otras alternativas text-to-video | No disponible | No disponible | No disponible | No disponible | No hay datos en la información proporcionada para comparar con otros modelos |

## Limitaciones y advertencias

- Sesgos: no disponibles en la información proporcionada; los modelos text-to-video heredan sesgos de sus datasets de entrenamiento, pero no hay datos específicos.
- Riesgo de alucinación visual: inherente a los modelos de difusión; no se aportan métricas de fidelidad al prompt.
- Idiomas: la lista de idiomas está marcada como no disponible, por lo que no hay garantía documentada de soporte multilingüe en los prompts.
- Licencia: el repositorio se declara Apache 2.0, pero la licencia del modelo base (`genmo/mochi-1-preview`) no está confirmada en la información suministrada; conviene verificar las condiciones antes de uso comercial.
- Acceso gated: requiere aceptar condiciones en Hugging Face; no es descargable de forma anónima.
- Runtime propietario/alternativo: depende de la librería `neurobrix` y kernels Triton; la compatibilidad con versiones específicas de GPU y CUDA no está documentada.
- Tamaño del repositorio (204,1 GB): requiere almacenamiento considerable y ancho de banda elevado para la descarga.
- Sin datos de benchmarks ni de cuantización: la planificación de despliegue en producción queda sujeta a medición empírica propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Neurobrix/mochi-1-preview-nbx
- Modelo base referenciado: https://huggingface.co/genmo/mochi-1-preview
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
