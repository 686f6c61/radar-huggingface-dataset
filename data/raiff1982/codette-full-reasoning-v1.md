# Raiff1982/Codette-Full-Reasoning-v1

## Resumen

Codette-Full-Reasoning-v1 es un modelo derivado de meta-llama/Llama-3.1-8B-Instruct mediante un adaptador LoRA, publicado por el usuario Raiff1982 en Hugging Face. Se distribuye principalmente como archivos GGUF para su uso con llama.cpp, con lo que el objetivo declarado en los tags es ofrecer una variante orientada al razonamiento ("reasoning") del modelo base de 8.000 millones de parámetros de Meta.

El repositorio ocupa 5,5 GB y fue creado el 25 de diciembre de 2026, con una actualización al día siguiente. Cuenta con 78 descargas y ningún "like" en el momento de la consulta. El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

Su relevancia es limitada pero identificable: se trata de un ajuste comunitario con licencia propia combinada con la de Llama 3.1, que exige revisar las condiciones de ambas antes de cualquier uso en producción. No hay información publicada sobre datos de entrenamiento, idiomas soportados ni resultados de evaluación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Llama 3.1 8B Instruct (adaptador LoRA sobre el modelo base; detalles del adaptador no disponibles) |
| Parametros totales | No verificado; el recuento de parámetros del repositorio no está verificado y no debe inferirse del tamaño de los pesos |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base según su configuración, sin confirmar en la información proporcionada) |
| Tipos de cuantizacion | GGUF (el repositorio incluye archivos GGUF; niveles concretos no disponibles) |
| Idiomas soportados | No disponibles |
| Licencia | codette-csal-1.0-and-llama3.1 (etiquetada como "other") |
| Formato de pesos | GGUF (para llama.cpp); otros formatos no disponibles |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B-Instruct, un transformer denso de 8.000 millones de parámetros de la familia Llama 3.1. Sobre esa base se aplica un adaptador LoRA, según los tags del repositorio, orientado a reforzar capacidades de razonamiento ("reasoning"). No se dispone de información sobre el conjunto de datos utilizado, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO adicionales.

Tampoco se documenta ninguna innovación técnica específica del adaptador (como decodificación especulativa, atención lineal o modos de pensamiento extendido). Los tags indican compatibilidad con llama-cpp y con archivos GGUF, lo que sugiere que el artefacto principal está pensado para inferencia local con llama.cpp. La etiqueta "reasoning" indica la intención del autor, pero no se aportan métricas que la respalden.

## Capacidades

- Generación de texto en el ámbito de las capacidades heredadas de Llama 3.1 8B Instruct, sin documentación específica del ajuste.
- Razonamiento: el autor lo etiqueta como "reasoning", pero no se detalla en qué consiste el ajuste ni si emplea etiquetas think.
- Código y matemáticas: no hay evidencia publicada sobre el comportamiento tras el ajuste LoRA.
- Tool calling / function calling: no disponible en la información proporcionada; el modelo base lo soporta, pero no se confirma que el ajuste lo preserve.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modos de pensamiento): no disponibles.

## Casos de uso

- Experimentación local con llama.cpp: el repositorio incluye GGUF y tags de llama-cpp, por lo que puede cargarse en entornos de escritorio para probar el ajuste de razonamiento sin infraestructura de servidor.
- Evaluación comparativa frente al modelo base: útil como caso de estudio de adaptadores LoRA comunitarios sobre Llama 3.1 8B Instruct, comparando respuestas del ajuste con las del original en tareas de razonamiento.
- Prototipos de asistentes conversacionales en local: al derivar de un instruct de 8B, puede integrarse en aplicaciones de chat offline en equipos con GPU de consumo, siempre que se respete la licencia combinada.
- Investigación sobre licencias de modelos derivados: el caso permite estudiar la interacción entre una licencia comunitaria propia (codette-csal-1.0) y la de Llama 3.1 en modelos ajustados.
- Generación de texto asistida en entornos con acceso restringido: el modelo está gated, lo que encaja en flujos donde se requiere control de acceso y aceptación explícita de condiciones antes de la descarga.
- Docencia y formación en despliegue de GGUF: sirve para practicar la carga de modelos GGUF con llama.cpp y la gestión de modelos con acceso restringido en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El tamaño del repositorio es de 5,5 GB, pero el recuento de parámetros no está verificado y no debe usarse para inferir VRAM. Como referencia genérica de la familia Llama 3.1 8B, las cuantizaciones GGUF de 4 bits suelen situarse en torno a 5 GB de memoria, cifra no confirmada para este repositorio.
- GPU recomendadas: no disponibles en la información proporcionada.
- GPU de consumo: no confirmado; depende de los niveles de cuantización GGUF incluidos, que no se detallan.
- Opciones de despliegue: llama.cpp (indicado por los tags y el formato GGUF). Otras opciones como vLLM, Ollama o TGI no están documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Codette-Full-Reasoning-v1 | No verificado (base Llama 3.1 8B) | No disponible | Sin benchmarks publicados | codette-csal-1.0-and-llama3.1 | Gated en Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K (según ficha oficial de Meta) | Benchmarks públicos de Meta | Llama 3.1 Community License | Gated en Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (ajustes LoRA de razonamiento sobre Llama 3.1 8B).

## Limitaciones y advertencias

- Ausencia total de documentación sobre datos de entrenamiento, evaluación y configuración del adaptador LoRA; no es posible verificar la calidad del ajuste de razonamiento.
- Riesgo de alucinación heredado del modelo base de 8B, sin evidencia de mitigación específica en el ajuste.
- Idiomas soportados no documentados; no se confirma el multilingüismo.
- Licencia combinada codette-csal-1.0-and-llama3.1: es obligatorio revisar ambas condiciones, incluida la política de uso aceptable de Llama 3.1, antes de cualquier uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que afecta a la automatización de descargas en pipelines.
- Recuento de parámetros sin verificar: no deben inferirse requisitos de VRAM a partir del tamaño del repositorio (5,5 GB).
- Repositorio con muy baja adopción (78 descargas, 0 "like") y creado recientemente (diciembre de 2026): no hay historial de uso en producción.
- Los niveles de cuantización GGUF incluidos no están detallados, lo que dificulta planificar el despliegue.
- No hay información sobre soporte de tool calling tras el ajuste, algo relevante si se integra en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raiff1982/Codette-Full-Reasoning-v1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- DOI asociado: doi:10.57967/hf/12797
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
