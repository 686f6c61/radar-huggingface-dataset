# vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V1-BF16

## Resumen

Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V1-BF16 es un checkpoint derivado de Qwen4-35B-A3B, publicado por el usuario independiente vosldtgbj en Hugging Face. Se trata de un ajuste fino mediante aprendizaje por refuerzo (RL) sobre tareas multiturno de ingenieria de software y terminal, ejecutadas en un entorno aislado (sandbox). El modelo propone acciones, observa los resultados y continua hasta que la tarea puede ser evaluada; cada trayectoria recibe una unica puntuacion final, sin parche de referencia supervisado ni etiquetas de correccion por comando.

El checkpoint es un modelo fusionado independiente en BF16 (33 shards de safetensors, aproximadamente 105,8 GiB) que incorpora el resultado de una unica actualizacion del optimizador sobre adaptadores LoRA de bajo rango. La arquitectura subyacente es un modelo MoE multimodal de tipo `qwen4_moe`: 35B de parametros de lenguaje con unos 3B activos por token, mas unos 20B en embeddings de n-gramas y 2B en prediccion multi-token. El contexto maximo configurado es de 1.048.576 posiciones.

Su relevancia es como material de investigacion: permite comparar directamente el checkpoint V1 con la revision exacta V0 (Qwen/Qwen4-35B-A3B) para estudiar el efecto de un unico lote de entrenamiento por RL en tareas de agentes. No se reporta ninguna evaluacion independiente en held-out, por lo que no debe considerarse un modelo de produccion validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal `Qwen4MoeForConditionalGeneration` (tipo `qwen4_moe`), atencion hibrida Gated DeltaNet + Qwen Sparse Attention |
| Parametros totales | 56.823.261.843 (metadatos del Hub); ~35B de lenguaje + ~20B de embeddings de n-gramas + ~2B de prediccion multi-token |
| Parametros activos | ~3B por token (top 8 de 256 expertos enrutados + 1 experto compartido, ancho intermedio 512) |
| Longitud de contexto | 1.048.576 posiciones configuradas en `config.json` |
| Tipos de cuantizacion | No disponible (el checkpoint publicado esta en BF16; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (33 shards, 113.646.722.552 bytes, ~105,8 GiB) |

Especificaciones adicionales de la arquitectura heredada:

| Componente | Configuracion |
|---|---|
| Pila de lenguaje | 40 capas, ancho oculto 2.048, vocabulario 248.320 |
| Atencion hibrida | 10 repeticiones de 3 capas Gated DeltaNet + 1 capa Qwen Sparse Attention |
| DeltaNet | 16 cabezas de clave y 32 de valor, ancho 128 por cabeza |
| Atencion dispersa | 16 cabezas de consulta, 2 de clave/valor, ancho 256, presupuesto de indexador 2.048 |
| Embeddings de n-gramas | Capa ID 2, vocabulario base 10.000.000, ancho 2.048 |
| Otros componentes | Codificador de vision y componente de prediccion multi-token de una capa |

## Arquitectura y entrenamiento

La arquitectura base combina capas Gated DeltaNet (un mecanismo de atencion lineal recurrente) con capas de Qwen Sparse Attention en un patron de diez repeticiones de tres DeltaNet por cada capa dispersa. El bloque MoE enruta cada token a los 8 mejores de 256 expertos mas un experto compartido. Ademas, el modelo incluye una tabla de embeddings de n-gramas de 10 millones de entradas y un componente de prediccion multi-token, lo que explica la diferencia entre los 35B de lenguaje declarados y los 56,8B de parametros totales del repo.

El entrenamiento de este checkpoint consistio en una unica actualizacion del optimizador sobre adaptadores LoRA de bajo rango inicializados desde cero, partiendo de la revision `c93e56b88723044caa5fb44d752795e41f7a0cc8` de Qwen/Qwen4-35B-A3B. Los datos fueron 512 trayectorias aceptadas, 18.095 llamadas al modelo y 15.218.112 tokens de respuesta aceptados, repartidos en 64 entradas de tarea distintas de 5 conjuntos de datos de Harbor Hub. La senal de recompensa es un unico score final por trayectoria: el aprendiz aumenta o reduce la probabilidad de las acciones aceptadas en relacion con otros intentos de la misma tarea. No se usaron parches de referencia ni etiquetas por comando. El resultado se exporto como pesos Qwen4 ordinarios fusionados; el repositorio excluye estado del optimizador, adaptadores separados, paquetes de tareas, prompts, trayectorias y contenidos del sandbox.

## Capacidades

- Generacion de texto y razonamiento en tareas de ingenieria de software y terminal (foco del ajuste RL).
- Interaccion multiturno con acciones en entorno aislado: proponer comandos, observar resultados y continuar hasta completar la tarea.
- Soporte de tool calling / function calling heredado de la arquitectura base (el entrenamiento RL se realizo sobre interacciones con herramientas).
- Capacidad multimodal de entrada imagen-texto segun el pipeline declarado (`image-text-to-text`) y el codificador de vision retenido, aunque el autor advierte que esta etapa RL no valida calidad de imagen ni video.
- Capacidad de agentes y razonamiento multi-paso, limitada por el limite de llamadas del entrenamiento (sustancialmente inferior a 1M de tokens).
- Capacidades multilingues: no disponible.
- Prediccion multi-token (componente de una capa retenido de la base), sin validacion especifica en este checkpoint.

## Casos de uso

- Investigacion sobre aprendizaje por refuerzo en agentes: comparar V1 con la revision V0 exacta para medir el efecto de un unico lote de actualizacion sobre tareas de software, usando el mismo protocolo de evaluacion en sandbox.
- Reproduccion de experimentos de RL con recompensa final unica: servir el modelo en un entorno de evaluacion propio y generar trayectorias multiturno para estudiar como cambia la probabilidad de acciones aceptadas frente a fallidas.
- Agente de terminal en entornos controlados: el modelo puede encadenar comandos, inspeccionar salidas y decidir el siguiente paso en un sandbox, util para prototipos de automatizacion de tareas de sistema antes de llevar el flujo a un modelo de produccion.
- Generacion y edicion de codigo asistida en pipelines de investigacion: integrar el checkpoint en un bucle de propuesta-verificacion donde un verificador externo puntua el resultado, aprovechando el formato de pesos estandar de transformers.
- Estudio de arquitecturas hibridas DeltaNet + atencion dispersa: el checkpoint permite analizar el comportamiento de un MoE de 35B con contexto configurado de 1M posiciones en tareas de codigo, siempre que se valide el rendimiento real a esas longitudes.
- Base para experimentos de fusion de LoRA: al ser un modelo fusionado en BF16 con linaje V0 a V1 documentado, sirve como referencia para validar metodologias de fusion de adaptadores en modelos MoE grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que es un checkpoint intermedio y que no se reporta ninguna puntuacion de calidad independiente en held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: no establecida por el autor. El checkpoint completo pesa aproximadamente 105,8 GiB en BF16, por lo que la memoria debe cubrir todos los expertos aunque cada token solo active ~3B parametros, mas cache KV, estados recurrentes, buffers de comunicacion y kernels.
- GPU recomendadas: la configuracion de rollout del autor uso paralelismo tensorial y de expertos de 2 sobre un par de H200 por motor, con los embeddings de n-gramas en memoria del host. No se han establecido requisitos minimos.
- GPU de consumo: no disponible; el tamano del checkpoint en BF16 hace inviable su carga completa en GPU de consumo sin cuantizacion, y no se publican variantes cuantizadas.
- Opciones de despliegue: transformers con una version que soporte explicitamente Qwen4 MoE y su tokenizador. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. El autor advierte de revisar los archivos Python de tokenizador y procesador antes de habilitar codigo remoto, y senala diferencias de IDs de tokens entre el tokenizador de referencia (basado en `tiktoken`) y la plantilla retrocompatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V1-BF16 (este) | 56,8B totales, ~3B activos | 1.048.576 configurados | Sin evaluacion independiente reportada | Apache 2.0 | Hugging Face, 23 descargas |
| Qwen/Qwen4-35B-A3B (V0, revision `c93e56b...`) | 56,8B totales, ~3B activos | 1.048.576 configurados | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (modelo base oficial) |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa relevante es con la revision V0 del modelo base, que es el punto de partida exacto de este ajuste. No se dispone de datos de benchmarks de ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio de investigacion: no hay evaluacion independiente en held-out; no debe usarse en produccion sin validacion propia.
- El ajuste RL solo cubrio texto e interacciones con herramientas; no valida calidad de imagen, video, decodificacion especulativa ni comportamiento a un millon de tokens. El limite de llamadas del entrenamiento fue sustancialmente inferior al contexto configurado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero al ser un ajuste de una unica actualizacion sobre un modelo base, hereda los sesgos y riesgos del original.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni validacion de calidad.
- No aplicar de nuevo el adaptador de entrenamiento: el repositorio contiene el modelo ya fusionado; reaplicar el adaptador duplicaria la actualizacion.
- Requisitos de hardware no establecidos: el checkpoint completo (~105,8 GiB en BF16) exige almacenar todos los expertos aunque solo se activen ~3B por token.
- Tokenizador: el tokenizador de referencia usa `tiktoken` y su manejo de tokens especiales puede producir IDs distintos a la plantilla retrocompatible; revisar antes de desplegar.
- El repositorio excluye estado del optimizador, adaptadores, paquetes de tareas, prompts, trayectorias y contenidos del sandbox, por lo que la reproducibilidad completa del entrenamiento no es posible solo con este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vosldtgbj/Qwen4-35B-A3B-Orenda-Harbor-AgentRL-019-V1-BF16
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision V0 usada como punto de partida: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Model card del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/README.md
- Perfil del autor: https://huggingface.co/vosldtgbj
- Paper LoRA (referenciado en los tags): arxiv:2106.09685
- Paper adicional referenciado en los tags: arxiv:2610.11959
