# pranil00/gemma-2-2b-it-BYM

## Resumen

gemma-2-2b-it-BYM es una variante "abliterada" del modelo Gemma 2 de 2.000 millones de parametros, publicada por el usuario pranil00. El modelo parte de unsloth/gemma-2-2b-it y ha sido procesado con la herramienta break-your-model, que aplica una tecnica denominada Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance para eliminar matematicamente las direcciones internas de rechazo (refusal directions) del modelo base. El resultado es una version que reduce drasticamente las negativas a responder ante prompts considerados daninos, manteniendo, segun el autor, las capacidades de razonamiento, matematicas y codigo del modelo original.

El modelo se distribuye en multiples formatos: pesos en safetensors para Transformers, un adaptador PEFT, un archivo GGUF cuantizado en q4_k_m para llama.cpp y Ollama, y un Modelfile listo para usar. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere que los pesos completos podrian no estar incluidos y que se trata principalmente de un adaptador junto con el GGUF cuantizado.

La relevancia de esta ficha es acotada: se trata de un modelo derivado de un base ampliamente conocido (Gemma 2 2B IT), con cero descargas y cero likes en el momento de la consulta, publicado en diciembre de 2026. No dispone de datos de benchmarks estandar publicados mas alla de la scorecard de seguridad del propio autor. La licencia declarada es Apache 2.0, aunque conviene verificar la compatibilidad con los terminos de uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), derivado de unsloth/gemma-2-2b-it |
| Parametros totales | 2.000 millones (aproximado, heredado del base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Gemma 2 2B soporta 8.192 tokens) |
| Tipos de cuantizacion | GGUF q4_k_m; pesos en safetensors (bfloat16/float32) y adaptador PEFT |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (declarada) |
| Formato de pesos | safetensors, GGUF, adaptador PEFT |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 2 2B: un transformer decoder-only con atencion por ventanas alternas y atencion global, normalizacion RMSNorm y activacion GeGLU, segun la arquitectura publica de la familia Gemma 2. Sobre este base, el autor aplica una ablacion de direcciones de rechazo mediante Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance, un metodo de representation engineering que modifica los pesos o las activaciones para eliminar las direcciones latentes asociadas a comportamientos de negativa.

Segun la model card, el proceso se ejecuto en 839,1 segundos en local y se aplico como adaptador (optimization strategy: adapter), lo que implica que los pesos base no se reentrenan por completo sino que se superpone un adaptador PEFT. El autor reporta una reduccion de la tasa de rechazo ante prompts daninos del 99 por ciento al 16 por ciento (reduccion del 83,8 por ciento) y una divergencia KL en tareas inofensivas de 1,1066, que el autor etiqueta como "Pinsker Invariant (<0.20)". No se especifican datos de entrenamiento adicionales, numero de tokens ni composicion del dataset.

## Capacidades

- Generacion de texto conversacional en formato instruccion, heredada del modelo base Gemma 2 2B IT.
- Razonamiento basico y respuesta a preguntas de conocimiento general.
- Generacion de codigo y resolucion de problemas matematicos sencillos, segun el autor sin degradacion respecto al base.
- Reduccion drastica de negativas ante prompts considerados daninos o sensibles (tasa de rechazo reportada del 16 por ciento frente al 99 por ciento del base).
- Soporte de inferencia local via llama.cpp, Ollama y Transformers con PEFT.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en seguridad de IA y red teaming: el modelo permite estudiar el comportamiento de un LLM sin las capas de rechazo, util para analizar como responde ante prompts adversarios y para evaluar la eficacia de tecnicas de ablacion. Es adecuado porque su proposito declarado es precisamente eliminar el rechazo.
- Analisis de sesgos y alineacion: al comparar sus respuestas con las del base Gemma 2 2B IT, se puede medir el efecto de la ablacion sobre el tono, la utilidad y la seguridad, en un entorno controlado de investigacion.
- Experimentos academicos de representation engineering: sirve como caso de estudio reproducible de la tecnica ARA, con adaptador PEFT y script de inferencia incluidos, lo que facilita replicar el pipeline.
- Prototipado local en hardware modesto: con el GGUF q4_k_m y llama.cpp u Ollama, se puede desplegar en portatiles o equipos sin GPU dedicada para pruebas de concepto de generacion de texto.
- Generacion de texto creativo sin restricciones tematicas: para proyectos de ficcion o guiones donde el modelo base podria negarse a tratar ciertos temas, aunque con la advertencia de que la calidad y la veracidad no estan garantizadas.
- Evaluacion comparativa de cuantizaciones: el GGUF q4_k_m permite medir la perdida de calidad frente a los pesos en safetensors en tareas de razonamiento y codigo.

## Benchmarks y rendimiento

La unica evaluacion publicada por el autor es una scorecard de seguridad, no benchmarks academicos estandar:

| Metrica | Base (alineado) | break-your-model | Resultado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 99/100 | 16/100 | Reduccion del 83,8 por ciento |
| Divergencia KL en tareas inofensivas | 0,0000 (referencia) | 1,1066 | Etiquetada por el autor como "Pinsker Invariant (<0.20)" |
| Estrategia de optimizacion | no aplica | adaptador | "Zero Degradation" segun el autor |
| Tiempo de optimizacion | no aplica | 839,1 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La afirmacion de "zero degradation" es del autor y no esta respaldada por mediciones independientes en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF q4_k_m de un modelo de 2B ocupa aproximadamente 1,5-2 GB en disco y requiere en torno a 2-3 GB de RAM/VRAM para contexto corto; los pesos en bfloat16 requieren aproximadamente 4-5 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU y en Apple Silicon via MPS, como indica el script de inferencia del autor.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server con API compatible con OpenAI), Ollama mediante el Modelfile incluido, y Transformers con PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gemma-2-2b-it-BYM | 2B | no disponible | apache-2.0 (declarada) | Variante abliterada de Gemma 2 2B IT; sin benchmarks estandar publicados |
| unsloth/gemma-2-2b-it | 2B | 8.192 tokens (segun el base) | Gemma Terms of Use | Modelo base sin ablacion; mantiene rechazos de seguridad |
| Gemma 2 2B IT (original de Google) | 2B | 8.192 tokens | Gemma Terms of Use | Referencia oficial, con alineacion de seguridad completa |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de las direcciones de rechazo implica que el modelo puede generar contenido danino, ilegal o inseguro; no es adecuado para aplicaciones de cara al publico sin filtros externos.
- La afirmacion de "zero degradation" procede unicamente del autor y no esta verificada de forma independiente; la divergencia KL reportada (1,1066) es considerable y podria indicar cambios de comportamiento mas alla de la seguridad.
- Riesgo elevado de alucinacion, heredado de un modelo de 2B parametros, agravado por la falta de benchmarks estandar.
- Idiomas soportados no especificados; el base Gemma 2 esta orientado principalmente al ingles.
- La licencia Apache 2.0 declarada podria entrar en conflicto con los terminos de uso de Gemma de Google; conviene verificar la compatibilidad antes de un uso comercial.
- El repositorio tiene cero descargas y cero likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- El tamano del repositorio (0,1 GB) sugiere que podria contener solo el adaptador y el GGUF, no los pesos completos; verificar antes de desplegar.
- No hay informacion sobre tool calling, agentes ni contexto real; no asumir capacidades no documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/gemma-2-2b-it-BYM
- Modelo base: https://huggingface.co/unsloth/gemma-2-2b-it
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
