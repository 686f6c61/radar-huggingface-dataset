# RepublicOfModders/DeepSeek-V4-Pro-DSpark

## Resumen

DeepSeek-V4-Pro-DSpark es una variante del checkpoint DeepSeek-V4-Pro publicada por el usuario RepublicOfModders en Hugging Face. No se trata de un modelo nuevo: segun la propia model card, es el mismo checkpoint con un modulo adicional de decodificacion especulativa acoplado (DSpark), orientado a acelerar la inferencia. El modelo base pertenece a la serie DeepSeek-V4 de DeepSeek AI, una familia de modelos de lenguaje Mixture-of-Experts (MoE) con soporte de contexto de un millon de tokens.

El modelo base DeepSeek-V4-Pro tiene 1,6 billones de parametros totales con 49.000 millones activos por token, y se presenta como la version mas capaz de la serie, con un modo de razonamiento maximo denominado DeepSeek-V4-Pro-Max. La arquitectura incorpora atencion hibrida (Compressed Sparse Attention y Heavily Compressed Attention), conexiones residuales mejoradas (Manifold-Constrained Hyper-Connections) y entrenamiento con el optimizador Muon sobre mas de 32 billones de tokens.

Su relevancia radica en la combinacion de contexto ultralargo (1M tokens) con una reduccion declarada del 27 % de FLOPs por token y del 10 % de cache KV frente a DeepSeek-V3.2 en ese regimen, ademas de una licencia MIT y pesos en precision mixta FP4/FP8. El repositorio ocupa 892,8 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion hibrida CSA + HCA y conexiones mHC |
| Parametros totales | 1,6 T (modelo base DeepSeek-V4-Pro) |
| Parametros activos | 49 B (modelo base DeepSeek-V4-Pro) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | FP4 + FP8 mixto (expertos MoE en FP4, resto en FP8); tags del repo: 8-bit, fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 1,6 T de parametros totales y 49 B activos. La innovacion principal es la atencion hibrida, que combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA) para reducir el coste del contexto largo: en regimen de 1M tokens, DeepSeek-V4-Pro requiere solo el 27 % de los FLOPs de inferencia por token y el 10 % de la cache KV respecto a DeepSeek-V3.2. Se anaden Manifold-Constrained Hyper-Connections (mHC) para mejorar la estabilidad de la propagacion de senal entre capas sin perder expresividad, y se entrena con el optimizador Muon para una convergencia mas rapida y estable.

El preentrenamiento usa mas de 32 billones de tokens diversos y de alta calidad. El postentrenamiento sigue un paradigma en dos etapas: primero se cultivan expertos independientes por dominio mediante SFT y RL con GRPO, y despues se consolida un unico modelo mediante destilacion on-policy. La variante DSpark anade un modulo de decodificacion especulativa sobre el mismo checkpoint; la model card remite al repositorio DeepSpec para los detalles y a la carpeta `inference` para un ejemplo minimo de uso.

## Capacidades

- Generacion de texto y razonamiento avanzado, con un modo de esfuerzo maximo (DeepSeek-V4-Pro-Max) que incrementa la profundidad de razonamiento.
- Rendimiento de primer nivel en benchmarks de codigo, segun la model card.
- Razonamiento y tareas agenticas, con capacidad declarada de acercarse a modelos cerrados lideres.
- Procesamiento de contexto de hasta un millon de tokens, disenado para eficiencia en long-context.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.
- Aceleracion por decodificacion especulativa mediante el modulo DSpark acoplado.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto y atencion hibrida eficiente, el modelo puede ingerir bases de codigo extensas o monorepos y responder preguntas transversales sin fragmentar el contexto en trozos.
- Generacion y revision de codigo en produccion: la model card lo situa en rendimiento de primer nivel en benchmarks de codigo, lo que lo hace adecuado para tareas de autocompletado, refactorizacion y revision asistida en pipelines de desarrollo.
- Agentes autonomos multi-paso: su rendimiento declarado en tareas agenticas permite encadenar razonamiento, planificacion y ejecucion de acciones en flujos de trabajo complejos.
- Analisis de documentos legales o financieros de gran extension: el contexto de 1M tokens permite procesar contratos, expedientes o informes anuales completos en una sola pasada, reduciendo perdida de informacion por truncado.
- Razonamiento cientifico y matematico con presupuesto de pensamiento ampliado: el modo Pro-Max y el mayor presupuesto de razonamiento del modo Flash-Max estan orientados a tareas que requieren cadenas de razonamiento largas.
- Servicio de chat a gran escala con coste de cache reducido: la reduccion del 10 % de cache KV en contexto largo abarata el despliegue de conversaciones con historial extenso frente a generaciones anteriores.
- Aceleracion de inferencia en produccion: el modulo DSpark de decodificacion especulativa puede reducir la latencia de generacion en despliegues de alta concurrencia.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion del modelo base (DeepSeek-V4-Base) parcialmente truncada en la informacion disponible. Los unicos datos completos son de AGIEval (EM, 0-shot):

| Benchmark (metrica) | Shots | DeepSeek-V3.2-Base | DeepSeek-V4-Flash-Base | DeepSeek-V4-Pro-Base |
|---|---|---|---|---|
| Parametros activos | - | 37 B | 13 B | 49 B |
| Parametros totales | - | 671 B | 284 B | 1,6 T |
| AGIEval (EM) | 0-shot | 80,1 | 82,6 | 83,1 |

El resto de filas de la tabla (MMLU y siguientes) aparece truncado en la informacion proporcionada, por lo que no se reproducen. No hay resultados de benchmarks especificos para la variante DSpark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repositorio ocupa 892,8 GB en precision mixta FP4/FP8 y el recuento de parametros no esta verificado, por lo que no se infiere un requisito concreto.
- GPU recomendadas: no disponible en la informacion proporcionada; por el orden de magnitud del checkpoint (1,6 T de parametros en FP4/FP8), el despliegue requerira nodos multi-GPU de centro de datos (clase H100/H200 o superior), aunque esto es una estimacion general y no un dato publicado.
- Cabe en GPU de consumo: no, por el tamano del checkpoint.
- Opciones de despliegue: transformers (libreria declarada en el repo); la model card menciona un ejemplo minimo en la carpeta `inference` y el modulo DeepSpec para decodificacion especulativa. No se confirman vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible; la decodificacion especulativa de DSpark esta orientada a reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Precision | Licencia |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-DSpark | 1,6 T (base) | 49 B (base) | 1M | FP4 + FP8 mixto | MIT |
| DeepSeek-V4-Pro | 1,6 T | 49 B | 1M | FP4 + FP8 mixto | MIT |
| DeepSeek-V4-Flash | 284 B | 13 B | 1M | FP4 + FP8 mixto | MIT |
| DeepSeek-V3.2-Base | 671 B | 37 B | no disponible | FP8 mixto | MIT |

La variante DSpark se diferencia de DeepSeek-V4-Pro unicamente por el modulo de decodificacion especulativa; el checkpoint es el mismo. Frente a DeepSeek-V4-Flash, el modelo Pro es aproximadamente 5,6 veces mayor en parametros totales y 3,8 veces en activos, a cambio de mayor capacidad en conocimiento y tareas agenticas complejas segun la model card. Frente a DeepSeek-V3.2, la serie V4 reduce drasticamente el coste de atencion en contexto de 1M tokens.

## Limitaciones y advertencias

- Es un repositorio de terceros (RepublicOfModders) que replica un checkpoint de DeepSeek AI con un modulo adicional; conviene verificar la integridad de los pesos antes de usarlo en produccion.
- El recuento de parametros del repo no esta verificado y el tamano del repositorio (892,8 GB) no permite inferir directamente el requisito de VRAM.
- Riesgo de alucinacion: no se documenta en la informacion disponible; como modelo generativo de gran escala, es un riesgo inherente que debe mitigarse con verificacion externa.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- La informacion de benchmarks esta truncada, por lo que no se puede evaluar el rendimiento completo del modelo base ni de la variante DSpark.
- El modulo de decodificacion especulativa puede introducir requisitos adicionales de memoria y compatibilidad con el motor de inferencia; la model card remite a DeepSpec para detalles.
- Uso comercial: la licencia MIT lo permite, pero la ausencia de documentacion sobre sesgos y limitaciones exige evaluacion propia antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RepublicOfModders/DeepSeek-V4-Pro-DSpark
- Informe tecnico (arXiv): https://arxiv.org/abs/2606.19348
- Repositorio DeepSpec: https://github.com/deepseek-ai/DeepSpec
- DeepSeek-V4-Pro en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro
- DeepSeek-V4-Flash en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- DeepSeek-V4-Pro-Base en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-Base
- DeepSeek-V4-Flash-Base en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Chat de DeepSeek: https://chat.deepseek.com/
- Web de DeepSeek: https://www.deepseek.com/
