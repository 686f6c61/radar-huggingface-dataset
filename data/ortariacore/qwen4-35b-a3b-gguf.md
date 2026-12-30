# OrtariaCore/Qwen4-35B-A3B-GGUF

## Resumen
OrtariaCore/Qwen4-35B-A3B-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen4-35B-A3B, distribuido por el usuario OrtariaCore para su uso con el motor de inferencia OrtariaCore. No se trata de un modelo entrenado por OrtariaCore: los pesos proceden de ISTA-DASLab y Unsloth, y el borrador (draft model) de RadixArk, publicados bajo licencia Apache 2.0. El repositorio reúne en un único lugar los ficheros que el motor OrtariaCore utiliza en tarjetas gráficas de 8 GB o más con 16 GB de RAM.

El modelo base tiene 56.376.690.560 parámetros totales según los metadatos del Hub (denominación comercial Qwen4-35B-A3B), con cuantización IQ3_XXS en formato GGUF dividido en dos ficheros (00001-of-00002 y 00002-of-00002) y un draft model en `dflash2.safetensors` para decodificación especulativa. El repositorio ocupa 27,8 GB y está etiquetado como conversacional y compatible con endpoints.

Es relevante para desarrolladores que quieren desplegar un modelo de la familia Qwen4 en equipos con VRAM moderada usando cuantización de muy baja precisión (IQ3_XXS) y decodificación especulativa, con la ventaja de disponer de todos los artefactos en un solo repositorio. No obstante, la información pública disponible es muy escasa: no hay datos de benchmarks, idiomas, arquitectura detallada ni contexto publicados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen4; no se detalla en la model card) |
| Parametros totales | 56.376.690.560 (metadatos del Hub; etiqueta comercial 35B-A3B) |
| Parametros activos | no disponible (la denominacion A3B sugiere 3B activos, sin confirmar en la card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (GGUF, dos ficheros) y draft model en safetensors |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en 00001-of-00002 y 00002-of-00002) y safetensors (draft model) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo. Por la denominación Qwen4-35B-A3B se infiere que pertenece a la familia Qwen4, pero no se especifica si es un transformer denso o un modelo de mezcla de expertos (MoE), ni la composición del conjunto de entrenamiento, el número de tokens procesados ni si se aplicó RLHF o DPO.

El repositorio es una redistribución: el fichero GGUF IQ3_XXS procede de ISTA-DASLab (primer split) y de Unsloth renombrado (segundo split), y el draft model `dflash2.safetensors` proviene de RadixArk. El autor indica que no ha cuantizado los ficheros, sino que son copias sin modificar. La técnica destacable implícita es la decodificación especulativa mediante el draft model de RadixArk, orientada a acelerar la generación en el motor OrtariaCore.

## Capacidades
- Generación de texto y uso conversacional (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Decodificación especulativa mediante draft model incluido (`dflash2.safetensors`).
- Soporte de tool calling, agentes, razonamiento, código, matemáticas o visión: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso
- Despliegue en estaciones de trabajo con GPU de 8 GB o más: el repositorio提供 los ficheros IQ3_XXS listos para el motor OrtariaCore en equipos con 16 GB de RAM, reduciendo el coste de memoria frente a los pesos completos.
- Inferencia local con decodificación especulativa: el draft model incluido permite acelerar la generación mediante propuestas de tokens en el motor OrtariaCore.
- Entornos Linux con GPU NVIDIA: es el único escenario probado según el autor ("They were run on NVIDIA cards under Linux"), adecuado para prototipos y desarrollo local.
- Integración en pipelines conversacionales: la etiqueta conversacional y la compatibilidad con endpoints permiten exponer el modelo como servicio de chat.
- Evaluación comparativa de cuantizaciones: al reunir los GGUF de ISTA-DASLab y Unsloth en un solo lugar, facilita reproducir experimentos de cuantización IQ3_XXS.
- Prototipado de aplicaciones con presupuesto de memoria limitado: para desarrolladores que no pueden servir el modelo en precisión completa y necesitan una alternativa GGUF compacta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repo ocupa 27,8 GB y el autor indica que está pensado para tarjetas de 8 GB o más con 16 GB de RAM.
- GPU recomendadas: NVIDIA (único hardware citado como probado); no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: sí, según el autor, en tarjetas de 8 GB o más.
- Opciones de despliegue: motor OrtariaCore (destino principal); no se confirma compatibilidad con llama.cpp, vLLM, Ollama o TGI, aunque el formato GGUF es estándar.
- Latencia y throughput: no disponibles; el draft model sugiere optimización mediante decodificación especulativa, sin cifras publicadas.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrtariaCore/Qwen4-35B-A3B-GGUF | 56,38B totales (metadatos Hub) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | Apache 2.0 (indicado en la card) | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | no disponible | Apache 2.0 (indicado en la card) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible (draft model) | no disponible | no disponible | Apache 2.0 (indicado en la card) | Hugging Face |

## Limitaciones y advertencias
- La model card es muy escasa: no hay información sobre arquitectura, contexto, idiomas, benchmarks ni sesgos conocidos.
- El repositorio no es un modelo original: redistribuye pesos de terceros; la responsabilidad de la cuantización y del rendimiento recae en las fuentes originales.
- Solo se ha probado en GPU NVIDIA bajo Linux; no hay mediciones en Windows ni en Radeon, según el autor.
- La cuantización IQ3_XXS implica pérdida de precisión frente a pesos completos, con posible degradación en tareas sensibles.
- Riesgo de alucinación no evaluado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los repositorios de origen (ISTA-DASLab, Unsloth, RadixArk).
- Los ficheros están diseñados para el motor OrtariaCore; su uso con otros motores no está documentado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/OrtariaCore/Qwen4-35B-A3B-GGUF
- Modelo base ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantización Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Draft model RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
