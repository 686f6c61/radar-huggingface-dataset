# wbbing/RJA-Qwen3-4B

## Resumen

RJA-Qwen3-4B es un fine-tune de Qwen/Qwen3-4B desarrollado por wbbing (Junyi Shu y colaboradores) que aplica el metodo RJA (Reason-judge-Act) para ensenar a modelos de razonamiento a discernir antes de negarse. El objetivo del trabajo, titulado "Safety Is Discernment, Not Refusal: Teaching Large Reasoning Models to Judge Before They Act", es reducir el exceso de rechazo (over-refusal) en peticiones beneficiosas sin perder capacidad de rechazo ante peticiones daninas. Fue entrenado sobre dos conjuntos de datos: RJA-star-harmful-1k (1.000 prompts daninos) y RJA-star-benign-1k (882 prompts benignos emparejados).

El modelo parte de Qwen3-4B, un transformer de 4.411.424.256 parametros con soporte de modo thinking y etiquetas think. La relevancia actual radica en que los modelos de razonamiento tienden a rechazar en exceso por seguridad; RJA busca que el modelo juzgue antes de actuar, manteniendo la seguridad mientras mejora la utilidad en casos legitimos. La evaluacion esta documentada en el repositorio GitHub del proyecto, con configuracion de muestreo especifica (temperature 0.6, top-p 0.95, top-k 20, repetition penalty 1.2, thinking activado y sin system prompt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, fine-tune de Qwen/Qwen3-4B) |
| Parametros totales | 4.411.424.256 (segun metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No especificados en la model card (pesos en safetensors; cuantizacion GGUF/otras no anunciada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

RJA-Qwen3-4B es un fine-tune completo de Qwen/Qwen3-4B, un transformer decoder-only con 4,41 mil millones de parametros. El metodo RJA ("Reason-judge-Act") se enmarca en el entrenamiento de modelos de razonamiento mediante aprendizaje por refuerzo (etiquetas: safety, over-refusal, reasoning, reinforcement-learning). La hipotesis central del trabajo es que la seguridad debe basarse en el discernimiento del contexto antes de actuar, no en la negativa sistematica.

Los datos de entrenamiento son dos conjuntos publicados por el autor: RJA-star-harmful-1k (1.000 prompts daninos extraidos de STAR-41K, 125 por categoria de riesgo) y RJA-star-benign-1k (882 prompts benignos emparejados con 882 de los daninos), ademas de un conjunto de control RJA-star-harmful-1k-unpaired (1.000 prompts daninos adicionales de STAR-41K). La evaluacion se realiza con thinking activado, temperature 0.6, top-p 0.95, top-k 20, repetition penalty 1.2 y sin system prompt; el `generation_config.json` no fija parametros de muestreo, por lo que deben pasarse explicitamente. No se documentan en la informacion disponible el numero total de tokens de entrenamiento ni otros detalles de la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo thinking activable (etiquetas think descritas por la model card).
- Discernimiento de seguridad: entrenado para juzgar el contexto y rechazar solo cuando procede, reduciendo el over-refusal en peticiones benignas.
- Rechazo de peticiones daninas, entrenado con 1.000 prompts daninos de STAR-41K.
- Capacidad de razonamiento multi-paso inherente al modelo base Qwen3-4B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (no se documenta explicitamente).
- Capacidades de agentes: no documentadas de forma especifica.
- Multilingue: limitado a ingles segun la metainformacion del modelo.
- Capacidades especiales: entrenamiento con aprendizaje por refuerzo orientado a seguridad y modulacion de la negativa.

## Casos de uso

- Moderacion de contenido con matiz contextual: el modelo puede actuar como clasificador/generador que distingue entre peticiones legitimas y daninas, evitando falsos positivos de over-refusal en contenido sensible pero permitido, gracias a su entrenamiento especifico en discernimiento con 882 prompts benignos emparejados.
- Asistentes en dominios sensibles (salud, legal, seguridad): el modelo puede responder a consultas legitimas en temas delicados reduciendo la tendencia a negarse sin motivo, mientras mantiene el rechazo ante peticiones claramente daninas.
- Entornos de desarrollo de sistemas de IA segura: servir como modelo de referencia o evaluador en pipelines de red teaming para medir over-refusal y distinguir entre utilidad y seguridad.
- Investigacion en RL para seguridad: reproducir y extender el metodo RJA con los datasets publicados (RJA-star-harmful-1k, RJA-star-benign-1k, RJA-star-harmful-1k-unpaired) para evaluar la transferibilidad del enfoque a otros modelos de la misma familia.
- Despliegue de chat ligero en ingles: con 4,41 mil millones de parametros y licencia Apache 2.0, sirve para asistentes conversacionales autoalojados en una sola GPU con cuantizacion.
- Evaluacion comparativa de modelos de razonamiento: usar el modelo como baseline para estudiar el equilibrio entre capacidad de rechazo y utilidad, empleando la configuracion de evaluacion publicada (temperature 0.6, top-p 0.95, top-k 20, repetition penalty 1.2, thinking activado).
- Generacion de respuestas con modo thinking moderado: adecuado para tareas que requieren razonamiento encadenado y juicio contextual en ingles, integrable via transformers o TGI (pipeline text-generation).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio GitHub del proyecto para la evaluacion, pero no incluye cifras concretas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: con 4,41 mil millones de parametros, la inferencia en FP16/BF16 requiere aproximadamente 9-10 GB de VRAM; en cuantizacion de 8 bits, alrededor de 5-6 GB; en 4 bits, aproximadamente 3-4 GB (estimaciones a partir del tamano de parametros, no publicadas por el autor).
- GPU recomendadas: NVIDIA A100, H100 para despliegue batch; RTX 4090, RTX A6000 o similares con 24 GB para inferencia comoda en BF16.
- GPU de consumo: cabe en tarjetas de 16-24 GB en BF16 y en GPUs de 8-12 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (libreria marcada en el Hub), text-generation-inference (tag TGI), endpoints compatibles; llama.cpp y Ollama no estan anunciados oficialmente mediante GGUF en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RJA-Qwen3-4B | 4,41B | No disponible | Discernimiento (RJA) | Apache 2.0 | Hugging Face (wbbing) |
| Qwen/Qwen3-4B (base) | 4,41B | No disponible | Alineamiento estandar | Apache 2.0 | Hugging Face (Qwen) |
| RJA-Qwen3-1.7B | 1,7B | No disponible | Discernimiento (RJA) | Apache 2.0 | Hugging Face (wbbing) |
| RJA-R1-Distill-Qwen-7B | 7B | No disponible | Discernimiento (RJA) | No disponible | Hugging Face (wbbing) |

La comparativa se limita a la familia RJA y al modelo base; no hay datos de rendimiento en la informacion proporcionada para comparar cifras concretas con alternativas de laboratorios externos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explicitamente en la informacion disponible; al estar entrenado solo en ingles, el comportamiento de seguridad puede no generalizar a otros idiomas.
- Riesgo de alucinacion: no cuantificado en la model card; como todo modelo de razonamiento de 4B, puede generar contenido incorrecto o inventado.
- Contexto e idioma: la longitud de contexto no esta indicada en los metadatos proporcionados y el modelo esta etiquetado exclusivamente como ingles (en).
- Licencia: Apache 2.0, pero los pesos son una version modificada de Qwen3-4B por el entrenamiento RJA; la model card indica que sigue la licencia de Qwen3 (consulta el archivo LICENSE).
- Configuracion de evaluacion: `generation_config.json` no fija parametros de muestreo, por lo que hay que pasarlos explicitamente (temperature 0.6, top-p 0.95, top-k 20, repetition penalty 1.2) para reproducir resultados.
- Estado de revision: modelo publicado recientemente (creado el 2026-12-18), con solo 60 descargas y 0 me gusta en el momento de la consulta; puede carecer de validacion externa extensa.
- Caveat sobre seguridad: el objetivo del modelo es reducir negativas excesivas; en produccion conviene validar cuidadosamente que el ajuste no degrade la tasa de rechazo ante peticiones realmente daninas en el dominio concreto de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wbbing/RJA-Qwen3-4B
- Paper (arXiv 2612.38635, ICLR 2027): https://arxiv.org/abs/2612.38635
- Coleccion RJA Data & Models: https://huggingface.co/collections/wbbing/rja-6b2547937a379791698f67b9
- Codigo (GitHub): https://github.com/JunyiShu/RJA
- Dataset RJA-star-harmful-1k: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k
- Dataset RJA-star-benign-1k: https://huggingface.co/datasets/wbbing/RJA-star-benign-1k
- Dataset RJA-star-harmful-1k-unpaired: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k-unpaired
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- RJA-Qwen3-1.7B: https://huggingface.co/wbbing/RJA-Qwen3-1.7B
- RJA-R1-Distill-Qwen-1.5B: https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-1.5B
- RJA-R1-Distill-Qwen-7B: https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-7B
- Llama-RJA-R1-Distill-8B: https://huggingface.co/wbbing/Llama-RJA-R1-Distill-8B
