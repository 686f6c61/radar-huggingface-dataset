# onyxtide/gemseek

## Resumen

gemseek es un harness de codigo abierto para orquestar agentes de programacion, no un modelo de lenguaje. Lo desarrolla onyxtide y propone un reparto de tareas entre un modelo Gemini que planifica, delega y revisa y un enjambre de workers DeepSeek que escriben el codigo. Incluye interfaz de linea de comandos, aplicacion web, apps de escritorio para Windows y Mac y apps complementarias para Android e iOS.

El proyecto se construye sobre el paquete `@deepseek-ai/dsh` (DeepSeek Harness) como una capa de configuracion y plugins, sin copiar codigo upstream, y es independiente de Google y DeepSeek. El repositorio de Hugging Face es un espejo de codigo fuente del repositorio de GitHub en el commit `f7cba2b`, no contiene pesos de modelo, y se encuentra en version temprana con pruebas ejecutadas contra sustitutos locales de ambas API.

Su relevancia actual es practica: permite aplicar un patron de orquestacion donde el modelo de mayor capacidad decide con pocos tokens y los workers de menor coste por token producen el volumen de codigo en paralelo, con controles de presupuesto y permisos integrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (harness de orquestacion de agentes sobre `@deepseek-ai/dsh`; no incluye pesos de modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (el repositorio contiene codigo fuente; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

gemseek no entrena ni distribuye un modelo. Es una capa de configuracion y plugins desplegada sobre el paquete publicado `@deepseek-ai/dsh`, documentada en `docs/architecture.md`. Su logica divide el trabajo en dos roles: un orquestador (por defecto `gemini-4-neon`, del que se indica que no tiene nivel gratuito) que planifica, delega y comprueba, y un conjunto de workers (por defecto `deepseek-flash`) que ejecutan la escritura de codigo en paralelo, con 8 workers simultaneos por defecto.

No se han publicado datos de entrenamiento, composicion de dataset ni tecnicas de ajuste (RLHF, DPO) para este proyecto, porque no es un modelo entrenado. La innovacion principal es el reparto de costes y el control operativo: limites de gasto estimado (`--budget`, 5 dolares por defecto), niveles de permiso (`read-only`, `workspace`, `full`) y una politica de rutas en codigo que impide usar credenciales de Antigravity, Gemini CLI o suscripciones de Google AI.

## Capacidades

- Orquestacion multi-agente: un planificador que delega tareas y revisa resultados frente a workers paralelos de escritura de codigo.
- Ejecucion de tareas de programacion desde terminal con `gemseek run "<tarea>"`.
- Interfaz web (`gemseek web`) y apps de escritorio para Windows y Mac que envuelven el harness completo.
- Apps complementarias para Android e iOS que se conectan al gemseek que corre en el ordenador del usuario.
- Soporte para anadir un ordenador Linux remoto mediante la propia cuenta de Cloudflare (`docs/computer.md`).
- Control de permisos por nivel (`read-only`, `workspace`, `full`) y presupuesto maximo estimado.
- Diagnostico de instalacion con `gemseek doctor`.
- Idiomas: ingles unicamente segun los metadatos.

## Casos de uso

- Arreglo de pruebas fallidas en un repositorio existente: `gemseek run "fix the failing tests"` lanza el orquestador para analizar el fallo y reparte la edicion entre hasta 8 workers, con permisos limitados al workspace.
- Refactorizacion paralela de modulos independientes: con `--workers` alto, el orquestador divide el trabajo en tareas y los workers `deepseek-flash` escriben cambios simultaneos, reduciendo el coste por token frente a usar solo el modelo planificador.
- Agente de programacion en CI/CD o entorno de desarrollo: la opcion `--permission read-only` permite ejecuciones de solo lectura para revisiones o analisis sin riesgo de escritura.
- Asistentes de desarrollo desde escritorio: las apps de Windows y Mac envuelven el harness, utiles para desarrolladores que prefieren interfaz grafica sobre la CLI.
- Control remoto del agente desde el movil: las apps de Android e iOS se conectan al gemseek de escritorio, permitiendo lanzar y supervisar tareas de codigo fuera del puesto de trabajo.
- Ejecucion de agentes en una maquina Linux remota: con `docs/computer.md` se puede delegar trabajo pesado a un servidor propio sobre Cloudflare.
- Limitacion de gasto en prototipos y pruebas: `--budget` detiene nuevas peticiones al alcanzar el gasto estimado desde el arranque, util para experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- gemseek no ejecuta pesos locales: requiere dos claves de API (Gemini desde Google AI Studio y DeepSeek desde su plataforma), por lo que la VRAM no es el requisito principal sino la conectividad a ambas APIs.
- Entorno de ejecucion: Node.js 24.22.3 o superior dentro de la rama 24, o Node.js 26.13.1 o superior.
- Instalacion mediante `git clone`, `npm ci` y `npm link --workspace gemseek`.
- El modelo por defecto del orquestador, `gemini-4-neon`, no dispone de nivel gratuito segun la documentacion.
- Las apps de escritorio se pueden compilar desde `apps/desktop/README.md` o tomar de la ultima ejecucion de CI; las builds no estan firmadas, por lo que cada sistema avisa antes de abrirlas.
- No hay datos de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

No disponible. gemseek es un harness de orquestacion y no un modelo de pesos, por lo que no hay comparacion directa con modelos de lenguaje; su referencia tecnica mas proxima declarada es DeepSeek Harness (`@deepseek-ai/dsh`), del que depende como capa de configuracion y plugins.

## Limitaciones y advertencias

- Version temprana: las pruebas se ejecutan contra sustitutos locales de las dos API, por lo que la fiabilidad en produccion no esta garantizada. Se recomienda probarlo en proyectos bajo control de versiones.
- No incluye pesos de modelo: el repositorio de Hugging Face es un espejo de codigo fuente del commit `f7cba2b`.
- Requiere claves de API y conectividad; el modelo por defecto `gemini-4-neon` no tiene nivel gratuito.
- Restricciones de las condiciones de uso de Google: hace falta ser mayor de 18 anos y estar en una region soportada; las apps ofrecidas a usuarios del EEE, Suiza o Reino Unido deben usar un plan de pago de Gemini.
- Politica de rutas intencionada: gemseek rechaza en codigo el uso de credenciales de Antigravity, Gemini CLI o suscripciones de Google AI; habilitarlas en la configuracion no las activa.
- Seguridad operativa: la documentacion pide leer `SECURITY.md` antes de ejecutar agentes en el ordenador; existen niveles de permiso para acotar el acceso al sistema de archivos.
- Salida potencialmente incorrecta o parecida a codigo existente: se recomienda revisar el resultado antes de usarlo; gemseek se distribuye sin garantia.
- Sin firmas en las builds de escritorio actuales.
- Idiomas: solo ingles segun los metadatos; no hay informacion sobre calidad multilingue.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse el aviso `NOTICE` y los terceros de `THIRD_PARTY_NOTICES.md`; las marcas registradas estan reguladas por `TRADEMARKS.md`.
- Sin datos de benchmarks ni de rendimiento medido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/onyxtide/gemseek
- Repositorio en GitHub: https://github.com/onyxtide/gemseek
- Commit espejo en GitHub: https://github.com/onyxtide/gemseek/commit/f7cba2b65de7a339d7b1ae6ccf6703891c038abb
- DeepSeek Harness: https://github.com/deepseek-ai/deepseek-harness
- Google AI Studio (claves de Gemini): https://aistudio.google.com/apikey
- Plataforma de API de DeepSeek: https://platform.deepseek.com/api_keys
- Documentacion de arquitectura: docs/architecture.md (en el repositorio de GitHub)
- Apps de escritorio: apps/desktop/README.md (en el repositorio de GitHub)
- Apps Android e iOS: apps/android/README.md, apps/ios/README.md y docs/phone.md (en el repositorio de GitHub)
- Ordenador remoto Linux: docs/computer.md (en el repositorio de GitHub)
- Flujo de CI: https://github.com/onyxtide/gemseek/actions/workflows/ci.yml
- Condiciones de uso de Gemini API: https://ai.google.dev/gemini-api/terms
- Regiones disponibles de Gemini API: https://ai.google.dev/gemini-api/docs/available-regions
- Terminos de Antigravity: https://antigravity.google/terms
- Licencia: https://huggingface.co/onyxtide/gemseek/blob/main/LICENSE
- Aviso: https://huggingface.co/onyxtide/gemseek/blob/main/NOTICE
- Privacidad, marcas y seguridad: PRIVACY.md, TRADEMARKS.md y SECURITY.md (en el repositorio)
- Ejemplos externos de proyectos desarrollados con este patron: https://blood-lang.org, https://github.com/sdairs/bloodhouse, https://clickhouse.com/blog/a-database-written-in-blood
