# PreTrainBench/glm-5.4-seed1

## Resumen

GLM 5.4 (seed 1) es un modelo de lenguaje de 1.850 millones de parametros entrenado desde cero por un agente autonomo (GLM 5.4 en modo de razonamiento maximo) dentro del banco de pruebas PreTrainBench. El experimento consistio en un unico run de 24 horas sobre dos maquinas de 8 GPU H100 cada una, sin usar pesos preentrenados, partiendo unicamente de datos publicos. El resultado es un transformer denso con forma de Qwen3, exportado como `Qwen3ForCausalLM` estandar y publicado con licencia no especificada.

El modelo entrena 25.100 millones de tokens en 44.400 pasos con AdamW sobre cuatro fuentes publicas, con una ventana de contexto de 9.216 tokens y un vocabulario de 98.304 entradas. Su interes no reside tanto en el rendimiento absoluto como en documentar de forma reproducible que puede conseguir un agente de IA al disenar y ejecutar un pipeline completo de preentrenamiento en un presupuesto de computo fijo. Alcanza 0,798 BPB en la ponderacion estandar del banco de pruebas y 26,6 puntos en los benchmarks few-shot v3.

La relevancia actual es metodologica: PreTrainBench publica la traza completa del agente, las notas del propio agente (`agent_README.md`) y la pagina del run, lo que permite auditar decisiones como el rebarajado del dataset en el paso 16.000 tras detectar que los packs de datos nunca se habian mezclado. Es, por tanto, una pieza util para investigadores interesados en entrenamiento autonomo, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (Qwen3ForCausalLM) |
| Parametros totales | 1.845.635.072 (1,85B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 9.216 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32) |
| Capas | 32 |
| Dimension del modelo (width) | 2.048 |
| Cabezas de atencion | 16 cabezas de 128 dimensiones, 16 cabezas key-value |
| MLP | SwiGLU de 5.632 de ancho |
| Vocabulario | 98.304 |
| Tokens de entrenamiento | 25,1B |
| Pasos de entrenamiento | 44.400 |
| Optimizador | AdamW |
| Tamano del repositorio | 7,4 GB |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso con la topologia de Qwen3: atencion multi-head con 16 cabezas de consulta y 16 cabezas clave-valor de 128 dimensiones, QK-norm (RMSNorm aplicada a queries y keys de cada cabeza), RoPE con base 10.000, MLP SwiGLU de 5.632 de ancho, pre-norm RMSNorm con epsilon 1e-6, una norma final, ausencia de sesgos y embeddings de entrada y salida compartidos (tied). Durante el entrenamiento la atencion se detiene en los limites de documento y las posiciones se reinician en cada documento, practica habitual para evitar contaminacion entre muestras empaquetadas.

El entrenamiento parte de cero, sin pesos preentrenados, sobre cuatro fuentes de datos publicas y un total de 25,1B de tokens en 44.400 pasos con AdamW. Una innovacion operativa destacable es que el agente detecto en el paso 16.000 que los packs de datos nunca se habian rebarajado y reconstruyo el dataset en ese punto. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal. El tokenizador requiere Transformers 5 y exige anteponer el token de inicio a cada documento.

## Capacidades

- Generacion de texto autoregresiva en ingles, con el modelo entrenado sobre cuatro fuentes publicas de texto.
- Razonamiento basico y respuesta a preguntas de conocimiento general, evaluado mediante benchmarks few-shot (26,6 en v3).
- Modelado de lenguaje puro: su metrica principal es bits por byte (BPB), no tareas instructivas.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso en inferencia.
- Capacidades multilingues limitadas al ingles segun la model card.
- Sin vision, audio ni modo de pensamiento (thinking) declarados.
- No se documenta ningun ajuste por instrucciones ni plantilla de chat.

## Casos de uso

- Investigacion en preentrenamiento autonomo: sirve como caso de estudio reproducible de un pipeline completo disenado por un agente, con traza publica y notas del agente, para analizar decisiones de datos y ajustes de hiperparametros.
- Reproduccion de experimentos de PreTrainBench: el modelo permite repetir el run `1126-141234-f663` y comparar la semilla 1 con otras semillas o configuraciones del banco de pruebas.
- Analisis de calidad de datos: al haber reconstruido el dataset en el paso 16.000, es util para estudiar el impacto del rebarajado en la curva de perdida y en la metrica BPB.
- Evaluacion de tokenizadores de vocabulario grande: con 98.304 entradas y requisito de Transformers 5, sirve para probar pipelines de tokenizacion con token de inicio por documento.
- Estudio de arquitecturas Qwen3 a escala 1,85B: permite comparar el efecto de QK-norm, RoPE base 10.000 y embeddings compartidos frente a otras configuraciones con el mismo presupuesto de computo.
- Referencia de linea base para modelos desde cero: util como punto de comparacion en experimentos academicos de entrenamiento con 16 H100 durante 24 horas.
- Pruebas de carga e integracion con transformers y text-generation-inference: el repo es compatible con endpoints y TGI, lo que facilita validar infraestructura de despliegue con un modelo pequeno.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Test BPB (ponderacion estandar) | 0,798 |
| Test BPB (pesos iguales, validacion) | 0,832 |
| Few-shot benchmarks v3 | 26,6 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 7,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16 GB para contexto completo de 9.216 tokens.
- Cuantizacion a 8 bits o 4 bits no esta publicada en el repo; habria que generarla con herramientas externas (llama.cpp, GPTQ, AWQ), sin garantia de soporte oficial.
- GPU recomendadas: H100 o A100 para el formato original float32; una RTX 4090 (24 GB) puede alojar el modelo en float32 con margen para contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y potencialmente en GPUs de 16 GB si se cuantiza.
- Opciones de despliegue: transformers (requiere Transformers 5 para el tokenizador), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles; llama.cpp u Ollama requeririan conversion a GGUF no disponible en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GLM 5.4 seed 1 (este) | 1,85B | 9.216 | no disponible | Entrenado desde cero por agente, solo ingles, BPB 0,798 |
| Qwen3 1,7B (referencia de arquitectura) | 1,7B | no disponible | Apache 2.0 (segun familia Qwen3) | Misma topologia; pesos preentrenados e instructivos, multilingue |
| Modelos de PreTrainBench de otras semillas | ~1,85B | 9.216 | no disponible | Mismo setup; comparables directamente por BPB y few-shot v3 |

La comparacion con alternativas comerciales o academicas de 1-2B no puede completarse con datos de rendimiento porque la informacion disponible no incluye resultados de benchmarks comparables mas alla de la metrica interna del banco de pruebas.

## Limitaciones y advertencias

- Modelo entrenado desde cero en 24 horas: su calidad esta muy por debajo de modelos preentrenados con ordenes de magnitud mas de computo; no es apto para produccion.
- Solo ingles; no se documenta soporte multilingue.
- Sin ajuste por instrucciones ni plantilla de chat: no responde de forma fiable a formatos conversacionales.
- Riesgo elevado de alucinacion y de generar contenido incoherente en dominios especializados.
- Sesgos desconocidos: no se documenta composicion del dataset ni filtrado de datos.
- Licencia no disponible: no se puede asumir permiso de uso comercial; hay que contactar con el autor antes de cualquier despliegue.
- Requiere Transformers 5 para el tokenizador y anteponer el token de inicio a cada documento; un uso incorrecto degrada la calidad de salida.
- Pesos en float32 (7,4 GB), sin versiones cuantizadas oficiales.
- No se documentan evaluaciones de seguridad, red teaming ni alineacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/glm-5.4-seed1
- Pagina del run: https://pretrainbench.org/run/1126-141234-f663
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Sitio de PreTrainBench: https://pretrainbench.org
