# Xylolabs/Arete-27B-MLX-8bit

## Resumen

Arete-27B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo NousResearch/Arete-27B, publicada por Xylolabs. El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5` en el repositorio) y cuenta con 26.895.993.856 parametros reales segun los pesos en safetensors, lo que lo situa en la categoria de modelos densos de ~27B. Su proposito es ofrecer una version de alta fidelidad numerica que pueda ejecutarse en equipos Mac con memoria unificada, sin depender de GPUs dedicadas.

La relevancia de esta publicacion radica en su enfoque de calibracion y evaluacion: el autor documenta la divergencia KL media y la tasa de acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, con valores de 0.001099 y 98.30 % respectivamente para la variante de 8 bits. Estos datos permiten estimar la perdida de calidad respecto al modelo original antes de desplegarlo.

Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y la libreria MLX, y esta pensado para generacion de texto y conversacion. La informacion publicada no detalla la composicion del dataset de entrenamiento ni los idiomas soportados por el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 26.895.993.856 (~26.9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 8 bits afina (grupo g=64, normas/escalas/sesgos en BF16); existe variante 4 bits OBS del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base es NousResearch/Arete-27B, identificado en el repositorio con la arquitectura Qwen3.5. Se trata de un transformer denso de aproximadamente 26.9 mil millones de parametros. La model card de esta cuantizacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original; esos datos corresponderian a la ficha del modelo base, no incluida en la informacion disponible.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: se aplica cuantizacion afina de 8 bits con tamanos de grupo de 64 y se mantienen normas, escalas y sesgos en BF16 para preservar la precision. El autor reporta ademas una calibracion OBS basada en Hessiano para la variante de 4 bits. La evaluacion se realiza calculando la divergencia KL media y el acuerdo top-1 frente a la referencia BF16, lo que constituye una metodologia de validacion cuantitativa poco habitual en cuantizaciones comunitarias.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y respuesta a instrucciones heredados del modelo base NousResearch/Arete-27B; el alcance exacto no esta documentado en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion nativa en Apple Silicon mediante MLX, con soporte de contexto de hasta 32K segun la tabla de hardware.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto en equipos con 48 GB o mas de memoria unificada, sin enviar datos a servicios externos.
- Prototipado y desarrollo en portatiles Apple: permite probar flujos de generacion de texto en un MacBook Pro con 48 GB antes de escalar a infraestructura GPU, gracias a la fidelidad del 8 bits (98.30 % de acuerdo top-1 en WikiText-2).
- Generacion de documentacion tecnica y resumenes de documentos largos: el contexto de 32K admite articulos, informes o transcripciones extensas en una sola pasada.
- Investigacion sobre cuantizacion: la publicacion incluye metricas de divergencia KL y acuerdo top-1, lo que la convierte en una referencia util para comparar tecnicas de cuantizacion (8 bits afina frente a 4 bits OBS) sobre un mismo modelo base.
- Despliegue en estaciones de trabajo Mac Studio para equipos pequenos: con 64 o 128 GB de memoria unificada se puede servir el modelo de forma local para tareas internas de redaccion y analisis.
- Evaluacion comparativa de modelos Qwen3.5: al ser una cuantizacion fiel del modelo base, sirve para medir el comportamiento real de la familia Qwen3.5 en hardware Apple sin necesidad de GPUs NVIDIA.
- Fine-tuning o experimentacion posterior: al estar bajo Apache 2.0 y en safetensors, los pesos pueden adaptarse en flujos compatibles con MLX, aunque el autor no documenta recetas de entrenamiento.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no resultados de tareas estandar (MMLU, HumanEval, GSM8K).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 28.58 GB | 0.001099 | 98.30 % | 0.001382 | 98.72 % |
| Xylolabs MLX 4-bit (OBS) | 15.49 GB | 0.019636 | 93.39 % | 0.034444 | 93.48 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 28.6 GB y la variante de 8 bits pesa 28.58 GB, por lo que se necesita al menos 48 GB de memoria unificada para ejecutarlo con contexto de 32K.
- Equipos compatibles segun la model card: MacBook Pro o Mac mini con 48 GB, MacBook Pro o Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB; en todos los casos el contexto indicado es de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato MLX esta orientado a Apple Silicon y la model card no documenta despliegue en GPUs NVIDIA.
- Cabe en GPU de consumo: no aplica al formato MLX; en Apple Silicon requiere configuraciones de 48 GB o superiores.
- Opciones de despliegue: `mlx_lm.generate` (comando documentado en la model card); otras herramientas como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Fidelidad reportada |
|---|---|---|---|---|---|
| Arete-27B-MLX-8bit (este) | ~26.9B | 32K | MLX, Apple Silicon | Apache 2.0 | KL 0.001099; top-1 98.30 % (WikiText-2) |
| Arete-27B-MLX-4bit (mismo autor) | ~26.9B | 32K | MLX, Apple Silicon | Apache 2.0 | KL 0.019636; top-1 93.39 % (WikiText-2) |
| NousResearch/Arete-27B (modelo base) | ~26.9B | No disponible | BF16, GPU | No disponible en esta ficha | Referencia de comparacion |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible de fidelidad: 98.30 % de acuerdo top-1 en WikiText-2 y 98.72 % en prosa reservada, con divergencia KL no nula; en tareas sensibles a la precision puede haber degradacion adicional no medida.
- No hay resultados de benchmarks de tareas (razonamiento, codigo, matematicas) que permitan validar el rendimiento real mas alla de la fidelidad de cuantizacion.
- El repositorio no declara idiomas soportados; el comportamiento multilingue del modelo base no esta verificado en esta ficha.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas de mitigacion en la model card.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base NousResearch/Arete-27B antes de un despliegue en produccion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a GPUs NVIDIA sin conversion.
- El modelo tiene pocas descargas (79) y un solo like en el momento de la consulta, por lo que la validacion comunitaria es escasa.
- No se documentan recetas de fine-tuning ni garantias de soporte por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-MLX-8bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Variante 4 bits del mismo autor: https://huggingface.co/Xylolabs/Arete-27B-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Arete-27B-MLX-8bit/blob/main/BENCHMARKS.md
