# OpenTARS/Gargantua-Pi

## Resumen

Gargantua Pi es un modelo de lenguaje de 268 millones de parámetros derivado de google/functiongemma-270m-it, afinado por MastLLM (publicado bajo la cuenta OpenTARS) para funcionar como motor de decisión de herramientas en el asistente openTARS Pi. Su propósito no es la generación libre de texto, sino la selección y el disparo de llamadas a funciones en entornos con recursos muy limitados: placas Raspberry Pi, Orange Pi y equipos sin GPU. Está empaquetado en un único GGUF Q8_0 de aproximadamente 0,3 GB y se ejecuta en CPU mediante llama.cpp u Ollama.

El modelo resuelve un problema muy concreto: convertir lenguaje natural en una de cuatro acciones (ejecutar un comando de terminal, buscar en la web, recordar un hecho u olvidar un hecho) con latencia y huella de memoria compatibles con hardware de 1 GB de RAM. Su relevancia actual radica en que demuestra que el tool calling fiable no requiere modelos de decenas de miles de millones de parámetros cuando la tarea está acotada y el entrenamiento es específico.

La arquitectura subyacente es la de Gemma 3 en su variante pequeña (transformer denso), con contexto corto y entrenamiento orientado a function calling. El modelo responde en portugués e inglés y hereda la licencia Gemma Terms of Use del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 3, base FunctionGemma 270M) |
| Parámetros totales | 268.098.176 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (fichero publicado de 0,3 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | portugués (pt), inglés (en) |
| Licencia | Gemma Terms of Use (heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, una variante de Gemma 3 de 270M parámetros ya instruida para function calling. MastLLM realizó un ajuste fino adicional sobre datos propios de uso de herramientas del asistente openTARS, restringidos a cuatro funciones: `execute_terminal`, `search_web`, `remember` y `forget`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica relevante no está en la arquitectura, sino en el empaquetado y la integración: el GGUF incluye renderer y parser `functiongemma` nativos en Ollama, de modo que el ciclo de parseo de llamadas a herramientas funciona sin capa adicional. El ajuste se orientó explícitamente a la precisión de selección de herramienta más que a la calidad generativa, con una temperatura recomendada de 0,1.

## Capacidades

- Selección de herramienta entre cuatro opciones fijas: ejecución de comandos de terminal, búsqueda web, memorización de hechos y borrado de hechos.
- Generación de los argumentos de cada llamada a función en formato compatible con el parser `functiongemma`.
- Respuesta en portugués e inglés.
- Rechazo explícito y educado de peticiones fuera de su alcance (por ejemplo, analizar la pantalla).
- Conversación multi-turno básica dentro del asistente openTARS Pi.
- Ejecución en CPU sin GPU, con el fichero mapeado en memoria.
- No dispone de modo de razonamiento extendido, visión, audio ni capacidades matemáticas o de código generales más allá del disparo de comandos.

## Casos de uso

- Asistente de terminal en placas SBC: el modelo traduce una petición en lenguaje natural ("¿cuánta memoria libre hay?") a una llamada `execute_terminal` con el comando adecuado, y el código del asistente ejecuta y formatea la salida. Encaja por su huella de 0,3 GB y su ejecución en CPU.
- Automatización doméstica de bajo consumo: en una Orange Pi Zero 2W puede recibir órdenes por voz o texto y decidir si debe buscar en la web o recordar un dato, con unos 9 tokens por segundo.
- Memoria persistente de hechos: las funciones `remember` y `forget` permiten construir un almacén de preferencias del usuario gestionado por el propio modelo, útil en asistentes personales sin backend complejo.
- Enrutador de intenciones en pipelines locales: dado un mensaje entrante, clasificarlo en una de cuatro acciones antes de derivarlo a un componente especializado, reduciendo el coste frente a un LLM grande.
- Prototipado educativo de function calling: sirve para enseñar el ciclo completo de tool use (renderer, parser, ejecución y realimentación) en hardware asequible.
- Agente de consulta web en dispositivos sin GPU: combinado con un buscador, el modelo decide cuándo lanzar `search_web` y con qué consulta, y el asistente responde con los resultados recuperados por código.
- Despliegue en entornos air-gapped o de baja potencia: al ser un GGUF local sin dependencias de API, puede integrarse en instalaciones sin conectividad para tareas de control de terminal y memoria.

## Benchmarks y rendimiento

Los datos disponibles son pruebas propias del autor, no benchmarks públicos.

| Prueba | Resultado |
|---|---|
| Selección del programa correcto (198 peticiones no vistas en entrenamiento) | 150 aciertos |
| Llamada correcta a terminal (mismas 198 peticiones) | 196 aciertos |
| Versión anterior del modelo, misma prueba de selección | 6 aciertos |
| Throughput en Orange Pi Zero 2W (4x Cortex-A53, 1 GB, Q8_0) | ~9 tokens/s en CPU |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está pensado para CPU. El fichero Q8_0 ocupa unos 0,3 GB y se mapea en memoria.
- RAM recomendada: al menos 1 GB para el modelo más el margen del sistema operativo y del asistente.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier GPU compatible con llama.cpp si se desea, sin datos de rendimiento publicados.
- Cabe en cualquier consumer GPU y en placas SBC; validado en Orange Pi Zero 2W.
- Opciones de despliegue: llama.cpp y Ollama (renderer y parser `functiongemma` integrados). Otros motores no están documentados.
- Latencia y throughput: aproximadamente 9 tokens/s en Orange Pi Zero 2W con Q8_0; no hay cifras para otro hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gargantua Pi | 268M | no disponible | Tool calling acotado a 4 funciones | Gemma Terms of Use | GGUF en Hugging Face |
| google/functiongemma-270m-it | 270M | no disponible | Function calling genérico | Gemma Terms of Use | Hugging Face |
| Modelos de 0,5-1B tipo Qwen o Llama (generales) | 500M-1B | variable | Generación general | variable | Hugging Face |

Frente al modelo base, Gargantua Pi añade un ajuste específico sobre cuatro herramientas y un empaquetado GGUF listo para Ollama, a costa de perder generalidad. Frente a modelos generales de 0,5-1B, ofrece menor huella y mayor especialización, pero no cubre generación libre ni razonamiento. No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No debe confiarse en él para hechos ni rutas de fichero: el propio autor advierte que el asistente responde esas cuestiones por código y búsqueda, no por generación del modelo.
- Riesgo de alucinación alto en cualquier tarea fuera de las cuatro funciones entrenadas; su utilidad generativa es mínima.
- Solo portugués e inglés; no hay soporte documentado de castellano.
- Ventana de contexto no especificada; probablemente corta, lo que limita conversaciones largas.
- Licencia Gemma Terms of Use: quien redistribuya el modelo debe transmitir esas condiciones; revisar restricciones de uso comercial antes de integrarlo en producto.
- Requiere pasar las cuatro herramientas en la petición para que el modelo pueda invocarlas; sin ellas el comportamiento no está documentado.
- El autor recomienda pedir confirmación antes de ejecutar comandos que modifiquen el sistema, dado el riesgo inherente al tool `execute_terminal`.
- Sin datos de sesgos publicados; al ser un ajuste fino sobre Gemma, hereda los sesgos del modelo base.
- Solo se publica cuantización Q8_0; no hay variantes Q4 o Q5 para reducir aún más la huella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenTARS/Gargantua-Pi
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Proyecto openTARS: https://mastllm.github.io/OpenTARS/
- Repositorio openTARS Pi: https://github.com/MastLLM/OpenTARS-Pi
- Perfil del autor en Hugging Face: https://huggingface.co/Mast-LLM
