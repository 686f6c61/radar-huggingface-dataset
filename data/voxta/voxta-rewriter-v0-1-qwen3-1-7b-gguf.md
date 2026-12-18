# voxta/Voxta-Rewriter-v0.1-Qwen3-1.7B-GGUF

## Resumen

Voxta-Rewriter-v0.1-Qwen3-1.7B-GGUF es un modelo de generacion de texto derivado de Qwen/Qwen3-1.7B mediante la fusion de un LoRA de rango 32, publicado por el proyecto Voxta en formato GGUF. Su funcion es muy concreta: recortar una frase de una respuesta de chat hasta dejarla en lo que una persona diria realmente en voz alta, eliminando incisos, coletillas y ramificaciones sin reescribir ni anadir voz propia. Se ejecuta sobre cada frase de la respuesta de un personaje antes de ser sintetizada en el motor de Voxta.

El modelo no es un asistente generalista: es un componente de preprocesado conversacional para un pipeline de texto a voz. La mayor parte de las frases se devuelven sin cambios; cuando se recorta, se conservan las palabras originales y los rasgos de estilo presentes en la frase (tartamudeo, tercera persona, muletillas). La arquitectura subyacente es la de Qwen3-1.7B, un transformer denso de 1.720.574.976 parametros, con las etiquetas think desactivadas en la generacion y decodificacion voraz.

Su relevancia practica radica en el coste y la latencia: al estar cuantizado en GGUF y pesar 1,4 GB en el repositorio, puede ejecutarse en GPUs de consumo y en CPU, con un coste medido de entre 30 y 70 ms por frase en una GPU reciente. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B con LoRA de rango 32 fusionado) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; el repositorio publica el fichero `...-Q6_K.gguf` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (existe una variante EXL3 en la rama `6.0bpw` del repositorio hermano para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1.720.574.976 parametros, y le aplica un ajuste fino mediante LoRA de rango 32 que posteriormente se fusiona en los pesos base. No se han publicado datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card solo describe el comportamiento observado tras el ajuste.

La innovacion tecnica del modelo no esta en la arquitectura sino en la tarea: un rewriter orientado a voz que se ejecuta frase a frase dentro de un pipeline de chat. El prompt utiliza formato ChatML, desactiva el modo de razonamiento (etiquetas think vacias) y emplea decodificacion voraz. La entrada incluye un campo `Previous:` con las frases previas de la misma respuesta (omitido en la primera) y un campo `Text:` con la frase a recortar. La salida es la frase recortada o identica a la original; una respuesta vacia indica que la frase debe eliminarse de la respuesta.

## Capacidades

- Recorte de frases de chat para adecuarlas al habla: elimina incisos, ramificaciones y coletillas manteniendo el significado y las palabras originales.
- Preservacion del estilo: conserva rasgos como tartamudeos, tercera persona o muletillas presentes en la frase.
- Senalizacion de eliminacion: una salida vacia indica que la frase completa debe descartarse de la respuesta.
- Contexto de respuesta: acepta las frases previas de la misma respuesta mediante el campo `Previous:`.
- Generacion determinista: disenado para decodificacion voraz, sin muestreo.
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso: no es un asistente generalista.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Preprocesado de texto a voz en Voxta: el modelo se ejecuta sobre cada frase de la respuesta de un personaje antes de sintetizarla, eliminando lo que no se diria en voz alta y reduciendo la longitud del audio generado. Es su uso previsto y para el que esta medido.
- Reduccion de latencia y coste en TTS: al recortar aproximadamente el 8 % de las frases y acortar las frases largas, se reduce el tiempo de sintesis y el consumo de GPU en pipelines de voz en tiempo real.
- Limpieza de respuestas de LLM en asistentes conversacionales: integrado como paso posterior al LLM principal, elimina coletillas y ramificaciones que degradan la naturalidad de la conversacion hablada.
- Filtrado de frases prescindibles: la salida vacia permite descartar frases completas que no aportan a la respuesta, algo util en respuestas generadas por modelos propensos a la verbosidad.
- Sistemas de personajes con estilo marcado: al preservar tartamudeos y muletillas, mantiene la caracterizacion del personaje sin que el rewriter la normalice.
- Despliegue en hardware modesto: su tamano (1,4 GB en GGUF Q6_K) permite ejecutarlo en GPUs de consumo o en CPU junto al LLM principal, sin requerir un segundo servidor de inferencia de gran tamano.
- Evaluacion de naturalidad conversacional: puede usarse como referencia para medir cuanto texto de una respuesta generada es realmente pronunciable en voz alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye mediciones especificas de la tarea:

| Metrica | Valor |
|---|---|
| Conjunto de evaluacion | 499 respuestas de modelos de chat en personaje (1.849 frases) |
| Frases recortadas | 8 % |
| Respuestas rechazadas | 3 % |
| Palabras de contenido conservadas tras un recorte | Aproximadamente la mitad |
| Latencia por frase | 30 a 70 ms en una GPU reciente |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q6_K ocupa 1,4 GB en el repositorio; la VRAM necesaria es del orden de 1,5 a 2 GB incluyendo el contexto, aunque la longitud de contexto no esta documentada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; el autor reporta 30 a 70 ms por frase en una GPU reciente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (por ejemplo, series RTX 30/40 de gama de entrada) y tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (LlamaSharp, llama-cpp-python) para el formato GGUF; ExLlamaV3 para la variante EXL3 de la rama `6.0bpw`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 30 a 70 ms por frase en GPU reciente; no se publica throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales frente a modelos de la misma familia y tamano.

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Voxta-Rewriter-v0.1-Qwen3-1.7B | 1.720.574.976 | No disponible | Recorte de frases para voz | Apache 2.0 | GGUF, EXL3 |
| Qwen/Qwen3-1.7B (base) | 1.720.574.976 | No disponible | Generacion de texto general | Apache 2.0 | safetensors |
| Voxta-Rewriter-v0.1-Qwen3-1.7B-EXL3 | 1.720.574.976 | No disponible | Recorte de frases para voz | Apache 2.0 | EXL3 (rama `6.0bpw`) |

La diferencia frente al modelo base es el ajuste LoRA fusionado y la especializacion en la tarea de recorte; frente a la variante EXL3, el formato de pesos y el motor de inferencia objetivo (llama.cpp frente a ExLlamaV3).

## Limitaciones y advertencias

- Solo ingles: el modelo no soporta otros idiomas.
- Riesgo de recorte excesivo: aproximadamente una de cada cinco frases recortadas a menos del 40 % de su longitud pierde contenido relevante.
- No elimina frases completas con frecuencia: la senal de salida vacia existe pero rara vez se activa.
- Sin memoria entre respuestas: procesa una respuesta cada vez, por lo que no corrige frases o estructuras que se repiten a lo largo de varias respuestas.
- No reescribe ni corrige gramatica: si la frase original tiene errores, se conservan.
- Contexto no documentado: no se especifica la longitud maxima de contexto, lo que limita su uso con respuestas muy largas o cadenas de `Previous:` extensas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; no se han documentado restricciones adicionales.
- Dependencia del prompt: el comportamiento depende de seguir el formato ChatML y el esquema `Previous:`/`Text:` descritos; desviarse de el puede degradar el resultado.
- Modelo de nicho: no debe emplearse como asistente general, generador de codigo ni para tareas fuera del recorte de frases conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voxta/Voxta-Rewriter-v0.1-Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Sitio de Voxta: https://voxta.ai/
- Portal de Voxta: https://portal.voxta.ai/
- Documentacion de Voxta: https://doc.voxta.ai/docs/server/get-started/install
- Organizacion de Voxta en GitHub: https://github.com/voxta-ai/
