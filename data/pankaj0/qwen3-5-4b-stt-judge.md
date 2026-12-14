# pankaj0/qwen3.5-4b-stt-judge

## Resumen

`pankaj0/qwen3.5-4b-stt-judge` es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen3.5-4B`, publicado por el usuario pankaj0 en Hugging Face. Se trata de un modelo de generacion de texto de la familia Qwen 3.5, con aproximadamente 4.000 millones de parametros, orientado por su nombre a tareas de evaluacion o "judge" sobre transcripciones de voz (STT, speech-to-text), aunque la model card no detalla el dataset ni el procedimiento de entrenamiento.

El modelo se distribuye en formato safetensors y es compatible con `transformers` y `text-generation-inference`, lo que facilita su despliegue en infraestructura estandar de inferencia. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas, y el unico idioma declarado es el ingles.

Su relevancia radica en que ejemplifica el flujo habitual de la comunidad open source: partir de un modelo base reciente (Qwen 3.5, en su variante de 4B) y especializarlo con herramientas como Unsloth y TRL para una tarea concreta. No obstante, la ausencia de documentacion tecnica, benchmarks y detalles del dataset limita seriamente su evaluacion objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, segun el modelo base) |
| Parametros totales | ~4.000 millones (derivado del nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `unsloth/Qwen3.5-4B`, que a su vez pertenece a la familia Qwen 3.5 de Alibaba. La model card indica que el entrenamiento se realizo con Unsloth, una libreria de optimizacion de fine-tuning que la propia card describe como "2x faster" respecto a un entrenamiento convencional, y menciona TRL (la libreria de post-entrenamiento de Hugging Face) entre las etiquetas del repositorio. No se especifica si el ajuste fue mediante SFT, DPO, RLHF u otra tecnica, ni se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas adicionales como decodificacion especulativa o atencion lineal.

No hay informacion sobre innovaciones tecnicas propias del ajuste. Toda la arquitectura subyacente (atencion, normalizacion, posicionamiento, uso de etiquetas think si las hubiera en el modelo base) procede del checkpoint `unsloth/Qwen3.5-4B`, cuyos detalles no se reproducen en esta ficha porque no estan en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen 3.5.
- Evaluacion o juicio de transcripciones de voz (STT), segun sugiere el nombre del repositorio, aunque la model card no describe el formato de entrada ni de salida esperado.
- Razonamiento y generacion de codigo: capacidades tipicas de la familia Qwen, pero no confirmadas en la informacion disponible para este ajuste concreto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion automatizada de transcripciones STT: el modelo puede actuar como juez para puntuar o clasificar la calidad de transcripciones generadas por sistemas de reconocimiento de voz, comparando la salida del ASR con una referencia o aplicando criterios de fidelidad. Es el caso de uso que sugiere el nombre `stt-judge`, aunque el prompt y el esquema de salida no estan documentados.
- Control de calidad en pipelines de subtitulado: integrado como paso de verificacion tras un sistema ASR, el modelo puede marcar segmentos con errores probables (omisiones, sustituciones, palabras inventadas) antes de la publicacion final.
- Filtrado de datos de entrenamiento para ASR: el modelo puede usarse para descartar pares audio-transcripcion de baja calidad en la construccion de datasets, reduciendo el ruido en el corpus de entrenamiento.
- Prototipado rapido de evaluadores LLM-as-a-judge: al ser un modelo de 4B y licencia Apache 2.0, sirve como base para experimentar con rubricas de evaluacion en entornos de investigacion con presupuesto de GPU limitado.
- Despliegue en entornos con recursos modestos: su tamano permite ejecutarlo en una unica GPU consumer con cuantizacion, lo que facilita pruebas locales de pipelines de evaluacion sin depender de APIs externas.
- Generacion de texto general en ingles: puede emplearse como modelo conversacional o de completado en aplicaciones donde el ajuste especifico no degrade las capacidades del base, aunque esto no esta verificado con benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8-9 GB en FP16/BF16 para un modelo de ~4B parametros; aproximadamente 4-5 GB en cuantizacion de 8 bits y 2,5-3,5 GB en cuantizacion de 4 bits (estimaciones basadas en el tamano del modelo, no en mediciones publicadas).
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor con `text-generation-inference` o vLLM; RTX 4090, RTX 4080 o RTX 3090 para inferencia local en FP16.
- GPU consumer: cabe en GPUs con 8 GB o mas de VRAM si se cuantiza a 4 u 8 bits (por ejemplo, RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070). En FP16 completo requiere al menos 12 GB para dejar margen de contexto y overhead.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference` presente en el repo), vLLM (compatible con safetensors), llama.cpp/Ollama si se generan conversiones GGUF a partir de los pesos safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| pankaj0/qwen3.5-4b-stt-judge | ~4B | no disponible | Apache 2.0 | Ajuste fino especifico para juicio STT; sin benchmarks publicados |
| unsloth/Qwen3.5-4B (base) | ~4B | no disponible | Apache 2.0 | Modelo base del que deriva; sin el ajuste especifico |
| Qwen3-4B (generacion anterior) | ~4B | 32K (segun documentacion publica de Qwen3) | Apache 2.0 | Alternativa de la misma familia y tamano; con benchmarks publicados y amplia adopcion |

La comparativa se limita a modelos de la misma familia y tamano porque no hay datos de rendimiento del ajuste que permitan comparar con modelos de otras familias (Llama, Gemma, etc.) en igualdad de condiciones.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, la tecnica de ajuste ni los hiperparametros, lo que impide evaluar el riesgo de sobreajuste o de sesgos introducidos por el ajuste.
- Riesgo de alucinacion: al ser un ajuste de un modelo de ~4B sin benchmarks publicados, no hay evidencia de su fiabilidad en tareas de juicio; en tareas de evaluacion, las alucinaciones pueden traducirse en puntuaciones erroneas.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta verificado y previsiblemente sera inferior.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible; no se debe asumir un contexto largo para tareas de juicio sobre transcripciones extensas.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de un modelo base de terceros conviene revisar tambien las condiciones del checkpoint `unsloth/Qwen3.5-4B`.
- Advertencia de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay una pipeline declarada; se recomienda validar el modelo con un conjunto de pruebas propio antes de integrarlo en cualquier flujo productivo.
- No hay informacion sobre el formato de prompt esperado para la tarea de juicio STT, lo que dificulta su uso directo sin ingenieria inversa.

## Enlaces

- Hugging Face: https://huggingface.co/pankaj0/qwen3.5-4b-stt-judge
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
