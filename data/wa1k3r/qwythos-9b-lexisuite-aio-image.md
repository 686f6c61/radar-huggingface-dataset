# Wa1k3r/Qwythos-9B-LexiSuite-AIO-Image

## Resumen

Qwythos-9B-LexiSuite-AIO-Image es una imagen de arranque en USB publicada por Wa1k3r que incluye, ya integrado, el modelo Qwythos 9B Claude Mythos 5 1M de empero-ai en su cuantizacion Q4_K_M original. No se trata de un modelo nuevo, sino de un empaquetado todo-en-uno: un sistema LexiOS sobre Linux 7.4-rc6 con el motor de inferencia LexiEngine, el panel de control LexiPanel y el agente LexiAgent, todos escritos en Rust, listos para ejecutar inferencia local sobre GPU Vulkan sin descargar nada adicional.

El modelo subyacente esta construido sobre Qwen3.5-9B y su archivo GGUF declara una longitud de contexto de hasta 1.048.576 tokens, lo que lo situa en la categoria de modelos de 9B con contexto extremadamente largo. La imagen ocupa 7,2 GB comprimida (13,8 GB escrita) y cabe en un pendrive de 16 GB, con el archivo del modelo (5,6 GB) verificable por SHA-256 contra el repositorio del autor original.

Su relevancia radica en el enfoque de despliegue: elimina la friccion de configurar motor, modelo y entorno, y ofrece un kit de desarrollo Rust offline en la particion de datos. Esta orientado a desarrolladores que quieren probar un LLM local de contexto largo en hardware de consumo, concretamente GPUs AMD RDNA3 como la Radeon RX 7900 XTX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9B (segun denominacion del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens declarados en el archivo; 131.072 tokens verificados en RX 7900 XTX con KV en 16 bits |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Qwythos-9B-Claude-Mythos-5-1M-Q4_K_M.gguf`, 5,6 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwythos 9B Claude Mythos 5 1M mas alla de que deriva de Qwen3.5-9B. El archivo GGUF declara un contexto maximo de 1.048.576 tokens. El modelo se distribuye sin modificaciones: la imagen incluye exactamente el mismo archivo Q4_K_M publicado por empero-ai, con SHA-256 `5c09e7f207d2fd9069c802ff77632fa7cdaffe7fb5ba40ff9f060aaeaa09acd5`, verificado al construir la imagen.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable de este repositorio no esta en el modelo sino en el entorno: LexiEngine (motor de inferencia en Rust con soporte Vulkan), LexiPanel (panel de control web), LexiAgent (agente con capacidad de swarm, busqueda en documentos y calculo sobre tablas) y un kit de desarrollo Rust 1.100.1 completamente offline. La version de la imagen es LexiSuite Developer `d85535a` (14 de diciembre de 2026).

## Capacidades

- Generacion de texto en ingles con ventana de contexto declarada de hasta 1.048.576 tokens.
- Recuperacion de informacion en contextos largos: en pruebas con el motor incluido se recupero una clave situada al inicio de prompts de 46.367 y 92.078 tokens al final de los mismos (2 de 2).
- Tool calling / function calling: las llamadas a herramientas se devuelven como llamadas estructuradas (6 de 6 en las pruebas del autor).
- Soporte de agentes: LexiAgent incluye un modo swarm donde un agente lider reparte tareas entre trabajadores sobre el mismo motor.
- Busqueda en documentos y calculo exacto sobre tablas de datos (funciones Knowledge y Tables de LexiAgent).
- Servicio via API HTTP: rutas de chat, responses y messages (62 de 62 peticiones respondidas en las pruebas).
- Ajuste de precision y abliteration desde el panel (funciones Fit y abliteration).
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Analisis de repositorios y documentos extensos: con 131.072 tokens de contexto verificado en una RX 7900 XTX, el modelo puede cargar varios archivos de codigo o documentacion completa en un unico prompt y responder preguntas sobre ellos sin fragmentar el contenido.
- Asistentes de desarrollo offline: la imagen incluye el toolchain Rust 1.100.1 y un almacen de crates local, de modo que el modelo puede asistir en la generacion y revision de codigo en entornos sin conexion a red.
- Automatizacion con agentes: LexiAgent permite dividir tareas entre varios agentes trabajadores sobre el mismo motor, util para flujos multi-paso como extraccion, verificacion y sintesis de informacion.
- Consulta estructurada sobre tablas: la funcion Tables de LexiAgent calcula respuestas exactas sobre datos tabulares, evitando que el modelo tenga que hacer aritmetica aproximada.
- Integracion en pipelines mediante API: las rutas chat, responses y messages con tool calling estructurado permiten conectar el modelo a scripts o herramientas internas como si fuera un endpoint remoto, pero ejecutandose en local.
- Entornos de desarrollo aislados o air-gapped: al arrancar desde USB con Secure Boot y sin dependencias de red, es adecuado para laboratorios, formacion o auditorias donde no se permite instalar software en el equipo anfitrion.
- Evaluacion rapida de modelos de contexto largo: el panel y el motor permiten cambiar entre modelos y precisiones para comparar comportamiento sin montar infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta pruebas funcionales del entorno:

| Prueba | Resultado |
|---|---|
| Peticiones en rutas chat, responses y messages | 62 de 62 respondidas |
| Llamadas a herramientas estructuradas | 6 de 6 |
| Recuperacion de clave en prompts de 46.367 y 92.078 tokens | 2 de 2 |
| Contexto sostenido en RX 7900 XTX (24 GB), KV en 16 bits | 131.072 tokens (17,5 GB reservados, 8,6 GB para KV) |
| Comprobaciones de arranque Secure Boot en maquina virtual | 9 de 9 superadas |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M pesa 5,6 GB; con KV en 16 bits y 131.072 tokens de contexto el motor reservo 17,5 GB en total (8,6 GB para claves y valores) en una RX 7900 XTX de 24 GB.
- GPU recomendadas: Radeon RX 7900 XTX (24 GB) es la tarjeta de referencia probada. Cualquier GPU Vulkan con memoria suficiente deberia funcionar, con contexto mas corto en tarjetas mas pequenas.
- GPU de consumo: si, en GPUs AMD RDNA3 con 16 GB o mas para contextos largos; en tarjetas de 8-12 GB cabe el modelo pero con ventanas de contexto reducidas.
- Opciones de despliegue: imagen de arranque USB con LexiEngine (Vulkan) y LexiPanel; el archivo GGUF es estandar, por lo que tambien puede usarse con llama.cpp, Ollama u otros motores compatibles con GGUF, aunque no esta documentado en la informacion disponible.
- Latencia y throughput: no disponibles.
- Almacenamiento: pendrive de 16 GB o mas (imagen escrita de 13,8 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwythos 9B (esta imagen) | 9B | 1.048.576 declarados; 131.072 verificados | Apache-2.0 | GGUF Q4_K_M | Empaquetado con LexiSuite para arranque USB |
| Qwen3.5-9B (base) | 9B | No disponible | No disponible | No disponible | Modelo original sobre el que se construye |
| Inkling-2-Mini (LexiSuite AIO) | No disponible | No disponible | No disponible | Imagen USB | Otra imagen del mismo autor con modelo distinto |
| MedGemma 2 26B-A4B-it (LexiSuite AIO) | 26B (A4B) | No disponible | No disponible | Imagen USB | Imagen del mismo autor orientada a dominio medico |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado principalmente en ingles, el rendimiento en otros idiomas puede degradarse notablemente.
- Riesgo de alucinacion: inherente a los modelos de 9B; el autor no reporta evaluaciones de fidelidad.
- Idioma: solo se declara ingles (`en`); no hay soporte multilingue documentado.
- Contexto: aunque el archivo declara 1.048.576 tokens, la ventana verificada en hardware de consumo es de 131.072 tokens; contextos mayores requeriran mas VRAM o cuantizacion del KV cache.
- Licencia: Apache-2.0 para la imagen, pero conviene verificar la licencia del modelo base de empero-ai antes de uso comercial, ya que no se detalla en la informacion disponible.
- Estabilidad: el propio autor indica que son builds de desarrollo, no releases cualificados para produccion.
- Secure Boot: la imagen esta firmada con un certificado de desarrollo de LexiSuite, por lo que los equipos con Secure Boot activado requeriran confiar en dicha clave.
- Al escribir la imagen en USB se borra todo el contenido del dispositivo.
- El certificado del panel web es propio y el navegador advertira una vez; se recomienda comparar la huella mostrada en pantalla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wa1k3r/Qwythos-9B-LexiSuite-AIO-Image
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- GGUF del modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M-GGUF
- LexiSuite sin modelo: https://huggingface.co/Wa1k3r/LexiSuite
- Guia de inicio de LexiSuite: https://lexipanel.com/docs/Getting-Started.html
- Documentacion de hardware: https://lexipanel.com/docs/Hardware.html
- Notas de version: https://github.com/W61k3r/LexiSuite-Releases/wiki/Release-Notes
- Imagen Inkling-2-Mini: https://huggingface.co/Wa1k3r/Inkling-2-Mini-LexiSuite-AIO-Image
- Imagen MedGemma 2 26B-A4B: https://huggingface.co/Wa1k3r/MedGemma-2-26B-A4B-it-LexiSuite-AIO-Image
