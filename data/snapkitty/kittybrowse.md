# Snapkitty/kittybrowse

## Resumen

KittyBrowse es un andamiaje (scaffold) de navegador basado en Chromium orientado a agentes, publicado por el desarrollador Snapkitty bajo el identificador `Snapkitty/kittybrowse` en Hugging Face. No se trata de un modelo de lenguaje: el repositorio contiene el codigo y la documentacion de una aplicacion Electron que envuelve Chromium y trata cada pestana como un contexto de agente, cada pagina como una superficie de ejecucion y cada URL como un puntero de tarea. Su relevancia no esta en pesos neuronales ni en capacidades de inferencia, sino en la propuesta de arquitectura para orquestar agentes que operan sobre la web.

La arquitectura descrita combina una interfaz Chromium/Electron, una capa de runtime de agente en el proceso principal, un planificador de entropia determinista, una malla de eventos NATS y un puente hacia maquinas virtuales, IDEs y herramientas. El sustrato de ejecucion preferido por el autor es APL/Rust/WASM, y TypeScript queda relegado a la coordinacion de UI, IPC y NATS, sin ser fuente de verdad para la logica financiera, el sellado ni la evaluacion de pruebas.

El repositorio no incluye informacion sobre parametros, contexto, cuantizacion ni idiomas, porque no es un modelo entrenado. Cualquier evaluacion de capacidades linguisticas, benchmarks o requisitos de VRAM carece de sentido en este caso y se marca como no disponible a lo largo de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicacion Electron sobre Chromium con runtime de agente, planificador de entropia y malla NATS |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Sovereign Source License (identificador `other`) |
| Formato de pesos | no disponible (repositorio de codigo, no de pesos) |

## Arquitectura y entrenamiento

El proyecto define una cadena de componentes: interfaz Chromium en Electron, capa de runtime de agente, planificador de entropia, malla de eventos NATS, puente VM/IDE/herramientas y flujo de salida unificado. La implementacion actual incluye un shell Electron con puente IPC de preload seguro, un runtime de agente local en el proceso principal, un adaptador NATS con fallback en proceso cuando `NATS_URL` no es accesible, un planificador determinista basado en dependencias, tasa de fallo y latencia, manifiestos de plugins para VM e IDE con objetivos en lista blanca y sin ejecucion directa de shell, y un crate minimo de puente Rust en `crates/rust-vm-bridge`. Tambien hay una suite de tests en Node para el planificador y el despacho del runtime.

No existe entrenamiento, dataset, RLHF ni DPO asociado: el repositorio es codigo de infraestructura. La documentacion incluye un protocolo propio (`docs/kitty-protocol-v1.md`), una frontera APL/WASM (`docs/apl-wasm-runtime.md`), un puente NATS en Rust (`docs/nats-rust-bridge.md`) y manifiestos de plugins para APL/WASM, VSCode y Rust VM. Las fronteras de seguridad declaradas incluyen ausencia de acceso directo a Node desde el renderer, enrutado mediante mensajes IPC tipados, ejecucion de puente simulada hasta que se implementen adaptadores objetivo, envelopes NATS estructurados con posibilidad de firma en esa capa, control de IDE limitado a LSP y ausencia intencionada de ejecucion de shell en el scaffold.

## Capacidades

- Orquestacion de agentes por pestana: cada pestana de Chromium actua como contexto de agente independiente.
- Planificacion determinista de tareas mediante el planificador de entropia, que ordena la ejecucion segun dependencias, tasa de fallo y latencia.
- Comunicacion por malla de eventos NATS con fallback en proceso para entornos sin broker.
- Integracion con IDEs mediante manifiestos de plugin y control limitado a LSP.
- Integracion con maquinas virtuales a traves de manifiestos con objetivos en lista blanca.
- Puente Rust para VM disponible como crate minimo.
- Frontera APL/WASM documentada para logica financiera y evaluacion de pruebas.
- No incluye generacion de texto, razonamiento, codigo, vision ni tool calling de un modelo de lenguaje; esas capacidades no estan disponibles en este repositorio.

## Casos de uso

- Automatizacion de navegacion web supervisada: el scaffold permite asociar tareas a URLs y ejecutar flujos por pestana, con el planificador de entropia priorizando pasos segun dependencias y latencia.
- Orquestacion de agentes multi-paso en entornos de desarrollo: la capa de runtime y los manifiestos de plugins permiten encadenar acciones sobre IDE y VM sin exponer shell directo.
- Integracion de agentes en pipelines internos con NATS: el adaptador de malla y el fallback en proceso facilitan desplegar el runtime tanto en local como contra un broker NATS compartido.
- Prototipado de interfaces de agente sobre Chromium: el shell Electron con puente IPC seguro sirve como base para construir UIs de agentes que necesitan aislar el renderer del sistema.
- Evaluacion de fronteras APL/WASM: la documentacion y los manifiestos permiten probar la separacion entre coordinacion en TypeScript y logica financiera en APL/WASM.
- Entornos de investigacion sobre planificacion determinista: el planificador basado en dependencias, tasa de fallo y latencia es reutilizable para estudiar politicas de despacho reproducibles.
- Base para herramientas de desarrollo con control de IDE via LSP: util para construir asistentes que solo manipulan el editor a traves del protocolo estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no es un modelo neuronal.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Despliegue: ejecucion local con `npm install`, `npm test` y `npm run dev`; NATS opcional mediante `docker run --rm -p 4222:4222 nats:2-alpine` y variable `NATS_URL`.
- Latencia y throughput: no disponibles; el planificador es determinista y prioriza por dependencias, tasa de fallo y latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snapkitty/kittybrowse | Scaffold de navegador para agentes (Electron/Chromium) | no aplica | no aplica | Sovereign Source License | Hugging Face y GitHub |
| Alternativas de modelos de lenguaje | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde a prompts y no tiene capacidades linguisticas evaluables.
- La ejecucion de puente esta simulada hasta que se implementen los adaptadores objetivo; no debe asumirse funcionalidad completa en produccion.
- La licencia Sovereign Source License es no estandar y debe revisarse el texto completo antes de cualquier uso comercial; el identificador de Hugging Face es `other`.
- El scaffold declara ausencia intencionada de ejecucion de shell; cualquier extension que la anada cambia el modelo de seguridad.
- El control de IDE debe mantenerse limitado a LSP segun la documentacion; desviarse de esa frontera introduce riesgo.
- Los mensajes NATS son envelopes estructurados sin firma por defecto; la firma debe anadirse en la capa de envelope si se requiere integridad.
- El renderer no tiene acceso directo a Node; cualquier cambio que lo conceda rompe la frontera de seguridad declarada.
- No hay datos de sesgos, alucinacion ni limitaciones de contexto porque no aplica a un modelo entrenado.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/kittybrowse
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/kittybrowse
- Licencia: https://huggingface.co/Snapkitty/kittybrowse/blob/main/LICENSE
- Protocolo: `docs/kitty-protocol-v1.md`
- Frontera APL/WASM: `docs/apl-wasm-runtime.md`
- Puente NATS en Rust: `docs/nats-rust-bridge.md`
- Manifiesto de plugin APL/WASM: `plugins/vm/apl-wasm/kitty.plugin.json`
- Manifiesto de plugin VSCode: `plugins/ide/vscode/kitty.plugin.json`
- Manifiesto de plugin Rust VM: `plugins/vm/rust/kitty.plugin.json`
- Crate de puente Rust: `crates/rust-vm-bridge`
