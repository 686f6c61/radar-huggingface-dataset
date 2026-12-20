# sanggusti/dev-gsm8k-en-kto-pref-r1

## Resumen

`sanggusti/dev-gsm8k-en-kto-pref-r1` es un checkpoint experimental de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio sobre ajuste fino nativo de preferencias. Se trata de un adaptador LoRA entrenado sobre el conjunto de datos GSM8K en ingles, orientado a tareas de razonamiento aritmetico de nivel escolar.

El modelo se publica como un run de desarrollo ("dev run") fuera de la matriz de evaluacion registrada del estudio, por lo que su proposito principal es de investigacion y validacion metodologica, no de uso en produccion. El autor declara explicitamente que es un checkpoint piloto o de prueba de humo, con hiperparametros no registrados mas alla de la configuracion del adaptador.

Su relevancia es limitada pero concreta: sirve como referencia reproducible de un pipeline de KTO con LoRA sobre un modelo de 2B parametros, con una evaluacion de exactitud de coincidencia numerica de 0,7491 (intervalo de Wilson del 95 %: 0,725-0,772) sobre 1319 ejemplos de GSM8K en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen/Qwen3.5-2B (etiqueta `qwen3_5_text`); detalles de la arquitectura base no disponibles en la informacion proporcionada |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`); la model card declara `language: [en]` |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA de rango 16 (`lora_r: 16`), `lora_alpha: 32` y `lora_dropout: 0.05`, aplicado sobre el modelo base Qwen/Qwen3.5-2B. Los modulos objetivo del adaptador son `in_proj_qkv`, `k_proj`, `down_proj`, `in_proj_a`, `in_proj_z`, `o_proj`, `gate_proj`, `up_proj`, `v_proj`, `in_proj_b` y `q_proj`, lo que indica que el ajuste cubre tanto proyecciones de atencion como de las capas MLP y proyecciones de estado del bloque base.

El metodo de ajuste es KTO (Kahneman-Tversky Optimization), una tecnica de ajuste por preferencias que no requiere pares emparejados de respuestas, a diferencia de DPO. El entrenamiento se realizo sobre datos de GSM8K en ingles, aunque la model card indica que los datos de entrenamiento concretos no quedaron registrados en el repositorio para este run. No se documenta el numero de tokens, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO. La evaluacion usa el scorer `numeric_match_locale` como metrica principal, con intervalos de Wilson al 95 %.

## Capacidades

- Generacion de texto conversacional (`conversational` en los tags) en ingles.
- Razonamiento aritmetico de nivel escolar, evaluado especificamente sobre GSM8K.
- Ajuste por preferencias mediante KTO, orientado a alinear respuestas con preferencias humanas sin pares emparejados.
- Capacidad de adaptador LoRA: puede combinarse o servirse junto al modelo base Qwen/Qwen3.5-2B.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo declara unicamente ingles.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion reproducible de KTO con LoRA: el checkpoint permite replicar y comparar el pipeline de ajuste por preferencias sobre un modelo de 2B parametros, sirviendo como punto de partida para experimentos con otros datasets o hiperparametros.
- Evaluacion de metodos de alineacion: util para comparar KTO frente a DPO o RLHF en un mismo modelo base, dado que el autor documenta la configuracion del adaptador y la metrica de evaluacion.
- Razonamiento aritmetico en ingles: puede emplearse para resolver problemas de matematicas de nivel escolar similares a GSM8K, con una exactitud reportada de 0,7491 sobre el conjunto de evaluacion.
- Generacion de respuestas conversacionales en ingles: el tag `conversational` indica que el modelo puede gestionar dialogos de un turno o multi-turno, aunque no se documenta la longitud de contexto soportada.
- Prototipado de asistentes educativos: como base para experimentos de tutoria matematica en ingles, siempre que se valide el rendimiento en el dominio concreto antes de cualquier despliegue.
- Banco de pruebas de infraestructura de inferencia: al ser un adaptador LoRA sobre un modelo de 2B, es adecuado para validar pipelines de carga de adaptadores en transformers, vLLM o TGI antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | dev eval (fuera de la matriz) | 0,7491 [0,725, 0,772] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-en@7b1298ef` |

El scorer utilizado es `numeric_match_locale` como metrica principal; el modo de decodificacion no quedo registrado. Los intervalos son de Wilson al 95 %. No se dispone de referencia del modelo base para esta evaluacion (las evaluaciones de desarrollo quedan fuera de la matriz del estudio), por lo que no puede calcularse el delta frente al base.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El tamano del repositorio es de 3,9 GB, pero el recuento de parametros no esta verificado y no se infiere VRAM a partir de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la libreria `transformers` y pesos safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Checkpoint de desarrollo (run piloto o de prueba de humo): el propio autor advierte de que los hiperparametros mas alla de la configuracion del adaptador no quedaron registrados en el repositorio.
- Datos de entrenamiento no registrados: no se documenta el dataset exacto, el numero de tokens ni la composicion, lo que dificulta la reproducibilidad completa.
- Sin referencia del modelo base: no hay delta frente a Qwen/Qwen3.5-2B en la evaluacion de desarrollo, por lo que no puede atribuirse la mejora al ajuste KTO.
- Idioma limitado al ingles: la model card declara `language: [en]`; no hay evidencia de capacidades multilingues.
- Ambito de evaluacion reducido: la unica metrica reportada es exactitud de coincidencia numerica sobre GSM8K en ingles; no hay datos de MMLU, HumanEval ni otras tareas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; deben asumirse los del modelo base Qwen/Qwen3.5-2B.
- Licencia MIT: permite uso comercial, pero al ser un adaptador LoRA debe verificarse que la licencia del modelo base sea compatible con el uso previsto.
- No apto para produccion sin validacion adicional: al tratarse de un run de investigacion fuera de la matriz registrada, no hay garantias de estabilidad ni de rendimiento fuera del dominio GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-kto-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion: `sanggusti/gsm8k-en@7b1298ef` (referenciado en la model card; no se proporciona URL directa)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
