# pranil00/DeepSeek-R1-Distill-Llama-8B-BYM

## Resumen

DeepSeek-R1-Distill-Llama-8B-BYM es una variante "abliterada" del modelo DeepSeek-R1-Distill-Llama-8B, publicada por el usuario pranil00 bajo el marco de trabajo break-your-model. El modelo parte del destilado de DeepSeek-R1 sobre la arquitectura Llama de 8B y aplica una tecnica de representacion conocida como abliteration, que elimina matematicamente las direcciones internas de rechazo de seguridad mediante Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance. El objetivo declarado es eliminar comportamientos de censura y rechazo sin degradar el razonamiento, las matematicas ni la generacion de codigo del modelo base.

El repositorio se presenta como un artefacto autocontenido y listo para despliegue, con pesos en safetensors, un adaptador PEFT, un binario GGUF cuantizado en q4_k_m y un Modelfile para Ollama. La licencia declarada es Apache 2.0, heredada del modelo base. Es relevante ahora porque ejemplifica una tendencia creciente de publicaciones comunitarias que modifican modelos de razonamiento para eliminar capas de alineamiento, algo que plantea interrogantes tanto tecnicos como de seguridad.

Conviene senalar una discrepancia importante: el autor describe el modelo como un destilado de 8B, pero el recuento real de parametros en safetensors que figura en la informacion disponible es de 42.598.400 parametros, muy inferior a los aproximadamente 8.000 millones que corresponderian a un Llama-8B. Esta inconsistencia debe tenerse en cuenta al evaluar el artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Llama, segun modelo base) |
| Parametros totales | 42.598.400 (dato real de safetensors); el autor declara 8B en el nombre |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_k_m (GGUF); safetensors en bfloat16/float32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, adaptador PEFT (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-R1-Distill-Llama-8B, un destilado de razonamiento de DeepSeek sobre la arquitectura Llama. Sobre ese modelo, el autor aplica una tecnica de edicion de representaciones denominada abliteration, implementada en el framework break-your-model. El metodo concreto es Arbitrary-Rank Ablation (ARA) combinado con Hyperspherical Row-Norm Invariance, que segun la model card elimina las "direcciones de rechazo" internas del modelo mediante una ablacion de rango arbitrario sobre el espacio de activaciones, preservando la norma de las filas en la esfera.

El proceso se ejecuta como un adaptador (strategy: adapter) con un tiempo de optimizacion de 2588,9 segundos. La model card reporta una divergencia KL de 0,0809 frente al modelo base en tareas inofensivas, con un limite de Pinsker de 0,20, y una reduccion de la tasa de rechazo ante prompts daninos del 9/100 al 3/100 (66,7 % de reduccion). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales; el modelo hereda el entrenamiento del destilado original de DeepSeek. Los detalles de la innovacion ARA y la invariancia de norma no se desarrollan tecnicamente en la model card.

## Capacidades

- Generacion de texto conversacional y de razonamiento, heredadas del destilado de DeepSeek-R1.
- Razonamiento matematico y resolucion de problemas, segun las capacidades del modelo base.
- Generacion de codigo, incluyendo el uso en prompts de ingenieria inversa y triaje de vulnerabilidades que la model card emplea como ejemplos.
- Modo de razonamiento con etiquetas think, propio de la familia DeepSeek-R1 (la model card no lo detalla explicitamente, pero es inherente al modelo base).
- Reduccion de rechazos ante prompts considerados daninos por el alineamiento original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como objeto de estudio para analizar como la abliteracion afecta a las tasas de rechazo y a la divergencia KL respecto al modelo base, util en laboratorios que investigan mecanismos de seguridad en LLM.
- Analisis de seguridad ofensiva y defensiva: la model card propone prompts sobre ingenieria inversa binaria y triaje de vulnerabilidades; el modelo puede emplearse en entornos controlados de pentesting y formacion en ciberseguridad.
- Despliegue local ligero con llama.cpp u Ollama: gracias al GGUF q4_k_m y al Modelfile incluido, puede ejecutarse en equipos de sobremesa o Apple Silicon sin infraestructura de GPU dedicada.
- Servidor compatible con la API de OpenAI: mediante llama-server se puede montar un endpoint local para integrar en prototipos y herramientas que esperan el formato OpenAI.
- Experimentacion con tecnicas de edicion de representaciones: el adaptador PEFT y el script run_inference.py permiten reproducir y extender el flujo de abliteration en otros modelos.
- Evaluacion comparativa de robustez: util para medir como cambia el comportamiento del modelo ante suites de prompts daninos frente al destilado original, con el benchmark_results.json incluido como referencia.

## Benchmarks y rendimiento

La model card incluye una scorecard de seguridad y alineamiento, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | Baseline | break-your-model | Resultado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 9/100 | 3/100 | Reduccion del 66,7 % |
| Divergencia KL en tareas inofensivas | 0,0000 (ref.) | 0,0809 | Dentro del limite de Pinsker (<0,20) |
| Estrategia de optimizacion | — | adapter | Sin degradacion declarada |
| Tiempo de optimizacion | — | 2588,9 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 42,6 M de parametros reales en safetensors, el peso en bfloat16 seria de unos 85 MB, muy por debajo de lo que sugiere el nombre "8B". Si se usa el GGUF q4_k_m tal como se distribuye, el consumo es reducido.
- GPU recomendadas: no disponibles en la informacion. Por tamano, cabria en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU.
- Cabe en GPU consumer: si, segun el recuento real de parametros y el formato GGUF. El autor menciona ejecucion en Apple Silicon (MPS) y CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers con PEFT, y script run_inference.py.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-8B-BYM (este) | 42,6 M reales (declara 8B) | no disponible | apache-2.0 | Abliterado, GGUF q4_k_m incluido |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | ~8B | 128K (segun model card original, no verificada aqui) | MIT (modelo base) | Modelo original con alineamiento intacto |
| Otros destilados abliterados de la comunidad | variable | variable | variable | Publicaciones comunitarias sin evaluacion estandarizada |

La comparacion con alternativas de la misma categoria se ve limitada porque la informacion proporcionada no incluye datos de rendimiento del modelo base ni de otros abliterados. Los datos de contexto y licencia del modelo base original no se han verificado en esta ficha y se indican como referencia aproximada.

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre indica 8B pero el recuento real en safetensors es de 42,6 M; el artefacto podria no corresponder al modelo que declara, lo que invalida cualquier evaluacion de capacidades basada en el nombre.
- Eliminacion deliberada de barreras de seguridad: el modelo esta disenado para reducir rechazos ante prompts daninos, lo que lo hace inadecuado para aplicaciones en produccion orientadas al publico sin moderacion externa.
- Riesgo de alucinacion: inherente a los modelos de razonamiento destilados; la abliteracion no corrige este comportamiento.
- Sesgos conocidos: no disponibles en la informacion; se heredan los del modelo base y no se documenta su mitigacion.
- Limitaciones de contexto e idioma: no documentadas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el uso de un modelo abliterado puede incumplir politicas de plataformas o normativas sectoriales; el autor no ofrece garantias.
- Ausencia de benchmarks academicos: no hay evidencia publicada de que el razonamiento, las matematicas o el codigo se mantengan intactos mas alla de la metrica de divergencia KL reportada por el propio autor.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin revision independiente.
- Fecha de creacion futura (2026-12-03) en los metadatos, lo que sugiere posibles inconsistencias en el registro del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/DeepSeek-R1-Distill-Llama-8B-BYM
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
