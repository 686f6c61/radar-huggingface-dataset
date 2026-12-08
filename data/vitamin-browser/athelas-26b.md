# vitamin-browser/athelas-26b

## Resumen

Athelas-26B es un adaptador LoRA de rango 32 construido sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un Mixture-of-Experts multimodal con vision nativa de capturas de pantalla. Lo desarrolla el proyecto Vitamin-Browser y esta especializado en una tarea muy concreta: la desofuscacion de JavaScript y la recuperacion de source maps. El modelo toma codigo JavaScript minificado, empaquetado u ofuscado y recupera nombres idiomaticos de variables, funciones, clases y propiedades mangled, preservando la equivalencia AST exacta para poder emitir Source Maps v3 verificados.

El modelo forma parte del ecosistema SourceMedic, una herramienta de linea de comandos y servicio que mapea aplicaciones web en vivo, directorios de build o scripts minificados. Athelas-26B se distribuye como pesos LoRA PEFT (1,48 GB) que se aplican sobre el modelo base de 26,4B parametros totales, 3,4B activos y 5,4B efectivos, con arquitectura MoE con bucles y contexto multimodal.

Su relevancia actual radica en que aborda un problema practico del desarrollo web (recuperar codigo legible de bundles de produccion) con un modelo especializado que supera al modelo base y a alternativas con herramientas en las metricas publicadas de F1 de subtokens y coincidencia exacta de identificadores. La licencia Apache 2.0 y la disponibilidad del checkpoint en Tinker sin necesidad de GPU local facilitan su adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, all-linear) sobre Inkling-2-Mini, MoE con bucles y vision nativa |
| Parametros totales | 26,4B (modelo base); adaptador LoRA de 1,48 GB |
| Parametros activos | 3,4B activos / 5,4B efectivos (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Modelo base distribuido en precision mixta NVFP4/MXFP8; adaptador en safetensors |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_config.json` + `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, un modelo con arquitectura MoE con bucles (looped MoE) de 24 capas, distribuido en precision mixta NVFP4/MXFP8 y con vision nativa para capturas de pantalla. El adaptador es un LoRA de rango 32 de tipo `all-linear` que apunta a las proyecciones de atencion (`attn.gate_attn`, `attn.wk`, entre otras segun la model card). Fue exportado directamente desde Tinker mediante `save_weights_external`.

El entrenamiento esta orientado a la desofuscacion de JavaScript: recuperacion de nombres de variables, funciones, clases y propiedades mangled a partir de codigo minificado con perfiles como Terser, esbuild, SWC, Closure (SIMPLE y ADVANCED), Webpack 5, `javascript-obfuscator` y `js-confuser`. El objetivo de entrenamiento preserva la equivalencia AST exacta para permitir la emision de Source Maps v3 verificados. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO. La model card menciona un modo de razonamiento hibrido con un parametro `effort` (0,5 para maxima precision, 0,0 para el modo mas rapido).

## Capacidades

- Desofuscacion de JavaScript: recupera nombres idiomaticos de variables, funciones, clases y propiedades mangled en codigo minificado, empaquetado u ofuscado.
- Recuperacion de source maps: emite Source Maps v3 verificados con equivalencia AST exacta.
- Vision nativa: procesa capturas de pantalla como entrada multimodal (pipeline `image-text-to-text`).
- Razonamiento hibrido: modo de esfuerzo configurable (`effort`) que equilibra precision y velocidad.
- Capacidad de reparacion iterativa: el modelo requiere turnos de reparacion para corregir mapeos, con un uso reducido de los mismos segun los benchmarks.
- Integracion con herramientas: se usa a traves de SourceMedic (CLI y servicio) con modos de cluster automatico y sin indice de librerias.
- Capacidades multilingues: limitadas al ingles (`en`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Recuperacion de codigo legible en produccion: dado un bundle minificado de una aplicacion web, Athelas-26B recupera nombres de variables y funciones y emite un source map para depurar en el navegador con nombres originales.
- Auditoria de seguridad de aplicaciones ofuscadas: el modelo permite reconstruir la estructura logica de scripts ofuscados con `javascript-obfuscator` o `js-confuser`, facilitando el analisis de comportamiento malicioso.
- Ingenieria inversa de aplicaciones web de terceros: SourceMedic puede mapear una URL en vivo (`npx @vitamin-browser/sourcemedic map https://app.example.com/`) y generar mapas para inspeccionar la logica del cliente.
- Analisis de dependencias de build: mapear un directorio `dist/` completo para identificar que codigo original corresponde a cada fragmento empaquetado por Webpack o esbuild.
- Depuracion de errores en produccion: a partir de un stack trace minificado, el modelo ayuda a reconstruir los nombres de funciones implicados y a generar el source map correspondiente.
- Integracion en pipelines de CI/CD: el servicio SourceMedic puede desplegarse con Docker Compose o como backend Tinker para automatizar la generacion de source maps en cada build.
- Formacion y documentacion: generar versiones legibles de ejemplos minificados para materiales didacticos o documentacion tecnica.
- Cumplimiento de licencias de codigo abierto: identificar nombres y estructura de librerias empaquetadas para verificar atribuciones y licencias.

## Benchmarks y rendimiento

Resultados del Wide Bench (42 activos estratificados en 14 perfiles de minificador, bundler y ofuscador; 553 unidades de funcion), evaluados de extremo a extremo mediante SourceMedic (`cluster_mode="auto"`, `effort=0.5`, sin indice de librerias ni caches):

| Metrica (42 activos, 553 unidades) | Athelas-26B | Base Inkling-2-Mini | opencode (base) | pi (base) |
|---|---:|---:|---:|---:|
| Mapa valido byte-exacto (0 fallos) | 42/42 (100,0%) | 42/42 (100,0%) | 36/42 (85,7%) | 30/42 (71,4%) |
| F1 de subtokens verificado (vF1) | 53,9% (+7,9 pts) | 46,0% | 17,9% | 17,3% |
| Coincidencia exacta de identificador | 42,4% (+10,1 pts) | 32,3% | 10,4% | 10,8% |
| Bindings renombrados | 95,6% | 93,7% | 48,4% | 40,6% |
| Unidades probadas y verificadas | 99,6% (551/553) | 90,5% | — | — |
| Turnos de reparacion requeridos | 59 (2,8x menos) | 164 | — | — |
| Tiempo medio por activo | 24,7 s (2,8x mas rapido) | 68,8 s | 144,9 s | 71,1 s |

Splits estrictamente no vistos (sin solapamiento de entrenamiento):

| Split | vF1 | Exacto | Prop F1 | Verificado | Tiempo medio |
|---|---:|---:|---:|---:|---:|
| `dev-unseen` (13 apps) | 23,7% (+1,8 vs base) | 13,2% (+2,5) | 22,6% (+0,1) | 100,0% (99/99) | 12,1 s (2,9x mas rapido) |
| `v0` (17 apps) | 50,5% | 40,5% | — | 99,4% | 34,7 s (2,6x mas rapido que base 90,0 s) |

Ganancias destacadas en objetivos dificiles dentro de `dev-unseen`: `closure_advanced` 11,1% → 19,2% vF1, `js_confuser` 6,9% → 23,3% vF1, `swc_es5` 44,3% → 68,7% vF1, `terser_mangle` 20,3% → 23,6% vF1, `webpack5_mangle_exports` 21,7% → 23,1% vF1.

Paridad end-to-end en headless Chrome (`/v1/map`, 24 apps): 24/24 (100,0%, 0 errores en tiempo de ejecucion), 95,6% de bindings renombrados (2.256/2.360), 39,0% de coincidencia exacta, F1 estricto 0,487 / F1 suave 0,552 (0,578 sobre renombrados). Subconjunto ofuscado: 97,8% de cobertura, 47,0% de coincidencia exacta, F1 0,543 (0 no observados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base de 26,4B parametros en precision mixta NVFP4/MXFP8 requiere hardware compatible con estas precisiones; el adaptador LoRA ocupa 1,48 GB adicionales.
- GPU recomendadas: no disponible en la informacion proporcionada. La receta oficial de vLLM para Inkling-2-Mini puede consultarse en el enlace de vLLM Recipes.
- Cabe en GPU consumer: no disponible; depende del modelo base y de la cuantizacion empleada.
- Opciones de despliegue: backend Tinker (recomendado, sin GPU local, usando `TINKER_API_KEY`), servicio SourceMedic con Docker Compose (`--profile tinker`), vLLM segun la receta oficial de Inkling-2-Mini, y carga del adaptador PEFT sobre el modelo base.
- Latencia y throughput: tiempo medio por activo de 24,7 s en el Wide Bench (2,8x mas rapido que el base) y 12,1 s en `dev-unseen`; no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | vF1 (Wide Bench) | Exacto | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Athelas-26B | 26,4B totales (3,4B activos) | no disponible | 53,9% | 42,4% | Apache 2.0 | Tinker + LoRA en HF |
| Base Inkling-2-Mini | 26,4B totales (3,4B activos) | no disponible | 46,0% | 32,3% | Apache 2.0 | HF |
| opencode (base) | no disponible | no disponible | 17,9% | 10,4% | no disponible | no disponible |
| pi (base) | no disponible | no disponible | 17,3% | 10,8% | no disponible | no disponible |

Las alternativas comparadas en la model card son configuraciones con herramientas sobre el modelo base, no modelos especializados en desofuscacion. No se dispone de datos de otros modelos especializados en la misma tarea para una comparativa directa.

## Limitaciones y advertencias

- El modelo solo soporta ingles (`en`); no se declaran capacidades multilingues.
- La especializacion es muy estrecha: desofuscacion de JavaScript y recuperacion de source maps; no es un modelo de proposito general.
- En splits estrictamente no vistos el rendimiento cae de forma notable (vF1 de 23,7% en `dev-unseen` frente a 53,9% en el bench principal), lo que indica sensibilidad a perfiles de ofuscacion no vistos durante el entrenamiento.
- Requiere turnos de reparacion (59 en el bench principal) para alcanzar la equivalencia AST exacta, lo que anade latencia y complejidad al pipeline.
- Riesgo de alucinacion en la recuperacion de nombres: aunque el modelo preserva la equivalencia AST, los nombres generados pueden no coincidir con los originales, como refleja la tasa de coincidencia exacta del 42,4%.
- Dependencia del modelo base `thinkingmachines/Inkling-2-Mini` y de su receta de despliegue (precision mixta NVFP4/MXFP8), lo que puede limitar el hardware compatible.
- El checkpoint publico en Tinker requiere `TINKER_API_KEY` y conexion a un servicio externo; el autohospedaje del adaptador exige cargar el modelo base completo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de Tinker para despliegues en produccion.
- No se detallan sesgos conocidos ni evaluaciones de robustez fuera del dominio de JavaScript.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vitamin-browser/athelas-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio SourceMedic: https://github.com/Vitamin-Browser/sourcemedic
- Tinker: https://thinkingmachines.ai/tinker/
- Receta oficial de vLLM para Inkling-2-Mini: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
