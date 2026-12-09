# theguywhosucks/major-1-flash

## Resumen

Major 1 Flash es un modelo de lenguaje conversacional de 43,36 millones de parámetros desarrollado por el usuario theguywhosucks, diseñado específicamente para ejecutarse en microcontroladores, con el ESP32-S3 (16 MB de flash y 8 MB de PSRAM) como objetivo principal. Se distribuye con pesos cuantizados a 2 bits (embeddings a 4 bits) en un único fichero de 13,2 MB que empaqueta pesos y tokenizador, lo que lo convierte en uno de los modelos de chat más pequeños publicados con intención de uso real en hardware embebido.

El modelo emplea una arquitectura propia denominada Needle 2, entrenada desde cero, que combina un MLP con transformada de Hadamard, tablas de engram y un flujo residual de cuatro carriles. Incluye un mecanismo de calculadora externa: cuando el modelo emite una operación aritmética, el programa de inferencia rellena el resultado y el modelo continúa la respuesta. Esta versión Flash sustituye a la Major 1 original (diciembre de 2026) con nuevos pesos y mejoras notables en pruebas internas de matemáticas de un paso y recuperación de hechos.

Su relevancia es acotada pero clara: demuestra que es posible desplegar un chat funcional en un microcontrolador sin conexión, con un consumo de memoria de 512 tokens de contexto y un peso de 13,2 MB. No compite con modelos convencionales; su interés es la viabilidad técnica del despliegue extremo y la experimentación con arquitecturas alternativas a escala mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Needle 2 (MLP con Hadamard, tablas de engram, flujo residual de 4 carriles), entrenada desde cero |
| Parametros totales | 43.361.908 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | 2 bits en pesos, 4 bits en embeddings (formato `.cact`); GGUF en FP16 solo para conversion e investigacion |
| Idiomas soportados | Ingles |
| Licencia | AGPL-3.0 (componentes de Needle 2 bajo Apache-2.0) |
| Formato de pesos | `.cact` (2 bits, 13,2 MB, incluye tokenizador); `.gguf` (FP16, 86,9 MB, no ejecutable en llama.cpp/Ollama/LM Studio) |

## Arquitectura y entrenamiento

La arquitectura Needle 2, de la que el autor toma el diseno, el formato de fichero y el tokenizador (bajo licencia Apache-2.0 de Cactus Compute, sin reutilizar pesos), se aparta del transformer convencional: emplea un MLP con transformada de Hadamard, tablas de engram para memorizar asociaciones y un flujo residual de cuatro carriles. El modelo se entrena desde cero, sin destilacion de pesos de otros modelos, sobre una mezcla de FineWeb-Edu, Cosmopedia, TinyStories, Simple English Wikipedia, smol-smoltalk, everyday-conversations, OASST1, Dolly 15k, conversaciones generadas por Qwen2.5-7B-Instruct y conjuntos sinteticos. Parte de estos datos son share-alike (CC BY-SA).

La innovacion operativa mas destacable es el acoplamiento con una calculadora externa: el modelo escribe la operacion (`<numero> <signo> <numero> =`), el motor de inferencia anade el resultado y el modelo continua con la respuesta final. Este diseno traslada la aritmetica exacta fuera de la red neuronal, algo coherente con un modelo de 43M de parametros. La version Flash es una mezcla a partes iguales de dos ejecuciones de entrenamiento, elegida por su rendimiento en las pruebas internas del autor. No se documenta el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas directas y breves.
- Recuperacion de un conjunto acotado de hechos cotidianos aprendidos durante el entrenamiento (78% en preguntas reformuladas sobre hechos ensenados).
- Aritmetica de un solo paso mediante calculadora externa (obligatorio activar `--calc 1`).
- Seguimiento de conversacion multi-turno corto, con memoria de 512 tokens.
- Recuerdo de un dato tras 1 a 9 preguntas intermedias (54 de 60 en la prueba interna).
- Identificacion de su propio nombre ante preguntas reformuladas (27 de 30).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido. Existe una variante separada, Major 1 Think, que escribe un plan breve antes de responder.

## Casos de uso

- Chat offline en microcontrolador: desplegado en un ESP32-S3 con 16 MB de flash y 8 MB de PSRAM, permite conversaciones basicas sin conexion ni servidor, util para prototipos de interfaz de voz o texto en dispositivos empotrados.
- Demostracion educativa de inferencia en el borde: sirve para ensenar cuantizacion a 2 bits, arquitecturas alternativas y el ciclo completo de entrenamiento a inferencia en hardware de bajo coste.
- Pruebas de concepto de asistentes de dispositivo: respuestas a preguntas cotidianas y operaciones aritmeticas simples en un reloj, electrodomestico o juguete conectado, siempre que el alcance se limite a dominios ensenados.
- Investigacion sobre arquitecturas Needle 2: el GGUF en FP16 y el codigo Python permiten estudiar el comportamiento de tablas de engram y flujo residual de cuatro carriles a escala minima.
- Evaluacion de la calculadora acoplada: caso de estudio de como externalizar la aritmetica exacta en modelos diminutos y medir su impacto en tareas de un paso.
- Benchmarking de despliegue extremo: comparar latencia y huella de memoria de un motor C nativo frente a una implementacion Python ingenua en el mismo hardware.
- Juguete conversacional o instalacion interactiva: chat web sin instalacion (via la pagina del proyecto) para demostraciones publicas de modelos de menos de 15 MB.

## Benchmarks y rendimiento

| Prueba | Major 1 original | Major 1 Flash |
|---|---|---|
| Matematicas de un paso, reformuladas (155) | 14 | 142 |
| Problemas de varios pasos (40) | no ejecutado | 14 |
| Hechos ensenados, preguntados de otra forma (225) | 10% | 78% |
| Hechos nunca ensenados (45) | no ejecutado | 3 |
| Seguimientos cortos, tipo "What about Germany?" (39) | 7 | 32 |
| Comprobaciones de conversacion (160) | 32% | 51% |
| Recuerdo de un hecho tras 1 a 9 preguntas (60) | 52 | 54 |
| Nombre propio, preguntado de distintas formas (30) | 21 | 27 |

Las puntuaciones de matematicas de Flash son con la calculadora activada. El autor advierte que Flash es una mezcla de dos ejecuciones de entrenamiento elegida por su rendimiento en algunas de estas pruebas, por lo que las cifras pueden ser ligeramente favorables. Los benchmarks publicos (ARC, PIQA, HellaSwag) no se repitieron para Flash; la Major 1 original promediaba 35,9, cercano al azar. Las pruebas son internas y pequenas, por lo que diferencias de pocos puntos son ruido.

## Requisitos de hardware

- VRAM/RAM de inferencia: aproximadamente 13,2 MB para los pesos en formato `.cact` a 2 bits, mas el estado de inferencia para 512 tokens de contexto.
- Hardware objetivo: ESP32-S3 con 16 MB de flash y 8 MB de PSRAM; tambien funciona en cualquier CPU convencional.
- GPU: no requiere GPU; no se han publicado requisitos ni rendimiento en A100, H100 o RTX 4090.
- Cabe en cualquier GPU de consumo, pero no se aprovecha de ella; el cuello de botella es el motor de inferencia, no la memoria.
- Despliegue: motor C nativo incluido en el repositorio (`nd_chat`, recomendado, mismo motor que en el chip) y script Python (`chat.py`, lento: recalcula todo el chat por cada palabra, de segundos a un minuto por respuesta). No es compatible con vLLM, llama.cpp, Ollama, LM Studio ni TGI: el GGUF falla con `unknown model architecture: 'needle2'`.
- Latencia y throughput: no disponibles de forma cuantitativa; el autor solo indica que la version Python tarda de segundos a un minuto por respuesta y que la version C es rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue en microcontrolador |
|---|---|---|---|---|---|
| Major 1 Flash | 43,36 M | 512 tokens | Ingles | AGPL-3.0 | Si (ESP32-S3, `.cact` de 13,2 MB) |
| Major 1 Think | 43,36 M (mismo tamano) | no disponible | Ingles | no disponible en la informacion | Si, misma familia |
| Needle 2 (Cactus Compute) | no disponible | no disponible | no disponible | Apache-2.0 | Si, arquitectura de referencia |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada. La comparativa se limita a tamano, contexto, licencia y soporte de hardware.

## Limitaciones y advertencias

- Frecuentemente no capta la intencion del mensaje y responde con una frase hecha.
- Conoce los hechos ensenados y muy pocos mas; inventa el resto (3 de 45 en hechos no ensenados).
- La aritmetica solo funciona en un paso; los problemas de varios pasos fallan en su mayoria (14 de 40).
- Si no se le ha dicho el nombre del usuario, a veces se lo inventa.
- El rendimiento se degrada en conversaciones que superan los 512 tokens de memoria.
- No es apto para codigo.
- No comprende mensajes serios o angustiosos: el autor prohibe explicitamente su uso para soporte, seguridad o preguntas medicas.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse principalmente con datos en ingles, su cobertura linguistica y cultural es limitada.
- Riesgo de alucinacion elevado por el tamano y la naturaleza del entrenamiento.
- Licencia AGPL-3.0: el uso comercial en red exige cumplir las obligaciones de copyleft del codigo; los componentes de Needle 2 mantienen Apache-2.0.
- El GGUF no es ejecutable en las herramientas habituales; requiere el fichero `.cact` y el motor propio.
- Las cifras de rendimiento son de pruebas internas pequenas y pueden estar sesgadas por la seleccion del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theguywhosucks/major-1-flash
- Repositorio GitHub: https://github.com/yixuanxu-ai/major
- Demo web de chat: https://yixuanxu-ai.github.io/major/chat/
- White paper: https://yixuanxu-ai.github.io/major/paper/
- Historial de versiones del repositorio: https://huggingface.co/theguywhosucks/major-1-flash/commits/main
- Variante Major 1 Think: https://huggingface.co/theguywhosucks/major-1-think
