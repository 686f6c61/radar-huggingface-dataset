# reaperdoesntknow/Qwen3-1.7B-Thinking-Distil

## Resumen

Qwen3-1.7B-Thinking-Distil es un modelo de generacion de texto derivado de Qwen3-1.7B, publicado por el usuario reaperdoesntknow (Convergent Intelligence LLC, Research Division) bajo licencia Apache 2.0. Se trata de un ajuste fino supervisado (SFT) de dicho modelo base destinado a destilar los patrones de razonamiento extendido del profesor Qwen3-30B-A3B-Thinking, es decir, la variante que genera cadenas de razonamiento largas antes de emitir una respuesta.

El modelo conserva la arquitectura Qwen3ForCausalLM del estudiante, con unos 2.031 millones de parametros (1,7B efectivos), 28 capas, atencion con GQA (16 cabezas de consulta y 8 de clave-valor) y una longitud maxima de contexto de 40.960 tokens. El entrenamiento se realizo mediante SFT con TRL sobre el conjunto longwriter-6k, con una longitud maxima de secuencia de 4.096 tokens y en precision BF16 sobre NVIDIA H100.

Su relevancia radica en que ofrece capacidades de razonamiento deliberativo de tipo "thinking" en un modelo pequeno apto para entornos de borde y despliegue con recursos limitados, y es el modelo mas descargado de la coleccion DistilQwen del autor (2.774 descargas en el momento de la consulta). La model card no documenta resultados de benchmarks ni una lista explicita de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal con GQA) |
| Parametros totales | 2.031.739.904 (~2,03B; 1,7B efectivos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens (max position) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Detalles arquitectonicos adicionales declarados en la model card: hidden size de 2048, 28 capas, 16 cabezas de consulta y 8 de clave-valor, dimension intermedia de 6144, dimension de cabeza de 128, vocabulario de 151.936 tokens y activacion SiLU.

## Arquitectura y entrenamiento

El modelo es un transformer causal autoregresivo de la familia Qwen3. El proceso de destilacion se articula en dos niveles: primero, un estudiante Qwen3-1.7B (via el modelo base reaperdoesntknow/Disctil-Qwen3-1.7B) recibe ajuste fino supervisado para imitar las trazas de razonamiento extendido generadas por el profesor Qwen3-30B-A3B-Thinking. El conjunto de datos principal es longwriter-6k, complementado con los datasets 0xZee/dataset-CoT-Differential-Equations-636 y 0xZee/dataset-CoT-Linear-Algebra-667, que aportan cadenas de pensamiento de ecuaciones diferenciales y algebra lineal.

El metodo es SFT directo con TRL (SFTTrainer), en BF16, con secuencia maxima de 4.096 tokens y sobre NVIDIA H100. Segun la model card, se opto por SFT directo en lugar de destilacion a nivel de logits de forma deliberada: la senal relevante reside en la estructura de la generacion larga (como el profesor plantea, reconsidera y resuelve), no solo en las probabilidades finales por token. El autor remite a TopologicalQwen para la variante con pipeline completo de destilacion (descomposicion BV, deteccion de saltos y ordenacion curricular). La etiqueta "thinking" que aparece en los tags hace referencia al uso de etiquetas think para delimitar el razonamiento interno, heredadas del profesor.

## Capacidades

- Generacion de texto conversacional y de formato largo, con soporte de plantilla de chat (apply_chat_template).
- Razonamiento deliberativo extendido: tiende a razonar antes de responder, emitiendo trazas internas delimitadas por etiquetas think.
- Razonamiento matematico y cientifico: los datasets de entrenamiento incluyen cadenas de pensamiento de algebra lineal y ecuaciones diferenciales.
- Generacion de texto largo: el entrenamiento sobre longwriter-6k esta orientado a respuestas extensas y estructuradas.
- Uso compatible con text-generation-inference y endpoints (tags del Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; la model card solo menciona la herencia del razonamiento extendido del profesor.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Vision y audio: no soportados (modelo solo de texto).

## Casos de uso

- Razonamiento matematico asistido en entornos de borde: el modelo puede resolver problemas de algebra lineal y ecuaciones diferenciales generando cadenas de razonamiento paso a paso, gracias a su entrenamiento con datasets CoT especificos de esas areas y a sus ~1,7B parametros efectivos, que permiten ejecucion en GPU de consumo.
- Generacion de contenido largo y estructurado: gracias al entrenamiento sobre longwriter-6k y al aviso de la model card sobre darle margen (1024-2048 tokens de generacion), es adecuado para redactar informes, guiones o documentacion extensa.
- Tutor o explicador tecnico: su tendencia a razonar antes de responder lo hace util para desglosar conceptos complejos en pasos, con temperatura recomendada de 0,6-0,8 y penalizacion de repeticion de 1,1-1,2.
- Prototipado rapido de asistentes conversacionales: con la plantilla de chat y su compatibilidad con transformers y text-generation-inference, puede desplegarse en endpoints para pruebas de concepto de bajo coste.
- Analisis de problemas con incertidumbre: la model card destaca que la destilacion del pensamiento captura la re-evaluacion y el retroceso ante incertidumbre, util en tareas de diagnostico o analisis de causa raiz.
- Evaluacion academica de tecnicas de destilacion: al ser el punto de partida de la coleccion DistilQwen y estar documentado su linaje (profesor 30B-A3B-Thinking, SFT directo, pipeline posterior hacia Disctil y TopologicalQwen), sirve como referencia comparativa en investigacion sobre destilacion de razonamiento.
- Despliegue en hardware limitado: su tamano de ~2B y formato safetensors permiten ejecutarlo en tarjetas de consumo para tareas de generacion offline o en dispositivos de borde, segun el objetivo declarado en los tags ("edge").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en BF16 (~4 GB de pesos) se requieren aproximadamente 5-6 GB de VRAM contando cache KV para contextos moderados; con cuantizacion de 4 bits (no documentada por el autor, pero factible con herramientas estandar sobre safetensors) podria bajar a ~2-3 GB. No hay cifras oficiales en la model card.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA H100; para inferencia, cualquier GPU con al menos 6-8 GB de VRAM es suficiente en BF16.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060/4060 (8-12 GB), RTX 4070/4080 o RTX 4090 (16-24 GB), con holgura creciente. En GPU de 8 GB conviene usar cuantizacion.
- Opciones de despliegue: transformers (metodo mostrado en la model card), text-generation-inference (tag oficial) y endpoints compatibles del Hub. Para llama.cpp u Ollama seria necesaria una conversion a GGUF no publicada en la informacion disponible; vLLM no se menciona explicitamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card recomienda max_new_tokens de 1024-2048 y temperatura 0,6-0,8 con repetition_penalty 1,1-1,2 para razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Thinking-Distil (este) | ~2,03B (1,7B efectivos) | 40.960 tokens | SFT sobre longwriter-6k para razonamiento extendido | Apache 2.0 | Hub: reaperdoesntknow/Qwen3-1.7B-Thinking-Distil |
| TopologicalQwen | ~1,7B | no disponible | Pipeline completo TKD (descomposicion BV + formato DualMind) | Apache 2.0 (misma coleccion) | Hub: reaperdoesntknow/TopologicalQwen |
| Qwen3-1.7B-Coder-Distilled-SFT | ~1,7B | no disponible | Destilacion del profesor Coder; descomposicion jerarquica | Apache 2.0 (misma coleccion) | Hub: reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT |
| Qwen3-30B-A3B-Thinking (profesor) | ~30B totales (MoE A3B) | no disponible | Modelo profesor de razonamiento extendido | no disponible en la informacion | Referenciado en la model card |

Los tres primeros pertenecen a la coleccion DistilQwen del mismo autor y comparten base Qwen3-1.7B; las diferencias residen en el profesor destilado y en la metodologia (SFT directo frente a pipeline TKD). No hay datos de benchmarks comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de bucles de razonamiento: la propia model card recomienda repetition_penalty de 1,1-1,2 para evitar que el modelo quede atrapado en razonamiento repetitivo durante generaciones largas.
- Sesgos conocidos: no se documenta ningun analisis de sesgos ni de seguridad en la model card; al derivar de Qwen3 y de datasets comunitarios (longwriter-6k y datasets de 0xZee), hereda los sesgos de esas fuentes.
- Alucinacion: no hay evaluacion publicada de fidelidad ni de tasas de alucinacion; el razonamiento extendido puede aumentar la aparente confianza en respuestas incorrectas.
- Idioma: no se declara soporte multilingue; el comportamiento en castellano no esta verificado. Los datasets de entrenamiento son en ingles.
- Contexto efectivo en generacion: aunque el max position es de 40.960 tokens, el entrenamiento se hizo con secuencia maxima de 4.096, por lo que el rendimiento con contextos muy largos no esta garantizado.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene revisar las condiciones del dataset longwriter-6k y de los datasets derivados de 0xZee antes de usos productivos.
- Madurez del proyecto: el modelo lo publica un autor individual/entidad pequena (Convergent Intelligence LLC), con 1 like y sin un paper asociado que respalde las afirmaciones metodologicas de la model card; se recomienda validacion propia antes de produccion.
- Cuantizacion: no hay versiones GGUF/AWQ/GPTQ oficiales publicadas en la informacion disponible; cualquier cuantizacion seria auto-convertida por el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Modelo base: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- DiStil-Qwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- DistilQwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Dataset longwriter-6k: https://huggingface.co/datasets/longwriter-6k
- Dataset CoT de ecuaciones diferenciales: https://huggingface.co/datasets/0xZee/dataset-CoT-Differential-Equations-636
- Dataset CoT de algebra lineal: https://huggingface.co/datasets/0xZee/dataset-CoT-Linear-Algebra-667
