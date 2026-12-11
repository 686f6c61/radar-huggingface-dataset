# svdhub/ReadyArt_Darker-Scarlett-27B-v0.1_LoRA

## Resumen

ReadyArt_Darker-Scarlett-27B-v0.1_LoRA es un adaptador LoRA extraído mediante descomposición en valores singulares (SVD) del modelo ReadyArt/Darker-Scarlett-27B-v0.1, que a su vez es un ajuste fino del modelo base Qwen/Qwen3.8-27B. Lo publica el usuario svdhub en Hugging Face bajo licencia Apache 2.0. El adaptador está pensado para roleplay conversacional y contenido para adultos, con etiquetas que lo marcan explícitamente como NSFW, unaligned y mature.

El interés técnico del artefacto reside en su método de obtención: en lugar de entrenar un LoRA desde cero, se aplica SVD sobre el modelo ajustado completo para destilar la diferencia respecto al base en un adaptador de rango 128. Esto permite reconstruir aproximadamente el comportamiento del finetune original con una fracción del peso, aunque con pérdida de fidelidad respecto al modelo completo.

El repositorio ocupa 1,3 GB y contiene pesos en formato safetensors compatibles con la librería PEFT. No se han publicado datos sobre idiomas soportados, benchmarks ni detalles del dataset de entrenamiento del modelo original. La información disponible sobre arquitectura y parámetros del base (Qwen3.8-27B) es limitada y no se detalla en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.8-27B; arquitectura del base no disponible |
| Parámetros totales | no disponible (adaptador LoRA; el base se denomina 27B pero no se confirma) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos del adaptador son safetensors; la cuantización dependerá del base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se extrae por SVD a rango 128 del modelo ReadyArt/Darker-Scarlett-27B-v0.1, un finetune de Qwen/Qwen3.8-27B. No se especifica la arquitectura interna del modelo base ni la composición del dataset de ajuste fino original. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineamiento; las etiquetas "unaligned" y "explicit" sugieren que el finetune se orientó deliberadamente a reducir restricciones de contenido.

La innovación técnica destacable es el propio método de extracción: aplicar SVD para aproximar la matriz de actualización de pesos del finetune en un adaptador de bajo rango. Este enfoque permite distribuir el comportamiento del modelo ajustado como un LoRA de 1,3 GB, aplicable sobre el base con PEFT, a costa de una aproximación que puede degradar capacidades respecto al finetune completo. No se proporcionan datos sobre el número de tokens de entrenamiento ni la composición del corpus.

## Capacidades

- Generación de texto conversacional orientada a roleplay.
- Diálogo multi-turno con personajes, según las etiquetas del repositorio.
- Contenido para adultos y explícito (NSFW), marcado explícitamente por el autor.
- Comportamiento "unaligned": menor adherencia a restricciones de seguridad del base.
- Soporte de tool calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Roleplay conversacional para entretenimiento: el adaptador está diseñado para mantener personajes y diálogos multi-turno, por lo que encaja en aplicaciones de ficción interactiva para público adulto.
- Generación de narrativa explícita: útil en plataformas de contenido para adultos que requieran texto generado con menor filtrado del base.
- Prototipado de chatbots de personaje: permite experimentar con personalidades sobre Qwen3.8-27B sin desplegar el finetune completo, gracias al reducido tamaño del adaptador.
- Investigación sobre alineamiento y jailbreaking: sirve para estudiar cómo un finetune "unaligned" se comporta frente al base y qué se preserva tras la extracción por SVD.
- Evaluación de técnicas de extracción LoRA: caso práctico para medir la fidelidad de la aproximación SVD rango 128 respecto al modelo original.
- Despliegue con recursos limitados: al cargarse como adaptador PEFT sobre el base, permite alternar entre comportamiento base y ajustado sin duplicar los 27B de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.8-27B; no disponible en la información proporcionada. El adaptador en sí ocupa 1,3 GB.
- GPU recomendadas: no disponible; para un base de ~27B se requerirían GPUs de alta gama (A100, H100) o cuantización agresiva en consumer.
- ¿Cabe en consumer GPU?: el adaptador sí; el base completo probablemente no sin cuantización, dato no confirmado.
- Opciones de despliegue: PEFT con Transformers; compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ReadyArt_Darker-Scarlett-27B-v0.1_LoRA | no disponible (LoRA sobre ~27B) | no disponible | Apache 2.0 | safetensors (PEFT) | Extracción SVD rango 128 |
| ReadyArt/Darker-Scarlett-27B-v0.1 | ~27B (según nombre) | no disponible | no disponible | no disponible | Modelo completo del que se extrae |
| Qwen/Qwen3.8-27B | ~27B (según nombre) | no disponible | no disponible | no disponible | Modelo base |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Contenido NSFW y explícito: no apto para todos los públicos; el repositorio está marcado como "not-for-all-audiences".
- Comportamiento "unaligned": puede producir respuestas que el base filtraría; riesgo elevado en producción sin capas de moderación.
- La extracción por SVD a rango 128 es una aproximación; la fidelidad respecto al finetune original no está documentada.
- Riesgo de alucinación: no evaluado; sin benchmarks publicados.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede incumplir políticas de plataformas o normativa sobre contenido adulto.
- Sin datos de entrenamiento, sesgos potenciales no caracterizados.
- Descargas y likes nulos en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/svdhub/ReadyArt_Darker-Scarlett-27B-v0.1_LoRA
- Modelo original: https://hf.co/ReadyArt/Darker-Scarlett-27B-v0.1
- Modelo base: https://hf.co/Qwen/Qwen3.8-27B
