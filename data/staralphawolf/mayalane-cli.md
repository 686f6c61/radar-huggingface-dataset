# Staralphawolf/mayalane-cli

## Resumen

`Staralphawolf/mayalane-cli` no es un modelo de lenguaje, sino un repositorio alojado en Hugging Face que contiene una herramienta CLI escrita en Node.js (v0.2.0) para delegar tareas de un IDE a modelos servidos en una malla local (Ollama o endpoints compatibles con OpenAI). Su objetivo declarado es conseguir que determinadas tareas se ejecuten en terminal y no a traves del agente del IDE, de modo que no consuman tokens facturados por el IDE, acompanado de telemetria honesta sobre el consumo real de cada "lane".

El repositorio incluye documentacion sobre medicion (`MAYA_TELEMETRY_SPEC.md`), auditoria de delegacion (`DELEGATION_AUDIT.md`) y seguridad (`SECURITY.md`). No publica pesos, arquitectura ni datos de entrenamiento, ya que no entrena ni distribuye un modelo propio. Su relevancia actual es acotada: es una utilidad de orquestacion local, no un modelo evaluable en terminos de capacidades o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta CLI, no modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (menciona q4_K_M para inferencia en CPU en `SECURITY.md`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica (no distribuye pesos; el codigo es `maya-cli.mjs`) |

## Arquitectura y entrenamiento

El artefacto principal es `maya-cli.mjs`, un CLI sin dependencias que requiere Node >= 18. Soporta dos tipos de "lanes": lanes nativas de Ollama via `/api/chat`, con `keep_alive` para mantener los modelos cargados en RAM, parametros `num_ctx` y `num_predict`, y reporte de carga en frio frente a caliente y tokens/s reales; y lanes compatibles con OpenAI via `/v1/...` con `apiKey`.

No hay entrenamiento ni ajuste de pesos. La documentacion describe tres dominios de medicion (facturado por IDE, lane y delegacion humana) y reglas sobre que puede reportar honestamente cada uno. Tambien documenta palancas de rendimiento del lado del servidor (`OLLAMA_KEEP_ALIVE`, `OLLAMA_NUM_PARALLEL`, `OLLAMA_NUM_THREADS`) y una auditoria de seguridad que senala como principal problema la exposicion publica del puerto `:11434`.

## Capacidades

- Orquestacion de llamadas a modelos locales servidos por Ollama o endpoints compatibles con OpenAI.
- Comandos de gestion: `init`, `lanes` (sondeo en paralelo de todas las lanes), `bench`, `ask`, `file`, `batch` y `log`.
- Streaming de respuestas (`--stream`), reintentos (`--retry`) y lane de respaldo (`--fallback`).
- Procesamiento por lotes con multiples workers (`batch tasks.txt --workers 3`).
- Analisis de ficheros con una tarea especificada (`file big_module.py --task "..."`).
- Telemetria del lado de la lane: consumo y velocidad, explicitamente no presentada como "tokens ahorrados".
- No incluye capa de "zero refusal" ni puede modificar la facturacion del bucle de agente nativo del IDE.

## Casos de uso

- Delegacion de tareas pesadas a un modelo local: ejecutar `maya-cli.mjs ask` en terminal para tareas de diseno o analisis que no requieren el agente del IDE, evitando consumo de tokens facturados por este.
- Auditoria de codigo en local: `maya-cli.mjs file big_module.py --task "audit for security issues"` envia el fichero a una lane local (por ejemplo `s1coder`) para revision sin salir de la red local.
- Procesamiento por lotes de tareas: `batch tasks.txt --workers 3` permite ejecutar varias peticiones en paralelo contra lanes locales, util para tareas repetitivas de clasificacion o resumen.
- Verificacion de rendimiento de lanes: `bench s1` mide activacion, carga en frio y en caliente y tokens/s, util para comparar configuraciones de Ollama o cuantizaciones.
- Monitorizacion de consumo real: `log` reporta el consumo de las lanes para auditar coste y velocidad, sin prometer ahorro de tokens del IDE.
- Despliegue de malla local con respaldo: combinar lanes nativas de Ollama y endpoints OpenAI-compatibles con `--fallback local` para mantener disponibilidad si una lane falla.
- Diagnostico de seguridad de servidores Ollama: aplicar las correcciones de `SECURITY.md` (exposicion de `:11434`, `OLLAMA_KEEP_ALIVE`, `OLLAMA_NUM_PARALLEL`, `OLLAMA_NUM_THREADS`, `q4_K_M` para CPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona metricas de bench por lane (carga en frio frente a caliente y tokens/s reales) pero no incluye cifras concretas.

## Requisitos de hardware

- No aplica al repositorio en si: `maya-cli.mjs` es un CLI en Node >= 18 sin dependencias, ejecutable en cualquier maquina con Node instalado.
- Los requisitos de VRAM y GPU dependen de los modelos servidos en las lanes (Ollama o endpoints compatibles con OpenAI), no del CLI.
- La documentacion menciona `q4_K_M` como cuantizacion recomendada para inferencia en CPU en el contexto de servidores Ollama.
- Opciones de despliegue: Ollama (lane nativa via `/api/chat`) y servidores compatibles con OpenAI (`/v1/...`).
- Latencia y throughput: no disponibles; el propio CLI reporta tokens/s reales mediante `bench` y `log`.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje, por lo que no hay comparativa directa en terminos de parametros, contexto o rendimiento. Como herramientas de la misma categoria (clientes CLI para modelos locales) podrian considerarse utilidades como `ollama` CLI o `llm` de Simon Willison, pero no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no tiene pesos, arquitectura ni capacidades de generacion propias; depende de los modelos servidos en las lanes.
- No puede cambiar la facturacion nativa del bucle de agente del IDE (D1).
- `log` y `bench` reportan consumo y velocidad de las lanes, no "tokens ahorrados"; ninguna herramienta externa puede observar el medidor del IDE.
- No incluye capa de "zero refusal"; ver `SECURITY.md` seccion 5.
- Ediciones pequenas y chat siguen siendo mas baratos dentro del propio IDE; la model card recomienda no delegarlos.
- Riesgo de seguridad documentado: exposicion publica del puerto `:11434` de Ollama, con correcciones en `SECURITY.md`.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Sin datos de idiomas, contexto ni cuantizaciones del modelo subyacente, ya que el repositorio no los define.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Staralphawolf/mayalane-cli
- Ficheros citados en la model card (dentro del repositorio): `maya-cli.mjs`, `MAYA_TELEMETRY_SPEC.md`, `DELEGATION_AUDIT.md`, `SECURITY.md`
- No se han encontrado otros enlaces (papers, blogs, repos externos o demos) en la informacion disponible.
