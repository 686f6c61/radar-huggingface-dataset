# OpenTARS/Gargantua-Pi

## Resumen

Gargantua Pi es un modelo de lenguaje de 270 millones de parámetros especializado en function calling y uso de herramientas, desarrollado por MastLLM (OpenTARS) como el miembro más pequeño de su familia de asistentes openTARS. Se construye mediante fine-tuning de google/functiongemma-270m-it sobre datos propios de uso de herramientas, y está diseñado específicamente para ejecutarse en placas de bajo consumo como Raspberry Pi, Orange Pi o cualquier ordenador sin tarjeta gráfica.

El modelo resuelve un problema muy concreto: dotar a dispositivos con recursos mínimos de una capa de enrutamiento de herramientas fiable. Elige entre cuatro funciones (`execute_terminal`, `search_web`, `remember` y `forget`) y responde en portugués e inglés, declinando educadamente las peticiones que no puede atender. Con un fichero GGUF Q8_0 de unos 300 MB, se carga en memoria en segundos y opera íntegramente en CPU.

Su relevancia actual radica en la tendencia hacia asistentes locales y agentes embebidos: demuestra que un modelo de menos de 300 M de parámetros, con el fine-tuning adecuado, puede pasar de una precisión prácticamente nula a un rendimiento útil en selección de herramientas, habilitando despliegues en hardware de 1 GB de RAM sin dependencia de la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, según tag `gemma3`; detalles no disponibles) |
| Parámetros totales | 268.098.176 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (fichero publicado, 0,3 GB); otras no disponibles |
| Idiomas soportados | Portugués (pt), inglés (en) |
| Licencia | Gemma Terms of Use (heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/functiongemma-270m-it, un modelo base de la familia Gemma 3 orientado a function calling. MastLLM aplicó un fine-tuning específico sobre datos propios de uso de herramientas para el asistente openTARS, centrado en cuatro funciones: ejecutar comandos de terminal, buscar en la web, recordar un hecho y olvidar un hecho. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal no reside en la arquitectura, sino en la especialización extrema: el autor reporta que la versión previa seleccionaba el programa correcto en solo 6 de 198 peticiones no vistas, mientras que esta versión acierta en 150 y llama al terminal en 196. El modelo se distribuye con renderer y parser `functiongemma` integrados en Ollama, lo que facilita el formateo de llamadas a herramientas sin ingeniería adicional.

## Capacidades

- Selección de herramientas entre cuatro funciones predefinidas: `execute_terminal`, `search_web`, `remember`, `forget`.
- Generación de llamadas a función estructuradas compatibles con el parser `functiongemma` de Ollama y llama.cpp.
- Conversación multi-turno básica en portugués e inglés.
- Gestión de memoria simple (recordar y olvidar hechos).
- Declinación explícita de peticiones fuera de alcance (por ejemplo, analizar la pantalla).
- Ejecución íntegra en CPU, sin requisito de GPU.
- No dispone de visión, audio ni modo de razonamiento extendido (etiquetas think no documentadas).

## Casos de uso

- Asistente de terminal en placas SBC: en una Orange Pi Zero 2W el modelo enruta peticiones en lenguaje natural hacia comandos de shell, permitiendo administrar el dispositivo por voz o texto sin conexión a la nube.
- Automatización de búsquedas web en dispositivos embebidos: el modelo decide cuándo invocar `search_web` y formula la consulta, integrándose en un agente que recupera y sintetiza resultados con código externo.
- Gestión de memoria persistente en asistentes locales: mediante `remember` y `forget`, el modelo permite construir un asistente que recuerda preferencias del usuario entre sesiones en un dispositivo de 1 GB de RAM.
- Enrutador de intenciones en pipelines de agentes: dado su bajo coste, puede actuar como primera capa que clasifica la petición del usuario y delega en modelos mayores solo cuando es necesario.
- Kioscos y dispositivos IoT con interfaz conversacional: su tamaño de 300 MB y su ejecución en CPU permiten incorporar interacción por lenguaje natural en hardware sin acelerador.
- Prototipado rápido de function calling en local: sirve como banco de pruebas para validar esquemas de herramientas y flujos de agente antes de escalar a modelos mayores, con latencia y requisitos mínimos.
- Educación y demostraciones de agentes: su reducido tamaño facilita explicar y depurar el ciclo completo de llamada a herramienta en talleres y entornos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta únicamente pruebas propias:

| Prueba | Resultado |
|---|---|
| Selección del programa correcto (198 peticiones no vistas) | 150 aciertos |
| Invocación del terminal (198 peticiones no vistas) | 196 aciertos |
| Selección del programa correcto, versión previa | 6 aciertos |
| Velocidad en Orange Pi Zero 2W (4x Cortex-A53, 1 GB) | ~9 tokens/s en CPU |

## Requisitos de hardware

- VRAM: no requiere GPU; el fichero Q8_0 ocupa 0,3 GB y puede mapearse en memoria.
- RAM: funciona en sistemas con 1 GB, como demuestra la prueba en Orange Pi Zero 2W.
- GPU recomendadas: ninguna necesaria; cualquier GPU consumer (RTX 4090, etc.) lo ejecutaría con holgura pero no aporta ventaja significativa.
- Cabe en cualquier GPU consumer e incluso en placas SBC sin acelerador.
- Despliegue: llama.cpp y Ollama (renderer y parser `functiongemma` integrados). No se documenta soporte para vLLM o TGI.
- Latencia y throughput: ~9 tokens/s en CPU de 4 núcleos Cortex-A53; en hardware x86 moderno se espera bastante más, aunque no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gargantua Pi | 268 M | No disponible | Function calling (4 herramientas) | Gemma Terms of Use | GGUF en HF |
| google/functiongemma-270m-it | 270 M | No disponible | Function calling genérico | Gemma Terms of Use | HF |
| Qwen2.5-0.5B-Instruct | 500 M | 32 K (según versión) | Instrucciones generales | Apache 2.0 | HF, GGUF |
| SmolLM2-360M-Instruct | 360 M | 8 K (según versión) | Instrucciones generales | Apache 2.0 | HF, GGUF |

Gargantua Pi se distingue por su especialización estrecha en cuatro herramientas y su licencia Gemma, más restrictiva que las alternativas Apache 2.0. Los datos de contexto y benchmarks de los comparables no se detallan aquí por falta de información verificada en la fuente.

## Limitaciones y advertencias

- A este tamaño no debe confiarse en hechos ni rutas de fichero generados por el modelo; el autor recomienda resolverlos por código o búsqueda.
- Riesgo elevado de alucinación en contenido factual y en argumentos de herramientas no vistos durante el entrenamiento.
- Solo soporta portugués e inglés; no se garantiza calidad en otros idiomas.
- Longitud de contexto no documentada, lo que limita su uso en conversaciones largas.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obliga a transmitir los términos en redistribuciones.
- Especializado en cuatro herramientas concretas; fuera de ese conjunto su utilidad es marginal.
- No dispone de visión ni audio; declina explícitamente ese tipo de peticiones.
- Requiere pasar las herramientas en la petición y, en producción, validar y confirmar acciones que modifiquen el sistema antes de ejecutarlas.

## Enlaces

- Hugging Face: https://huggingface.co/OpenTARS/Gargantua-Pi
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Proyecto openTARS: https://mastllm.github.io/OpenTARS/
- Repositorio openTARS Pi: https://github.com/MastLLM/OpenTARS-Pi
- Perfil del autor en Hugging Face: https://huggingface.co/Mast-LLM
- Web de MastLLM: https://mastllm.com
