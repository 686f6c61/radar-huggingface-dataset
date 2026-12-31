# Skelletunes/draw-seven-qwen3-4b-v2-MLC

## Resumen

draw-seven-qwen3-4b-v2-MLC es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B de Alibaba, desarrollado por el usuario Skelletunes para la aplicación draw-seven, un simulador "goldfish" de Magic: The Gathering centrado en el formato Commander. El modelo está especializado en tareas de lectura de cartas, análisis de mazos y recomendaciones específicas para una lista concreta: qué carencias importan, qué cartas preseleccionadas las cubren, qué recortar, recuento de roles por bracket, decisiones de keep-or-mulligan y cómo gana un mazo.

El modelo se entrenó a partir de ediciones posteriores de mazos reales, mazos reales enmascarados, medias por bracket de EDHREC y veredictos del simulador. Se publica con licencia Apache 2.0 y un repositorio de 2,3 GB en formato MLC, lo que sugiere pesos optimizados para despliegue en dispositivos Apple mediante MLC LLM. Es relevante para desarrolladores que construyen asistentes de construcción de mazos de Commander que necesitan un modelo pequeño (4B parámetros) ejecutable localmente, con conocimiento específico del dominio y sin depender de APIs externas.

No se dispone de información sobre el pipeline, los idiomas soportados ni el número de descargas o valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3-4B), cuantizada/compilada con MLC LLM |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Formato MLC (pesos compilados para MLC LLM); niveles concretos no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (repo de 2,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parámetros de la familia Qwen3. Sobre esa base se realizó un ajuste fino supervisado orientado al dominio de Magic: The Gathering y, en particular, al formato Commander. La model card indica que el entrenamiento utilizó ediciones posteriores de mazos reales, mazos reales enmascarados, medias por bracket de EDHREC y veredictos generados por el simulador. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO.

Como innovación práctica, el ajuste está alineado con el pipeline de la herramienta draw-seven (disponible en GitHub) y se distribuye en formato MLC, lo que permite ejecutar inferencia en hardware Apple (Apple Silicon) mediante compilación específica de pesos. La combinación de un modelo de 4B con cuantización MLC apunta a un despliegue local con baja huella de memoria, aunque no se publican métricas de latencia ni de throughput.

## Capacidades

- Generación de texto especializada en dominio de Magic: The Gathering.
- Lectura e interpretación de cartas individuales (card readings).
- Análisis de mazos de Commander y diagnóstico de carencias.
- Recomendación de cartas para cubrir carencias concretas de una lista dada.
- Sugerencias de recortes (what to cut) y recuento de roles por bracket.
- Decisiones de keep-or-mulligan.
- Explicación de la estrategia de victoria de un mazo.
- Integración esperada con el simulador draw-seven y sus veredictos.
- No consta soporte explícito de tool calling, agentes, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Asistente de construcción de mazos de Commander: el modelo puede analizar una lista de 100 cartas y señalar carencias estructurales (rampa, robo, interacción, wipes) y proponer cartas de una lista preseleccionada que las cubran, aprovechando su entrenamiento sobre ediciones reales de mazos.
- Apoyo a decisiones de mulligan: integrado en el simulador draw-seven, el modelo puede evaluar una mano inicial y emitir una recomendación de keep-or-mulligan coherente con el bracket del mazo.
- Auditoría de recortes: dado un mazo sobredimensionado, el modelo sugiere qué cartas retirar según su función y su encaje en la estrategia, útil en herramientas de edición de mazos.
- Verificación de bracket: el modelo puede estimar recuentos de roles por bracket (por ejemplo, número de wipes o de fuentes de rampa) para comprobar si un mazo cumple las expectativas del nivel declarado.
- Explicación de cómo gana un mazo: generación de resúmenes estratégicos para jugadores que adoptan una lista ajena, útil en guías o fichas de mazo.
- Simulación local en dispositivos Apple: al estar en formato MLC, el modelo puede ejecutarse en un Mac con Apple Silicon sin conexión a la nube, lo que resulta adecuado para herramientas offline de teoria de mazos.
- Evaluación automatizada en pipelines de la comunidad: el repositorio incluye la carpeta `bench/` para reproducir benchmarks, por lo que puede usarse como componente en pruebas comparativas de asistentes de Commander.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de una carpeta `bench/` en el repositorio para evaluaciones, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K u otras) en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 4B en cuantización MLC de 4 bits se sitúa típicamente en el rango de 2,5 a 3,5 GB, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el formato MLC está orientado a Apple Silicon; la ejecución en GPU NVIDIA no está confirmada en la información disponible.
- Opciones de despliegue: MLC LLM (formato nativo del repo). No consta soporte de vLLM, llama.cpp, Ollama ni TGI con estos pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| draw-seven-qwen3-4b-v2-MLC | 4B (Qwen3-4B) | No disponible | Magic: The Gathering / Commander | Apache 2.0 | Hugging Face (Skelletunes) |
| Qwen/Qwen3-4B (base) | 4B | No disponible en esta ficha | Generalista | Apache 2.0 | Hugging Face (Qwen) |

No se han identificado en la información proporcionada otros modelos comparables especializados en Magic: The Gathering / Commander, por lo que la comparativa con alternativas de dominio queda como "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con mazos reales y medias de EDHREC, es esperable una sobrerrepresentación de arquetipos populares, aunque no se documenta.
- Riesgo de alucinación: no evaluado en la información proporcionada; en tareas de reglas de Magic o cartas concretas conviene verificar las salidas contra bases de datos oficiales.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; el ajuste está orientado a contenido en inglés propio de Magic.
- Restricciones de licencia: el modelo se publica bajo Apache 2.0, pero la model card advierte de que se trata de contenido no oficial de fans permitido por la política de contenido de fans de Wizards of the Coast y no está aprobado ni respaldado por Wizards. El uso comercial de material derivado de Magic debe revisarse frente a dicha política.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha (publicado el 2026-12-31), sin validación externa conocida; los pesos están en formato MLC, lo que limita su portabilidad a otros runners sin conversión previa.

## Enlaces

- Hugging Face: https://huggingface.co/Skelletunes/draw-seven-qwen3-4b-v2-MLC
- Proyecto draw-seven: https://github.com/AidanPlayfair/draw-seven
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
