# Staralphawolf/mayalane-cli

## Resumen

`mayalane-cli` no es un modelo de lenguaje, sino un conjunto de herramientas de línea de comandos (CLI) publicado en Hugging Face bajo el identificador `Staralphawolf/mayalane-cli`. Su propósito es orquestar la delegación de tareas hacia modelos locales servidos mediante Ollama o mediante endpoints compatibles con la API de OpenAI, de modo que el trabajo se ejecute fuera del agente del IDE y no consuma tokens facturados por el proveedor del IDE. El repositorio incluye además utilidades de telemetría, ajuste de rendimiento y auditoría de seguridad.

El componente principal, `maya-cli.mjs` (v0.4.0), es un ejecutable de Node.js (≥ 18) sin dependencias externas que gestiona "lanes" (rutas hacia modelos), permite peticiones individuales, procesamiento por lotes con reanudación, benchmarking en frío y en caliente, y registro de métricas por llamada. El repositorio se distribuye con licencia MIT y se actualizó por última vez el 15 de diciembre de 2026.

La relevancia del proyecto radica en su enfoque explícitamente escéptico sobre las métricas de ahorro: distingue entre dominios de medición (IDE facturado, lane y delegación humana) y rechaza afirmaciones no verificables como porcentajes de ahorro no medidos. Esto lo convierte en una herramienta interesante para desarrolladores que quieran auditar el coste real de sus flujos con modelos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta CLI, no modelo de lenguaje) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | Configurable por lane mediante `num_ctx` (valor por defecto no disponible) |
| Tipos de cuantizacion | No aplica al CLI; depende del modelo servido por cada lane |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio contiene scripts `.mjs`, `.md` y `install.sh`) |

## Arquitectura y entrenamiento

El proyecto no entrena ni publica pesos de un modelo. Se compone de varios scripts en JavaScript/Node.js y documentación técnica:

- `maya-cli.mjs`: CLI principal con soporte para lanes nativas de Ollama (`/api/chat`, con `keep_alive`, `num_ctx` y `num_predict`) y lanes compatibles con OpenAI (`/v1/...`, con `apiKey` y `stream_options.include_usage`).
- `tune.mjs`: detecta el hardware del host (Apple Silicon frente a x86, núcleos físicos, RAM, modelos instalados), genera configuraciones de entorno para systemd o launchd, fusiona lanes ajustadas y verifica con `--verify` el rendimiento en frío y en caliente.
- `mock-ollama.mjs`: servidor de sustitución sin dependencias que emula ambas formas de API con métricas deterministas (5 tokens en 125 ms, lo que debe producir 40,0 tok/s).
- `test.mjs`: 16 pruebas de comportamiento sin red ni modelo.

No se describe ningún proceso de entrenamiento, dataset, RLHF ni innovación algorítmica sobre pesos. La innovación del proyecto está en la capa de orquestación y medición: cálculo derivado de tokens por segundo en lugar de estimado, verificación de carga en frío frente a caliente y control de `OLLAMA_NUM_PARALLEL` para evitar colas en trabajos por lotes.

## Capacidades

- Delegación de tareas hacia modelos locales servidos por Ollama o por endpoints compatibles con OpenAI.
- Ejecución de peticiones individuales con streaming, reintentos (`--retry`) y fallback entre lanes.
- Procesamiento por lotes desde un fichero de tareas, con `--workers` y reanudación (`--resume`).
- Envío de ficheros completos con una tarea asociada (`maya file <ruta> --task "..."`), sujeto a un límite de tamaño (`--max-kb`).
- Sobrescritura por llamada de parámetros: `--model`, `--temperature`, `--seed`, `--num-ctx`, `--max-tokens`, `--max-ms`.
- Salida en modo silencioso (`--quiet`) para scripting y salida JSON de un único objeto (`--json`, que fuerza modo no streaming).
- Diagnóstico de entorno (`maya doctor`), sondeo de lanes (`maya lanes`) y listado de modelos servidos (`maya models`).
- Estadísticas agregadas de uso (`maya log --stats`) con percentiles p50 y p95, totales de tokens y tipos de llamada por lane.
- Ajuste y verificación de rendimiento con `tune.mjs`: detección de host, generación de configuración y benchmarking en frío y en caliente.
- Advertencia de seguridad sobre lanes con HTTP plano en direcciones no loopback.

## Casos de uso

- Auditoría de consumo de tokens en flujos con IDE: el CLI permite separar el trabajo ejecutado en terminal (dominio D3, sin petición al IDE) del ejecutado mediante el agente del IDE, para que el desarrollador compare con el panel de uso de su proveedor.
- Ejecución de tareas de código en local sin coste de IDE: `maya ask "diseña el esquema para X" --lane local --stream` envía la tarea a un modelo local mediante Ollama y evita cualquier petición al agente del IDE.
- Revisión de ficheros concretos: `maya file big_module.py --task "audita problemas de seguridad" --lane coder` limita el contexto al fichero indicado, con control del tamaño máximo mediante `--max-kb`.
- Procesamiento masivo de tareas en lote: `maya batch tasks.txt --lane local --workers 2 --resume` permite reanudar lotes interrumpidos, con el número de workers ajustado a `OLLAMA_NUM_PARALLEL` para no generar colas.
- Ajuste de rendimiento en servidores de modelos locales: `tune.mjs --verify` compara la carga en frío y en caliente y reporta tokens por segundo medidos, útil para decidir entre `keep_alive`, `num_ctx`, paralelismo, cuantización y tipo de caché KV.
- Integración en pipelines de CI o scripts: el modo `--json` con salida de un único objeto y `--quiet` con stderr limpio facilita el consumo programático de los resultados.
- Pruebas de integración sin GPU ni modelo: `mock-ollama.mjs 11434` emula la API de Ollama con métricas deterministas, permitiendo validar el CLI en entornos de CI.
- Comprobación de exposición de seguridad: `maya doctor` advierte sobre lanes configuradas con HTTP plano fuera de loopback, señalando la exposición pública de `:11434` como el principal riesgo identificado en la auditoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio sí documenta métricas de verificación internas: el mock produce de forma determinista 5 tokens en 125 ms, lo que exige que cualquier cálculo honesto de velocidad imprima 40,0 tok/s. El modo `--verify` de `tune.mjs` reporta exclusivamente números medidos en el host del usuario, sin valores de referencia publicados.

## Requisitos de hardware

- VRAM: no aplica al CLI, que no ejecuta inferencia por sí mismo; depende del modelo servido por cada lane (no disponible).
- GPU: no disponible; el proyecto detecta Apple Silicon frente a x86 y ajusta la configuración del servidor Ollama según el host.
- Ejecución sin modelo: `test.mjs` (16 pruebas, aproximadamente 5 s) y `mock-ollama.mjs` funcionan sin red, sin modelo y sin GPU.
- Despliegue: lanes nativas de Ollama (`/api/chat`) y lanes compatibles con OpenAI (`/v1/...`), con configuración de entorno generada para systemd (Linux) o launchd (macOS) mediante `tune.mjs --apply`.
- Latencia y throughput: no disponibles como cifras publicadas; el propio CLI mide tokens por segundo y latencia por llamada, con percentiles p50 y p95 en `maya log --stats`.
- Requisito de runtime: Node.js ≥ 18, sin dependencias externas.

## Comparativa con modelos similares

No disponible. `mayalane-cli` no es un modelo de lenguaje sino una herramienta de cliente para modelos locales, por lo que no existe una comparativa directa con modelos de la misma categoría. Como alternativas funcionales podrían considerarse clientes de Ollama o herramientas de orquestación de inferencia local, pero no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni capacidad de inferencia propia; requiere un servidor Ollama o un endpoint compatible con OpenAI.
- El CLI no puede observar ni reportar el contador de tokens del IDE, porque ese contador reside en el servidor del proveedor. Cualquier afirmación de porcentaje de ahorro debe verificarse con el panel de uso del proveedor.
- La cifra de "95%+ de ahorro" es una afirmación de flujo de trabajo, no una medición; solo se sostiene si al menos el 95% del volumen de tareas se traslada a terminal, y la proporción de tokens no equivale a la proporción de tareas.
- No existe mecanismo para hacer que un modelo "no rechace nada": el comportamiento de rechazo reside en los pesos, no en el enrutado.
- El repositorio no certifica calidad global de los modelos ni de las configuraciones; todas las métricas son por llamada, por lane y medidas.
- Riesgo de seguridad documentado: la exposición pública del puerto `:11434` de Ollama es el mayor agujero identificado en la auditoría del 15 de diciembre de 2026; `maya doctor` advierte de cualquier lane HTTP plano fuera de loopback.
- El número de workers en modo lote no debe superar `OLLAMA_NUM_PARALLEL`; por encima de ese valor, los trabajos se encolan sin ganancia.
- El modo `--json` fuerza el modo no streaming para mantener la salida JSON válida, lo que puede aumentar la latencia percibida en tareas largas.
- Licencia MIT: permisiva para uso comercial, sin restricciones adicionales conocidas.
- Los idiomas soportados no están documentados; dependen del modelo servido en cada lane.

## Enlaces

- Hugging Face: https://huggingface.co/Staralphawolf/mayalane-cli
- Instalación: https://huggingface.co/Staralphawolf/mayalane-cli/resolve/main/install.sh
- Documentación incluida en el repositorio: `TUNING.md`, `MAYA_TELEMETRY_SPEC.md`, `DELEGATION_AUDIT.md`, `SECURITY.md`, `STRUCTURE.md`
