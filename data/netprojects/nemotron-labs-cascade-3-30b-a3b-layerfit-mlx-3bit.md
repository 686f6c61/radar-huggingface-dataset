# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, preparada por NetProjects para su ejecución en Macs con Apple Silicon. El modelo base es un mixture-of-experts (MoE) de 30.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, diseñado por NVIDIA para programación agéntica, uso de herramientas (tool calling) y razonamiento, con una ventana de contexto de hasta 1 millón de tokens.

La particularidad de esta build es la receta LayerFit v3, que optimiza el rango de redondeo de cada grupo de pesos en función de la importancia de cada entrada sobre texto de muestra. En modelos MoE con 128 expertos por capa (23 capas de expertos en Cascade 3), cada experto se redondea sobre el texto que realmente se enruta hacia él. El resultado, según el autor, reduce la divergencia KL de 0,060 a 0,026 en las respuestas del propio modelo y de 0,130 a 0,083 en documentos, manteniendo el mismo tamaño de 15,2 GB.

El paquete ocupa 15,2 GB en disco, funciona en la versión estándar de mlx-lm y está pensado para equipos con 24 GB de memoria unificada. Se publica bajo licencia OpenMDW 1.1 y su relevancia radica en acercar un MoE de 30B con contexto de 1M a hardware de consumo Apple sin pérdida severa de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Transformer + Mamba (nemotron_h), 23 capas de expertos con 128 expertos por capa |
| Parametros totales | 30B (según denominación del modelo base) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 3 bits en expertos; 8 bits en atención, Mamba, expertos compartidos y embeddings/capa de salida; BF16 en routers y normas |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (etiquetada como "other" con license_name openmdw-1.1) |
| Formato de pesos | safetensors (MLX), librería mlx, custom_code |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida nemotron_h que combina mecanismos de atención con capas Mamba y una estructura MoE con 128 expertos en cada una de sus 23 capas de expertos. Con 30B parámetros totales y unos 3B activos por token, el modelo separa cómputo de capacidad de almacenamiento, lo que permite ventanas de contexto de 1M tokens con un coste de inferencia contenido. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La build concreta aplica LayerFit v3, una técnica de cuantización post-entrenamiento de NetProjects que busca el rango de redondeo óptimo por grupo de pesos usando la importancia de las activaciones sobre texto de calibración. El conjunto de calibración mezcla respuestas del propio modelo, texto general, código y varios idiomas, incluido el set oMLX (Apache-2.0). La receta se publica en `layerfit-recipe.json` y el código en el repositorio de LayerFit. En esta build los expertos son de 3 bits y el resto de componentes de 8 bits o BF16, con un tamaño final de 15,2 GB.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento multi-paso (reasoning).
- Programación agéntica y generación de código.
- Soporte de tool calling y function calling, confirmado por el autor ("tool calls work") en mlx-lm estándar.
- Ejecución de flujos de agentes con contexto muy largo: hasta 1M tokens.
- Capacidades multilingües: el autor indica que el texto de calibración incluye "varios idiomas", pero no se detalla la lista.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistente de programación en local sobre Mac: el modelo puede usarse con mlx-lm como backend de un asistente de código que aprovecha tool calling y ventana de 1M tokens para mantener ficheros y conversaciones largas en contexto.
- Agente de automatización de tareas en un portátil Apple Silicon: con ~3B parámetros activos y 17,2 GB de memoria pico en pruebas, puede ejecutar bucles de razonamiento y llamadas a herramientas sin depender de la nube.
- Análisis de documentos extensos: la ventana de 1M tokens permite procesar repositorios, expedientes o contratos largos en una sola pasada, aunque la cuantización de 3 bits introduce mayor deriva en documentos (88,9% de acierto en next token frente al 95,2% en respuestas propias).
- Soporte técnico y atención al cliente offline: se pueden mantener conversaciones multi-turno con contexto largo en sectores con requisitos de privacidad donde no se permite enviar datos a APIs externas.
- Prototipado de razonadores y evaluación de MoE en investigación: el modelo permite estudiar el efecto de la cuantización por experto en un MoE grande sin necesidad de GPU dedicada.
- Educación y demostraciones: ejecutar un modelo de 30B con capacidad de razonamiento y herramientas en un Mac de 24 GB facilita talleres y pruebas de concepto sin infraestructura cloud.
- Pipeline de resumen y extracción estructurada: la reducción de KL a 0,026 en respuestas propias sugiere calidad razonable para generar resúmenes y JSON estructurados, siempre con verificación posterior.

## Benchmarks y rendimiento

Los datos disponibles provienen de las pruebas del autor sobre quality y memoria, no de benchmarks estándar de terceros. Se muestra la comparación entre esta build y variantes del mismo tamaño cuando el autor las ofrece.

| Build | Tamano | Mismo next token, respuestas propias | Mismo next token, documentos | KL respuestas | KL documentos | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 3-bit (esta build) | 15,2 GB | 95,2% | 88,9% | 0,026 | 0,083 | 47/50 | 17,2 GB |
| Plain 3-bit, mismo tamano | 15,2 GB | 92,7% | 85,5% | 0,060 | 0,130 | 45/50 | 17,2 GB |
| oQ3.5e (masaomi346) | 15,2 GB | 94,7% | 88,7% | 0,032 | 0,084 | no disponible | no disponible |
| LayerFit 4-bit (referencia) | 18,9 GB | 96,7% | 92,2% | 0,012 | 0,040 | 46/50 | 20,8 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval completo, GSM8K a 8-shot, etc.) en la información proporcionada para este modelo.

## Requisitos de hardware

- Memoria unificada estimada: 15,2 GB de pesos; memoria pico reportada de 17,2 GB en las pruebas del autor, por lo que se recomienda un Mac con 24 GB de memoria unificada.
- El autor posiciona esta build en la fila "24 GB" de su tabla de mapeo Mac-build; con 24 GB también se ofrece una variante 2,5-bit (13,4 GB) para dejar más espacio a la ventana de contexto.
- No se documentan requisitos para GPU NVIDIA/AMD: es una build exclusivamente MLX para Apple Silicon.
- Opciones de despliegue: mlx-lm estándar (no es necesario `--trust-remote-code` para esta build; las variantes TCQ sí lo requieren).
- Existe una variante GGUF publicada por el mismo autor para llama.cpp, aunque no es este repositorio.
- Latencia y throughput no están publicados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Rendimiento comparado |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B LayerFit MLX 3-bit (este) | 30B (3B activos) | 1M | OpenMDW 1.1 | MLX, 15,2 GB | 95,2% next token propias (autor) |
| Nemotron-Labs-Cascade-3-30B-A3B LayerFit MLX 4-bit | 30B (3B activos) | 1M | OpenMDW 1.1 | MLX, 18,9 GB | 96,7% next token propias, KL 0,012 |
| Nemotron-Labs-Cascade-3-30B-A3B LayerFit MLX 6-bit | 30B (3B activos) | 1M | OpenMDW 1.1 | MLX, 26,2 GB | 97,8% next token propias, KL 0,006 |
| Nemotron-Labs-Cascade-3-30B-A3B oQ3.5e | 30B (3B activos) | 1M | no disponible | MLX, 15,2 GB | 94,7% next token propias, KL 0,032 |

Como alternativas del mismo tamaño y familia, las variantes de mayor precisión de la misma serie (4, 6 y 8 bits) ofrecen mayor fidelidad a costa de más memoria. No hay datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Cuantización agresiva: la build de 3 bits degrada la coincidencia de next token en documentos al 88,9% y eleva la KL a 0,083, por lo que tareas sensibles a la fidelidad textual prolongada pueden requerir la build de 4 o 6 bits.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a modelos de lenguaje; no se documenta evaluación específica para esta build.
- Idiomas soportados: no detallados por el autor; no se garantiza calidad multilingüe fuera de los idiomas usados en calibración (el texto de calibración menciona "varios idiomas" sin lista).
- Licencia: OpenMDW 1.1; hay que revisar sus términos para uso comercial antes de integrar en producción.
- Exclusiva para Apple Silicon: no se puede desplegar en servidores Linux con GPU sin recurrir a las variantes GGUF u otras builds publicadas aparte.
- El autor marca LayerFit como marca registrada de NetProjects y la build depende de código personalizado (custom_code) del repositorio de LayerFit.
- El contexto de 1M tokens solo será aprovechable si el hardware deja memoria libre más allá de los 17,2 GB de pico base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Calibration set oMLX (Apache-2.0): https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Variantes LayerFit MLX 8-bit, 6-bit, 4-bit, 2.5-bit, 2-bit y TCQ: enlazadas en la model card https://huggingface.co/netprojects
- Builds GGUF del mismo autor: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Build pública alternativa (masaomi346, oQ3.5e): https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
