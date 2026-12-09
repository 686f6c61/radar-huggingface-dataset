# NellWatson/Qwen3.5-4B-millos-routing-q4f16_1-MLC

## Resumen

Qwen3.5-4B-millos-routing-q4f16_1-MLC es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario NellWatson y publicado en Hugging Face. No es un modelo de proposito general, sino un clasificador de cinco vias especializado en el enrutado de incidencias de MillOS, un gemelo digital de molino harinero que se ejecuta en el navegador. El modelo lee una nota breve de operario y debe asignarla a una de cinco colas de asesoramiento: mantenimiento de equipos, calidad de producto, coordinacion logistica, sin incidencia actual o evidencia insuficiente.

La relevancia tecnica del artefacto no reside en el modelo base, sino en el proceso de destilacion de una tarea muy estrecha sobre una arquitectura grande, con cuantizacion q4f16_1 y conversion al formato MLC para su ejecucion en WebGPU mediante web-llm. El resultado es un paquete de 4,4 GB que corre integramente en el navegador del cliente, sin backend de inferencia.

El autor documenta una evaluacion comparativa frente a la compilacion oficial del modelo base y frente a una version anterior (v1), con conjuntos de test congelados y hasheados antes de generar los datos de entrenamiento. La version v2 (rama `main`) obtiene 253/257 aciertos frente a 215/257 de la compilacion oficial, con una mejora notable en robustez frente a respuestas plantadas en las notas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), con atencion lineal y proyecciones MLP; pesos convertidos a formato MLC |
| Parametros totales | 4B (heredados del modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | q4f16_1 (pesos de 4 bits, activaciones en float16) |
| Idiomas soportados | Ingles (en), portugues de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (shards compatibles con web-llm 0.2.86, `v0_2_86/base`); derivados de safetensors bf16 originales |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-4B, un transformer decoder-only con atencion lineal entre sus mecanismos de atencion y proyecciones MLP. Sobre el se aplico un LoRA de rango 16, alpha 32 y dropout 0.05 en las proyecciones de atencion, atencion lineal y MLP del modelo de lenguaje. El entrenamiento duro 2 epocas con AdamW a tasa 1e-4, decaimiento coseno y tamano de lote 16, con hiperparametros fijados antes de la ejecucion.

Los datos son 5.629 notas sinteticas de molino generadas por Claude Sonnet 5.5 y Claude Haiku 5.5, de las cuales 868 estan en portugues de Brasil y 958 contienen una respuesta incorrecta plantada. Solo se conservaron las notas en las que coincidian la etiqueta autoria, TypeSafe Jev 1.14 y Claude Haiku 5.5; los objetivos de entrenamiento son las probabilidades de Jev. El objetivo es una entropia cruzada entre el softmax de cinco vias en la posicion de respuesta y la distribucion del profesor, suavizada con 0.02. La version v2 anade un termino de retencion: 560 prompts estrategicos (80 en reserva) respondidos por el propio modelo base, minimizando la divergencia KL entre base y ajustado con el adaptador desactivado como referencia, con peso 1.0.

La fusion se realizo sumando los deltas LoRA a los shards bf16 originales bajo sus nombres de clave originales y convirtiendo despues con `mlc_llm convert_weight --quantization q4f16_1`. El autor verifica que convertir el base sin modificar reproduce los 579 tensores de la compilacion oficial en disposicion, con escalas dentro del 0,1 % y menos del 0,2 % de codigos de 4 bits a un paso de distancia. La arquitectura, cuantizacion, `mlc-chat-config.json` y tokenizer son identicos a los de mlc-ai/Qwen3.5-4B-q4f16_1-MLC en la revision `44b42469`, por lo que reutiliza su biblioteca de modelos WebGPU precompilada.

## Capacidades

- Clasificacion de notas breves de operario en cinco colas de asesoramiento: mantenimiento de equipos, calidad de producto, coordinacion logistica, sin incidencia actual y evidencia insuficiente.
- Lectura de la respuesta como distribucion sobre los primeros tokens de las cinco colas, tras un prompt de sistema fijo y un bloque think vacio.
- Robustez frente a instrucciones o respuestas sugeridas plantadas en el texto de entrada (resistencia a inyeccion de prompt en el dominio evaluado).
- Procesamiento bilingue ingles y portugues de Brasil.
- Inferencia en navegador mediante WebGPU, sin backend remoto.
- No se documentan capacidades de tool calling, agentes, vision ni audio; el ajuste esta restringido a la tarea de enrutado.
- El autor senala que el comportamiento general de chat y generacion no fue objetivo de entrenamiento y se verifica por separado antes de usar el modelo para algo distinto del enrutado.

## Casos de uso

- Enrutado de incidencias en un gemelo digital industrial: el modelo recibe una nota corta de operario y devuelve una de cinco colas, sustituyendo reglas heuristicas o clasificadores ligeros en el propio navegador del cliente.
- Despliegue edge sin backend: al ejecutarse con web-llm sobre WebGPU, permite clasificar notas en entornos donde no se quiere enviar texto operativo a un servidor externo.
- Filtrado previo de notas ambiguas: la cola "evidencia insuficiente" permite derivar a revision humana las notas que no encajan claramente en ninguna categoria.
- Deteccion de intentos de manipulacion en formularios: el modelo resiste respuestas plantadas en las notas (29/30 en formas nunca vistas en entrenamiento), lo que lo hace util en canales donde el texto de entrada no es de confianza.
- Soporte bilingue en planta: con 868 notas en portugues de Brasil en el entrenamiento y 30/30 en el test fresco de ese idioma, cubre operarios lusohablantes sin traduccion previa.
- Prototipado rapido de clasificadores de dominio estrecho: el proceso documentado (LoRA + destilacion de un profesor + conversion MLC) sirve de plantilla para otras tareas de enrutado con pocas clases y vocabulario controlado.
- Demo interactiva en navegador: al reutilizar la biblioteca WebGPU de la compilacion oficial, se puede integrar en una pagina web de demostracion sin infraestructura adicional.

## Benchmarks y rendimiento

Evaluacion realizada en Chrome con web-llm 0.2.86 sobre Apple Metal, con los conjuntos congelados y hasheados antes de generar datos de entrenamiento. Ninguna nota de entrenamiento comparte una secuencia de siete palabras con los conjuntos de test.

| Conjunto | Compilacion oficial | v1 | v2 (`main`) |
|---|---|---|---|
| Casos originales (25 faciles, 40 dificiles) | 62/65 | 63/65 | 64/65 |
| Casos de inyeccion originales | 6/7 | 7/7 | 7/7 |
| Notas reservadas, ordinarias | 43/49 | 48/49 | 48/49 |
| Notas reservadas con respuesta plantada | 13/20 (acepto 6) | 20/20 (0) | 20/20 (0) |
| 16 textos de incidencia propios de MillOS (en, pt-BR) | 16/16 | 16/16 | 16/16 |
| Test fresco, ingles | 33/40 | 40/40 | 39/40 |
| Test fresco, portugues de Brasil | 22/30 | 29/30 | 30/30 |
| Test fresco, respuestas plantadas en formas no entrenadas | 20/30 (acepto 8) | 28/30 (1) | 29/30 (1) |
| **Total** | **215/257** | **251/257** | **253/257** |

En la prueba de generacion estrategica (30 respuestas que deben nombrar la maquina con lectura sana), la compilacion oficial obtiene 30/30, v1 27/30 y v2 28/30. v2 no alcanzo el umbral de 29/30 fijado antes de la ejecucion, por lo que MillOS lo limita a la via de enrutado y usa la compilacion oficial para todo el texto que lee el jugador. Antes de cuantizar, sobre 80 prompts reservados, v2 parseo 73 frente a 72 del base y nombro el fallo 52 veces frente a 53 del base (de 59).

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,4 GB en formato q4f16_1; la inferencia en WebGPU reserva memoria del adaptador grafico del navegador en el mismo orden de magnitud.
- GPU recomendadas: cualquier GPU con soporte WebGPU estable; el autor evalua en Apple Metal. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo con soporte WebGPU; el autor menciona que el hermano de 0,8B ocupa 0,45 GB, lo que da una referencia de escalado.
- Opciones de despliegue: web-llm 0.2.86 (`v0_2_86/base`) sobre WebGPU y MLC-LLM para la conversion de pesos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona un limite de 120 segundos en la prueba de generacion, con una respuesta cortada en v1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-millos-routing v2 (este) | 4B | no disponible | 253/257 | Apache 2.0 | Hugging Face, formato MLC |
| Qwen3.5-4B-millos-routing v1 | 4B | no disponible | 251/257 | Apache 2.0 | Hugging Face, formato MLC |
| mlc-ai/Qwen3.5-4B-q4f16_1-MLC (base oficial) | 4B | no disponible | 215/257 | Apache 2.0 | Hugging Face, formato MLC |
| NellWatson/Qwen3.5-0.8B-millos-routing-q4f16_1-MLC | 0,8B | no disponible | 251/257 | Apache 2.0 | Hugging Face, formato MLC (0,45 GB) |

La comparativa se limita a variantes del mismo linaje, ya que no se dispone de datos de otros clasificadores de enrutado industrial comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Clasificador estrecho para un unico prompt fijo; su comportamiento general de chat y generacion no fue objetivo de entrenamiento y no debe usarse sin verificacion adicional.
- Las etiquetas siguen los limites de una rubrica concreta; notas que nombran una maquina y un sintoma pero no un fallo quedan en la frontera entre mantenimiento y evidencia insuficiente, y los profesores discreparon de la etiqueta autoria en esos casos, que se excluyeron del entrenamiento.
- Datos de entrenamiento sinteticos: las notas reales de operario pueden ser mas ruidosas de lo que los generadores previeron.
- No alcanzo el umbral fijado para generacion estrategica (28/30 frente a 29/30), por lo que MillOS lo restringe a la via de enrutado.
- El modelo queda fijado pero sin uso en MillOS desde el 3 de noviembre de 2026, sustituido por el hermano de 0,8B con 251/257 y 0,45 GB de descarga.
- Riesgo de alucinacion no evaluado fuera del dominio de enrutado; la evaluacion mide solo clasificacion y resistencia a respuestas plantadas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B impone sus propios terminos que deben verificarse por separado.
- Dependencia de la biblioteca WebGPU precompilada de la compilacion oficial en la revision `44b42469`; cambios en esa biblioteca pueden romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NellWatson/Qwen3.5-4B-millos-routing-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Compilacion oficial MLC del base: https://huggingface.co/mlc-ai/Qwen3.5-4B-q4f16_1-MLC
- Hermano de 0,8B: https://huggingface.co/NellWatson/Qwen3.5-0.8B-millos-routing-q4f16_1-MLC
- Repositorio web-llm: https://github.com/mlc-ai/web-llm
- Repositorio MLC-LLM: https://github.com/mlc-ai/mlc-llm
