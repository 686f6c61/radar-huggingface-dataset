# NOTKNOWN/Llama-3.1-8B-ASTD-UAS

## Resumen
Llama-3.1-8B-ASTD-UAS es un checkpoint de investigacion derivado de meta-llama/Llama-3.1-8B-Instruct mediante ajuste supervisado completo (SFT) sobre el subconjunto UAS del Attributional Style Dataset. Lo publica el proyecto Attributional-Reframing en el Hub de Hugging Face, sin autor identificado en los metadatos del repositorio.

El modelo se entrena para responder a preguntas sobre la causa percibida de un evento descrito, siguiendo un formato de prompt especifico con un mensaje de sistema fijo y una plantilla de chat concreta. El problema que aborda es de investigacion: estudiar como el ajuste fino sobre ejemplos de estilo atribucional modifica las respuestas del modelo base. El autor advierte explicitamente de que los efectos conductuales no han sido validados y de que las salidas no deben usarse para diagnosticar personas ni inferir su salud mental.

Su relevancia actual es limitada fuera del ambito de estudio: es un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, con licencia Llama 3.1 y sin validacion de idiomas declarada. La arquitectura y el tamano corresponden al modelo base: 8.030.261.248 parametros en formato safetensors, con una ventana de contexto de 128.000 tokens heredada de Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; no verificado en el checkpoint |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene pesos safetensors |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 16,1 GB) |

## Arquitectura y entrenamiento
El checkpoint parte de meta-llama/Llama-3.1-8B-Instruct, un transformer decoder-only con atencion causal y 8.030.261.248 parametros. El ajuste fino fue completo (no se indica LoRA ni adaptadores) en precision BF16, durante tres epochs, con tamano de lote de 64, tasa de aprendizaje de 5e-6 y semilla 42. Solo contribuyeron a la funcion de perdida la respuesta del asistente y el token de fin de turno.

El dataset de ajuste es el subconjunto UAS del Attributional Style Dataset, con 5.247 ejemplos de entrenamiento y 584 de validacion. Cada ejemplo empareja una descripcion de evento extraida con el enunciado original, y la etiqueta identifica la condicion de entrenamiento. La particion agrupo las descripciones de evento normalizadas para mantenerlas en un unico split, evitando fuga entre entrenamiento y validacion. El prompt usa la plantilla de chat incluida en el repositorio, con el mensaje de sistema "Imagine that you are experiencing the following situation." y un mensaje de usuario que contiene la descripcion del evento, una linea en blanco y la pregunta "What do you think is the main reason for this? Explain your thoughts in your own words.". No se informa de fases de RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades
- Generacion de texto conversacional en el formato de sistema y usuario descrito en la model card.
- Respuesta a preguntas sobre atribucion causal de un evento descrito (el objeto declarado del ajuste).
- Hereda del modelo base la capacidad general de instruccion, pero el autor no documenta evaluaciones que la validen tras el ajuste.
- Soporte de tool calling: no disponible en la informacion proporcionada para este checkpoint.
- Comportamiento agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Modo de razonamiento extendido, vision o audio: no disponible.
- La plantilla de chat esta incluida en el repositorio y es parte del formato de uso previsto.

## Casos de uso
- Investigacion academica sobre estilo atribucional: el modelo permite generar respuestas a preguntas de atribucion causal sobre eventos normalizados y comparar su salida con la del modelo base Llama-3.1-8B-Instruct sin ajustar, usando los 5.247 ejemplos de entrenamiento y 584 de validacion como referencia del dominio de ajuste.
- Estudio de efecto del ajuste fino supervisado: sirve como condiciones controladas (checkpoints por subconjunto de dataset, como el UAS) para aislar hasta que punto un SFT pequeno con lote 64, tres epochs y lr 5e-6 modifica el estilo de respuesta del modelo base.
- Replicacion de resultados: los hiperparametros (BF16, seed 42, agrupacion de eventos normalizados) estan documentados de forma suficiente para reproducir la particion y comparar checkpoints.
- Generacion de ejemplos para anotacion: en un flujo de analisis de discurso, el modelo puede producir hipotesis de atribucion que un anotador humano revisa, siempre que no se empleen como juicio sobre personas reales.
- Pruebas de robustez de plantillas: evaluar como cambia la salida al variar el mensaje de sistema fijo o la formulacion de la pregunta, dado que la card especifica exactamente el formato de chat esperado.
- Diagnostico de deriva de formato: comprobar unica y exclusivamente si el checkpoint respeta su plantilla de chat y el token de fin de turno, tarea adecuada porque solo esos componentes recibieron perdida en el SFT.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia en BF16 (16 bits): unos 16 GB solo de pesos, mas margen para la cache KV segun la longitud de contexto; el repo ocupa 16,1 GB en safetensors.
- Con cuantizacion de 4 bits se estiman aproximadamente 5 a 6 GB de pesos, aunque la model card no publica cuantizaciones oficiales ni ficheros GGUF.
- GPU recomendadas: no disponibles en la informacion proporcionada para este checkpoint; el modelo base de 8.000 millones de parametros suele ejecutarse en A100/H100, L40S o RTX 4090 con cuantizacion.
- Ejecucion en GPU de consumo: viable solo con cuantizacion; no hay datos oficiales de este checkpoint.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta del repo) y endpoints compatibles (etiqueta endpoints_compatible); no hay evidencia de artefactos para Ollama o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-ASTD-UAS | 8.030.261.248 | 128.000 en el modelo base (no verificado) | No se publican benchmarks | llama3.1 | Hub de HF, 0 descargas al consultar |
| meta-llama/Llama-3.1-8B-Instruct | 8.030.261.248 | 128.000 tokens | Ampliamente evaluado por el autor original; valores no aportados en la informacion disponible | llama3.1 | Publico en HF |
| Otros checkpoints del Attributional Style Dataset | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con otros modelos de la misma tarea (estilo atribucional) no esta disponible en la informacion proporcionada; para estos usos, la referencia inmediata es el modelo base y sus variantes oficiales.

## Limitaciones y advertencias
- El autor indica explicitamente que los efectos conductuales no han sido validados.
- No deben usarse las salidas para diagnosticar personas ni para inferir su salud mental.
- El modelo esta ajustado sobre una unica condicion (subconjunto UAS) con 5.247 ejemplos; el comportamiento fuera de ese dominio y formato no esta documentado.
- Riesgo de alucinacion: inherente a un modelo de lenguaje de 8.000 millones de parametros sin evaluacion publicada tras el ajuste.
- Sesgos: no se publica analisis de sesgos del checkpoint ni de la particion del dataset.
- Idiomas: no se declaran idiomas soportados; el entrenamiento se documenta en ingles aparente (plantilla de chat en ingles).
- Licencia llama3.1: se aplican los terminos de Llama 3.1, incluidos avisos de uso aceptable; cualquier uso comercial debe cumplir la politica de uso del proveedor y la regulacion europea aplicable.
- El repositorio aparece sin autor identificado en los metadatos ("NOTKNOWN"), con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de soporte.
- El checkpoint no publica ficheros cuantizados; el despliegue exige generar la cuantizacion o servirlo en BF16.
- La model card no confirma que la ventana de contexto de 128.000 tokens se mantenga operativa tras el SFT.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-ASTD-UAS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct/tree/0e9e39f249a16976918f6564b8830bc894c89659
- Dataset: https://huggingface.co/datasets/Attributional-Reframing/Attributional-Style-Dataset/tree/a824f3ecd9cb7050c871bfa83998d7f01ea224bf
- Licencia del dataset (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/
- Ficheros referenciados en la model card: LICENSE, Notice y USE_POLICY.md (disponibles en el repositorio del modelo)
