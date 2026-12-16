# Voltron2112/FateEngine-Decider-Flash-v1.3-Q8-GGUF

## Resumen

FateEngine-Decider-Flash-v1.3-Q8-GGUF es una cuantizacion Q8_0 en formato GGUF de un ajuste fino (LoRA) del modelo Perplexity Decider Flash v1.3, desarrollado por el usuario Voltron2112 para el motor de ficcion interactiva FateEngine. El modelo base deriva de Qwen3.5-4B y esta especializado en clasificacion de texto: responde preguntas binarias (si/no) y de opcion multiple que el motor formula dos veces por turno, una como "Judge" (que cambia la accion del jugador antes de escribir la siguiente pagina) y otra como "Verifier" (que comprueba que la nueva pagina y las opciones no contradicen decisiones previas ni revelan secretos antes de tiempo).

El ajuste fino congela el backbone y entrena adaptadores LoRA de rango 16 sobre 28 proyecciones lineales de los ultimos ocho bloques, ademas de actualizar la cabeza de decision, con 4.617.728 parametros entrenables. El resultado se fusiona, se cuantiza a Q8_0 (5.157.833.408 bytes) y se distribuye como un unico GGUF que incluye pesos, cabeza de decision y plantilla "System One", con soporte para el protocolo v4 en modo separado a traves del endpoint `/v1/systemone`. Es relevante porque demuestra un caso de uso muy concreto de modelos pequenos (aprox. 4,8B) como clasificadores de decision de baja latencia en pipelines de generacion interactiva, con mejoras medibles frente al modelo base en un examen independiente de 256 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B; ajuste LoRA sobre el backbone congelado) |
| Parametros totales | Aprox. 4,8B (segun el nombre del archivo; el recuento no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (valor probado en LM Studio) |
| Tipos de cuantizacion | Q8_0 (unica variante publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5.157.833.408 bytes; SHA-256 6617e3614c2f33487c1fff32ab5c24cdd7e6872675bad09a70c7814677211674) |
| Modelo base | perplexity-ai/pplx-decider-flash-v1.3 |
| Pipeline | text-classification |
| Parametros entrenables (LoRA + cabeza) | 4.617.728 |

## Arquitectura y entrenamiento

El modelo parte de Perplexity Decider Flash v1.3, que a su vez deriva de Qwen3.5-4B. Sobre ese backbone congelado se entrenaron adaptadores LoRA de rango 16 en 28 proyecciones lineales de los ultimos ocho bloques, junto con la actualizacion de la cabeza de decision. El entrenamiento uso 1.024 preguntas autorales (mitad Judge, mitad Verifier) mas 512 preguntas de partidas privadas, para las cuales el Flash v1.3 original aporto distribuciones de probabilidad que ayudan a preservar el comportamiento previo. La optimizacion empleo AdamW con batch efectivo de 32, cuatro epocas y 192 actualizaciones, learning rates base de 0,00012 para los adaptadores y 0,00003 para la cabeza, con warmup y decaimiento coseno, semilla 131226.

El checkpoint de la epoca 3 fue el que menos errores cometo en 256 preguntas de desarrollo; se fusiono y se cuantizo a Q8_0. Se probaron ajustes de probabilidad sobre 192 preguntas de calibracion separadas, pero aumentaban los errores de desarrollo, por lo que la version publicada usa las probabilidades sin calibrar. Una particularidad tecnica importante es que el modelo emplea atencion no causal, de modo que cada pregunta y su estado completo deben caber en un unico batch fisico; por eso el autor recomienda configurar tanto el batch de evaluacion como el microbatch fisico a 4.096.

## Capacidades

- Clasificacion binaria (si/no) y de opcion multiple sobre texto en ingles.
- Rol de "Judge": determinar que cambia la accion del jugador antes de generar la siguiente pagina.
- Rol de "Verifier": detectar problemas en una pagina nueva y sus opciones (por ejemplo, anular decisiones del jugador o revelar secretos demasiado pronto).
- Funcionamiento en modo separado, una pregunta por llamada, mediante el endpoint `/v1/systemone` del protocolo v4.
- Incluye en el propio GGUF los pesos fusionados, la cabeza de decision y la plantilla System One; no requiere adaptador externo.
- Solo decisiones de texto: el export no soporta otras modalidades.
- No dispone de tool calling, modo thinking, vision ni audio segun la informacion disponible.

## Casos de uso

- Ficcion interactiva con motor de decision: integrar el modelo como Judge y Verifier en FateEngine o en un motor propio, formulando dos preguntas por turno para validar cambios de estado y coherencia narrativa antes de mostrar la pagina al jugador.
- Validacion de coherencia en generacion de historias: usar el Verifier para marcar paginas que contradicen decisiones previas del usuario o filtran informacion reservada, con umbrales de decision ajustables.
- Clasificacion de opcion multiple de baja latencia: emplear el modelo como clasificador local en tareas de enrutamiento o seleccion entre alternativas discretas, aprovechando su tamano reducido y su formato GGUF.
- Control de calidad en pipelines de texto generado: detectar parafrasis no fieles o anadidos no autorizados en dialogos generados, como muestra la evaluacion de dialogo reescenificado (53/64 aciertos frente a 42/64 del modelo base).
- Despliegue local en escritorio con LM Studio: ejecutar el modelo en un equipo con GPU consumer mediante el servidor local de LM Studio y consumirlo desde una aplicacion cliente via API compatible con OpenAI.
- Evaluacion comparativa de ajustes finos: usar el examen independiente de 128 pares de preguntas como referencia para medir mejoras de un fine-tune frente al modelo base en tareas de decision.
- Prototipado de agentes con preguntas de si/no: sustituir heuristicas por un clasificador entrenado en escenarios donde cada paso requiere una decision binaria verificable.

## Benchmarks y rendimiento

| Evaluacion | Flash v1.3 Q8 original | Flash v1.3 Q8 ajustado |
|---|---:|---:|
| Examen independiente · Judge | 115 / 128 | 117 / 128 |
| Examen independiente · Verifier | 112 / 128 | 123 / 128 |
| Examen independiente · total | 227 / 256 | 240 / 256 |
| Turnos completos · 16 historias | 192 / 208 | 203 / 208 |
| Dialogo reescenificado | 42 / 64 | 53 / 64 |

El examen independiente consta de 128 pares de preguntas en los que cada par varia un hecho que cambia la respuesta correcta. Los errores del examen bajaron de 29 a 16 (reduccion del 44,8%), y el Verifier aporto 11 de las 13 respuestas correctas adicionales. Las tres evaluaciones quedaron fuera del entrenamiento y de la seleccion de checkpoint. En 343 turnos guardados, el modelo ajustado marco 111 paginas para posible reescritura frente a 62 del modelo base; la mayoria de las marcas adicionales se referian a habla o agencia del jugador y no tenian etiquetas independientes. En la prueba de dialogo etiquetada, el ajuste detecto 23 de 32 anadidos no autorizados y marco dos parafrasis fieles, mientras que el modelo base detecto 10 anadidos y no marco ninguna parafrasis fiel.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 5,16 GB, por lo que se necesita al menos esa cantidad mas el espacio de la cache KV; con contexto de 8.192 tokens y offload de KV a GPU, el consumo total sera algo superior a 5,2 GB (no se proporciona una cifra exacta).
- GPU recomendadas: no se especifican modelos concretos; el autor probo el modelo en LM Studio con runtime Linux CUDA 12 llama.cpp 2.86.1.
- Cabe en GPU consumer: si, en tarjetas con 8 GB de VRAM o mas (estimacion a partir del tamano del archivo; no confirmado por el autor).
- Opciones de despliegue: LM Studio (metodo documentado, con descarga via `lms get`), servidor local de LM Studio con endpoint `/v1/systemone`; no se mencionan vLLM, Ollama ni TGI.
- Configuracion probada en LM Studio: contexto 8.192, batch de evaluacion 4.096, microbatch fisico 4.096, 1 peticion paralela, Flash Attention activado y offload de KV a GPU activado. Con microbatch de 512 se produjeron 134 llamadas fallidas por ejecucion de Auto-tune; con la configuracion recomendada se completaron las 278 llamadas de las dos pasadas de verificacion sin fallos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en examen independiente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FateEngine-Decider-Flash-v1.3-Q8-GGUF | Aprox. 4,8B | 8.192 | 240 / 256 | Apache 2.0 | GGUF en Hugging Face |
| Perplexity Decider Flash v1.3 (base) | No disponible | No disponible | 227 / 256 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (origen del backbone) | Aprox. 4B | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros clasificadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo admite texto en ingles; no hay soporte multilingue declarado.
- El export solo soporta decisiones de texto, una pregunta por llamada y en modo separado; no es un modelo generativo general.
- Usa atencion no causal: cada pregunta y su estado deben caber en un batch fisico; un microbatch demasiado pequeno provoca fallos de llamada.
- El modelo ajustado tiende a marcar mas paginas para reescritura (111 frente a 62 en 343 turnos), lo que puede generar falsos positivos en habla o agencia del jugador.
- Riesgo de alucinacion no evaluado en la informacion disponible; el uso previsto es clasificacion, no generacion.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Licencia Apache 2.0 con aviso de atribucion del modelo base; conviene revisar el NOTICE del upstream antes de uso comercial.
- El modelo depende del runtime llama.cpp de LM Studio y del endpoint `/v1/systemone`; otros servidores pueden no ser compatibles con el protocolo.
- Los ejemplos de juego usados en el ajuste permanecieron en local; la evaluacion de turnos completos y dialogo son diagnosticos separados, no etiquetas independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Voltron2112/FateEngine-Decider-Flash-v1.3-Q8-GGUF
- Archivo GGUF: https://huggingface.co/Voltron2112/FateEngine-Decider-Flash-v1.3-Q8-GGUF/blob/main/FateEngine-Decider-Flash-4.8B-v1.3-Q8_0.gguf
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3/tree/3df8d577c17facbdc995536bfb65785f1582a1e6
- Licencia del modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3/blob/3df8d577c17facbdc995536bfb65785f1582a1e6/LICENSE
- Aviso de atribucion: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3/blob/3df8d577c17facbdc995536bfb65785f1582a1e6/NOTICE
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- LM Studio: https://lmstudio.ai/
- Documentacion CLI de LM Studio: https://lmstudio.ai/docs/cli/local-models/get
