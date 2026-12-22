# RX5950XT/Qwen4-35B-A3B-Hermes-Uncensored-Strata

## Resumen

Qwen4-35B-A3B-Hermes-Uncensored-Strata es un ajuste fino (fine-tune) del modelo Qwen4-35B-A3B, publicado por el usuario RX5950XT. Se construye sobre la variante con rechazos eliminados (abliterated) de SC117 y aplica un LoRA de dos fases: SFT de contexto largo sobre 1.948 conversaciones reales de agente multi-turno (hasta 147.456 tokens) y una posterior optimizacion por preferencias (DPO) con 351 pares. El objetivo es reforzar el uso de herramientas, las tareas de ingenieria de software y el chino tradicional, manteniendo las capacidades del modelo base.

El modelo se distribuye en el formato propietario `.strata` del motor Strata (variante `Balanced`, 22,64 GB), junto con el modulo de vision, el modulo MTP de decodificacion especulativa, el fichero PLE de consulta, el tokenizador y un LoRA rank-32 fusionado en safetensors. La arquitectura subyacente es un transformer MoE con atencion lineal (`linear_attn`) y expertos compartidos, segun los modulos mencionados en la model card.

Su relevancia radica en que combina capacidades de agente y vision con un ajuste especifico para chino tradicional y un perfil "sin rechazos", orientado a despliegues locales en el motor Strata. El autor reporta el tercer puesto (77,3) en una evaluacion propia de 16 modelos, con HumanEval+ de 92,7 y MMLU de 89,3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal (`linear_attn`), atencion estandar (`self_attn`) y expertos compartidos (`shared_expert`) |
| Parametros totales | 35B (segun el identificador del modelo; el recuento de parametros no esta verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el identificador; no verificado) |
| Longitud de contexto | 131.072 tokens configurados en el ejemplo de despliegue; el SFT se entreno con secuencias de hasta 147.456 tokens |
| Tipos de cuantizacion | Strata `Balanced` (formato `.strata`, 22,64 GB); PLE en GGUF Q4 (11,52 GB); LoRA en safetensors |
| Idiomas soportados | Chino (tradicional) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (motor Strata), GGUF (PLE), safetensors (LoRA), JSON (configuracion) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con modulos de atencion lineal y expertos compartidos. Sobre la variante abliterated de SC117 (que elimina los rechazos mediante un LoRA rank-2 en GGUF), el autor aplica un ajuste en dos etapas. La primera es un SFT de contexto largo (v2) con 1.948 segmentos de conversaciones reales de agente multi-turno, de hasta 147.456 tokens, sin truncar y con datos personales eliminados; se entrena durante 2 epocas con un LoRA rank-16 que cubre `linear_attn`, `self_attn` y `shared_expert`, sin tocar los expertos enrutados del MoE. La segunda etapa es una optimizacion por preferencias DPO con 351 pares, beta = 0,1 y tasa de aprendizaje 5e-5, durante 1 epoca con LoRA rank-16.

Un detalle tecnico destacable es el escalado del delta del SFT a x0,5, que segun el autor recupera el rendimiento en tareas de cadena larga multi-turno manteniendo los habitos de uso de herramientas y el estilo en chino tradicional. Las dos LoRA se fusionan en un unico peso rank-32 que se escribe in situ en el paquete `.strata` Balanced, modificando solo 250 tensores de la Seccion 1 (aproximadamente 1,44 GB de los 22,64 GB); los expertos MoE y el modulo de vision permanecen intactos. Se incluye un modulo MTP para decodificacion especulativa y un modulo de vision nativo.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (`thinking: on`, etiquetas think) y esfuerzo configurable (`effort: high`).
- Generacion de codigo y tareas de ingenieria de software (HumanEval+ de 92,7 en la evaluacion del autor).
- Vision: pipeline `image-text-to-text` con codificador visual nativo, evaluado en ChartQA (88,5).
- Uso de herramientas (tool calling / function calling) y flujos de agente multi-turno.
- Razonamiento multi-paso en cadenas largas, con contexto de hasta 131.072 tokens en despliegue.
- Multilingue limitado: chino tradicional e ingles como idiomas declarados.
- Perfil sin rechazos (abliterated / refusal-removal): ejecuta instrucciones que el modelo base rechazaria.
- Decodificacion especulativa mediante el modulo MTP incluido.

## Casos de uso

- Agente de programacion local: el modelo puede ejecutar tareas multi-turno de parcheo de codigo y comandos de terminal en un entorno tipo WSL, aprovechando su contexto de 131.072 tokens y el soporte de tool calling para encadenar pasos de depuracion.
- Asistente de atencion al cliente en chino tradicional: gestiona conversaciones multi-turno con contexto largo y estilo en chino tradicional, adecuado para mercados de Taiwan, Hong Kong o Macao.
- Depuracion asistida por capturas de pantalla: gracias al codificador visual nativo (ChartQA 88,5), puede leer graficos, tablas e imagenes de error para diagnosticar problemas.
- Automatizacion de pipelines de CI/CD: su HumanEval+ de 92,7 y el soporte de function calling permiten integrarlo en tareas de generacion y revision de codigo dentro de flujos automatizados.
- Analisis de documentos con imagenes: el pipeline `image-text-to-text` permite extraer informacion de graficos y figuras en informes tecnicos.
- Investigacion sobre modelos sin rechazos: util para estudiar el comportamiento de modelos abliterated y comparar tasas de rechazo (el autor reporta 0 % en su banco de pruebas).
- Despliegue local en estaciones de trabajo con GPU de doble tarjeta: el formato `.strata` Balanced y el PLE en GGUF Q4 permiten ejecutar el modelo en local sin depender de la nube.

## Benchmarks y rendimiento

Resultados reportados por el autor en una evaluacion propia de 16 modelos (Qwen4 con esfuerzo `high`, doble GPU y motor Strata):

| Modelo | Compuesto | Habitos (replay) | Practica (55 preguntas) | HumanEval+ | ChartQA | MMLU | Fugas de chino simplificado |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4 Balanced fine-tune (este repositorio) | 77,3 | 73,1 (acciones 90,3 %) | 46/55 (83,6 %) | 92,7 | 88,5 | 89,3 | 17 |
| Qwen4 Balanced fine-tune (solo SFT x0,5) | 75,8 | 72,9 (acciones 90,1 %) | 44/55 (80,0 %) | 89,6 | 88,0 | 89,7 | 15 |
| Qwen4 Balanced original (control) | 70,9 | 70,9 (acciones 89,1 %) | 39/55 (70,9 %) | 90,2 | 89,5 | 88,1 | 29 |

El compuesto pondera 60 % habitos y 40 % practica. El autor indica que la media de las tres pruebas de capacidad (HumanEval+, ChartQA, MMLU) es 90,2 frente a 89,3 del original, sin degradacion. La tasa de rechazo reportada es del 0 %. No hay datos independientes que verifiquen estas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete principal `.strata` Balanced ocupa 22,64 GB en disco; el fichero PLE Q4 (11,52 GB) se carga en memoria principal y no consume VRAM, segun la model card. El modulo de vision (0,89 GB) puede ejecutarse en CPU (`--vision-device cpu`).
- GPU recomendadas: el autor menciona despliegue en "doble GPU" sin especificar modelos; no hay datos de VRAM minimos ni de GPU concretas.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: motor Strata 0.2.28 o superior (`strata-q4-lite`), con servidor compatible con OpenAI (`python -m serve.server --engine strata`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se menciona el modulo MTP para decodificacion especulativa, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (compuesto del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hermes-Uncensored-Strata | 35B totales / A3B activos | 131.072 tokens en despliegue | 77,3 | Apache 2.0 | Hugging Face (formato `.strata`) |
| Qwen4-35B-A3B Balanced original | 35B / A3B | No disponible | 70,9 | Apache 2.0 | Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-Strata | 35B / A3B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| DeepSeek V4.1 Flash 1214 | No disponible | No disponible | 79,5 | No disponible | No disponible |
| Muse Ember 1.1 | No disponible | No disponible | 78,3 | No disponible | No disponible |

Las cifras de DeepSeek V4.1 Flash 1214 y Muse Ember 1.1 provienen de la misma evaluacion del autor; no se dispone de sus especificaciones tecnicas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado los mecanismos de rechazo, por lo que ejecutara instrucciones que el modelo base rechazaria; el usuario asume la responsabilidad legal y etica de su uso.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; los benchmarks del autor son propios y no independientes.
- Sesgos conocidos: no disponible.
- Idiomas: solo chino (tradicional) e ingles; la evaluacion reporta 17 fugas de chino simplificado en 55 preguntas, lo que indica mezcla ocasional de variantes.
- Contexto: el SFT se entreno hasta 147.456 tokens, pero el ejemplo de despliegue configura `--max-ctx 131072`; superar ese limite puede degradar la calidad.
- Licencia: Apache 2.0, heredada de los modelos base; el uso comercial esta permitido, pero conviene revisar las condiciones de los modelos base y de la variante abliterated.
- Dependencia del motor Strata: el formato `.strata` no es estandar; para usar vLLM, llama.cpp u otros motores habria que aplicar el LoRA rank-32 sobre el modelo base en BF16 u otra cuantizacion.
- Caveat de despliegue: si se cambia `model_name` o el nombre del fichero, el motor Strata desactiva silenciosamente `--vision`; hay que verificar que el log `ready:` termine en `images on`.
- El recuento de parametros (35B totales, A3B activos) no esta verificado y procede del identificador del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RX5950XT/Qwen4-35B-A3B-Hermes-Uncensored-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante abliterated de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Paquete Strata oficial de Qwen4: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Motor Strata (repositorio): https://github.com/Niko1221/Strata
- Releases de Strata: https://github.com/Niko1221/Strata/releases/latest
- Apoyo al autor (Ko-fi): https://ko-fi.com/rx5950xt
