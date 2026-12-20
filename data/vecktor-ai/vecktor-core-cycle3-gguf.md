# VecKtor-AI/VecKtor-Core-Cycle3-GGUF

## Resumen

VecKtor-Core-Cycle3-GGUF es una adaptación en formato GGUF del modelo Google Gemma 4 26B A4B IT, publicada por VecKtor-AI bajo el proyecto "VecKtor-Core 28+". El nombre comercial "28+" es una denominación del proyecto y no un recuento de parámetros medido: los metadatos del Hub indican 28.089.242.366 parámetros totales, coherentes con la arquitectura A4B (MoE con aproximadamente 4B parámetros activos) del modelo base.

La ficha corresponde a la "Community Preview" del ciclo 3, pensada para ejecutarse sin el LoRA separado del proyecto. El repo ocupa 18,7 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en runtimes GGUF locales. La relevancia principal radica en que permite ejecutar un modelo de la familia Gemma 4 en GPU de consumo (16 GB de VRAM) con cuantización GGUF y una plantilla de chat nativa.

El autor reporta mediciones en un único equipo de referencia (Radeon RX 9060 XT de 16 GB, Intel Core i9-11900K, 64 GB de RAM) usando un motor propietario no publicado (VecKtor V8 BALANCED), por lo que los datos de rendimiento deben interpretarse como observaciones de laboratorio y no como especificaciones garantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de google/gemma-4-26B-A4B-it) |
| Parametros totales | 28.089.242.366 (metadatos del Hub) |
| Parametros activos | Aproximadamente 4B segun la nomenclatura A4B del modelo base (no confirmado en la informacion disponible) |
| Longitud de contexto | 32.768 tokens configurados en las pruebas publicadas; maxima nativa no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo verificado: `vecktor-core-28b-v3-cycle3.gguf`) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de Gemma 4 26B A4B IT, un transformer de mezcla de expertos (MoE) con aproximadamente 4B parámetros activos por token, según la convención A4B del nombre del modelo base. El proceso de cuantización emplea imatrix, una técnica de calibración que ajusta los factores de cuantización por capa para reducir la pérdida de calidad respecto a una cuantización uniforme.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO. La model card indica que esta distribución es independiente del motor Windows V8 y de VecKtor OS, y que no requiere cargar el LoRA del ciclo 3. Tampoco se documentan innovaciones técnicas adicionales propias del autor más allá de la adaptación GGUF y el ajuste de la plantilla de chat.

## Capacidades

- Generación de texto conversacional en formato chat con plantilla nativa de Gemma.
- Razonamiento y respuesta a instrucciones, con la posibilidad de desactivar el modo de razonamiento mediante `chat_template_kwargs.enable_thinking=false`.
- Recuperación de contexto largo: el piloto RC1 reporta 27.693 tokens de entrada sin truncamiento y recuperación de tres marcadores.
- Capacidad de seguir instrucciones en pruebas controladas (831/1.000 en un A/B de 100 prompts).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas explícitamente.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio): no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno con hasta 32.768 tokens de contexto configurado, lo que permite mantener conversaciones largas en un equipo con 16 GB de VRAM.
- Procesamiento de documentos extensos: con casi 28.000 tokens de entrada verificados sin truncamiento, es adecuado para resumir o responder preguntas sobre contratos, informes o transcripciones de longitud media.
- Generación de código asistida en local: el modelo base Gemma IT está orientado a instrucciones y puede usarse en editores o pipelines de revisión estática; el autor advierte que las respuestas de código se evaluaron de forma estática, no ejecutada.
- Prototipado de aplicaciones de IA sin dependencia de la nube: al distribuirse en GGUF bajo Apache 2.0, puede integrarse en herramientas de escritorio o servidores internos con runtimes compatibles con la plantilla Gemma.
- Evaluación de modelos MoE en hardware de consumo: sirve como banco de pruebas para medir throughput y latencia de un MoE de ~4B activos en GPU de gama media.
- Investigación de cuantización con imatrix: el repo permite comparar la calidad de distintos niveles GGUF frente al modelo base en tareas de instrucción.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local, evita el envío de datos a APIs externas, siempre que se valide el runtime elegido.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| A/B controlado, 100 prompts, sin LoRA | 831/1.000, 62 respuestas perfectas, 0 incompletas, 0 errores técnicos | Motor VecKtor V8 BALANCED, temperatura 0, top_p 1, seed 314159, máximo 1.024 tokens generados |
| Rendimiento sin LoRA en el A/B | 43,01 tokens/s extremo a extremo; primer token visible ~265 ms; ~13 GiB de VRAM dedicada | Radeon RX 9060 XT 16 GB, i9-11900K, 64 GB RAM |
| Piloto RC1 en navegador | 27.693 tokens de entrada sin truncamiento; 3/3 marcadores recuperados; 110/130 en 13 ítems nuevos | Prueba separada del A/B |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores corresponden a pruebas propias del autor en un único equipo y no son comparables con evaluaciones públicas normalizadas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 13 GiB de VRAM dedicada observados en la prueba de referencia con el archivo GGUF publicado.
- GPU recomendadas: el autor solo valida Radeon RX 9060 XT de 16 GB; no se ha establecido compatibilidad con otras GPU.
- GPU de consumo: cabe en tarjetas con 16 GB o más de VRAM; no hay datos para tarjetas de 8 o 12 GB.
- Opciones de despliegue: el autor indica usar un runtime GGUF compatible con la plantilla nativa de Gemma; el motor probado (VecKtor V8 BALANCED) no es público. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 43,01 tokens/s extremo a extremo y ~265 ms hasta el primer token visible en el equipo de referencia.
- RAM del sistema: 64 GB en el equipo de prueba; mínimo no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VecKtor-Core-Cycle3-GGUF | 28,09B totales (~4B activos) | 32.768 configurados | Apache 2.0 | GGUF en Hugging Face | Adaptación comunitaria de Gemma 4 26B A4B IT |
| google/gemma-4-26B-A4B-it | ~26B totales (~4B activos) | No disponible | No disponible | Modelo base en Hugging Face | Origen oficial de la adaptación; pesos originales no GGUF |
| Alternativas MoE de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables concretos en la información proporcionada |

La comparación con otros modelos de la misma categoría no está disponible en los datos proporcionados; únicamente se conoce el modelo base del que deriva.

## Limitaciones y advertencias

- El autor reconoce que el modelo puede malinterpretar instrucciones y generar afirmaciones sin respaldo.
- Las respuestas de código se evaluaron de forma estática, no ejecutada; no hay garantía de corrección funcional.
- Los benchmarks publicados provienen de un único equipo y de un motor propietario no liberado, por lo que no son reproducibles de forma directa.
- No se ha validado el comportamiento en Windows limpio ni en entornos sin conexión de red.
- La compatibilidad con runtimes GGUF distintos del probado no está establecida.
- Los idiomas soportados no están documentados; no se puede asumir un rendimiento multilingüe concreto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma puede tener condiciones adicionales que deben verificarse antes de producción.
- El nombre "28+" es comercial y no debe interpretarse como un recuento de parámetros medido.
- No hay datos sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/VecKtor-AI/VecKtor-Core-Cycle3-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- GitHub del proyecto: https://github.com/techno4242-cmyk/VecKtor-Core
- Sitio oficial: https://vecktor-os.com/
- Model card del repositorio: MODEL_CARD.md
- Créditos: CREDITS.md
- Modificaciones: MODIFICATIONS.md
- Avisos legales: NOTICE
