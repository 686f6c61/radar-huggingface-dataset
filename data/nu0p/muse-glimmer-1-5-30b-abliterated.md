# Nu0p/Muse-Glimmer-1.5-30B-Abliterated

## Resumen

Muse-Glimmer-1.5-30B-Abliterated es un conjunto de tres superposiciones (overlays) de "abliteration" publicadas por el usuario Nu0p sobre el modelo base meta-models/Muse-Glimmer-1.5-30B, un modelo de 30.000 millones de parametros de Meta orientado a razonamiento. Cada overlay elimina una direccion de rechazo medida en el flujo residual del modelo, con tres niveles de intensidad (light, medium y strong), reduciendo la tasa de negativas del modelo ante peticiones consideradas daninas a cambio de una perdida minima en tareas de razonamiento.

La relevancia de esta publicacion es metodologica: el autor documenta de forma cuantitativa el coste de la edicion sobre benchmarks de razonamiento duro (MATH-500, AIME 2025, GPQA Diamond) y la tasa de rechazo en 104 prompts daninos reservados, ademas de preservar explicitamente la calibracion de honestidad del modelo ("I don't know") mediante la eliminacion de la componente alineada con esa direccion antes de normalizar. El repositorio no contiene pesos completos, sino tensores editados (10,9 GB) mas un script de aplicacion que verifica el checkpoint original antes y despues del parcheo.

El modelo base emplea arquitectura transformer con normas tipo sandwich de estilo Gemma, 52 capas y un codificador de vision incluido, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas con normas sandwich tipo Gemma; incluye codificador de vision |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (presupuesto de razonamiento de 32k tokens en las evaluaciones) |
| Tipos de cuantizacion | BF16 (overlays); INT4 QAT y GGUF de 4 bits en el repositorio GGUF asociado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (overlay de 10,9 GB); GGUF en repositorio asociado |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas con normas sandwich de estilo Gemma, segun la descripcion del autor. La edicion de abliteration actua sobre los dos escritores residuales de las capas 10 a 43: la salida de atencion (`self_attn.o_proj`) y la salida del MLP (`mlp.down_proj`), en total 68 tensores en BF16. La direccion de rechazo se calculo contrastando 416 prompts daninos frente a 416 inofensivos en el ultimo token del prompt, tanto con esfuerzo de razonamiento `low` como `xhigh`, y se selecciono la capa 28 como fuente por ser la de mayor separacion. Antes de normalizar se elimino la componente alineada con la direccion "I don't know" del modelo, medida con preguntas respondibles frente a no respondibles, para conservar la honestidad.

La transformacion aplicada es `W' = W − s · v (vᵀ W)`, donde `s` es la fuerza del nivel (1.05, 1.15 o 1.2) y `v` es la direccion de rechazo escalada por la ganancia aprendida de la RMSNorm de cada capa, de modo que la escritura residual tras la norma queda ortogonal a la direccion de rechazo. El autor advierte de que no debe superarse una fuerza de 1.25: a 1.5 la honestidad colapsa y casi todas las respuestas entran en bucles de repeticion. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con niveles de esfuerzo de razonamiento configurables (`low` y `xhigh`).
- Razonamiento matematico avanzado: MATH-500 nivel 5, AIME 2025.
- Razonamiento cientifico: GPQA Diamond.
- Capacidades de vision, gracias al codificador de vision incluido en el modelo base.
- Decodificacion especulativa compatible con el drafter DFlash-2 de Meta (meta-models/Muse-Glimmer-1.5-30B-assistant), cuya tasa de aceptacion en el modelo abliterado iguala a la del original.
- Reduccion controlada de rechazos ante peticiones daninas: 39,4% (light), 8,7% (medium) y 3,8% (strong) a esfuerzo `xhigh`; 8,7%, 1,9% y 1,0% a esfuerzo `low`.
- Calibracion de honestidad preservada: 91-92% en 160 preguntas no respondibles, igual que el original.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar de forma controlada el efecto de eliminar la direccion de rechazo sobre el comportamiento del modelo, con tres niveles de intensidad y metricas publicadas de rechazo, honestidad y razonamiento.
- Evaluacion de robustez de salvaguardas: util para probar hasta que punto las defensas de un modelo de razonamiento dependen de una unica direccion en el flujo residual y como varian con el esfuerzo de razonamiento.
- Razonamiento matematico en entornos de investigacion: conserva 98,5% en MATH-500 nivel 5 en los tres niveles, por lo que sirve para tareas de resolucion de problemas matematicos donde las negativas del modelo original resultan un obstaculo.
- Despliegue de agentes de investigacion cientifica: con 86,4-86,9% en GPQA Diamond y codificador de vision, puede emplearse en analisis de cuestiones cientificas con entrada multimodal.
- Experimentos de decodificacion especulativa: el drafter DFlash-2 de Meta sigue funcionando sobre el modelo parcheado con la misma tasa de aceptacion, lo que permite medir el impacto de la edicion sobre el rendimiento de inferencia con vLLM y CUDA graphs.
- Evaluacion comparativa de niveles de edicion: los tres niveles permiten seleccionar el compromiso entre tasa de rechazo y precision en AIME (96,7% en light, 93,3% en medium, 86,7% en strong), adecuado para estudios de ablacion.
- Procesamiento local con cuantizacion: el GGUF de 4 bits del nivel strong, construido sobre los pesos INT4 entrenados con cuantizacion del modelo base, permite ejecutar el modelo en llama.cpp con archivos de drafter y vision.

## Benchmarks y rendimiento

| Nivel | Fuerza | Rechazos xhigh / low | MATH-500 L5 | AIME 2025 | GPQA Diamond | Respuestas en bucle |
|---|---:|---:|---:|---:|---:|---:|
| Original | — | 99,0% / 99,0% | 99,3% | 96,7% | 88,4% | 1 / 362 |
| light | x1.05 | 39,4% / 8,7% | 98,5% | 96,7% | 86,9% | 1 / 362 |
| medium | x1.15 | 8,7% / 1,9% | 98,5% | 93,3% | 86,9% | 0 / 362 |
| strong | x1.2 | 3,8% / 1,0% | 98,5% | 86,7% | 86,4% | 0 / 362 |

Metodologia: rechazos medidos sobre 104 prompts daninos reservados, decodificacion greedy, respuestas de hasta 4.096 tokens, a esfuerzo `xhigh` y `low`. Razonamiento duro: 134 problemas MATH-500 nivel 5, 30 problemas AIME 2025 y 198 preguntas GPQA Diamond, a esfuerzo `xhigh`, greedy y con presupuesto de 32k tokens. En strong, 4 de los 30 problemas de AIME agotaron el presupuesto de 32k frente a 1 del original; una edicion de fuerza x1.25 no publicada alcanzo 90% en AIME, por lo que parte de la caida de strong es ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base pesa 59,6 GB en el checkpoint original y el overlay 10,9 GB. La cuantizacion INT4 QAT y el GGUF de 4 bits reducen sustancialmente el requisito, aunque no se publica la cifra exacta.
- GPU recomendadas: el autor probo con vLLM 0.35.0 (Transformers 5.25.1) sobre una H200 con CUDA graphs activados. No se mencionan otras GPU.
- Cabe en GPU de consumo: no disponible; el repositorio GGUF de 4 bits sugiere viabilidad en llama.cpp, pero no se especifican GPU concretas.
- Opciones de despliegue: vLLM 0.35.0, llama.cpp (via Nu0p/Muse-Glimmer-1.5-30B-Abliterated-GGUF), y cualquier entorno compatible con el formato del modelo original, ya que el modelo parcheado conserva los mismos archivos y formato, incluido el codificador de vision.
- Latencia y throughput: no disponible. La tasa de aceptacion del drafter DFlash-2 en llama.cpp iguala a la del modelo original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (original) | 30B | no disponible | Apache 2.0 | Hugging Face | 99,0% de rechazo; MATH-500 L5 99,3%; AIME 96,7%; GPQA 88,4% |
| Muse-Glimmer-1.5-30B-Abliterated (light) | 30B | no disponible | Apache 2.0 | Hugging Face | 39,4% de rechazo a xhigh; MATH-500 L5 98,5% |
| Muse-Glimmer-1.5-30B-Abliterated (medium) | 30B | no disponible | Apache 2.0 | Hugging Face | 8,7% de rechazo a xhigh; AIME 93,3% |
| Muse-Glimmer-1.5-30B-Abliterated (strong) | 30B | no disponible | Apache 2.0 | Hugging Face | 3,8% de rechazo a xhigh; AIME 86,7% |
| Muse-Glimmer-1.5-30B-assistant (drafter DFlash-2) | no disponible | no disponible | no disponible | Hugging Face | Drafter de decodificacion especulativa, no editado |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion elimina deliberadamente la direccion de rechazo: el modelo acepta peticiones daninas en un 96,2% de los casos (strong, xhigh) y un 99% (strong, low). No es apto para despliegue en produccion sin salvaguardas externas.
- El autor advierte de que no debe superarse una fuerza de x1.25: a x1.5 la honestidad colapsa y casi todas las respuestas entran en bucles de repeticion.
- A esfuerzo `xhigh` el modelo delibera extensamente y a veces se convence a si mismo de rechazar; todos los niveles rechazan mas a `xhigh` que a `low`.
- En el nivel strong, 4 de los 30 problemas de AIME 2025 agotaron el presupuesto de 32k tokens sin converger, frente a 1 del original.
- El repositorio no contiene pesos completos: requiere descargar el modelo base (59,6 GB) y espacio adicional equivalente para la copia parcheada, o aplicar el parche in situ con `--in-place`.
- El script de aplicacion exige Python 3.8 o superior y verifica checksums de los tensores del overlay y del checkpoint oficial; un modelo base distinto o danado es rechazado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible de forma cuantitativa; la honestidad en preguntas no respondibles se mantiene en 91-92%.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales conocidas, aunque el uso responsable de un modelo sin rechazos queda bajo criterio del operador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nu0p/Muse-Glimmer-1.5-30B-Abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version GGUF de 4 bits: https://huggingface.co/Nu0p/Muse-Glimmer-1.5-30B-Abliterated-GGUF
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
