# XSamaelX/Ada

## Resumen

Ada es un bundle de pesos y adaptadores publicado por el usuario XSamaelX en Hugging Face. No se trata de un modelo monolítico entrenado desde cero, sino de un conjunto de checkpoints que componen lo que el autor denomina "arquitectura cognitiva modular": un especialista de lenguaje (`m1-merged`), adaptadores secuenciales cross-modales (`TM1`/`TM2`) y un orquestador (`PM`). El repositorio ocupa 8,4 GB y se distribuye en formato safetensors bajo una licencia propietaria denominada "ADA Revenue-Share License v1.0".

El componente principal de lenguaje es un Qwen3-4B afinado con LoRA SFT sobre datos en portugués de Brasil (PT-BR) y posteriormente fusionado (merged). El orquestador `PM` se encarga presumiblemente de enrutar entre especialistas, y un segundo especialista `M2` (Qwen2.5-Math-1.5B-Instruct) no se incluye en el bundle, sino que se carga directamente desde el repositorio upstream de Qwen.

La relevancia del proyecto es limitada por el momento: cero descargas y cero likes en el momento de la consulta, sin model card detallada más allá de la estructura del bundle, sin benchmarks publicados y sin especificación de idiomas soportados más allá de la mención al PT-BR en el especialista de lenguaje. Es un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modular: especialista de lenguaje basado en Qwen3-4B (transformer) + adaptadores secuenciales + orquestador; especialista matematico Qwen2.5-Math-1.5B-Instruct cargado desde upstream |
| Parametros totales | No disponible con precision; el especialista de lenguaje parte de Qwen3-4B (~4.000 M). El total del bundle no se especifica |
| Parametros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | Portugues de Brasil (PT-BR) en el especialista de lenguaje; resto no disponible |
| Licencia | ADA Revenue-Share License v1.0 (categoria "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El bundle se organiza en tres rutas: `models/m1-merged` contiene un Qwen3-4B afinado mediante LoRA SFT sobre datos en PT-BR y posteriormente fusionado en los pesos base; `models/adapters` aloja los adaptadores cross-modales `TM1` y `TM2`, cuya función exacta (proyección entre modalidades, secuencias o especialistas) no se detalla en la información disponible; y `models/pm-int` contiene el checkpoint del orquestador `PM`. El especialista `M2` no forma parte del repositorio y debe descargarse desde `Qwen/Qwen2.5-Math-1.5B-Instruct`.

No se especifican el número de tokens de entrenamiento, la composición del dataset de SFT, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La información pública se limita a la estructura del bundle y a la licencia.

## Capacidades

- Generación de texto en portugués de Brasil mediante el especialista `m1-merged`, derivado de Qwen3-4B.
- Razonamiento matemático a través del especialista `M2` (Qwen2.5-Math-1.5B-Instruct), cargado desde upstream.
- Orquestación modular: el checkpoint `PM` está diseñado para coordinar los especialistas, aunque el mecanismo concreto no se documenta.
- Adaptadores cross-modales `TM1`/`TM2`: la model card los describe como "sequence adapters", sin especificar qué modalidades cubren.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo se menciona PT-BR; el resto no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre arquitecturas modulares de agentes: el bundle permite estudiar cómo un orquestador (`PM`) enruta entre un especialista de lenguaje y uno matemático, útil para experimentos académicos sobre composición de modelos.
- Procesamiento de texto en portugués de Brasil: el especialista `m1-merged` puede emplearse para tareas de generación y comprensión en PT-BR, aunque sin garantías de calidad al no haber benchmarks publicados.
- Resolución de problemas matemáticos: el especialista `M2` (Qwen2.5-Math-1.5B-Instruct) es adecuado para aritmética y álgebra de complejidad media en entornos con recursos limitados.
- Prototipado de pipelines multi-especialista: sirve como base para experimentar con enrutamiento dinámico entre modelos de distinto tamaño y dominio.
- Evaluación de adaptadores cross-modales: los adaptadores `TM1`/`TM2` pueden analizarse para entender su función en la arquitectura, siempre que se documente su comportamiento.
- Docencia y formación: útil como ejemplo práctico de bundle modular con licencia propietaria y de las implicaciones legales de las licencias revenue-share.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el especialista de lenguaje Qwen3-4B en fp16 requiere aproximadamente 8 GB; el especialista matemático Qwen2.5-Math-1.5B-Instruct en fp16 requiere unos 3 GB. El total del bundle (8,4 GB en disco) sugiere que la inferencia conjunta puede necesitar 12-16 GB de VRAM, aunque no se especifica.
- GPU recomendadas: una RTX 4090 (24 GB) o A100/H100 para ejecutar el bundle completo con holgura; una RTX 3090 (24 GB) también sería suficiente en fp16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090; en GPUs de 8-12 GB solo cabría un especialista a la vez.
- Opciones de despliegue: al distribuirse en safetensors, es compatible con vLLM, TGI y transformers; para cuantización habría que convertir a GGUF manualmente (no se proporcionan versiones GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ada (bundle) | ~4B + 1.5B (modular) | No disponible | ADA Revenue-Share v1.0 | Hugging Face, 0 descargas |
| Qwen3-4B | ~4B | No disponible en esta ficha | Apache 2.0 (upstream) | Hugging Face, ampliamente usado |
| Qwen2.5-Math-1.5B-Instruct | ~1.5B | No disponible en esta ficha | Apache 2.0 (upstream) | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | ~3B | 128K | Llama 3.2 Community License | Hugging Face, ampliamente usado |

La comparativa es limitada porque Ada no publica benchmarks ni especificaciones de contexto. Frente a los modelos upstream de Qwen, la diferencia principal es la licencia propietaria revenue-share y la falta de documentación técnica.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia pública de calidad en ninguna tarea.
- Cero descargas y cero likes: no hay validación por parte de la comunidad.
- Licencia "ADA Revenue-Share License v1.0": impone condiciones de reparto de ingresos que deben revisarse antes de cualquier uso comercial; no es una licencia open source estándar.
- Idiomas: solo se documenta PT-BR para el especialista de lenguaje; el rendimiento en castellano u otros idiomas es desconocido.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin evaluación específica no puede cuantificarse.
- Sesgos: no documentados; el SFT en PT-BR puede introducir sesgos culturales y lingüísticos no evaluados.
- Dependencia de un componente externo (`M2`) que debe descargarse por separado, lo que complica la reproducibilidad.
- Arquitectura modular sin documentación del orquestador: difícil de depurar y de integrar en producción.
- Fecha de creación futura (2026-12-04) en los metadatos de Hugging Face, lo que sugiere posible error de registro o manipulación de metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XSamaelX/Ada
- Modelo upstream del especialista matemático: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
- Modelo upstream del especialista de lenguaje (referencia): https://huggingface.co/Qwen/Qwen3-4B
