# Zaykdev/Zaykupl

## Resumen

Zaykupl (identificado en la model card como Zcore, agente ZaykDev de Zayk Developments) es un paquete de identidad, instrucciones y plantillas de memoria publicado en Hugging Face bajo el identificador `Zaykdev/Zaykupl`. No es un modelo entrenado desde cero: consiste en un `Modelfile` de Ollama, un prompt de sistema y ficheros de memoria de proyecto (`game_bible.md` y `architecture.json`) que se aplican sobre un modelo open-weight elegido por el operador. Su ámbito declarado es el desarrollo de videojuegos: generación de código completo, scripts, arquitectura de proyecto y memoria persistente de decisiones.

La base por defecto es Qwen2.5 Instruct (licencia Apache-2.0), en concreto `qwen2.5:1.5b-instruct`, con `qwen2.5:0.5b-instruct` como alternativa ligera; el `Modelfile` también permite sustituir la línea `FROM` por bases DeepSeek open-weight como `deepseek-r1:1.5b` (MIT). El contexto por defecto configurado en el `Modelfile` es de 4096 tokens (`PARAMETER num_ctx`).

Su relevancia es acotada pero clara: muestra un patrón reproducible de «agente como capa de configuración» sobre pesos abiertos, con licencia MIT para los artefactos propios (prompt, `Modelfile`, plantillas y documentación) y una nota explícita de transparencia sobre qué no ha sido entrenado por el autor. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: capa de identidad/prompt sobre modelo base open-weight (Qwen2.5 Instruct por defecto; arquitectura transformer del modelo base) |
| Parametros totales | No disponible para los artefactos publicados; el modelo base por defecto tiene 1,5 mil millones de parametros (alternativa de 0,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens por defecto (`PARAMETER num_ctx` en el `Modelfile`, configurable) |
| Tipos de cuantizacion | No disponible en el repositorio; el ejemplo usa GGUF `q4_k_m` del modelo base |
| Idiomas soportados | Portugues y ingles (`pt`, `en`) |
| Licencia | MIT para los artefactos de Zayk Developments; Qwen2.5 bajo Apache-2.0; bases DeepSeek bajo sus licencias originales (mayoritariamente MIT) |
| Formato de pesos | No se publican pesos propios; el repositorio contiene `Modelfile`, plantillas Markdown/JSON y documentacion. Los pesos se obtienen del modelo base en formato GGUF para llama.cpp/Ollama |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado: no hay pesos propios, ni dataset, ni proceso de entrenamiento publicado. Lo que se distribuye es un `Modelfile` de Ollama con un prompt de sistema extenso que define la personalidad, las reglas de comportamiento y el formato de respuesta del agente ZaykDev, junto con dos plantillas de memoria de proyecto: `templates/memory/game_bible.md` (concepto, pilares, bucle de juego, mundo y personajes) y `templates/memory/architecture.json` (motor, lenguaje, carpetas, escenas, sistemas y build). El agente lee estos ficheros antes de crear nada y los actualiza con lo aprendido.

La arquitectura efectiva es, por tanto, la del modelo base seleccionado: Qwen2.5 Instruct en su variante de 1,5 mil millones de parametros por defecto, o `qwen2.5:0.5b-instruct` para equipos modestos, o bases DeepSeek open-weight como `deepseek-r1:1.5b`. Cada base conserva su propia licencia y su plantilla de chat, que Ollama hereda al ejecutar `ollama create`. La model card indica que, cuando se complete la primera ronda de fine-tune LoRA/QLoRA de Zayk Developments, los adaptadores o pesos GGUF se añadirán al repositorio indicando la base empleada. No se documenta RLHF, DPO ni ninguna innovación técnica adicional.

## Capacidades

- Generación de texto en portugués e inglés orientada a desarrollo de videojuegos.
- Generación de código completo, scripts y fragmentos de lógica de juego.
- Sugerencia de arquitectura de proyecto (motor, estructura de carpetas, escenas y sistemas) a partir de la memoria local.
- Memoria duradera de proyecto mediante lectura y actualización de `memory/game_bible.md` y `memory/architecture.json`.
- Soporte de flujo de trabajo multi-paso guiado por el prompt de sistema (leer memoria, planificar, crear, actualizar memoria).
- Integración con motores de inferencia locales: Ollama (`ollama create`/`ollama run`) y llama.cpp (`llama-server` compatible con la API de OpenAI, `llama-cli`).
- Capacidad de intercambiar el modelo base sin cambiar el prompt, manteniendo la identidad del agente.
- Soporte multilingüe limitado a portugués e inglés según los metadatos declarados.
- No se declaran capacidades de tool calling nativo, visión, audio, razonamiento con etiquetas think ni ejecución de agentes autónomos más allá del patrón de memoria descrito.

## Casos de uso

- Prototipado de estructura de juego: el agente lee `architecture.json` y propone la estructura de carpetas, escenas y sistemas para un motor concreto, como se muestra en el ejemplo del repositorio con Godot 4.
- Generación de scripts de gameplay: con el prompt de sistema activo, produce scripts de mecánicas (movimiento de plataformas, disparo 2D, IA básica) sobre un modelo base pequeño que cabe en portátiles.
- Documentación viva del proyecto: mantiene `game_bible.md` actualizado con concepto, pilares, bucle de juego, mundo y personajes, sirviendo como fuente de verdad para el equipo.
- Asistente local sin conexión: despliegue con Ollama o llama.cpp en la máquina del desarrollador, sin enviar código propietario a servicios en la nube, con Qwen2.5 1,5B o 0,5B en cuantización Q4.
- Integración en pipeline propio: el servidor `llama-server` con flag `--system` y puerto 8081 permite que herramientas internas (por ejemplo, el CLI `zayk`/`zaykdev` descrito en la model card, que lee `~/.config/zayk/zaykdev/system.txt`) consuman el agente mediante API compatible con OpenAI.
- Personalización de identidad para estudios pequeños: sustituir la línea `FROM` del `Modelfile` para usar una base DeepSeek open-weight y conservar el prompt y la memoria del proyecto.
- Base para experimentos de fine-tune: el repositorio está preparado para alojar adaptadores LoRA/QLoRA en GGUF cuando se completen, lo que permite construir una línea de trabajo reproducible con versionado de la base empleada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, ni para el agente ni para las bases sugeridas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en el repositorio; depende del modelo base. Con `qwen2.5:1.5b-instruct` en GGUF `q4_k_m` (el ejemplo de llama.cpp del propio README) el consumo típico ronda los 1-2 GB de memoria, y con `qwen2.5:0.5b-instruct` es aún menor.
- GPU recomendadas: no se especifican; por el tamaño de las bases (0,5B y 1,5B) cualquier GPU consumer reciente es suficiente, e incluso es viable la ejecución en CPU.
- Cabe en GPU consumer: sí, en cualquier tarjeta con 4 GB de VRAM o más (por ejemplo, RTX 3050, RTX 4060, RTX 4090); en el caso de 0,5B también en CPU con memoria RAM moderada.
- Opciones de despliegue: Ollama (`ollama pull`, `ollama create zcore -f Modelfile`, `ollama run zcore`), llama.cpp (`llama-server` con API compatible con OpenAI en el puerto 8081 y `llama-cli`). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; no se aportan mediciones. El contexto por defecto de 4096 tokens limita la longitud de las interacciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zaykupl / Zcore (este repositorio) | No aplica (capa sobre base de 0,5B o 1,5B) | 4096 tokens por defecto | No disponible | MIT (artefactos propios) | Hugging Face, Ollama, llama.cpp |
| Qwen2.5 1.5B Instruct (base por defecto) | 1,5B | No disponible en la informacion proporcionada | No disponible | Apache-2.0 | Hugging Face, Ollama |
| Qwen2.5 0.5B Instruct (base alternativa) | 0,5B | No disponible en la informacion proporcionada | No disponible | Apache-2.0 | Hugging Face, Ollama |
| DeepSeek-R1 1.5B (base alternativa) | 1,5B | No disponible en la informacion proporcionada | No disponible | MIT | Hugging Face, Ollama |

La comparativa se limita a las bases que la propia model card menciona; no se aportan datos de rendimiento de ninguna de ellas en la información disponible.

## Limitaciones y advertencias

- No es un modelo entrenado: el rendimiento y las capacidades reales dependen por completo del modelo base que elija el operador.
- El repositorio no publica pesos propios; cualquier expectativa de un modelo afinado por Zayk Developments es prematura hasta que se publiquen los adaptadores LoRA/QLoRA anunciados.
- Contexto por defecto de solo 4096 tokens, insuficiente para proyectos de juego grandes si no se incrementa `PARAMETER num_ctx` (con el coste de memoria asociado).
- Idiomas declarados: portugués e inglés. El rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación heredado de bases de 0,5B-1,5B; la propia model card advierte de que el agente no debe declarar que ha probado algo que no ha probado y que los hechos de la empresa deben entrar después vía RAG.
- Las bases alternativas (DeepSeek, Qwen) mantienen sus propias licencias y plantillas de chat; el operador debe verificar la licencia de la base elegida antes de uso comercial.
- El texto del prompt de sistema es reutilizable comercialmente bajo MIT, pero debe conservarse el aviso de copyright de Zayk Developments.
- Sin métricas de calidad, seguridad ni evaluación publicadas; sin historial de descargas ni validación comunitaria (0 descargas, 0 likes en el momento de la consulta).
- El repositorio se creó y actualizó el 1 de enero de 2027 en un intervalo de minutos, lo que sugiere una publicación recién inicializada sin rodaje en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zaykdev/Zaykupl
- Modelo base por defecto (Qwen2.5 1.5B Instruct): https://ollama.com/library/qwen2.5
- Modelo base alternativo (DeepSeek-R1 1.5B): https://ollama.com/library/deepseek-r1
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
