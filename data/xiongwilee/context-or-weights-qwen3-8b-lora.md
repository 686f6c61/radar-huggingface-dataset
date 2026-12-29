# xiongwilee/context-or-weights-qwen3-8b-lora

## Resumen

Context or Weights, Qwen3-8B (LoRA) es un adaptador LoRA de investigación publicado por el usuario xiongwilee sobre el modelo base Qwen/Qwen3-8B. Acompaña al borrador del artículo *Context, Weights, or Both? How Fine-Tuned Tool Agents Handle Unseen Business Rules*, cuyo objetivo es estudiar cómo un agente de herramientas entrenado con ajuste fino aplica reglas de negocio que permanecen en el contexto (el prompt) en lugar de memorizarlas en los pesos.

El adaptador enseña al modelo a consultar un registro, leer la regla en un manual proporcionado en el prompt, aplicarla y escribir solo cuando el usuario ha dado su consentimiento. Las tareas son sintéticas, en chino, y cubren un asistente de compras, un asistente de aprendizaje y pequeñas tareas de programación. El modelo parte de Qwen3-8B (8.000 millones de parámetros, transformer denso) y se distribuye como adaptador PEFT (safetensors) más una copia original en formato MLX; el repositorio ocupa 0,3 GB.

Es relevante porque cuantifica explícitamente el compromiso entre reglas en contexto y reglas en pesos: con reglas nunca vistas en entrenamiento pasa del 23,4 % (Qwen3-8B sin entrenar) al 52,1 %, y con reglas vistas y contenido modificado en el manual alcanza el 92,4 %. El autor advierte de que falla casi la mitad de las tareas con reglas nuevas y de que no se ha medido la capacidad general tras el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA; rank 16, escala 20, sobre 7 proyecciones en las 36 capas |
| Parametros totales | Modelo base de 8.000 millones de parametros (el adaptador LoRA anade un conjunto reducido de matrices de bajo rango; el repositorio pesa 0,3 GB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | Adaptador PEFT en safetensors y adaptador MLX original; existe una version MLX 4-bit publicada por el mismo autor (xiongwilee/context-or-weights-qwen3-8b-mlx-4bit) |
| Idiomas soportados | Chino (zh); no se han probado otros idiomas |
| Licencia | Apache 2.0, siguiendo la licencia de Qwen3-8B |
| Formato de pesos | Safetensors (PEFT) en la carpeta principal, MLX en `mlx/`; tambien hay una version fusionada (xiongwilee/context-or-weights-qwen3-8b-merged) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B (revision base `b968826d9c46dd6066d109eabc6255188de91218`), un transformer denso de 8.000 millones de parámetros. El ajuste fino emplea LoRA con rango 16, escala 20 y 7 proyecciones en las 36 capas. El entrenamiento se realizó con MLX en un único Apple M5 Pro: 300 episodios sintéticos por dominio (900 en total) con reglas constantes y el manual incluido en el prompt, tasa de aprendizaje 1e-5, tamaño de lote 4, 2 épocas (450 pasos) y pérdida calculada únicamente sobre los tokens generados por el modelo.

Los episodios se generaron con ayuda de un asistente de IA y, según el autor, no consta una revisión humana de las tareas muestreadas. El modelo espera el protocolo JSON de herramientas y el system prompt usados en entrenamiento (definidos en `bank/env.py` y `bank/arms.py` del repositorio) y opera en modo no thinking. El adaptador PEFT de la carpeta principal se convirtió desde el adaptador MLX y se comparó tensor a tensor, pero según la model card todavía no se ha ejecutado con la librería PEFT.

## Capacidades

- Generación de texto en chino orientada a tareas con herramientas JSON.
- Tool calling conforme al protocolo JSON de entrenamiento: consulta de registros, lectura de reglas en el prompt y ejecución de escrituras condicionadas al consentimiento del usuario.
- Aplicación de reglas de negocio presentadas en el contexto, incluido el dominio de asistente de compras, asistente de aprendizaje y tareas pequeñas de programación.
- Razonamiento de varios pasos limitado al patrón consultar, leer regla, aplicar y escribir.
- Capacidades multilingües: solo chino verificado; otros idiomas no fueron probados.
- Modo thinking: no soportado en el ajuste (entrenado en modo no thinking); las etiquetas think de Qwen3 no se usan en el protocolo de entrenamiento.

## Casos de uso

- Prototipado de agentes con reglas en contexto: usar el adaptador para evaluar si el modelo aplica políticas incluidas en el prompt sin incorporarlas a los pesos, escenario que motiva el artículo.
- Asistentes de compras en chino: el modelo consulta el registro del producto, lee en el manual la regla de devolución o descuento y solo ejecuta la escritura tras la confirmación explícita del usuario.
- Asistentes de aprendizaje con criterios de corrección en el prompt: permite cambiar los criterios de evaluación en cada sesión sin reentrenar, aunque con las limitaciones de generalización señaladas.
- Tareas pequeñas de programación guiadas por normas: aplicar convenciones o restricciones de estilo incluidas en el manual y ejecutar cambios solo cuando el usuario lo autoriza.
- Investigación sobre ajuste fino de agentes: línea base reproducible para comparar reglas en contexto frente a reglas en pesos (seeds 1001 a 1005, media 53,0 % en reglas no vistas).
- Integración en prototipos con MLX en Apple Silicon: el adaptador MLX permite experimentar en un M5 Pro con `mlx_lm.generate --adapter-path`, útil para pruebas de concepto locales.
- Evaluación de seguridad en escrituras: el autor reporta 0 % de escrituras sin consentimiento en reglas no vistas, frente al 8,3 % del modelo sin entrenar, lo que hace del adaptador una referencia para analizar salvaguardas.

## Benchmarks y rendimiento

Resultados con el manual en el prompt, medidos con el adaptador MLX sobre pesos bf16 (modelo publicado con semilla 1001, elegida antes de ejecutar las pruebas):

| Prueba | Qwen3-8B sin entrenar | Este modelo |
|---|---|---|
| Reglas nunca vistas en entrenamiento (192 tareas) | 23,4 % | 52,1 % |
| Reglas entrenadas sin cambios (288 tareas) | 29,9 % | 94,1 % |
| Reglas entrenadas con contenido cambiado y nuevo manual (288 tareas) | 28,5 % | 92,4 % |

Desglose por dominio en reglas no vistas: compras 57,8 %, aprendizaje 43,8 %, programación 54,7 %. Cinco semillas de entrenamiento de esta configuración puntúan entre 45,8 % y 58,9 % (media 53,0 %).

## Requisitos de hardware

- Inference con el adaptador PEFT: requiere cargar Qwen3-8B en bf16 (aproximadamente 16 GB de pesos) más el adaptador; con cuantización 4-bit se reduce a unos 5-6 GB, aunque la model card no publica cifras de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada; el entrenamiento se hizo en un Apple M5 Pro con MLX.
- Visión de consumo: Qwen3-8B cabe en tarjetas de gama alta de consumo (por ejemplo RTX 4090) en bf16 sin cuantizar o en RTX 3090/4080 con cuantización 8 o 4 bits; cifras exactas no confirmadas.
- Opciones de despliegue: PEFT con Transformers (código incluido en la model card), `mlx_lm` para Apple Silicon, y el repositorio ofrece además una versión fusionada y una cuantización MLX 4-bit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tareas del artículo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3-8B) | 8.000 millones + LoRA | No disponible | 52,1 % reglas nuevas; 94,1 % reglas entrenadas | Apache 2.0 | Hugging Face (PEFT, MLX, fusionado, MLX 4-bit) |
| Qwen3-8B sin ajuste | 8.000 millones | No disponible | 23,4 % reglas nuevas; 29,9 % reglas entrenadas | Apache 2.0 | Hugging Face |
| Otras semillas del mismo ajuste | 8.000 millones + LoRA | No disponible | 45,8 %-58,9 % reglas nuevas | Apache 2.0 | No publicadas |

No hay comparativas con modelos de terceros publicadas en la información disponible.

## Limitaciones y advertencias

- Falla casi la mitad de las tareas con reglas nuevas (52,1 % de éxito); el autor desaconseja usar el modelo sin supervisión.
- Escribe contenido incorrecto con más frecuencia que el modelo sin entrenar en reglas no vistas: 16,1 % de las tareas frente a 9,9 %, en parte porque escribe más a menudo. No realizó escrituras sin consentimiento en esa prueba (8,3 % en el base).
- La mayoría de los errores restantes consisten en reglas aplicadas o calculadas de forma incorrecta.
- La capacidad general tras el entrenamiento no ha sido medida; fuera de estas tareas puede ser peor que el modelo base.
- Solo funciona con el protocolo JSON de herramientas y el system prompt de entrenamiento, y en modo no thinking; otros conjuntos de herramientas, idiomas o documentos de políticas largos no se han probado.
- Las tareas de entrenamiento fueron escritas por un asistente de IA y no consta comprobación humana de las muestras.
- El adaptador PEFT no se ha ejecutado con la librería PEFT: solo se ha verificado la igualdad tensor a tensor con el adaptador MLX evaluado.
- Licencia Apache 2.0 heredada de Qwen3-8B; los pesos son una modificación de aquel modelo.
- Repositorio de código todavía privado en el momento de la publicación; las condiciones de reutilización del código no están disponibles.

## Enlaces

- Adaptador LoRA (PEFT): https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-lora
- Versión fusionada: https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-merged
- Versión MLX 4-bit: https://huggingface.co/xiongwilee/context-or-weights-qwen3-8b-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Código, datos y resultados (repositorio privado por el momento): https://github.com/xiongwilee/context-or-weights
- Contacto del autor: xiongwilee@foxmail.com
