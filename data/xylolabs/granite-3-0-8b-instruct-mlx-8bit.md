# Xylolabs/granite-3.0-8b-instruct-MLX-8bit

## Resumen

Xylolabs/granite-3.0-8b-instruct-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo ibm-granite/granite-3.0-8b-instruct de IBM, un transformer decoder-only denso de aproximadamente 8.170 millones de parametros. El modelo original esta disenado para generacion de texto conversacional, razonamiento, codigo y tareas de instruccion, y esta publicado bajo licencia Apache 2.0. Esta version concreta la produce el usuario Xylolabs mediante cuantizacion afina de 8 bits con grupo de 64, manteniendo normas, escalas y sesgos en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B en hardware Apple Silicon con memoria unificada modesta (desde 16 GB), manteniendo una fidelidad muy alta respecto al modelo de referencia BF16. Segun la model card, la divergencia KL media en WikiText-2 es de 0,001185 con un 98,24% de acuerdo en el token top-1, y en prosa reservada de 0,001221 con un 97,99% de acuerdo. Esto lo convierte en una opcion practica para desarrollo local en Mac, prototipado y despliegue en entornos sin GPU dedicada.

El modelo base Granite 3.0 8B Instruct es un modelo denso de 8B con una ventana de contexto de 32K tokens en la configuracion documentada para esta cuantizacion (aunque en equipos de 16 GB se recomienda limitar a 8K). Esta orientado a aplicaciones empresariales, con soporte de tool calling y capacidades multilingues, y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Granite 3.0 8B Instruct) |
| Parametros totales | 8.170.848.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (8K recomendado en equipos de 16 GB) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64; normas, escalas y sesgos en BF16 (existe variante 4-bit OBS del mismo autor) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Granite 3.0 es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de IBM con 8.170 millones de parametros, entrenado por IBM para tareas de instruccion y conversacion. Esta version no ha sido reentrenada: es una cuantizacion post-entrenamiento del checkpoint ibm-granite/granite-3.0-8b-instruct (revision 5af56291). La cuantizacion aplica un esquema affine de 8 bits con tamano de grupo 64, manteniendo en BF16 las normas, escalas y sesgos para preservar la estabilidad numerica. El autor publica ademas una variante de 4 bits calibrada con OBS (Hessian), lo que sugiere que el flujo de trabajo incluye calibracion basada en datos para las versiones de baja precision.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones arquitectonicas especificas mas alla de las propias del modelo Granite 3.0. La innovacion tecnica de esta publicacion concreta es la evaluacion de fidelidad de la cuantizacion: el autor reporta divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en un conjunto de prosa reservada, lo que permite cuantificar la perdida de calidad introducida por la cuantizacion de 8 bits.

## Capacidades

- Generacion de texto conversacional multi-turno en el modelo base.
- Razonamiento y respuesta a instrucciones.
- Generacion de codigo y tareas de programacion (capacidad heredada del modelo base Granite 3.0).
- Matematicas y resolucion de problemas (heredado del modelo base).
- Soporte de tool calling / function calling en el modelo base.
- Capacidades multilingues en el modelo base (idiomas concretos no disponibles en la informacion proporcionada).
- Ejecucion local en Apple Silicon mediante la libreria MLX (mlx_lm).
- No se documentan capacidades de vision ni audio en la informacion proporcionada.

## Casos de uso

- Desarrollo local en Mac: ejecutar el modelo con `mlx_lm.generate` o `mlx_lm.server` en un MacBook con 16 GB de memoria unificada para prototipar asistentes conversacionales sin depender de la nube, limitando el contexto a 8K.
- Asistente de codigo en el editor: integrar el modelo como backend local de autocompletado y explicacion de codigo, aprovechando la fidelidad del 8-bit (98,24% de acuerdo top-1 en WikiText-2) para mantener calidad cercana al BF16.
- Atencion al cliente automatizada: gestionar conversaciones multi-turno con contexto de hasta 32K tokens en equipos de 24 GB o mas, adecuado para historiales de soporte largos.
- Procesamiento por lotes de documentos: resumir y extraer informacion de textos largos en un Mac Studio con 64-128 GB, donde el contexto de 32K y el tamano de 8,68 GB dejan margen para lotes.
- Agentes con tool calling: usar el modelo como planificador local en pipelines de agentes que invocan APIs, gracias al soporte de function calling del modelo base.
- Evaluacion y experimentacion en investigacion: comparar el comportamiento del 8-bit frente al BF16 usando las metricas KL y top-1 publicadas, como referencia para estudios de cuantizacion.
- Despliegue en entornos sin GPU dedicada: servir el modelo en Mac mini o Mac Studio como endpoint de generacion de texto para equipos pequenos.

## Benchmarks y rendimiento

La model card no reporta benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si reporta metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,68 GB | 0,001185 | 98,24% | 0,001221 | 97,99% |
| Xylolabs MLX 4-bit (OBS) | 5,99 GB | 0,032784 | 92,45% | 0,026210 | 91,43% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 8,68 GB de pesos; con overhead de contexto y runtime, se recomienda al menos 16 GB de memoria unificada.
- Equipos Apple Silicon soportados segun la model card:
  - 16 GB (MacBook Air / Mac mini): cabe, contexto recomendado 8K.
  - 24 GB, 36 GB, 48 GB, 64 GB, 128 GB, 256 GB (MacBook Pro / Mac Studio): cabe, contexto 32K.
- GPU dedicadas: no aplica; esta cuantizacion esta pensada para MLX en Apple Silicon. Para CUDA se deberia usar el modelo base o cuantizaciones GGUF/AWQ equivalentes.
- Opciones de despliegue: libreria MLX (`mlx_lm.generate`, `mlx_lm.server`). No se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-MLX-8bit | 8,17B | 32K | MLX 8-bit, Apple Silicon | Apache 2.0 | Hugging Face |
| Xylolabs/granite-3.0-8b-instruct-MLX-4bit | 8,17B | 32K | MLX 4-bit OBS, Apple Silicon | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.0-8b-instruct (base) | 8,17B | 32K | safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de benchmarks de tareas para comparar el rendimiento frente a otras familias de modelos del mismo tamano.

## Limitaciones y advertencias

- La cuantizacion de 8 bits introduce una perdida minima pero no nula de calidad: 98,24% de acuerdo top-1 en WikiText-2 y 97,99% en prosa reservada, con divergencia KL de aproximadamente 0,0012.
- El modelo hereda los sesgos y riesgos de alucinacion del modelo base Granite 3.0 8B Instruct; no se documentan mitigaciones adicionales en esta publicacion.
- La ventana de contexto practica depende del hardware: en equipos de 16 GB se recomienda limitar a 8K tokens.
- Los idiomas soportados no estan documentados en la informacion proporcionada; conviene verificar el comportamiento multilingue del modelo base antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribuir correctamente al modelo base de IBM.
- El formato MLX limita el despliegue a Apple Silicon; no es portable directamente a CUDA sin conversion.
- El repositorio tiene pocas descargas (61) y ningun like en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- No se han publicado evaluaciones de seguridad, sesgo o toxicidad especificas para esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-8bit
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de MLX: no disponible en la informacion proporcionada.
