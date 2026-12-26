# NukeTorch/Muse-Glimmer-1.5-30B-INT4

## Resumen

Muse-Glimmer-1.5-30B-INT4 es la distribucion cuantizada de 4 bits publicada por NukeTorch de Muse-Glimmer-1.5-30B, un modelo de lenguaje de tipo texto-a-texto desarrollado por meta-models. NukeTorch convierte los pesos originales de 16 bits a 4 bits y los acompaña de un motor propio escrito en C++ y Metal, diseñado especificamente para ejecutar el modelo en Apple silicon con aceleracion Metal. El objetivo es claro: ofrecer en un Mac un servidor local compatible con las APIs de OpenAI y de Anthropic, utilizable con agentes de programacion como Claude Code u OpenCode.

Su relevancia actual radica en que desplaza la inferencia de un modelo de 30.000 millones de parametros al hardware de sobremesa de Apple. Segun la documentacion del autor, la ventana de contexto soportada alcanza hasta 1 millon de tokens "segun lo permita la memoria", con niveles de esfuerzo de razonamiento configurables mediante el parametro `reasoning_effort` (low, medium, high y xhigh, este ultimo por defecto). El repositorio ocupa 14,0 GB en disco y el peso descargable se estima en torno a 16 GB.

La licencia de los pesos es propia (`nuketorch-weights`), distinta de la del modelo base, y la del motor restringe la gratuidad a uso personal, instituciones academicas y organizaciones con menos de 10 millones de dolares. El modelo cuenta con apenas 17 descargas y ningun "me gusta" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30.000 millones (segun el nombre del modelo y del base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.000.000 de tokens, condicionada por la memoria disponible |
| Tipos de cuantizacion | 4 bits (conversion propia de NukeTorch desde los pesos de 16 bits de Meta) |
| Idiomas soportados | no disponible |
| Licencia | `nuketorch-weights` (licencia personalizada, `license: other`) |
| Formato de pesos | safetensors; requiere ademas una segunda carpeta de pesos (`-DFlash2`) |
| Motor de inferencia | NukeTorch Glimmer Edition 2.0 (C++ y Metal, exclusivo Apple silicon) |
| Plataformas soportadas | Apple M4 y M5, macOS 27.2 o posterior (M2 y M3 no probados) |
| Memoria recomendada | 32 GB minimo, 48 GB recomendado |
| Version del modelo base | Muse-Glimmer-1.5-30B de meta-models |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: no se indica si es un transformer denso, un mezcla de expertos (MoE), un hibrido o un modelo de espacio de estados. Tampoco se documenta el proceso de entrenamiento, el numero de tokens consumidos, la composicion del dataset ni si se aplicaron tecnicas de alineamiento como RLHF o DPO. Todo lo conocible proviene de la informacion del modelo base (meta-models/Muse-Glimmer-1.5-30B), de la que solo consta el identificador y el parametro de tamaño.

Lo que si se documenta de forma exhaustiva es la capa de conversion y ejecucion de NukeTorch: los pesos originales de 16 bits se convierten a 4 bits con su propio flujo y se reparten en dos directorios (`4bit` y `4bit-DFlash2`) que deben descargarse en paralelo. El motor implementa decodificacion con cache de conversacion ("recuerda prompts anteriores" en lugar de releer toda la conversacion en cada turno), atencion con ventana de contexto configurable (`--max-context`), ejecucion concurrente de peticiones mediante `--lanes` (8 por defecto, ampliable a 16) y un limite de memoria con `--max-memory`. Los parametros de muestreo por defecto replican los recomendados por Meta: temperatura 1,0, top_p 0,95 y top_k 64.

## Capacidades

- Generacion de texto conversacional y de codigo, con etiquetas think para razonamiento interno cuya intensidad se ajusta con `reasoning_effort` (low, medium, high, xhigh).
- Tool calling o function calling, con soporte de streaming y de varias peticiones simultaneas.
- Uso como agente de programacion multi-paso, mediante integracion documentada con Claude Code y OpenCode.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/responses`, `/v1/models`) y con la API de Anthropic (`/v1/messages`).
- Interfaz web de chat en `http://127.0.0.1:8080` una vez iniciado el servidor.
- Ventana de contexto de hasta 1 millon de tokens, limitada por la memoria del equipo, con omision de reprocesado de turnos previos en conversaciones largas.
- Ejecucion totalmente local y privada en el Mac, sin dependencia de servicios en la nube.
- No se documenta soporte de vision, audio ni capacidades multimodales.

## Casos de uso

- **Asistente de programacion local con Claude Code:** el motor expone `/v1/messages` con el esquema de la API de Anthropic, por lo que basta apuntar `ANTHROPIC_BASE_URL` al servidor local para usar Claude Code contra el modelo. Es adecuado porque evita enviar codigo propietario a terceros y permite contexto muy largo.
- **Agente autonomo de edicion de codigo con OpenCode:** la configuracion documentada mediante proveedor compatible con OpenAI permite conectar OpenCode y trabajar en tareas de correccion y refactorizacion. Los benchmarks del autor miden especificamente "agent work with tools" y "fixing code", y las cifras de exito aumentan al desactivar el reprocesado del historial.
- **Chat de proposito general en el portatil de un desarrollador:** con una ventana de hasta 1 millon de tokens y cache de conversacion, resulta util para discusiones largas sobre documentacion tecnicos, revisiones de diseño o analisis de repositorios extensos sin salir del equipo.
- **Generacion de programas largos sobre repositorios completos:** la combinacion de contexto extenso y peticiones concurrentes (`--lanes`) permite procesar varios archivos o fragmentos en paralelo, lo que resulta util en tareas de sintesis y documentacion de bases de codigo.
- **Servidor interno para equipos pequeños o laboratorios:** la licencia del motor cubre universidades y organizaciones con menos de 10 millones de dolares de ingresos, por lo que un grupo de investigacion puede montar un endpoint local compatible con OpenAI sin coste de licencia del motor.
- **Evaluacion comparativa de motores de inferencia en Apple silicon:** el autor publica el conjunto de 40 prompts (`standard_bench_40_prompts.md`) y el informe completo con las condiciones de prueba, lo que permite reproducir y comparar NukeTorch frente a Splash, oMLX y muse-inference en un M4 Max o un M5 Max.
- **Despliegue en entornos air-gapped:** al ejecutarse sin conexion y con los pesos en disco (unos 16 GB), encaja en entornos con restricciones de red donde no se pueden usar modelos en la nube.

## Benchmarks y rendimiento

El autor publica cifras de velocidad de generacion (tokens por segundo) medidas de principio a fin sobre 40 tareas de codigo, con el modo de pensamiento activado, temperatura 1,0 y tres repeticiones por motor. No son benchmarks publicos tipo MMLU ni HumanEval, sino pruebas internas del propio proyecto.

**M5 Max (GPU de 40 nucleos, 64 GB), un usuario:**

| Tarea | NukeTorch Glimmer 2.0 | Splash 1.9.1 | oMLX 0.8.9 | muse-inference 0.1.0rc7 |
|---|---:|---:|---:|---:|
| Tareas cortas de codigo | 171,1 | 133,5 | 108,4 | 85,2 |
| Correccion de codigo | 201,6 | 153,7 | 123,6 | 72,7 |
| Trabajo con agentes y herramientas | 215,7 | 163,8 | 99,6 | 83,4 |
| Programas largos | 163,7 | 132,1 | 101,3 | 63,9 |
| Media de las 40 tareas | 188,0 | 145,8 | 108,2 | 76,3 |
| Respuestas correctas | 120 de 120 | 120 de 120 | 117 de 120 | 119 de 120 |

**M4 Max (GPU de 40 nucleos, 128 GB), mismos ajustes (NukeTorch dos repeticiones, el resto una):**

| Tarea | NukeTorch Glimmer 2.0 | Splash 1.9.1 | oMLX 0.8.9 | muse-inference 0.1.0rc7 |
|---|---:|---:|---:|---:|
| Tareas cortas de codigo | 92,0 | 70,4 | 66,5 | 65,5 |
| Correccion de codigo | 98,8 | 86,2 | 78,8 | 57,8 |
| Trabajo con agentes y herramientas | 102,5 | 91,8 | 77,1 | 64,4 |
| Programas largos | 87,6 | 77,0 | 67,4 | 48,7 |
| Media de las 40 tareas | 95,2 | 81,3 | 72,4 | 59,1 |
| Respuestas correctas | 79 de 80 | 40 de 40 | 40 de 40 | 40 de 40 |

No se han publicado resultados de benchmarks de calidad estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- **Memoria del sistema:** 32 GB minimo, 48 GB recomendado. La ventana de contexto maxima efectiva depende de este limite: 1 millon de tokens es el maximo teorico "segun lo permita la memoria".
- **Equipos soportados:** Apple M4 y M5 (incluidos M4 Max y M5 Max). M2 y M3 no han sido probados según el autor. Requiere macOS 27.2 o posterior.
- **Espacio en disco:** aproximadamente 16 GB para los pesos (el repositorio en Hugging Face ocupa 14,0 GB y hay que descargar dos carpetas).
- **GPU dedicadas (A100, H100, RTX 4090):** no aplica con el motor NukeTorch, que es exclusivo para GPU integrada de Apple con Metal. No hay informacion sobre uso en GPUs de NVIDIA.
- **Opciones de despliegue:** `nuketorch-server` (motor propio, con las opciones `--port`, `--max-context`, `--lanes` y `--max-memory`); intercambio de API con OpenAI y Anthropic. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- **Rendimiento observado:** 188,0 tok/s de media en un M5 Max y 95,2 tok/s en un M4 Max, con picos de 215,7 y 102,5 tok/s respectivamente en tareas con herramientas. La latencia no se reporta de forma explicita.

## Comparativa con modelos similares

| Caracteristica | NukeTorch Muse-Glimmer-1.5-30B-INT4 | Splash 1.9.1 (motor) | oMLX 0.8.9 (motor) | muse-inference 0.1.0rc7 (motor) |
|---|---|---|---|---|
| Modelo ejecutado | Muse-Glimmer 1.5 30B en 4 bits | Muse-Glimmer 1.5 30B (no se detalla cuantizacion) | Muse-Glimmer 1.5 30B con sus pesos oQ4e | Muse-Glimmer 1.5 30B |
| Plataforma | Apple silicon (M4/M5) | Apple silicon | Apple silicon | Apple silicon |
| Media tok/s en M5 Max | 188,0 | 145,8 | 108,2 | 76,3 |
| Media tok/s en M4 Max | 95,2 | 81,3 | 72,4 | 59,1 |
| Aciertos en M5 Max | 120/120 | 120/120 | 117/120 | 119/120 |
| Aciertos en M4 Max | 79/80 | 40/40 | 40/40 | 40/40 |
| Licencia | `nuketorch-weights` (personal, academico y organizaciones < 10 M USD) | no disponible | no disponible | no disponible |
| Disponibilidad | Hugging Face y GitHub | no disponible | no disponible | no disponible |

La comparativa disponible es entre motores de inferencia, no entre modelos de distinta procedencia. No se dispone de datos de otros modelos de 30.000 millones de parametros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- **Datos de arquitectura ausentes:** la ficha no puede detallar numero de capas, dimensiones, tipo de atencion ni composicion del dataset, porque el autor no los publica.
- **Idiomas no declarados:** no se especifica que idiomas soporta el modelo ni su rendimiento en castellano; no hay garantia de calidad fuera del ingles.
- **Rendimiento solo valido en su motor:** todos los benchmarks se han medido con NukeTorch Glimmer Edition 2.0; esa version "debe usarse" con estos pesos concretos, por lo que no son extrapolables a otros motores.
- **Restricciones de licencia de los pesos:** `nuketorch-weights` con `license: other`; hay que revisar `LICENSE.md` antes de cualquier uso comercial, y no es la misma licencia que la del modelo base de Meta.
- **Restricciones de licencia del motor:** gratuito para uso personal, escuelas y universidades y organizaciones con menos de 10 millones de dolares; cualquier otra entidad necesita autorizacion.
- **Fragmentacion de artefactos:** los pesos estan partidos en dos repositorios (`-4bit` y `-4bit-DFlash2`) y el motor se descarga por separado desde GitHub; la instalacion depende de tres artefactos independientes que pueden quedar desalineados de version.
- **Compatibilidad de hardware acotada:** no se soportan ni se han probado Apple M2 ni M3; Requiere macOS 27.2 o superior, lo que excluye equipos con versiones anteriores.
- **Riesgo de alucinacion:** no se documenta ningun proceso de alineamiento ni evaluacion de seguridad, y el modelo está pensado para uso agente con acceso a herramientas, donde una alucinacion puede traducirse en ejecucion de comandos erroneos.
- **Cifras de exito con muestra pequeña y desigual:** en el M4 Max, NukeTorch registro 79 de 80 respuestas correctas frente a 40 de 40 de los otros motores, con un numero de repeticiones distinto; la comparacion de fiabilidad no es equivalente.
- **Adopcion muy baja:** 17 descargas y 0 likes implican poco contraste comunitario de errores y una base de usuarios minima.
- **Concurrencia limitada:** 8 peticiones simultaneas por defecto y 16 como maximo, insuficiente para cargas de produccion con muchos usuarios.
- **Memoria como cuello de botella real:** aunque se anuncie 1 millon de tokens de contexto, en la practica una ventana grande puede impedir el arranque en equipos de 32 GB; conviene fijar `--max-context` y `--max-memory` de forma explicita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NukeTorch/Muse-Glimmer-1.5-30B-INT4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio y ejecutable del motor: https://github.com/NukeTorch/Muse-Glimmer-1.5-30B-4bit/releases/latest/download/NukeTorch-Glimmer-1.5-30B.tar.gz
- Informe completo de benchmarks: https://huggingface.co/NukeTorch/Muse-Glimmer-1.5-30B-INT4/blob/main/benchmark/glimmer15_30b_M5.pdf
- Prompts de prueba (40 tareas): https://huggingface.co/NukeTorch/Muse-Glimmer-1.5-30B-INT4/blob/main/benchmark/standard_bench_40_prompts.md
- Licencia de los pesos: https://huggingface.co/NukeTorch/Muse-Glimmer-1.5-30B-INT4/blob/main/LICENSE.md
- Pesos complementarios: https://huggingface.co/NukeTorch/Muse-Glimmer-1.5-30B-4bit y https://huggingface.co/NukeTorch/Muse-Glimmer-1.5-30B-4bit-DFlash2
