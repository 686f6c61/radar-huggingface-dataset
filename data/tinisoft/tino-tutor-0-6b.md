# tinisoft/tino-tutor-0.6b

## Resumen

Tino Tutor 0.6B es un ajuste fino completo de Qwen3-0.6B desarrollado por Tinisoft, disenado como tutor conversacional para ninos de 8 a 12 anos que aprenden Python mediante un juego llamado Tino's Code Adventure. El modelo no depura codigo ni responde preguntas generales: su unica tarea es convertir un "hallazgo" (finding) ya diagnosticado por el motor del juego en una pregunta alentadora en el idioma del nino.

Con 596 millones de parametros y una ventana de contexto heredada de Qwen3-0.6B (no especificada en la model card), el modelo cubre cinco registros linguisticos: ingles, tamil, tanglish (tamil codigo-mezclado), hindi y hinglish. Su relevancia radica en cerrar una brecha concreta del modelo base: Qwen3-0.6B responde en escritura latina aproximadamente la mitad de las veces cuando se le pide tamil, mientras que este ajuste alcanza el 100 % de respuestas usables segun la guarda de ejecucion del propio juego.

La model card es explicita sobre el alcance: el modelo forma parte de un arnes mayor que ejecuta el codigo del nino contra un tablero real, identifica el error y entrega al modelo un finding ya resuelto. Fuera de ese contexto, el rendimiento cae drasticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 378 MB); safetensors en bf16 (1,2 GB) |
| Idiomas soportados | en, ta, hi (incluye registros code-mixed: tanglish y hinglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) sobre Qwen3-0.6B, con 3 epocas, tasa de aprendizaje 1e-5, precision bf16 y calculo de perdida unicamente en los turnos del asistente, con un ejemplo de entrenamiento por turno. El conjunto de datos consta de 570 conversaciones sinteticas estudiante/tutor en cinco idiomas.

Los datos no son inventados: el juego muta cada una de sus 20 soluciones de hoja de ejercicios en los errores tipicos que cometen los ninos (un bucle con una iteracion de menos, turnos intercambiados, un bucle desenrollado a mano, dos puntos ausentes), ejecuta las 161 variantes con su propio evaluador y solo entonces pide a un modelo mayor (gemma-4-26B) que redacte el intercambio. Cada respuesta generada se comprueba contra la guarda que el juego aplica en tiempo de ejecucion y se descarta si no la supera.

El particionado de entrenamiento y evaluacion se hace por *finding*, de modo que las cinco lenguas de una misma situacion nunca se reparten entre conjuntos. No se menciona el uso de RLHF ni DPO, ni innovaciones tecnicas especificas de decodificacion.

## Capacidades

- Generacion de texto conversacional en ingles, tamil, hindi y registros code-mixed (tanglish, hinglish).
- Reformulacion de un finding tecnico en una pregunta alentadora dirigida a un nino de 8 a 12 anos.
- Respuesta en el alfabeto correcto segun el idioma solicitado (tamil en escritura tamil, hindi en devanagari).
- Mantenimiento de conversaciones multi-turno dentro del dominio del juego (evaluado con self-play sobre 24 conversaciones completas).
- No escribe codigo por diseno: nunca genera programas Python.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso general.
- No tiene vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Tutoria integrada en el juego Tino's Code Adventure: el motor del juego ejecuta el codigo del nino, genera un finding estructurado y el modelo lo convierte en una pregunta alentadora en el idioma configurado. Es el unico caso de uso previsto por el autor.
- Localizacion automatica de retroalimentacion educativa en cinco registros: el mismo finding se reformula en ingles, tamil, tanglish, hindi o hinglish segun la preferencia del usuario, con 100 % de respuestas usables en la evaluacion.
- Despliegue embebido en aplicaciones infantiles: el archivo GGUF Q4_K_M de 378 MB cabe en dispositivos de consumo y se integra con llama.cpp o NobodyWho, lo que permite ejecutar el tutor sin conexion.
- Generacion de pistas pedagogicas a partir de metadatos estructurados: cualquier sistema que produzca un finding con campos (posicion actual, posicion objetivo, concepto ensenado) puede reutilizar el modelo como capa de verbalizacion.
- Evaluacion de calidad de retroalimentacion educativa: el modelo y su guarda de ejecucion sirven como referencia para medir si otras respuestas de tutoria cumplen los criterios de idioma y formato.
- Prototipado de tutores conversacionales de dominio estrecho: sirve como plantilla de ajuste fino de un modelo de 0.6B sobre datos sinteticos verificados por un evaluador externo.
- Investigacion sobre code-mixed en modelos pequenos: los registros tanglish y hinglish, aunque no verificados a escala, ofrecen un punto de partida para estudiar generacion en registros mezclados.

## Benchmarks y rendimiento

Evaluacion sobre 121 prompts retenidos de 11 findings no vistos, puntuados por la guarda de ejecucion del juego:

| Modelo | Usables | Escritura correcta | Tamil | Hindi |
|---|---|---|---|---|
| Qwen3-0.6B (base) | 83,5 % | 85,1 % | 50 % | 68 % |
| Tino Tutor 0.6B | 100 % | 100 % | 100 % | 100 % |
| Tino Tutor 0.6B Q4_K_M | 98,3 % | 100 % | 100 % | 100 % |

Perdida en retencion: 2,37 → 1,51 (perplejidad 10,7 → 4,5).

Self-play sobre 24 conversaciones completas, realimentando las respuestas del propio modelo:

| Modelo | Todos los turnos usables | Se repite | Responde a pregunta directa |
|---|---|---|---|
| Base | 75,0 % | 41,7 % | 50,0 % |
| Tino Tutor 0.6B | 100 % | 8,3 % | 79,2 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2 GB en bf16 (pesos de 1,2 GB mas overhead de activaciones y KV cache); aproximadamente 0,5-1 GB con el GGUF Q4_K_M de 378 MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y tambien en GPUs integradas o CPU.
- Cabe en GPU consumer: si, en practicamente todas las disponibles en el mercado.
- Opciones de despliegue: llama.cpp y NobodyWho para el GGUF; transformers para safetensors; tambien es compatible con text-generation-inference y endpoints segun los tags del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Tino Tutor 0.6B | 596 M | no disponible | Apache-2.0 | Tutor de dominio estrecho, 5 registros |
| Qwen3-0.6B (base) | 596 M | no disponible | Apache-2.0 | Modelo generalista multilingue |
| Gemma 3 1B | ~1 B | no disponible | Gemma Terms | Modelo generalista pequeno |
| SmolLM2 360M | 360 M | no disponible | Apache-2.0 | Modelo generalista pequeno |

Frente al modelo base, Tino Tutor mejora la tasa de respuestas usables del 83,5 % al 100 % y la adherencia al alfabeto tamil del 50 % al 100 %, a costa de perder capacidades generales fuera del dominio del juego. Frente a alternativas generalistas del mismo orden de tamano, la ventaja es la especializacion en tutoria infantil multilingue con registros code-mixed; la desventaja es que no sirve como asistente general.

## Limitaciones y advertencias

- Dominio muy estrecho: conoce un unico juego, 20 tableros y 12 tipos de finding. Fuera de ese ambito es un modelo de 0.6B con tendencia a formular preguntas sobre perros.
- Dos findings estan poco cubiertos: `wrong_tile` y `pass_long` se apoyan en 6 y 12 conversaciones de entrenamiento respectivamente; cabe esperar respuestas mas debiles.
- Los registros code-mixed (tanglish y hinglish) no estan verificados a escala: se muestrearon a mano y se leyeron bien, pero ningun hablante nativo ha revisado las 190 filas.
- La cuantizacion Q4_K_M cuesta un 1,7 % de usabilidad (dos respuestas tanglish demasiado largas de 121).
- Datos completamente sinteticos: los ninos del conjunto de entrenamiento son la idea de un modelo de 26B sobre como hablan los ninos.
- No debe usarse para depurar codigo ni como asistente general: el autor advierte que el modelo describira tableros inexistentes con gran confianza.
- Licencia Apache-2.0, sin restricciones conocidas para uso comercial, heredada de Qwen3-0.6B.
- Riesgo de alucinacion relevante si se le pide analizar programas o responder fuera del formato de finding esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinisoft/tino-tutor-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
