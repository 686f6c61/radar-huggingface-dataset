# ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF es la distribucion en formato GGUF, con cuantizacion mixta de precision (GSQ-RCO), del modelo Swift-Qwen4-35B-A3B de UkisAI. Se trata de un derivado de Qwen4-35B-A3B (modelo MoE de Qwen) optimizado para razonamiento eficiente en tokens: segun la model card, reduce un 54,2 % los tokens de pensamiento en mediana (48,2 % en media) en Terminal-Bench 2.1 mientras mejora al modelo base en codigo, matematicas, seguimiento de instrucciones y tareas agenticas.

El modelo combina una arquitectura MoE con atencion hibrida y ha sido entrenado con destilacion on-policy contextual, adaptive entropy-sparing y destilacion on-policy desacoplada por modulos, orientada a la arquitectura MoE de atencion hibrida de Qwen4. El pipeline declarado es image-text-to-text, por lo que el modelo base soporta entrada multimodal (imagen y texto), aunque en esta ficha no se detallan las capacidades de vision mas alla de esa etiqueta.

La relevancia de esta publicacion radica en que ofrece pesos cuantizados listos para llama.cpp con licencia Apache 2.0 y un volumen de descargas elevado (194.686), lo que facilita el despliegue en hardware de consumo de un modelo MoE de gran tamano con razonamiento token-eficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida (hibrido attention MoE, segun la model card) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B, es decir, 35B totales y 3B activos |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion mixta de precision (GSQ-RCO, mixed-precision); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con atencion hibrida. Sobre el modelo base Qwen4-35B-A3B, UkisAI aplico un proceso de post-entrenamiento centrado en eficiencia de razonamiento: identificaron tokens de alta entropia asociados a sobrepensamiento patologico y los penalizaron sin recompensar directamente la longitud de razonamiento. El entrenamiento combina destilacion on-policy contextual (arXiv:2608.07935) y adaptive entropy-sparing (arXiv:2611.11901), tecnicas descritas en los papers citados en la model card.

Como innovacion adicional, se introduce destilacion on-policy desacoplada por modulos adaptada a la arquitectura MoE de atencion hibrida de Qwen4: en los bloques MoE/MLP enrutados se fuerza una reduccion agresiva de tokens y mejoras en matematicas y codigo, mientras que las capas de atencion se anclan con la KL del modelo base para preservar y mejorar la precision agentica de largo horizonte. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think), con menos tokens de pensamiento que el modelo base.
- Codigo: mejoras declaradas de +7,1 pp en LiveCodeBench y +1,2 pp en DeepSWE v1.1 frente al base.
- Matematicas: +1,3 pp en AIME 2026 frente al base.
- Tareas agenticas y de terminal: +7,0 pp en Terminal-Bench 2.1 frente al base.
- Seguimiento de instrucciones y razonamiento multi-paso (etiquetas agentic, multi-step reasoning en los tags).
- Entrada multimodal imagen-texto: el pipeline del Hub es image-text-to-text; el alcance concreto de vision no esta detallado en la informacion disponible.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue via llama.cpp.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada.

## Casos de uso

- Agentes de terminal y automatizacion de sistemas: el modelo esta entrenado especificamente para Terminal-Bench 2.1 y tareas agenticas de largo horizonte, con mejoras de +7,0 pp sobre el base, lo que lo hace adecuado para agentes que ejecutan comandos y manipulan entornos.
- Generacion de codigo en produccion: con +7,1 pp en LiveCodeBench y +1,2 pp en DeepSWE v1.1, puede integrarse en pipelines de revision y generacion de codigo donde el coste por token de pensamiento importa.
- Razonamiento matematico con presupuesto de tokens ajustado: la reduccion del 54,2 % en tokens de pensamiento en mediana permite resolver problemas tipo AIME 2026 con menor coste de inferencia que el modelo base.
- Despliegue local en hardware de consumo: al ser un MoE de 3B activos en GGUF, puede ejecutarse con llama.cpp en GPUs consumer, sirviendo como asistente local de codigo y razonamiento.
- Atencion al cliente y conversaciones multi-turno: la arquitectura MoE con atencion hibrida y el formato conversacional permiten gestionar dialogos, aunque la longitud de contexto no esta publicada y debe verificarse antes de produccion.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text habilita casos de extraccion y analisis de informacion visual combinada con texto, sujeto a validar el soporte real de vision en los pesos GGUF.

## Benchmarks y rendimiento

La model card compara Swift Qwen4-35B-A3B con Qwen4-35B-A3B base usando los mismos protocolos de evaluacion y medias de cinco semillas (0-4) para puntuaciones de un solo turno:

| Benchmark | Diferencia frente al base | Reduccion de tokens de pensamiento |
|---|---|---|
| Terminal-Bench 2.1 | ~+7,0 pp | 54,2 % en mediana; 48,2 % en media |
| LiveCodeBench | +7,1 pp | no disponible |
| AIME 2026 | +1,3 pp | no disponible |
| DeepSWE v1.1 | +1,2 pp | no disponible |

No se han publicado las puntuaciones absolutas de cada modelo en la informacion disponible, solo las diferencias.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo GGUF ocupa 123,6 GB en total, por lo que el peso de una cuantizacion concreta dependera del nivel elegido (no se listan los niveles).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: el modelo declara 3B parametros activos y formato GGUF para llama.cpp, lo que sugiere viabilidad en GPUs consumer, pero no se confirman modelos concretos.
- Opciones de despliegue: llama.cpp (tag explicito), endpoints compatibles (tag endpoints_compatible); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Formato |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos (nombre); 56,4B en metadatos | no disponible | +7,0 pp Terminal-Bench 2.1, +7,1 pp LiveCodeBench frente al base | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | referencia de comparacion | no disponible en la ficha | safetensors |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B activos | no disponible | cuantizacion GSQ-RCO del base, sin el post-entrenamiento Swift | no disponible en la ficha | GGUF |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como modelo de razonamiento con modo de pensamiento, conviene validar salidas en dominios criticos.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan publicados; no asumir cobertura multilingue sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe revisarse el LICENSE-APACHE-2.0 del repo y las condiciones del modelo base Qwen4-35B-A3B.
- Caveat de cuantizacion: los pesos GGUF son cuantizaciones de precision mixta; el rendimiento puede degradarse respecto al modelo en safetensors y los resultados de benchmarks publicados corresponden al modelo Swift sin cuantizar.
- Inconsistencia de parametros: el nombre indica 35B-A3B mientras los metadatos del Hub reportan 56,4B parametros totales; conviene verificar el conteo real antes de dimensionar hardware.
- Soporte de vision: el pipeline es image-text-to-text, pero no se detalla si las capacidades multimodales se conservan en la cuantizacion GGUF.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base en safetensors: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Web de UkisAI: https://ukisai.com
- Pagina de producto Swift: https://ukisai.com/products/swift
- Configuraciones de evaluacion: https://github.com/UkisAI/Benchmark_configs
- Paper de destilacion on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper de adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
