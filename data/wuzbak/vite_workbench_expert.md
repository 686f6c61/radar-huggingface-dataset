# Wuzbak/vite_workbench_expert

## Resumen

vite_workbench_expert es una definicion de agente publicada en Hugging Face por el usuario Wuzbak dentro del ecosistema AxiomZero. No se trata de un modelo con pesos entrenados: segun la propia model card, los agentes de AxiomZero son "charters", es decir, artefactos cuyo contenido esencial es texto versionado, no parametros. El repositorio contiene dos ficheros, `agent.jsonc` (la definicion literal del agente) y `MANIFEST.json` (su hash SHA-256 para verificar integridad frente a la copia que se ejecuto).

El agente se presenta como un experto de dominio PsiCat para el PsiCat Vite Workbench, un entorno de trabajo de proyectos restringido a loopback (solo accesible desde la propia maquina) con plantillas de inicio curadas, que documenta que se ejecuta en local y por que una pestana del navegador no puede alojar por si sola un servidor de desarrollo. Su relevancia actual es limitada: no hay descargas ni "likes", la libreria declarada es `axiomzero-agent` y no consta pipeline ni datos de entrenamiento, por lo que debe entenderse como una especificacion de comportamiento de agente mas que como un modelo de lenguaje.

La ficha se redacta con la informacion disponible; cualquier dato ausente se marca explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (definicion de agente en texto, sin pesos entrenados) |
| Parametros totales | no disponible (no aplica: el artefacto es `agent.jsonc` + `MANIFEST.json`) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other / defensive-public-commons |
| Formato de pesos | no disponible (ficheros JSONC y JSON; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento documentado en la informacion disponible. El artefacto publicado es una definicion declarativa de agente: el fichero `agent.jsonc` contiene la charter que define su rol (experto en el PsiCat Vite Workbench) y `MANIFEST.json` almacena el SHA-256 de esa definicion para poder demostrar que la copia publicada coincide con la que se ejecuto. La libreria declarada es `axiomzero-agent`, propia del ecosistema AxiomZero.

No constan datos sobre volumen de entrenamiento, composicion del dataset, tecnicas de alineamiento como RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se especifica que modelo subyacente, si alguno, ejecuta la charter en produccion.

## Capacidades

- Especializacion declarada en el PsiCat Vite Workbench: entorno de trabajo de proyectos con acceso restringido a loopback.
- Conocimiento declarado sobre plantillas de inicio curadas ("curated starters") disponibles en el workbench.
- Capacidad declarada de explicar que componentes se ejecutan en local y por que.
- Capacidad declarada de razonar sobre por que una pestana del navegador no puede alojar por si sola un servidor de desarrollo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible (la charter menciona el rol de agente, pero no detalla mecanismos).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistencia en la puesta en marcha del PsiCat Vite Workbench: el agente guiaria al desarrollador en la seleccion de una plantilla de inicio curada y en la ejecucion del servidor de desarrollo en local, apoyandose en su conocimiento declarado del workbench.
- Resolucion de dudas sobre acceso en loopback: el agente explicaria por que el workbench solo es accesible desde la propia maquina y que implicaciones tiene para compartir una sesion de desarrollo.
- Diagnostico de errores de servidor de desarrollo en Vite: el agente aclararia que un servidor de desarrollo necesita un proceso en el sistema operativo y no puede ejecutarse dentro de una pestana del navegador, ayudando a descartar falsas expectativas.
- Documentacion interna de equipos: el contenido de la charter puede versionarse y auditarse mediante el `MANIFEST.json`, lo que facilita mantener trazabilidad de lo que se ejecuto frente a lo que se publico.
- Integracion como agente experto dentro de un sistema AxiomZero mayor: el fichero `agent.jsonc` podria cargarse en una orquestacion que enrute consultas sobre el workbench a esta charter y el resto a otros agentes del ecosistema.
- Verificacion de integridad en despliegue: el hash SHA-256 de `MANIFEST.json` permite comprobar en pipelines o en revisiones manuales que la definicion desplegada no ha sido alterada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Al no existir pesos de modelo, el recurso requerido es un interprete o entorno capaz de cargar `agent.jsonc` dentro del runtime AxiomZero, no memoria de GPU.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no aplica en los terminos publicados.
- Opciones de despliegue: el ecosistema AxiomZero, con instancia en https://axiomzerospc.org y gemela en el Space https://huggingface.co/spaces/Wuzbak/axiomzero-webspace. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan soportadas por el formato publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vite_workbench_expert (Wuzbak) | no disponible (sin pesos) | no disponible | no disponible | other / defensive-public-commons | Hugging Face, 0 descargas, 0 likes |
| Agentes PsiCat/AxiomZero del mismo autor | no disponible | no disponible | no disponible | no disponible | https://axiomzerospc.org |
| Modelos de proposito general comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion disponible modelos comparables de la misma categoria.

## Limitaciones y advertencias

- No es un modelo entrenado: no hay pesos, no hay pipeline y no constan tarjetas de datos; no puede ejecutarse como un LLM convencional.
- Desconocimiento del modelo subyacente: la charter no indica que motor de inferencia la ejecuta, por lo que el rendimiento real depende de un componente no documentado.
- Riesgo de alucinacion: no evaluable; no hay benchmarks ni pruebas publicadas.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; la charter esta en ingles.
- Licencia: `other` con nombre `defensive-public-commons`; no se detallan en la informacion disponible los terminos de uso comercial, modificacion ni redistribucion, por lo que se recomienda revisar el texto completo antes de un uso en produccion.
- Trazabilidad: el `MANIFEST.json` cubre la integridad del fichero, pero no garantiza el comportamiento en tiempo de ejecucion.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta; no hay senales de uso productivo ni de mantenimiento posterior (creado y actualizado el mismo dia, 2026-12-24).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wuzbak/vite_workbench_expert
- Space gemelo: https://huggingface.co/spaces/Wuzbak/axiomzero-webspace
- Sitio del ecosistema AxiomZero: https://axiomzerospc.org
- Paper, blog, repositorio de codigo o demo adicionales: no disponibles
