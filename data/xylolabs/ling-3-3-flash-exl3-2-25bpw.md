# Xylolabs/Ling-3.3-flash-EXL3-2.25bpw

## Resumen

Ling-3.3-flash-EXL3-2.25bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo inclusionAI/Ling-3.3-flash, publicada por Xylolabs. El modelo base es un Mixture-of-Experts nativo multimodal de 560B parámetros totales y 25B activos por token, con ventana de contexto de 1M tokens y soporte de texto, imagen y vídeo. Esta versión concreta es solo de texto y reduce el peso a aproximadamente 2,25 bits por parámetro (bpw), ocupando 168,4 GB en disco frente a los 194,4 GB de un IQ2_M GGUF o los 341,8 GB de una cuantización NVFP4.

La relevancia de esta publicación radica en que mantiene una divergencia KL inferior a la de cuantizaciones GGUF de tamaño comparable: 0,1423 en chat frente a 0,2112 del IQ2_M, y un 88,3 % de coincidencia top-1 con el modelo original. Está pensada para servirse con TabbyAPI y ExLlamaV3, e incluye instrucciones de instalación con una rama específica de ExLlamaV3 necesaria para cargar el modelo.

El modelo resuelve tareas de razonamiento, automatización de flujos multi-paso y comprensión de documentos profesionales en inglés y chino. Su licencia MIT, heredada del modelo original, facilita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido (bailing_hybrid), multimodal en el modelo base; esta cuantización es solo texto |
| Parámetros totales | 84.197.490.368 (metadatos del Hub); 560B según la model card del modelo base |
| Parámetros activos | 25B (modelo base) |
| Longitud de contexto | 1M tokens en el modelo base; 32.768 tokens configurados en el ejemplo de despliegue |
| Tipos de cuantización | EXL3 a 2,25 bpw (2 bits) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | Safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Ling-3.3-flash es un Mixture-of-Experts multimodal nativo con 560B parámetros totales y 25B activos por token, capaz de procesar texto, imagen y vídeo en una ventana de 1M tokens. La etiqueta de arquitectura del Hub indica "bailing_hybrid", lo que sugiere una arquitectura híbrida, aunque no se detalla en la información disponible la composición exacta de capas (atención completa frente a mecanismos lineales o recurrentes). Esta cuantización EXL3 conserva únicamente la parte de texto.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del modelo base menciona mejoras sustanciales respecto a Ling-3.2-flash en razonamiento científico (Terminal-Bench-Science 0.1 pasa de 19,1 % a 39,0 %; HLE Diamond de 18,5 a 37,1), automatización de flujos (AutomationBench-AA de 64,4 a 78,7) y fiabilidad factual (la tasa de alucinación en AA-Omniscience baja del 34,7 % al 20,8 %), lo que indica un entrenamiento orientado a razonamiento y agentes.

La cuantización EXL3 emplea el motor ExLlamaV3 con pesos de 2,25 bpw. Xylolabs mantiene una rama propia de ExLlamaV3 (rama "ling-3.3") porque la versión 1.7.6 no puede cargar este modelo.

## Capacidades

- Generación de texto, razonamiento y resolución de problemas complejos en inglés y chino.
- Modo de razonamiento ("thinking") activable o desactivable mediante `chat_template_kwargs` con `enable_thinking: false`.
- Automatización de flujos de trabajo multi-paso (puntuación de 78,7 en AutomationBench-AA).
- Comprensión de documentos profesionales (38,0 % de tareas cumplidas en GDP.pdf).
- Capacidades de razonamiento científico y terminal (Terminal-Bench-Science 0.1: 39,0 %).
- Conversación multi-turno con contexto largo (hasta 32.768 tokens en la configuración de ejemplo; 1M en el modelo base).
- Capacidades multimodales (imagen y vídeo) en el modelo base; no disponibles en esta cuantización solo texto.
- No se confirma en la información disponible el soporte de tool calling o function calling en esta cuantización.

## Casos de uso

- Automatización de flujos multi-paso: el modelo puntúa 78,7 en AutomationBench-AA, lo que lo hace adecuado para orquestar tareas encadenadas como extracción de datos, validación y generación de informes en pipelines internos.
- Comprensión de documentos profesionales: con un 38,0 % de cumplimiento completo en GDP.pdf, puede emplearse para analizar contratos, informes financieros o documentación técnica en inglés y chino, resumiendo y respondiendo preguntas sobre el contenido.
- Razonamiento científico asistido: su puntuación de 39,0 % en Terminal-Bench-Science 0.1 lo hace útil como asistente en entornos de investigación que requieren ejecutar comandos y razonar sobre resultados.
- Atención al cliente multi-turno: la ventana de 32.768 tokens configurada en el despliegue de ejemplo permite gestionar conversaciones largas con historial extenso, aunque el modelo solo cubre inglés y chino.
- Generación de código en entornos de terminal: su rendimiento en tareas de terminal permite integrarlo en agentes de codificación que ejecutan comandos y verifican resultados, siempre que el despliegue use TabbyAPI con la rama de ExLlamaV3 indicada.
- Despliegue en infraestructura con memoria limitada: al ocupar 168,4 GB frente a los 194,4 GB de IQ2_M, permite servir un modelo de 560B en dos GPU H200 (175 GB totales) con 22,5 tokens por segundo a 32.768 tokens de contexto.
- Evaluación de cuantizaciones: investigadores que comparan EXL3 con GGUF o MLX pueden usar esta versión como referencia de calidad a 2,25 bpw (KL de 0,1423 en chat, top-1 del 88,3 %).

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL respecto al modelo original y coincidencia top-1 en chat):

| Cuantización | Tamaño | KL chat | KL WikiText-2 | KL held-out | KL 32K | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 | 341,8 GB | 0,0638 | 0,0337 | 0,0255 | 0,0286 | 92,7 % |
| Q4_K_M | 336,9 GB | 0,0564 | 0,0278 | 0,0248 | 0,0238 | 93,1 % |
| MLX 4-bit | 325,7 GB | 0,0568 | 0,0321 | 0,0261 | 0,0282 | 93,0 % |
| Q3_K_M | 277,7 GB | 0,0950 | 0,0670 | 0,0460 | 0,0608 | 90,8 % |
| MLX 3-bit | 257,2 GB | 0,0974 | 0,0926 | 0,0614 | 0,0837 | 90,1 % |
| IQ3_M | 255,2 GB | 0,1247 | 0,0903 | 0,0639 | 0,0991 | 89,5 % |
| EXL3 3.0 bpw | 225,3 GB | 0,0797 | 0,0634 | 0,0432 | 0,0570 | 91,1 % |
| IQ2_M | 194,4 GB | 0,2112 | 0,2223 | 0,1361 | 0,1899 | 85,7 % |
| V3sr IQ2_XS-Q6p | 173,5 GB | 0,3140 | 0,3745 | 0,2372 | 0,6223 | 81,8 % |
| IQ2_S | 171,0 GB | 0,2637 | 0,3267 | 0,1743 | 0,2592 | 84,1 % |
| EXL3 2.25 bpw | 168,4 GB | 0,1423 | 0,1639 | 0,0979 | 0,1452 | 88,3 % |
| IQ1_M | 139,1 GB | 0,4246 | 0,6822 | 0,3596 | 0,5224 | 78,8 % |

Los datos de chat se promedian sobre 39 ventanas (40 en MLX y EXL3 3.0 bpw). La metodología y los textos están en BENCHMARKS.md.

Para el modelo base, la model card del autor original indica: Artificial Analysis Intelligence Index v5.1.1 de 41 (frente a 30 de Ling-3.2-flash), HLE Diamond 37,1 (frente a 18,5), Terminal-Bench-Science 0.1 del 39,0 % (frente al 19,1 %), AutomationBench-AA 78,7 (frente a 64,4), GDP.pdf 38,0 % de tareas cumplidas (frente a 24,8 %), y en AA-Omniscience una tasa de alucinación del 20,8 % con precisión del 34,0 % (frente a 34,7 % y 31,8 %).

## Requisitos de hardware

- VRAM estimada: más de 175 GB en total para cargar el modelo con 32.768 tokens de contexto; el repositorio ocupa 168,6 GB en disco.
- GPU recomendadas: dos NVIDIA H200 (175 GB combinados) según la model card, con 22,5 tokens por segundo a 32.768 tokens de contexto.
- GPU de consumo: no cabe en ninguna GPU de consumo (las más grandes disponibles comercialmente tienen 24 GB o, en el caso de soluciones de escritorio profesionales, 48-96 GB).
- Opciones de despliegue: TabbyAPI con ExLlamaV3 (rama específica de Xylolabs, commit 4e7b1ed980c1a2ec9974c95ae39b1fec0a804a54; TabbyAPI en commit e3fead4f08b309e40693da7ecf071ce48c17bbd4). Requiere Python 3.10 a 3.14 y git.
- Latencia y throughput: 22,5 tokens por segundo en dos H200 con contexto de 32.768 tokens.
- La versión 1.7.6 de ExLlamaV3 no puede cargar este modelo; es obligatoria la rama mencionada.
- Para desactivar el razonamiento: enviar `"chat_template_kwargs": {"enable_thinking": false}`.

## Comparativa con modelos similares

| Cuantización | Tamaño | KL chat | Top-1 | Formato | Licencia |
|---|---:|---:|---:|---|---|
| EXL3 2.25 bpw (esta) | 168,4 GB | 0,1423 | 88,3 % | EXL3 (ExLlamaV3) | MIT |
| IQ2_M | 194,4 GB | 0,2112 | 85,7 % | GGUF | MIT |
| IQ2_S | 171,0 GB | 0,2637 | 84,1 % | GGUF | MIT |
| IQ1_M | 139,1 GB | 0,4246 | 78,8 % | GGUF | MIT |
| EXL3 3.0 bpw | 225,3 GB | 0,0797 | 91,1 % | EXL3 | MIT |
| V3sr IQ2_XS-Q6p | 173,5 GB | 0,3140 | 81,8 % | GGUF (chonk.cpp) | no disponible |

Frente a alternativas del mismo rango de tamaño (IQ2_M, IQ2_S, IQ2_XS-Q6p), esta cuantización obtiene menor divergencia KL en las cuatro métricas y mayor coincidencia top-1. Frente a EXL3 3.0 bpw pierde calidad a cambio de 57 GB menos de tamaño. Todas las cuantizaciones comparadas derivan del mismo modelo base inclusAI/Ling-3.3-flash, por lo que la comparación es estrictamente de calidad de cuantización, no de capacidades del modelo.

No se dispone de comparación con modelos alternativos de otros autores del mismo tamaño y arquitectura.

## Limitaciones y advertencias

- El modelo base es multimodal, pero esta cuantización es solo texto; no procesa imágenes ni vídeo.
- Solo soporta inglés y chino; no hay soporte documentado de español ni de otros idiomas.
- La cuantización a 2,25 bpw introduce degradación medible: KL de 0,1423 en chat, 0,1639 en WikiText-2 y 0,1452 a 32K tokens, con un 11,7 % de discrepancias top-1 respecto al modelo original.
- La tasa de alucinación del modelo base en AA-Omniscience es del 20,8 %, cifra que debe tenerse en cuenta en aplicaciones de recuperación de hechos.
- Los sesgos del modelo base no están documentados en la información disponible.
- Requiere la rama específica de ExLlamaV3 de Xylolabs; la versión estándar 1.7.6 falla al cargar el modelo, lo que introduce un riesgo de mantenimiento y compatibilidad.
- El despliegue exige más de 175 GB de VRAM, lo que limita el uso a infraestructura de centro de datos con múltiples GPU H200 o superiores.
- La licencia MIT permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio para condiciones adicionales de atribución.
- La configuración de ejemplo limita el contexto a 32.768 tokens; usar la ventana completa de 1M del modelo base requeriría ajustar el despliegue y probablemente mucha más memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.3-flash-EXL3-2.25bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Página de la organización inclusionAI: https://huggingface.co/inclusionAI
- ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Rama de ExLlamaV3 de Xylolabs: https://github.com/XylolabsInc/exllamav3/tree/ling-3.3
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Cuantización GGUF de referencia V3sr: https://huggingface.co/V3sr/Ling-3.3-flash-chonk-GGUF
- Metodología de benchmarks: BENCHMARKS.md (en el repositorio del modelo)
- Licencia y avisos: NOTICE (en el repositorio del modelo)
