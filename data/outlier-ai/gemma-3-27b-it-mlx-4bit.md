# Outlier-Ai/gemma-3-27b-it-MLX-4bit

## Resumen
`Outlier-Ai/gemma-3-27b-it-MLX-4bit` es una conversion a 4 bits en formato MLX del modelo instructivo `google/gemma-3-27b-it`, publicada por Outlier-Ai para ejecutar inferencia local en Apple Silicon (M1, M2, M3 y M4) mediante Metal, sin depender de la nube. El modelo subyacente es un transformer denso de 27.000 millones de parametros, orientado a generacion de texto conversacional, razonamiento, codigo y uso de herramientas (tool calling), que aqui se redistribuye cuantizado a 4 bits en safetensors con una huella de 15,2 GB en el repositorio.

La relevancia de esta ficha radica en el nicho concreto: es una de las pocas conversiones publicadas de Gemma 3 27B para `mlx-lm`, pensada para MacBook Pro, Mac Studio y Mac mini, con 14 idiomas declarados (incluido el espanol) y licencia `gemma` heredada del modelo base. La model card indica explicitamente que no se distribuye dentro de la aplicacion Outlier y que las cifras citadas provienen de experimentos internos, no de las pruebas de release, por lo que las metricas oficiales deben consultarse en el repositorio original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Google Gemma 3) |
| Parametros totales | 27B (segun denominacion del modelo base; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (pesos cuantizados en MLX); no se detalla la granularidad exacta |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, ro, cs, hu, sv, da, fi (14 idiomas) |
| Licencia | gemma (heredada de google/gemma-3-27b-it) |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento
Esta publicacion es una cuantizacion post-entrenamiento a 4 bits realizada con MLX sobre el checkpoint instructivo `google/gemma-3-27b-it`. La arquitectura subyacente es un transformer denso de 27B del programa Gemma 3 de Google, con las innovaciones de la familia (atencion optimizada, tokenizador multilingue) tal como se describen en la model card del modelo original. No se aportan en este repositorio datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos detalles corresponden al modelo base y no se reproducen aqui.

El proceso de conversion se ha registrado con `library_name: mlx` y la relacion `base_model_relation: quantized`, con una actualizacion del repositorio en diciembre de 2026. La model card advierte de que las cifras internas que menciona son de experimentos del equipo y no de pruebas de release, por lo que el rendimiento real de la cuantizacion en Metal debe validarse en el hardware objetivo. Tampoco se documenta cuantizacion de la cache KV ni metodologia especifica de calibracion.

## Capacidades
- Generacion de texto conversacional multi-turno en formato chat/instruct.
- Razonamiento y conocimiento general (la model card incluye ejemplos de explicacion de MoE y de resumenes comparativos).
- Soporte de tool calling y function calling, segun las etiquetas `tool-use` y `function-calling`.
- Capacidades multilingues declaradas en 14 idiomas, incluido el castellano.
- Operacion completamente offline y on-device en macOS, con etiquetas `no-cloud`, `private` y `offline`.
- Intencion declarada de uso en agentes y aplicaciones locales mediante la app Outlier y `mlx-lm`.
- Capacidades de vision o audio: no disponibles en esta conversion, que se marca como `text-generation` y no hereda modulos de imagen en la informacion proporcionada.

## Casos de uso
- Asistente local en MacBook Air o Pro: ejecutar un chatbot privado sin conexion con `mlx-lm`, aprovechando los 14 idiomas para atencion en espanol y utilidades de traduccion informal.
- Automatizacion de escritorio con tool calling: integrar el modelo en un agente local que invoque scripts del sistema o APIs corporativas, ya que las etiquetas del repositorio explicitan soporte de function calling.
- Resumen y analisis de documentos privados: procesar contratos, notas de reunion o informes en local evitando el envio de datos a servicios en la nube, alineado con la propuesta `private-ai`.
- Prototipado de aplicaciones MLX: developers que construyen apps nativas para Apple Silicon usan esta conversion como modelo de referencia de 27B para validar pipelines sebelum pasar a produccion.
- Educacion e investigacion en hardware de consumo: estudiar el efecto de la cuantizacion a 4 bits frente al checkpoint original comparando respuestas en tareas de conocimiento.
- Generacion asistida de codigo en entornos sin red: tareas de autocompletado y explicacion de fragmentos en estaciones de trabajo aisladas, dentro de las capacidades genericas del modelo base.
- Evaluacion de agentes de multiple paso: servir como cerebro de un agente local en Mac Studio para pipelines de extraccion y clasificacion de informacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `outlier.host/data` para metricas de los modelos que distribuye su aplicacion, pero declara que esta conversion no se envia en la app y que sus cifras son de experimentos internos no auditados; no se reproducen numeros concretos por no estar verificados en el material proporcionado.

## Requisitos de hardware
- Huella del repositorio: 15,2 GB, cifra coherente con un checkpoint de 27B cuantizado a 4 bits.
- VRAM unificada estimada para inferencia: no disponible de forma oficial; como referencia practica, un checkpoint de 15,2 GB requiere memoria unificada holgada, y la mayoria de Mac capaces de cargarlo necesitan 24 GB o mas (no confirmado en la model card).
- GPU recomendadas: Apple Silicon de la familia M (etiquetas m1, m2, m3, m4), orientadas a MacBook Pro, Mac mini, Mac Studio, MacBook Air y macOS con Metal.
- Compatibilidad con GPU de consumo NVIDIA/AMD: no disponible; es un formato MLX especifico de Apple Silicon.
- Opciones de despliegue: `mlx-lm` (comando de ejemplo en la model card) y la aplicacion propietaria Outlier para Mac y Windows, aunque el README aclara que este modelo no esta incluido en dicha app.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/gemma-3-27b-it-MLX-4bit | 27B | MLX 4-bit, safetensors | No disponible | gemma | Hugging Face, 799 descargas |
| google/gemma-3-27b-it | 27B | safetensors original | No disponible | gemma | Modelo base oficial |
| Outlier-Ai/gemma-3-4b-it-MLX-4bit | 4B | MLX 4-bit | No disponible | gemma | HF, 87 descargas |
| Outlier-Ai/Outlier-Core-27B-MLX-4bit | 27B | MLX 4-bit | No disponible | gemma | HF, 55 descargas |

## Limitaciones y advertencias
- Es una cuantizacion no oficial del checkpoint de Google: la perdida de calidad frente al original no esta cuantificada en la informacion disponible.
- La model card indica que las cifras publicadas son de experimentos internos y no de pruebas de release, lo que reduce la fiabilidad de cualquier dato de rendimiento citado.
- El formato MLX limita el uso a Apple Silicon con Metal; no es directamente portable a GPU NVIDIA, CPU x86 o servicios en la nube sin reconversion.
- Licencia `gemma` heredada: existen terminos de uso del programa Gemma que condicionan la distribucion y el uso comercial; deben revisarse antes de desplegar en produccion.
- Riesgo de alucinacion inherente a modelos de 27B en tareas de conocimiento abierto; no hay evaluaciones publicadas de esta variante que lo acoten.
- No se documentan sesgos conocidos, longitud exacta de contexto ni metodologia de cuantizacion (grupo, escala, calibracion), por lo que el comportamiento en contextos largos o con tool calling intensivo no puede garantizarse sin pruebas propias.
- La model card contiene enlaces promocionales de Outlier y de su app; deben tratarse como material comercial y no como validacion tecnica.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/gemma-3-27b-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- App Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Datos de benchmarks de Outlier: https://outlier.host/data/?utm_source=huggingface&utm_medium=modelcard
- Otras conversiones citadas:
  - https://huggingface.co/Outlier-Ai/gemma-3-4b-it-MLX-4bit
  - https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
