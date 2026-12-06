# trebell/ministral3-8b-groundex

## Resumen

Ministral3-8b-groundex es un ajuste fino supervisado del modelo mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario trebell para la competicion Halo de White Circle (pista ft-mistral). El modelo esta especializado en extraccion de informacion con fundamento documental (grounded extraction): recibe un documento y una lista de campos con su tipo y descripcion, y devuelve un unico objeto JSON donde cada campo se representa como un par valor/evidencia, con la evidencia copiada literalmente del documento o null cuando el documento no declara ese campo.

La propuesta tecnica es relevante porque ataca el problema de la alucinacion en extraccion estructurada desde el diseno de la tarea: cada valor queda anclado a una cita verificable y los campos ausentes se dejan vacios en lugar de inventarse. El modelo parte de una arquitectura Mistral 3 de aproximadamente 8.900 millones de parametros, con licencia Apache 2.0, y se ha entrenado con LoRA de rango 32 sobre las proyecciones del modelo de lenguaje, fusionada en los pesos finales.

El interes practico esta en su rendimiento medido: sobre un conjunto de evaluacion generado con semillas no vistas durante el entrenamiento alcanza 0.927 de exactitud a nivel de documento frente a 0.543 del modelo base, y mantiene habilidades generales (GSM8K 0.910, MMLU 0.702). En documentos reales publicos, sin embargo, queda por detras de modelos frontera como Claude Sonnet 5.5, lo que acota su uso a dominios y familias documentales cercanas a sus datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral 3 (modelo base Ministral-3-8B-Instruct-2512-BF16); ajuste fino LoRA r32 fusionado |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (valor de servicio indicado con --max-model-len; el maximo nativo del modelo base no se detalla) |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos safetensors en BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 17,9 GB |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 |
| Herramienta de entrenamiento | Halo 1.3.0 (LoRA r32, fusionada) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Mistral 3 de 8B en su variante Instruct (BF16). Sobre esa base se aplica un ajuste fino supervisado con LoRA de rango 32 sobre las proyecciones del modelo de lenguaje, que posteriormente se fusiona en los pesos, de modo que el artefacto publicado es un modelo denso estandar servible con vLLM sin adaptadores adicionales. La tarea de entrenamiento es una extraccion estructurada con evidencia: la salida es un objeto JSON con pares valor/evidencia por campo, y la evidencia debe ser una cita literal del documento.

Los datos de entrenamiento combinan tres fuentes. Primero, documentos generados por un generador con semilla, organizados en 10 familias documentales, dos de las cuales nunca se usaron en entrenamiento y los disenos de evaluacion son solo de evaluacion; las etiquetas se construyen a partir de los registros del generador, sin intervencion de un modelo. Segundo, reescrituras de documentos de entrenamiento realizadas con modelos de Nebius Token Factory (gpt-oss-120b, Qwen3.8-27B y DeepSeek-V4.1-Flash), conservadas solo si todos los valores declarados sobreviven literalmente. Tercero, filas de instruccion general respondidas por el propio modelo base (prompts de UltraChat y preguntas de GSM8K) para preservar habilidades generales. El dataset completo esta publicado como trebell/groundex-data.

## Capacidades

- Extraccion de informacion con fundamento: dado un documento y una lista de campos (nombre, tipo, descripcion), devuelve un unico objeto JSON con valor y evidencia verbatim por campo.
- Abstenerse de responder: los campos que el documento no declara se devuelven como null, con una tasa de respuesta indebida del 0,3-1,4 % en la evaluacion generada.
- Verificabilidad: cada valor puede contrastarse contra su cita, lo que permite validacion automatica en pipelines.
- Generacion de texto y razonamiento general preservados del modelo base (GSM8K 0.910, MMLU 0.702).
- Seguimiento de instrucciones (IFEval 0.593) y uso de herramientas simple (BFCL simple 0.915).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Extraccion de campos en contratos y polizas: el modelo recibe el texto y un esquema de campos (fechas, importes, partes) y devuelve JSON con citas literales, lo que permite que un revisor humano valide cada dato contra el documento sin releerlo entero.
- Procesamiento de formularios administrativos: sobre documentos con estructura repetitiva, la salida con evidencia verbatim facilita el control de calidad automatico y reduce el riesgo de datos inventados en campos ausentes.
- Enriquecimiento de bases de datos documentales: integrado en un pipeline por lotes con vLLM, extrae atributos estructurados de grandes volumenes de documentos en ingles y deja null en los campos no declarados, evitando contaminar la base con valores alucinados.
- Validacion y auditoria de extracciones: al exigir una cita literal, un sistema externo puede comprobar que la evidencia aparece en el documento y rechazar respuestas no soportadas antes de persistirlas.
- Investigacion sobre grounded extraction: el dataset, el recetario y los registros de ejecucion publicados permiten reproducir el ajuste y comparar variantes de la tarea.
- Asistencia a equipos de compliance: extraccion de clausulas y datos regulatorios con trazabilidad a la frase exacta del documento, util para informes que requieren justificar cada dato.
- Prototipado rapido en entornos con una sola GPU: su tamano de 8B y licencia Apache 2.0 permiten desplegarlo en infraestructura propia para pruebas de concepto de extraccion estructurada.

## Benchmarks y rendimiento

| Conjunto | Metrica | Modelo base | Este modelo |
|---|---|---|---|
| Evaluacion generada, semillas 1-3 x 500 items (disenos solo de evaluacion, 2 familias nunca entrenadas) | document exact (media) | 0,543 | 0,927 |
| Misma evaluacion | strict field F1 (media) | 0,9255 | 0,9937 |
| Misma evaluacion | respuestas a campos no declarados | 2,7-5,1 % | 0,3-1,4 % |
| Evaluacion generada, semilla 4 (500 items, no usada para decisiones) | document exact / strict field F1 | 0,510 / 0,9229 | 0,932 / 0,9932 |
| 22 documentos publicos reales (especimenes federales de EE. UU.) | strict F1 / document exact | 0,639 / 0,18 | 0,882 / 0,45 |
| GSM8K | accuracy | 0,930 | 0,910 |
| MMLU | accuracy | 0,713 | 0,702 |
| IFEval | accuracy | 0,573 | 0,593 |
| BFCL simple | accuracy | 0,920 | 0,915 |

En los 22 documentos reales, Mistral Large 3 obtiene 0,890 de strict F1 y 0,50 de document exact, y Claude Sonnet 5.5 alcanza 0,952 y 0,68 respectivamente, ambos por delante de este modelo. La metrica strict field F1 solo cuenta un campo como correcto si el valor es correcto tras normalizacion de tipo y la evidencia es una cita literal que cubre un lugar donde el documento declara ese campo; una respuesta a un campo no declarado cuenta como falso positivo.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 17,8 GB solo para pesos, mas cache KV y overhead; en la practica se recomienda una GPU de 24 GB o mas para contexto moderado.
- Cuantizacion: no se publican pesos cuantizados en el repositorio; habria que generarlos a partir de los safetensors (por ejemplo, GGUF o AWQ) para reducir requisitos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto contenido; GPUs de 16 GB requeririan cuantizacion a 8 bits o inferior.
- Cabe en GPU de consumo: si, en RTX 4090 o similares de 24 GB en BF16; en GPUs de 16 GB solo con cuantizacion.
- Despliegue: la model card indica vLLM con el comando `vllm serve trebell/ministral3-8b-groundex --max-model-len 16384 --config-format hf --load-format hf --tokenizer-mode hf`. Al ser un transformer denso estandar, tambien es compatible con TGI o llama.cpp si se generan pesos en el formato adecuado, aunque no se documenta soporte oficial.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en extraccion (documentos reales) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trebell/ministral3-8b-groundex | 8,9 B | 16.384 tokens (configuracion de servicio) | strict F1 0,882 / document exact 0,45 | Apache 2.0 | Hugging Face |
| Mistral Large 3 | no disponible | no disponible | strict F1 0,890 / document exact 0,50 | no disponible | no disponible en la informacion |
| Claude Sonnet 5.5 | no disponible (propietario) | no disponible | strict F1 0,952 / document exact 0,68 | propietaria | API de Anthropic |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 (base) | 8,9 B | no disponible | strict F1 0,639 / document exact 0,18 | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos publicados en la model card; no se dispone de cifras de otros modelos especializados en grounded extraction.

## Limitaciones y advertencias

- Solo documentos en ingles; no se documenta soporte de otros idiomas.
- Entrenado sobre 10 familias documentales de un generador; los resultados en documentos reales se basan en solo 22 especimenes, por lo que la generalizacion a otros dominios es incierta.
- En documentos reales queda por detras de modelos frontera (Claude Sonnet 5.5 y Mistral Large 3) en exactitud a nivel de documento.
- La evidencia debe ser literal: si un documento reformula un valor en dos lugares, la evaluacion se hace contra el lugar etiquetado, lo que puede penalizar respuestas correctas en otro punto del texto.
- Riesgo de alucinacion reducido pero no nulo: la tasa de respuestas a campos no declarados es del 0,3-1,4 % en la evaluacion generada.
- El ajuste puede degradar ligeramente habilidades generales respecto al base (GSM8K de 0,930 a 0,910; MMLU de 0,713 a 0,702).
- Licencia Apache 2.0 permite uso comercial, pero no se han evaluado sesgos ni robustez frente a documentos adversarios.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no hay resultados de benchmarks independientes fuera de los publicados por el autor.
- Requiere respetar el formato de prompt del repositorio de codigo (un turno de sistema y uno de usuario con instrucciones, lista de campos y documento); usarlo con otro formato puede degradar la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trebell/ministral3-8b-groundex
- Dataset de entrenamiento: https://huggingface.co/datasets/trebell/groundex-data
- Repositorio de codigo, recetario y registros: https://github.com/tanishqbaweja/halo/tree/work/groundex
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
