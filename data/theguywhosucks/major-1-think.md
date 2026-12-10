# theguywhosucks/major-1-think

## Resumen

Major 1 Think es un modelo de lenguaje conversacional extremadamente pequeno (43,36 millones de parametros) desarrollado por el usuario theguywhosucks, pensado para ejecutarse en microcontroladores como el ESP32-S3 con 16 MB de flash y 8 MB de PSRAM. Deriva de Major 1 (ahora Major 1 Flash) y anade un modo de "planificacion" previa a cada respuesta: el modelo escribe un plan corto (que se le pregunta, que recordar, que responder) antes de contestar. Emplea una arquitectura propia denominada Needle 2, con MLP basada en transformada de Hadamard, tablas de engramas y un flujo residual de 4 carriles, entrenada desde cero.

El modelo se distribuye principalmente en formato propietario `.cact` (13,2 MB) que empaqueta pesos de 2 bits y el tokenizador en un unico fichero. Tambien hay un GGUF de 86,9 MB con los mismos pesos descomprimidos a FP16, pero que no es compatible con Ollama, LM Studio ni llama.cpp porque ninguno reconoce la arquitectura `needle2`. Su ventana de contexto es de solo 512 tokens y su idioma es exclusivamente el ingles.

Su relevancia es fundamentalmente experimental: demuestra que es posible entrenar un modelo conversacional funcional desde cero en un presupuesto minimo y desplegarlo en hardware de menos de 10 MB de RAM. No obstante, sus resultados en benchmarks publicos (media de 36,1 en ARC, PIQA y HellaSwag) estan cerca del azar, y sus propias pruebas internas muestran un rendimiento muy limitado fuera de los hechos que se le ensenaron explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Needle 2 (MLP con transformada de Hadamard, tablas de engramas, flujo residual de 4 carriles), transformer-like entrenado desde cero |
| Parametros totales | 43.361.908 (43,36 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | 2 bits (embedding de 4 bits) en `.cact`; FP16 en GGUF |
| Idiomas soportados | Ingles |
| Licencia | AGPL-3.0 (componentes de Needle 2 bajo Apache-2.0) |
| Formato de pesos | `.cact` (13,2 MB, pesos 2 bits + tokenizador), GGUF (86,9 MB, FP16, no ejecutable en runtimes estandar) |

## Arquitectura y entrenamiento

Major 1 Think usa la arquitectura Needle 2 de Cactus Compute (Apache-2.0), que combina una MLP con transformada de Hadamard, tablas de engramas y un flujo residual de 4 carriles. El modelo se entrena desde cero (no se reutilizan pesos de Needle) y se ajusta para generar un plan breve antes de cada respuesta, con un formato explicito de lineas "Thinking:" y "Answer:". Para matematicas, el modelo escribe la operacion y un programa externo (el flag `--calc 1` del motor C o la funcion `calc()` en Python) rellena el resultado, de modo que el modelo no calcula por si mismo sino que delega en una calculadora.

Los datos de entrenamiento incluyen FineWeb-Edu, Cosmopedia, TinyStories, Simple English Wikipedia, smol-smoltalk, everyday-conversations, OASST1, Dolly 15k, conversaciones generadas por Qwen2.5-7B-Instruct y conjuntos generados. Algunos de estos datasets son share-alike (CC BY-SA). No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO. La innovacion principal es el modo de planificacion previa ("think"), que actua mas como enrutamiento que como razonamiento real, y el empaquetado de pesos a 2 bits en un unico fichero `.cact` para despliegue en microcontroladores.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas cortas y centradas en el tema.
- Modo de planificacion previa: escribe un plan breve (pregunta detectada, hechos a recordar, respuesta) antes de contestar.
- Aritmetica de un solo paso cuando se activa la calculadora externa (`--calc 1`); sin ella, el modelo inventa los resultados.
- Recuerdo de hechos ensenados explicitamente durante el entrenamiento (hasta un 80 % de acierto en preguntas reformuladas segun pruebas internas del autor).
- Preguntas de seguimiento cortas, como "What about Germany?".
- Retencion de un hecho tras 1 a 9 preguntas intermedias (58 de 60 en la prueba interna del autor).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso (solo 2 de 40 problemas multi-paso resueltos).
- No soporta vision, audio ni otras modalidades.
- No es adecuado para generacion de codigo.

## Casos de uso

- Demo educativa de IA en microcontroladores: ejecutar un chatbot completo en un ESP32-S3 con 16 MB de flash y 8 MB de PSRAM, util para ensenar los fundamentos de inferencia en el borde.
- Prototipos de interfaz de voz o texto en dispositivos empotrados de bajo coste, donde el modelo responde a preguntas cerradas sobre un dominio acotado.
- Pruebas de concepto de asistentes con memoria de hechos: si se le ensena un conjunto reducido de datos (nombre, preferencias), puede recordarlos en conversaciones cortas dentro de los 512 tokens de contexto.
- Investigacion sobre arquitecturas alternativas: el codigo y el formato `.cact` permiten estudiar el diseno Needle 2, las tablas de engramas y la cuantizacion a 2 bits en un modelo reproducible.
- Benchmarking de tecnicas de planificacion ("think") en modelos minusculos: sirve para comparar el efecto del plan previo frente a la respuesta directa en tareas de enrutamiento.
- Calculadora conversacional de un solo paso: con la calculadora activada, puede resolver sumas y restas simples y verbalizar el resultado, util como juguete o demo.
- Chat de acompanamiento muy basico en ingles para entornos controlados, siempre que no se trate de temas sensibles (el propio autor lo desaconseja para soporte, seguridad o medicina).

## Benchmarks y rendimiento

Datos de las pruebas internas del autor (conjuntos propios y pequenos, segun el propio autor las diferencias de pocos puntos son ruido):

| Prueba | Major 1 | Think, primera version | Think, actual |
|---|---|---|---|
| Matematicas de un paso, formuladas de nuevas maneras (155) | 14 | 18 | 130 |
| Hechos ensenados, preguntados de nuevas maneras (225) | 10 % | 12 % | 80 % |
| Preguntas de seguimiento cortas (39) | 7 | 0 | 27 |
| Recuerda un hecho tras 1 a 9 preguntas (60) | 52 | 56 | 58 |
| Comprobaciones de conversacion (160) | 32 % | 51 % | 47 % |
| Problemas de varios pasos (40) | no ejecutado | no ejecutado | 2 |
| Hechos nunca ensenados (45) | no ejecutado | no ejecutado | 3 |

Benchmarks publicos (media de ARC, PIQA y HellaSwag): 36,1 para Major 1 Think, 35,9 para Major 1 y 39,0 para GPT-2, es decir, cerca del azar.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero `.cact` ocupa 13,2 MB; el modelo cabe holgadamente en los 8 MB de PSRAM del ESP32-S3 junto con el motor de inferencia, y en cualquier CPU moderna.
- GPU recomendadas: no requiere GPU; funciona en CPU. No se han publicado datos de latencia o throughput en GPU.
- Cabe en cualquier GPU de consumo (RTX 4090, etc.) e incluso en hardware sin GPU, pero no se aprovecha la GPU de forma nativa.
- Opciones de despliegue: motor C propio (`host/` del repositorio GitHub, compilado con CMake), script Python (`chat.py`), y demo web con cuenta gratuita. El GGUF no funciona en Ollama, LM Studio ni llama.cpp (error `unknown model architecture: 'needle2'`).
- Latencia: en Python, cada palabra se recalcula sobre todo el historial, por lo que una respuesta puede tardar de unos segundos a un minuto segun el equipo. En C es mas rapido. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Major 1 Think | 43,36 M | 512 tokens | Media 36,1 en ARC/PIQA/HellaSwag (cerca del azar) | AGPL-3.0 | Hugging Face, formato `.cact` y GGUF no estandar |
| Major 1 (Flash) | 43,36 M | 512 tokens (no confirmado) | Media 35,9 en ARC/PIQA/HellaSwag | AGPL-3.0 (presumible) | Hugging Face |
| GPT-2 | 124 M (version pequena) | 1024 tokens | Media 39,0 en ARC/PIQA/HellaSwag | MIT (pesos originales) | Amplia disponibilidad, compatible con llama.cpp y otros |
| TinyStories-based models | variable (1-30 M) | variable | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks comparables para modelos de tamano similar en la informacion proporcionada; la comparacion con GPT-2 es la unica referencia publica citada por el autor.

## Limitaciones y advertencias

- El plan es enrutamiento, no razonamiento: indica que se pregunto y que copiar; un plan erroneo produce una respuesta erronea.
- Cada plan anade unos 38 tokens, lo que ralentiza las respuestas.
- Entradas ilegibles pueden hacer que repita letras dentro del plan; hay que detenerlo si el mismo texto se repite.
- Solo conoce los hechos que se le ensenaron y muy poco mas; inventa el resto (3 de 45 aciertos en hechos no ensenados).
- Las matematicas funcionan solo en un paso; los problemas multi-paso fallan en su mayoria y confunde precios con centimos. Preguntar "are you sure?" tras una suma puede desencadenar un resultado incorrecto.
- No es adecuado para codigo.
- No entiende mensajes serios o angustiosos; el autor prohibe explicitamente su uso para soporte, seguridad o preguntas medicas.
- Contexto muy limitado (512 tokens): los planes antiguos llenan la memoria y el modelo olvida; hay que eliminarlos del historial (el script Python lo hace, el programa C no, por lo que hay que usar `/reset`).
- Licencia AGPL-3.0: el uso comercial requiere cumplir con las obligaciones de copyleft, lo que puede ser restrictivo para productos propietarios.
- Riesgo de alucinacion alto fuera de los hechos ensenados.
- Idioma exclusivamente ingles; no soporta castellano.
- El GGUF no es ejecutable en los runtimes habituales, lo que limita su integracion en pipelines estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theguywhosucks/major-1-think
- Repositorio GitHub: https://github.com/yixuanxu-ai/major
- Demo web: https://yixuanxu-ai.github.io/major/chat/
- White paper: https://yixuanxu-ai.github.io/major/paper/
- Major 1 Flash (modelo base): https://huggingface.co/theguywhosucks/major-1-flash
- Historial de commits del repositorio: https://huggingface.co/theguywhosucks/major-1-think/commits/main
- Needle 2 (arquitectura base, Apache-2.0): no disponible como enlace directo en la informacion proporcionada
