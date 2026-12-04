# software-mansion/runntime-whisper

## Resumen

runntime-whisper es un reempaquetado de los pesos de `openai/whisper-small` en formato safetensors, adaptado para ser cargado por runntime, el runtime de inferencia desarrollado por Software Mansion. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son identicos a los del modelo original de OpenAI, unicamente reorganizados en una jerarquia de directorios `<tamano>/<precision>/` y convertidos a dos precisiones distintas (f16 e int8). El modelo base, Whisper small, es un modelo de reconocimiento automatico del habla (ASR) y traduccion de voz a texto, con aproximadamente 244 millones de parametros.

La relevancia de este repositorio es principalmente practica: ofrece una via sencilla de ejecutar Whisper small dentro del ecosistema runntime, con una variante cuantizada a int8 que reduce el espacio en disco y, presumiblemente, los requisitos de memoria en inferencia. El repositorio ocupa 0,8 GB e incluye un `tokenizer.json` compartido en la raiz. No se ha publicado ninguna model card con detalles de rendimiento, idiomas o casos de uso mas alla de la descripcion del reempaquetado.

Dado que las descargas y los likes son cero y el pipeline no esta declarado, se trata de un artefacto recien publicado y practicamente sin adopcion documentada. Cualquier evaluacion de su calidad debe remitirse al modelo upstream `openai/whisper-small`, ya que el comportamiento del modelo no cambia con el reempaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, modelo base `openai/whisper-small`) |
| Parametros totales | aproximadamente 244 millones (heredado de whisper-small; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Whisper small procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | f16 e int8 (int8 con una escala float16 por grupo de 32 valores) |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`<size>/<precision>/model.safetensors`) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper small de OpenAI, un transformer encoder-decoder disenado para reconocimiento automatico del habla y traduccion de voz. El encoder procesa espectrogramas de audio y el decoder genera tokens de texto de forma autoregresiva. No se ha realizado ningun reentrenamiento ni fine-tuning: la model card indica explicitamente que "no weight values were retrained or fine-tuned". Por tanto, los datos de entrenamiento, el numero de tokens y las tecnicas de alineacion (si las hubo) corresponden integramente al modelo original de OpenAI y no se detallan en la informacion disponible.

La unica modificacion tecnica es el reempaquetado: en la variante f16, todos los tensores del `model.safetensors` original se convierten a float16; en la variante int8, las matrices de pesos se cuantizan a int8 con una escala float16 por cada grupo de 32 valores (mediante `runntime quantize --bits 8 --f16`), mientras el resto de tensores se mantiene en float16. El `tokenizer.json` se conserva sin cambios. El reempaquetado se realizo el 2026-12-03 a partir de la revision `973afd24965f72e36ca33b3055d56a652f456b4d` de `openai/whisper-small`.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto), heredado de Whisper small.
- Traduccion de voz a texto (capacidad nativa de la familia Whisper, sujeta a lo que soporte la variante small).
- Procesamiento de audio en ventanas de 30 segundos, segun el diseno de Whisper small.
- Carga e inferencia a traves del runtime runntime en precisiones f16 e int8.
- Soporte de tool calling / function calling: no disponible (no es una capacidad de este modelo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio como entrada multimodal, modo thinking): no disponibles; la unica modalidad de entrada es audio.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo puede convertir grabaciones de audio en texto ejecutandose en local mediante runntime, sin depender de servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado automatico de contenido audiovisual: integrado en un pipeline que segmenta el audio en ventanas de 30 segundos y llama al modelo para generar subtitulos en formato SRT.
- Prototipado de aplicaciones de voz: gracias a la variante int8 y al tamano reducido del modelo (aproximadamente 244 millones de parametros), es viable desplegarlo en equipos de desarrollo para iterar rapidamente sobre interfaces de voz.
- Investigacion en ASR: sirve como linea base reproducible para comparar tecnicas de cuantizacion (f16 frente a int8) sobre el mismo modelo upstream dentro del ecosistema runntime.
- Transcripcion en dispositivos con recursos limitados: la variante int8 reduce el espacio de pesos y facilita su ejecucion en hardware modesto, siempre que runntime soporte la plataforma objetivo.
- Evaluacion del runtime runntime: este repositorio es un artefacto de prueba util para validar el cargador de runntime y su pipeline de cuantizacion con un modelo de referencia conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, latencia ni throughput, ni comparaciones con otras variantes de Whisper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con aproximadamente 244 millones de parametros, la variante f16 ocupa alrededor de 0,5 GB en pesos y la int8 aproximadamente 0,25 GB, a lo que habria que sumar el coste de activaciones y del encoder de audio (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es apto para GPUs de consumo, aunque runntime debe soportar el backend correspondiente.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque no hay confirmacion oficial.
- Opciones de despliegue: runntime (libreria declarada). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser un formato de pesos especifico de runntime no es directamente portable a otros motores sin conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| runntime-whisper | aprox. 244 M | no disponible | apache-2.0 | Hugging Face (0 descargas) | Reempaquetado de whisper-small para runntime |
| openai/whisper-small | aprox. 244 M | ventanas de 30 s de audio | apache-2.0 | Hugging Face (ampliamente adoptado) | Modelo upstream original |
| openai/whisper-base | aprox. 74 M | ventanas de 30 s de audio | apache-2.0 | Hugging Face | Variante mas pequena de la misma familia |
| openai/whisper-medium | aprox. 769 M | ventanas de 30 s de audio | apache-2.0 | Hugging Face | Variante mayor, mayor precision a mayor coste |

Los datos de parametros de las variantes de Whisper corresponden a cifras publicas de la familia y no se detallan en la informacion proporcionada; los benchmarks comparativos no estan disponibles.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitacion de `openai/whisper-small` (sesgos, errores en acentos o audio con ruido, alucinaciones en pasajes ambiguos) se hereda integramente.
- Riesgo de alucinacion: Whisper puede generar texto plausible en segmentos de audio sin habla o de baja calidad; conviene aplicar deteccion de silencios y revision humana en produccion.
- Limitaciones de contexto: el modelo procesa audio en ventanas de 30 segundos; audios mas largos requieren segmentacion externa.
- Idiomas soportados: no se especifican en la informacion proporcionada; deben consultarse en la model card de `openai/whisper-small`.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo upstream y las condiciones de uso de OpenAI para los pesos originales.
- Dependencia de runntime: los pesos estan organizados para el cargador de runntime y no son directamente utilizables en otros motores sin conversion.
- Madurez: repositorio con cero descargas y sin pipeline declarado; no hay evidencia de uso en produccion ni validacion independiente de las variantes cuantizadas.
- La cuantizacion int8 puede degradar ligeramente la precision de transcripcion respecto a f16; no hay metricas publicadas que cuantifiquen esa diferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/software-mansion/runntime-whisper
- Modelo upstream: https://huggingface.co/openai/whisper-small
- Repositorio de runntime: https://github.com/software-mansion/runntime
