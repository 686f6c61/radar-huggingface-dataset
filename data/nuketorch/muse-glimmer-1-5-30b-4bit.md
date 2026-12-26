# NukeTorch/Muse-Glimmer-1.5-30B-4bit

## Resumen

Muse Glimmer 1.5 30B (4-bit) es un modelo de generacion de texto de la familia Muse Glimmer de Meta, distribuido en pesos cuantizados a 4 bits (INT4) y empaquetado por NukeTorch junto a un motor de inferencia propio escrito en C++ y Metal para Apple Silicon. El modelo base resuelve tareas de chat, generacion de codigo y uso de herramientas, con una ventana de contexto declarada de hasta 1 millon de tokens y soporte de niveles de razonamiento configurables.

La relevancia de esta ficha no esta en los pesos sino en el runtime: NukeTorch Glimmer Edition 1.1 evita la traduccion a GGUF o MLX y ejecuta directamente los pesos INT4 de Meta, exponiendo API compatible con OpenAI y Anthropic para integrarse con agentes de codigo como Claude Code u OpenCode. El autor reporta 177,3 tok/s de media en 40 tareas de codigo sobre un M5 Max (64 GB) y 92,2 tok/s sobre un M4 Max (128 GB).

El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, un tamano de repo de 0,0 GB (los pesos se descargan de los repositorios de Meta, no de aqui) y una licencia propia, `nuketorch-glimmer-edition-1.0`, con restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura detallada no disponible; el modelo base es de Meta) |
| Parametros totales | 30B (segun denominacion del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.000.000 de tokens (limitado por la memoria disponible del equipo) |
| Tipos de cuantizacion | INT4 (pesos oficiales de Meta, sin recuantizar) |
| Idiomas soportados | no disponible |
| Licencia | nuketorch-glimmer-edition-1.0 (motor); Apache 2.0 para pesos de Muse Glimmer 1.5 y para servidor y libreria cliente |
| Formato de pesos | Pesos INT4 de Meta (formato propietario del motor; no se indica GGUF ni safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni el proceso de entrenamiento del modelo base: la model card no describe numero de capas, atencion, datos de entrenamiento, tokens consumidos ni si hubo RLHF o DPO. Lo unico documentado es que Muse Glimmer 1.5 30B es un modelo de Meta publicado bajo Apache 2.0 y distribuido en una variante cuantizada a 4 bits (INT4) junto a un modelo auxiliar o draft (`Muse-Glimmer-1.5-30B-INT4-assistant`).

La innovacion tecnica documentada esta en el runtime. NukeTorch implementa en C++ y Metal un motor especifico para Apple Silicon que consume los pesos INT4 de Meta tal cual, sin conversion intermedia. Segun la model card, el modelo draft emplea el metodo DFlash-2 de Inco (decodificacion especulativa). El servidor mantiene cache de conversaciones largas de modo que los turnos previos no se reprocesan en cada peticion (reutilizacion de prefijo), soporta streaming y peticiones concurrentes (8 por defecto, configurable con `--lanes`) y aplica por defecto el muestreo recomendado por Meta: temperature 1.0, top_p 0.95 y top_k 64.

## Capacidades

- Generacion de texto conversacional y completado de codigo.
- Uso de herramientas (tool calls) y function calling.
- Trabajo con agentes de codigo en multiples pasos; la model card muestra integracion con Claude Code y OpenCode.
- Niveles de razonamiento configurables mediante `reasoning_effort`: low, medium, high y xhigh (valor por defecto).
- Ventana de contexto de hasta 1M de tokens, acotada por la memoria del equipo.
- Streaming de respuestas y atencion concurrente a varias peticiones.
- Cache de prefijo para conversaciones largas.
- Compatibilidad de API con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/responses`, `/v1/models`) y con Anthropic (`/v1/messages`).
- Ejecucion local y privada sobre Apple Silicon.

## Casos de uso

- Agente de codigo en entorno local: el modelo se conecta a Claude Code u OpenCode mediante la API compatible con Anthropic u OpenAI en `http://127.0.0.1:8080`, permitiendo refactorizaciones, parches y tareas de varios pasos sin enviar codigo a la nube.
- Asistencia de programacion con contexto de repositorio completo: con hasta 1M de tokens de ventana y cache de prefijo, se pueden inyectar ficheros grandes o historiales largos sin reprocesar el prompt en cada turno, algo util en tareas de "arreglar codigo" donde el autor reporta 185,4 tok/s en M5 Max.
- Servidor de chat interno para desarrollo: el endpoint `/v1/responses` y `/v1/chat/completions` permiten sustituir una API remota en herramientas que ya hablan el dialecto de OpenAI, con 8 peticiones concurrentes por defecto.
- Prototipado y evaluacion de prompts con control de razonamiento: el parametro `reasoning_effort` permite comparar respuestas rapidas (low) frente a respuestas mas deliberadas (xhigh) sobre el mismo prompt y a temperatura 1.0.
- Automatizacion de tareas de programacion en lote: los scripts Python con el cliente `openai` apuntando a `base_url` local permiten procesar N prompts de forma secuencial o concurrente, con limite de memoria controlado por `--max-memory`.
- Ejecucion en equipos con requisitos de soberania de datos: al correr sobre Mac con Apple Silicon y pesos locales, no hay salida de datos, util en entornos donde el codigo no puede salir de la maquina.
- Pruebas de agentes multi-paso con tool calling: la combinacion de tool calls, contexto largo y modo de razonamiento xhigh sirve para validar flujos de agente antes de llevar el prompt a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son de velocidad de generacion medidos por el autor sobre 40 tareas de codigo.

M5 Max (GPU de 40 nucleos, 64 GB), thinking activado, temperature 1.0, de primer a ultimo token:

| Tarea (media tok/s) | NukeTorch Glimmer 1.1 | Splash 1.9.1 | oMLX 0.8.8 | muse-inference 0.1.0rc7 |
|---|---:|---:|---:|---:|
| Tareas cortas de codigo | 160,8 | 133,4 | 97,7 | 84,1 |
| Arreglo de codigo | 185,4 | 156,5 | 107,0 | 76,1 |
| Agente con herramientas | 204,0 | 157,2 | 102,1 | 91,1 |
| Programas largos | 159,0 | 131,2 | 90,1 | 64,4 |
| Media de las 40 tareas | 177,3 | 144,6 | 99,2 | 78,9 |

M4 Max (GPU de 40 nucleos, 128 GB), mismas tareas y ajustes:

| Tarea (media tok/s) | NukeTorch Glimmer 1.1 | Splash 1.9.1 | oMLX 0.8.8 |
|---|---:|---:|---:|
| Tareas cortas de codigo | 88,1 | 70,4 | 46,8 |
| Arreglo de codigo | 93,6 | 86,2 | 53,6 |
| Agente con herramientas | 101,4 | 91,8 | 48,6 |
| Programas largos | 85,7 | 77,0 | 47,0 |
| Media de las 40 tareas | 92,2 | 81,4 | 49,0 |

Notas metodologicas de la model card: NukeTorch, Splash y oMLX ejecutaron las 40 tareas dos veces; muse-inference una sola vez. oMLX uso sus propios pesos oQ4e. Todos los motores resolvieron todas las tareas.

## Requisitos de hardware

- Solo Apple Silicon: Mac con macOS 27.2 o posterior; probado en M5 Max y M4 Max.
- Memoria unificada: minimo 36 GB para conversaciones cortas; se recomiendan 48 GB o mas.
- Disco: aproximadamente 18 GB para los pesos del modelo (mas el modelo assistant).
- GPU soportadas: GPUs integradas de Apple Silicon (Metal); no hay soporte documentado para NVIDIA ni AMD.
- No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI; el unico runtime documentado es `nuketorch-server`.
- Rendimiento observado: 177,3 tok/s de media en M5 Max y 92,2 tok/s en M4 Max sobre 40 tareas de codigo, con rangos por tarea entre 85,7 y 204,0 tok/s.
- Opciones del servidor relevantes para recursos: `--max-context` (tokens por peticion), `--lanes` (peticiones concurrentes, 8 por defecto), `--max-memory` (aborta si el modelo cargado excede los GB indicados), `--port`.

## Comparativa con modelos similares

| Aspecto | NukeTorch Glimmer 1.1 + Muse Glimmer 1.5 30B INT4 | Splash 1.9.1 (mismo modelo) | oMLX 0.8.8 (mismo modelo) | muse-inference 0.1.0rc7 (Meta) |
|---|---|---|---|---|
| Pesos | INT4 oficiales de Meta | No disponible | Pesos propios oQ4e | INT4 de Meta |
| Media 40 tareas (M5 Max) | 177,3 tok/s | 144,6 tok/s | 99,2 tok/s | 78,9 tok/s |
| Media 40 tareas (M4 Max) | 92,2 tok/s | 81,4 tok/s | 49,0 tok/s | No disponible |
| Contexto | Hasta 1M tokens (segun memoria) | No disponible | No disponible | No disponible |
| API OpenAI/Anthropic | Si, ambas | No disponible | No disponible | No disponible |
| Licencia del motor | nuketorch-glimmer-edition-1.0 (uso comercial restringido) | No disponible | No disponible | No disponible |

La comparativa disponible es de motores de inferencia sobre el mismo modelo, no de modelos alternativos; no se han publicado comparativas de calidad frente a otros modelos de 30B en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia del motor restrictiva: gratis solo para uso personal, escuelas y universidades y organizaciones con menos de 10 millones de USD de ingresos y menos de 250 personas; el resto solo dispone de 30 dias de evaluacion. Uso comercial requiere contacto con NukeTorch (contact@nuketorch.ai).
- Los pesos de Muse Glimmer 1.5 y su modelo draft son de Meta bajo Apache 2.0 y no forman parte de la descarga de NukeTorch; hay que obtenerlos por separado de los repositorios `meta-models/Muse-Glimmer-1.5-30B-INT4` y `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`.
- Dependencia de plataforma: exclusivo Apple Silicon con macOS 27.2 o posterior; no hay rutas documentadas para Linux, Windows ni GPUs NVIDIA.
- Requisito de memoria elevado: 36 GB minimo y 48 GB recomendados en memoria unificada, lo que excluye la mayoria de configuraciones de portatiles Mac base.
- Idiomas soportados no disponibles: la model card no documenta cobertura multilingue, por lo que no se puede asumir calidad fuera de los idiomas que el autor haya probado.
- Arquitectura y datos de entrenamiento no disponibles: sin informacion sobre sesgos, composicion del corpus ni riesgos de alucinacion especificos del modelo base.
- Los benchmarks publicados son exclusivamente de velocidad en tareas de codigo, con 40 prompts y dos repeticiones en la mayoria de motores; no hay evaluaciones de calidad, seguridad ni latencia p99.
- NukeTorch declara no tener afiliacion con Meta; la procedencia del binario del motor debe verificarse contra el repositorio de GitHub indicado.
- Repositorio con 0 descargas y 0 likes y creado el 23 de diciembre de 2026: no existe validacion de terceros en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NukeTorch/Muse-Glimmer-1.5-30B-4bit
- Repositorio GitHub del proyecto (referenciado para issues y releases): https://github.com/NukeTorch/Muse-Glimmer-1.5-30B-INT4
- Informe completo de benchmarks (PDF): benchmark/glimmer15_30b_M5.pdf (en el repositorio)
- Los 40 prompts del benchmark: benchmark/standard_bench_40_prompts.md (en el repositorio)
- Licencia del motor: LICENSE.md (en el repositorio)
- Metodo DFlash-2 de Inco: https://inco.ai/blog/dflash2
- Pesos base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Pesos assistant de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
