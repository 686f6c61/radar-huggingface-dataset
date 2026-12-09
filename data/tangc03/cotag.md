# Tangc03/CoTAG

## Resumen

CoTAG es un conjunto de pesos publicado por Tangc03 para el metodo descrito como "Post-Training Visual Autoregressive Models in Native Code Space". Se trata de un trabajo de ajuste fino (post-entrenamiento) sobre el modelo generativo de imagenes autorregresivo UniAR-SFT de ShareLab-SII, que opera en un espacio latente discreto basado en codigos BSQ en lugar de en pixeles o en el espacio latente de un VAE. El paquete incluye dos tipos de artefactos: modelos de recompensa que operan sobre codigos ("Code RMs") y politicas especializadas obtenidas mediante GRPO en ese mismo espacio de codigos.

La relevancia del trabajo reside en que el refuerzo (RL) se aplica directamente sobre la secuencia de codigos visuales, sin renderizar imagenes intermedias para calcular la recompensa. Esto reduce el coste computacional del bucle de RL y permite entrenar recompensas que correlacionan con senales como HPSv2, el recuerdo de palabras OCR o GenEval. Los Code RMs son transformers de 16 capas y 2048 dimensiones con 1,13 mil millones de parametros (0,31 mil millones corresponden al embedding de texto), entrenados con perdida de ranking ListNet.

El repositorio ocupa 71,3 GB e incluye tres Code RMs (hpsv2, ocr, geneval) y tres politicas especializadas, una por cada recompensa. La licencia es Apache 2.0 y el modelo base es UniAR-SFT, tambien Apache 2.0. No se han publicado datos de benchmarks en la informacion disponible, y el modelo no declara idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo sobre codigos visuales BSQ (base UniAR-SFT); Code RMs: transformer de 16 capas y 2048 dimensiones |
| Parametros totales | Code RM: 1,13 mil millones (0,31 mil millones en embedding de texto); politica: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la politica procesa 256 tokens visuales por imagen de 512x512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (Code RMs) y checkpoints de politica; safetensors declarado en los tags del repo |

## Arquitectura y entrenamiento

El modelo base UniAR-SFT es un generador de imagenes autorregresivo que representa cada imagen de 512x512 como una secuencia de 256 tokens visuales en un espacio de codigos BSQ (codigos con forma `(B, 256, 4, 4, 64)`). Sobre esa representacion, CoTAG entrena Code RMs: transformers de 16 capas y 2048 dimensiones que reciben los tokens de texto y los 256 tokens visuales y producen una puntuacion de recompensa sin necesidad de renderizar la imagen. Los Code RMs se entrenan con perdida de ranking ListNet sobre rollouts de la politica SFT etiquetados por la recompensa profesora (HPSv2, recuerdo de palabras OCR con EasyOCR o GenEval).

Las politicas especializadas se obtienen aplicando GRPO en el espacio de codigos durante 16.000 pasos, con 16 rollouts por prompt, tasa de aprendizaje 5e-6 y coeficiente KL de 0,1, usando como recompensa el Code RM correspondiente. Los prompts de entrenamiento provienen de BLIP3o-60k: 30.000 prompts generales, 9.999 prompts OCR de los subconjuntos `text_1` y `text_2` y 2.594 prompts del subconjunto `geneval_train`. El renderizador (`bsq_encoder/`, `sd3_transformer/`, `sd3_pipeline/`) no se modifica durante el entrenamiento y no se incluye en este repositorio; debe tomarse de UniAR-SFT.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en lenguaje natural, con resolucion de 512x512 y 256 tokens visuales por imagen.
- Puntuacion de recompensa sobre pares (prompt, secuencia de codigos) sin renderizado, mediante los Code RMs.
- Optimizacion de la politica con RL en espacio de codigos (GRPO), con tres objetivos especializados: calidad estetica y de alineacion (HPSv2), fidelidad de texto en imagen (OCR) y correccion composicional (GenEval).
- Uso de las politicas especializadas como profesores en destilacion multiobjetivo (MOPD), configurable mediante `configs/mopd_teachers.json`.
- Capacidad de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio o modo thinking: no disponible.

## Casos de uso

- Generacion de imagenes con texto legible: la politica `specialists/ocr` esta optimizada para maximizar el recuerdo de palabras medido con EasyOCR, lo que la hace adecuada para carteles, etiquetas, interfaces y graficos con texto incrustado.
- Generacion con control composicional estricto: `specialists/geneval` se entrena contra la recompensa GenEval, util para escenas con conteo de objetos, atributos y relaciones espaciales verificables.
- Filtrado y reranking de candidatos: el Code RM de HPSv2 permite puntuar secuencias de codigos generadas por la politica sin renderizar, lo que abarata el reranking en pipelines de generacion masiva.
- Investigacion en RL para generacion visual: el paquete sirve como referencia reproducible para experimentar con GRPO sobre espacios de codigos discretos y comparar con RL en espacio de pixeles o latente.
- Destilacion multiobjetivo: usar las tres politicas especializadas como profesores en MOPD para obtener un unico modelo que combine calidad estetica, OCR y composicion.
- Evaluacion automatizada de modelos generativos: los Code RMs pueden emplearse como metricas aprendidas que correlacionan con recompensas profesoras sobre rollouts de una politica dada.
- Ajuste de politicas para dominios concretos: el codigo de entrenamiento permite sustituir la recompensa profesora y reentrenar un Code RM especifico para un dominio (por ejemplo, tipografia o diagramas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es que cada `metrics.json` incluye la correlacion de Pearson con la recompensa profesora sobre un 5 % de split reservado, pero los valores concretos no se proporcionan en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 71,3 GB, pero ese tamano agrega tres Code RMs y tres politicas; el peso de un unico componente no se detalla.
- GPU recomendadas: no disponible. Por el tamano del Code RM (1,13 mil millones de parametros) y el modelo base UniAR-SFT, se requiere una GPU con memoria suficiente para el checkpoint completo, pero no se especifica cual.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card solo documenta uso mediante `transformers` y el modulo `token_reward.scorer.TokenRewardScorer` del repositorio de CoTAG. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de generacion texto-a-imagen o de recompensa visual que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio no incluye el renderizador (`bsq_encoder/`, `sd3_transformer/`, `sd3_pipeline/`); es obligatorio tomarlo de `ShareLab-SII/UniAR-SFT` para generar imagenes.
- Las politicas especializadas estan optimizadas para una unica recompensa; pueden degradar otros aspectos (por ejemplo, la politica OCR puede perder calidad estetica).
- Los Code RMs se entrenaron sobre rollouts de la politica SFT y prompts de BLIP3o-60k; su generalizacion fuera de esa distribucion no esta documentada.
- Riesgo de sobreoptimizacion (reward hacking) frente a las recompensas profesoras, ya que el RL se ejecuta durante 16.000 pasos contra un modelo de recompensa aprendido.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible, aunque al ser un modelo generativo de imagenes el riesgo se traslada a fidelidad prompt-imagen.
- Idiomas soportados: no declarados; los prompts de entrenamiento provienen de BLIP3o-60k, cuya composicion linguistica no se detalla.
- Restricciones de licencia: Apache 2.0 para los pesos de CoTAG; las recompensas profesoras (HPSv2, EasyOCR, Mask2Former, CLIP) y los datasets se usan bajo sus propias licencias y no se distribuyen en este repositorio.
- No se han publicado resultados de benchmarks ni latencias, por lo que la idoneidad para produccion no puede validarse con los datos disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tangc03/CoTAG
- Modelo base: https://huggingface.co/ShareLab-SII/UniAR-SFT
- Dataset de prompts: https://huggingface.co/datasets/BLIP3o/BLIP3o-60k
