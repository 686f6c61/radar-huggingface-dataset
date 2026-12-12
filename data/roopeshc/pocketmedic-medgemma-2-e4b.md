# roopeshc/pocketmedic-medgemma-2-e4b

## Resumen

PocketMedic MedGemma 2 E4B es una copia sin modificaciones del modelo `medgemma-2-e4b-it.litertlm` publicado por el colectivo litert-community, redistribuida por el usuario roopeshc para que los probadores de la aplicacion PocketMedic puedan descargarla directamente desde la app. No se trata de un fine-tuning ni de una variante entrenada por el autor: el repositorio contiene los mismos pesos que el modelo base, empaquetados en formato LiteRT-LM para ejecucion en dispositivo.

El modelo subyacente es MedGemma 2 E4B, una variante de la familia Gemma 2 orientada a tareas medicas y distribuida por Google bajo los Health AI Developer Foundations Terms of Use. El sufijo E4B hace referencia a una configuracion eficiente de aproximadamente 4 mil millones de parametros, pensada para inferencia local en movil y edge. El formato LiteRT-LM (antes TensorFlow Lite) permite desplegarlo en Android, iOS y otros entornos con aceleracion por GPU o NPU.

Su relevancia es practica: demuestra el flujo de distribucion de modelos medicos on-device dentro de aplicaciones de terceros. Sin embargo, al ser una mera copia, no aporta mejoras tecnicas respecto al original y su utilidad para terceros distintos de PocketMedic es limitada. La model card insiste en que no es un dispositivo medico y que las salidas no constituyen diagnostico ni consejo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), empaquetado LiteRT-LM |
| Parametros totales | aproximadamente 4 mil millones (denominacion E4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el artefacto `.litertlm` suele incluir cuantizacion int8/int4, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo base es MedGemma 2 E4B, una adaptacion de la arquitectura Gemma 2 (transformer decoder-only con atencion por ventanas alternas y normalizacion RMS) ajustada para el dominio medico. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; todos esos datos deben consultarse en la model card del repositorio original `litert-community/medgemma-2-e4b-it-litert-lm`.

La innovacion relevante en este repositorio no es arquitectonica sino de empaquetado: la conversion a LiteRT-LM permite ejecutar el modelo en dispositivos con recursos limitados mediante kernels optimizados para CPU, GPU movil y aceleradores NPU. El autor no documenta ningun proceso de cuantizacion, destilacion ni ajuste adicional; el artefacto es identico al del modelo base.

## Capacidades

- Generacion de texto e instrucciones en el dominio medico (el sufijo `it` indica ajuste a instrucciones).
- Razonamiento clinico basico y respuesta a preguntas de salud, segun el proposito declarado del modelo base.
- Inferencia on-device sin conexion, gracias al formato LiteRT-LM.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo base Gemma 2 es multilingue, pero no se confirma el alcance en esta variante.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Triaje informativo en aplicaciones moviles de salud: el modelo puede responder preguntas frecuentes y orientar al usuario sobre cuando buscar atencion medica, ejecutandose localmente sin enviar datos a un servidor.
- Asistencia a personal sanitario en entornos con conectividad limitada: al correr on-device, permite consultas de referencia sin depender de la nube.
- Educacion para pacientes: explicacion de terminos medicos y procedimientos en lenguaje llano dentro de una app de acompanamiento.
- Pruebas internas de PocketMedic: el repositorio existe precisamente para que los testers descarguen los pesos desde la aplicacion, lo que simplifica el ciclo de QA.
- Prototipado de asistentes clinicos embebidos: sirve como base para desarrolladores que quieran evaluar LiteRT-LM con un modelo medico antes de construir su propio producto.
- Demostraciones de privacidad por diseno: util para mostrar arquitecturas en las que los datos del paciente nunca abandonan el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 4,7 GB; en el dispositivo cabe esperar un consumo de memoria del orden de 2 a 4 GB segun la cuantizacion efectiva del artefacto `.litertlm`, aunque el dato exacto no esta confirmado.
- GPU de escritorio: no aplica de forma directa; LiteRT-LM esta orientado a aceleradores moviles y edge (GPU Mali, Adreno, Apple Neural Engine, NPU Snapdragon).
- GPU consumer: el modelo base de 4B podria ejecutarse en RTX 3060 o superiores mediante otros formatos (GGUF, safetensors), pero este repositorio concreto no incluye esos artefactos.
- Opciones de despliegue: LiteRT-LM runtime en Android/iOS; para servidor habria que recurrir al modelo base en otro formato con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| PocketMedic MedGemma 2 E4B (este) | ~4B | no disponible | Health AI Developer Foundations | LiteRT-LM | Copia de un modelo base |
| MedGemma 2 E4B (litert-community) | ~4B | no disponible | Health AI Developer Foundations | LiteRT-LM | Repositorio original |
| Gemma 2 2B / 9B | 2B / 9B | 8K (familia Gemma 2) | Gemma Terms of Use | safetensors, GGUF | Amplia |
| Modelos medicos open source tipo BioMistral o Meditron | 7B | variable | Apache 2.0 / otros | safetensors, GGUF | Comunidad |

La comparativa detallada de rendimiento no esta disponible porque no se han publicado benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico: las salidas son informativas y no constituyen diagnostico ni consejo medico, tal como advierte la model card.
- Riesgo de alucinacion: como cualquier LLM, puede generar afirmaciones clinicas incorrectas con apariencia de verosimilitud.
- Licencia restrictiva: los Health AI Developer Foundations Terms of Use incluyen restricciones de uso en la seccion 3.2 y una Prohibited Use Policy; es obligatorio revisarlas antes de cualquier despliegue, incluido el comercial.
- El autor no documenta sesgos, composicion del dataset ni evaluaciones de seguridad; esa informacion debe buscarse en el modelo base.
- Idiomas y contexto no confirmados: no se especifica la ventana de contexto ni la cobertura linguistica de esta variante.
- Es una copia sin modificar: no aporta mejoras tecnicas ni correcciones respecto al original, y su mantenimiento depende del repositorio de litert-community.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/roopeshc/pocketmedic-medgemma-2-e4b
- Modelo base: https://huggingface.co/litert-community/medgemma-2-e4b-it-litert-lm
- Terminos de uso: https://developers.google.com/health-ai-developer-foundations/terms
- Politica de usos prohibidos: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
