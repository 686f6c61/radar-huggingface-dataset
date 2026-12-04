# tarandar/Open-Jev-2B

## Resumen

Open-Jev-2B es un adaptador LoRA acompanado de una cabeza de decision escalar, entrenado sobre el modelo base Qwen/Qwen3.5-2B. Lo desarrolla el autor tarandar (con artefactos y loader publicados por Zefan-Cai) y su propuesta es poco convencional: en lugar de generar respuestas de forma autorregresiva, el modelo puntua directamente un conjunto de candidatos aportados por el llamador y devuelve decisiones tipadas. Es relevante porque ataca un problema recurrente en produccion, la necesidad de salidas estructuradas y calibradas (clasificacion de intencion, preguntas si/no, niveles ordinales) sin pagar el coste ni la variabilidad de la decodificacion generativa.

El modelo expone tres primitivas: "choice" (probabilidades sobre un conjunto de candidatos y el mas probable), "noul" (probabilidad de si/no) y "score" (probabilidades sobre niveles ordinales y su valor esperado). No es un modelo generativo y una llamada generica con AutoPeftModel no implementa esta interfaz, ya que requiere el loader especifico y la cabeza de decision separada junto con la temperatura guardada.

El checkpoint es un adaptador, no pesos fusionados ni autonomos: exige la revision exacta del modelo y tokenizador upstream Qwen/Qwen3.5-2B (`15852e8c16360a2fea060d615a32b45270f8a8fc`) y el repositorio Open-Jev para cargarse. La ventana de entrada maxima es de 4.096 tokens por candidato puntuado de forma independiente, con rechazo explicito de entradas mas largas en lugar de truncado silencioso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 8, alpha 16) sobre el backbone de texto de Qwen/Qwen3.5-2B, mas cabeza de decision escalar |
| Parametros totales | No disponible (adaptador LoRA sobre base de 2B; el repositorio ocupa 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de entrada por candidato puntuado independientemente |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3.5-2B, sin declarar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA + cabeza escalar) |
| Modelo base | Qwen/Qwen3.5-2B (revision `15852e8c16360a2fea060d615a32b45270f8a8fc`) |
| Libreria | peft |
| Temperatura guardada | 1.518796342858676 (calibrada sobre 512 filas) |

## Arquitectura y entrenamiento

El modelo combina un adaptador LoRA de rango 8 y alpha 16 sobre el backbone de texto de Qwen3.5-2B con una cabeza de decision escalar inicializada a partir del readout preentrenado Yes-minus-No y entrenada de forma conjunta con el adaptador. La interfaz no es generativa: el modelo puntua candidatos suministrados por el llamador y produce distribuciones de probabilidad tipadas. La temperatura de calibracion (1.5188) se ajusto unicamente sobre 512 filas de calibracion.

El entrenamiento consumio 20.204 pasos de optimizador con batch global 4, lo que equivale a 80.816 filas de entrenamiento, una pasada completa sobre el split de entrenamiento congelado `release-v2`. El commit de codigo de entrenamiento es `99e881108c6cacadafd364088505e84975ca43fc` y el manifiesto de datos congelado tiene SHA-256 `56105dc9fc89ef74919f5beb60bb6ae8c6e17bb95699dab59205f67d8b338d97`. El dataset publico redistribuible (`release-v2-redistributable`) contiene 79.116 filas en su split de entrenamiento, excluyendo 1.700 registros originales de `wikispeedia-v1` por falta de permiso de redistribucion, por lo que no es identico byte a byte al conjunto de 80.816 filas usado. La expansion posterior de navegador/dron y cinco corpus de control de extraccion no forman parte de esta mezcla de entrenamiento.

## Capacidades

- Decision de eleccion: devuelve probabilidades sobre un conjunto de candidatos aportado por el llamador y el candidato mas probable.
- Preguntas si/no ("noul"): emite una probabilidad calibrada para una cuestion booleana.
- Puntuacion ordinal ("score"): distribuye probabilidad sobre niveles ordinales suministrados y calcula el valor esperado.
- Salidas tipadas y calibradas: pensadas para integrarse en pipelines que necesitan probabilidades, no texto libre.
- Clasificacion de intencion y enrutamiento: adecuada para tareas discretas con criterios definidos por el llamador.
- Sin generacion autorregresiva: elimina la variabilidad y el coste de la decodificacion, a cambio de requerir candidatos predefinidos.
- Soporte de tool calling / function calling: no disponible como tal; el modelo no ejecuta acciones propuestas.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; solo puntua decisiones individuales.
- Capacidades multilingues: no disponibles declaradas; dependen del backbone Qwen3.5-2B.
- Capacidades especiales: modo de decision tipada, calibracion con temperatura guardada; no se declaran vision ni audio.

## Casos de uso

- Clasificacion de intencion en atencion al cliente: se envian las categorias como conjunto "choice" y el modelo devuelve la probabilidad de cada una; el ejemplo de la model card ("I was charged twice and want a refund") ilustra el enrutamiento hacia facturacion, tecnico u otro.
- Enrutamiento de tickets y triaje: con criterios definidos, el modelo asigna cada entrada a un equipo o cola con una probabilidad asociada, lo que permite umbrales y escalado a revision humana.
- Moderacion binaria: uso de "noul" para preguntas si/no (por ejemplo, si un contenido cumple una politica) con probabilidad calibrada para fijar umbrales.
- Encuestas y satisfaccion (NPS/CSAT): uso de "score" para mapear texto libre a niveles ordinales y calcular el valor esperado, util para agregar respuestas sin generacion.
- Extraccion de decisiones en pipelines de datos: puntuar candidatos predefinidos para etiquetado controlado, con salidas deterministas y auditables.
- Guardrails y validacion previa: comprobar condiciones booleanas antes de permitir una accion en un flujo automatizado, aprovechando que el modelo no ejecuta las acciones propuestas.
- Sistemas de recomendacion discreta: puntuar un conjunto acotado de opciones y ordenarlas por probabilidad.

## Benchmarks y rendimiento

La evaluacion completa cubre 10.532 registros de test y 15.920 OOD (26.452 en total), sin registros perdidos, duplicados ni fallos de inferencia, usando la mezcla congelada original (incluidos los registros Wiki).

| Split | Filas | Correctas duras / filas duras | Precision dura | Precision esperada | NLL | Brier | ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Test | 10.532 | 9.515 / 10.046 | 94,71% | 91,95% | 0,195380 | 0,076117 | 0,011606 |
| OOD | 15.920 | 13.287 / 15.446 | 86,02% | 84,62% | 0,802990 | 0,246450 | 0,105594 |

La precision dura excluye las filas con objetivos suaves. La precision esperada es la masa del objetivo de referencia en el candidato elegido sobre todas las filas y no es una tasa de exito de partida ni de finalizacion de flujo. NLL, Brier y ECE usan todas las filas y la calibracion guardada. No se evaluo una linea base con datos completos, por lo que esta tabla no establece la ganancia del entrenamiento. El paquete original conserva ademas metricas muestreadas de 512 test / 512 OOD en `package/metrics.json`, que no deben confundirse con la tabla anterior.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador sobre un backbone de 2B, la inferencia requiere cargar el modelo base completo mas el adaptador y la cabeza.
- GPU recomendadas: el ejemplo de la model card usa `--device cuda:0` con `--batch-size 1`; no se especifican modelos de GPU concretos.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 2B del backbone, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: servidor propio de Open-Jev (`python -m jev.server`) con `--max-length 4096`, `--batch-size 1` y `--no-prefix-cache`; requiere Transformers 5.10.2 y PEFT 0.19.1 a traves del extra `train`. La cache de prefijos es opcional y esta desactivada en el ejemplo.
- Latencia y throughput: no disponibles. La validacion A/B en GPU con el checkpoint real queda pendiente segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Open-Jev-2B | Adaptador sobre base 2B | 4.096 tokens por candidato | Decision tipada no generativa (LoRA + cabeza escalar) | Apache 2.0 | Hugging Face + loader Open-Jev |
| Qwen/Qwen3.5-2B | 2B | No disponible | LLM generativo base | No disponible | Hugging Face |
| Alternativas de clasificacion/decision | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de una comparativa con benchmarks frente a otros modelos de decision tipada en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base Qwen3.5-2B en la revision exacta y el loader de Open-Jev; una llamada generica con AutoPeftModel no funciona.
- No genera respuestas: solo puntua candidatos aportados por el llamador; no sirve para generacion de texto libre.
- Limite de entrada de 4.096 tokens por candidato; las entradas mas largas se rechazan en lugar de truncarse.
- El servidor devuelve claves declaradas y probabilidades, pero no ejecuta las acciones propuestas; la ejecucion queda del lado del llamador.
- La calibracion se ajusto sobre solo 512 filas, lo que limita la confianza en la calibracion fuera de la distribucion (ECE de 0,1056 en OOD frente a 0,0116 en test).
- El conjunto de datos publico no es identico al usado en entrenamiento (79.116 frente a 80.816 filas), lo que dificulta la reproduccion exacta.
- No se evaluo una linea base con datos completos, por lo que no se demuestra la ganancia del entrenamiento.
- Idiomas soportados no declarados; el comportamiento multilingue depende del backbone.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al no generar texto, el riesgo se traslada a la calibracion de las probabilidades.
- Uso comercial: permitido por Apache 2.0, sujeto a las condiciones del modelo base upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tarandar/Open-Jev-2B
- Repositorio del loader Open-Jev: https://github.com/Zefan-Cai/Open-Jev
- Dataset publico: https://huggingface.co/datasets/ZefanCai/Open-Jev
- Checkpoint de referencia del autor: https://huggingface.co/ZefanCai/Open-Jev-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
