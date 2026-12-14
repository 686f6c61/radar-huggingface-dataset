# Snapkitty/sovereign-engine-v2

## Resumen

Sovereign Engine v2 es un entorno de desarrollo para agentes LLM publicado por el usuario Snapkitty en Hugging Face. No es un modelo de lenguaje con pesos entrenados, sino un repositorio que empaqueta un IDE nativo en C para Win32, un motor de inferencia en Python (con enrutamiento MoE propio, agentes ReAct y 34 herramientas) y una capa de ensamblador NASM x86-64. Segun la model card, el proyecto suma 50.444 lineas de codigo repartidas en 142 ficheros fuente.

El repositorio se presenta como una alternativa "sin dependencias" a frameworks como LangChain, con almacenamiento binario WORM, una capa de continuidad de cuatro paradigmas y un pipeline de enrutamiento de 11 etapas. La fecha de creacion indicada en los metadatos es 2026-09-03.

Es relevante para desarrolladores interesados en arquitecturas de agentes de bajo nivel, pero conviene senalar que el repositorio tiene 0.0 GB de tamano, 0 descargas y 0 likes, y no incluye pesos de modelo ni datos de entrenamiento. La informacion disponible no permite verificar su funcionamiento ni su rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; es un entorno (IDE en C + motor Python + capa NASM) con enrutamiento MoE propio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-tri-license (en la model card se menciona tambien BSL 1.1 en un badge) |
| Formato de pesos | no disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

El proyecto se describe como un sistema de tres capas comunicadas por IPC: un IDE nativo Win32 escrito en C (47 ficheros, 4.459 lineas) con editor de buffer con huecos, terminal ConPTY, cliente LSP, depurador DAP, renderizado Direct2D y cliente git; un motor Python (87 modulos, 38.576 lineas) con pipeline de enrutamiento de 11 etapas, agente ReAct con observador en sombra, 34 herramientas en 9 espacios de nombres, almacenamiento binario WORM y un router QRA de 6 glifos; y una capa nativa en NASM x86-64 (7 ficheros, 7.019 lineas) con runtime, operaciones tensoriales QRA, bloques de Jordan con SSE2/AVX2, kernel NAND y despachador IPC con buffer circular mmap y sondeo de 50 microsegundos.

No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO. La model card menciona "Jordan Algebra" como base matematica del enrutamiento y un lenguaje DSL de origen, pero no detalla como se obtienen o entrenan los pesos del motor. No hay evidencia de que exista un modelo entrenado asociado.

## Capacidades

- Generacion de codigo mediante un agente ReAct que invoca 34 herramientas en 9 espacios de nombres.
- Edicion de codigo en un IDE nativo con LSP y DAP integrados.
- Ejecucion de comandos en terminal ConPTY embebida.
- Control de versiones con git desde el propio IDE.
- Almacenamiento persistente binario WORM para el estado del agente.
- Capa de continuidad de cuatro paradigmas (no se detalla cuales).
- Enrutamiento MoE propio con pipeline de 11 etapas y router QRA de 6 glifos.
- Ejecucion de operaciones tensoriales y bloques de Jordan en ensamblador x86-64 con SSE2/AVX2.
- Comunicacion IDE-motor mediante HTTP en el puerto 19000, named pipes y buffer mmap.
- No se documentan capacidades de vision, audio, tool calling estandar ni soporte multilingue.

## Casos de uso

- Desarrollo asistido en Windows: el IDE nativo en C con LSP y DAP permite editar, depurar y ejecutar codigo sin depender de Electron ni de un navegador, lo que reduce el consumo de recursos frente a alternativas basadas en web.
- Automatizacion de tareas de agente: el agente ReAct con 34 herramientas puede encadenar pasos multi-etapa (leer ficheros, ejecutar comandos, aplicar parches) dentro de un flujo controlado por el motor Python.
- Experimentacion con enrutamiento MoE propio: el pipeline de 11 etapas y el router QRA permiten investigar tecnicas de enrutamiento alternativas sobre un motor sin dependencias externas.
- Investigacion en computacion de bajo nivel: la capa NASM con bloques de Jordan y kernel NAND sirve como banco de pruebas para operaciones tensoriales en ensamblador x86-64.
- Integracion en pipelines de CI/CD: el motor se puede invocar desde Python (`SovereignEngine.run`) para tareas de generacion y analisis de codigo en entornos automatizados.
- Prototipado de almacenamiento persistente para agentes: el almacenamiento binario WORM ofrece un mecanismo de registro inmutable para trazas de agente y estados de sesion.
- Evaluacion de arquitecturas de continuidad: la capa de cuatro paradigmas permite estudiar como mantener contexto entre sesiones sin depender de ventanas de contexto de un LLM externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio no distribuye pesos de modelo.
- GPU recomendadas: no disponible. El IDE usa Direct2D, que requiere una GPU compatible con Windows.
- Cabe en GPU consumer: no aplica sin pesos; el IDE y el motor Python pueden ejecutarse en CPU.
- Opciones de despliegue: ejecucion directa con Python 3.11+ (`python -c "..."`), compilacion del IDE con CMake y MSVC en Windows, y comunicacion por HTTP en el puerto 19000, named pipes y mmap.
- Latencia y throughput: no disponible; la model card menciona un sondeo IPC de 50 microsegundos, pero no hay cifras de inferencia.

## Comparativa con modelos similares

No disponible. El proyecto no es un modelo de lenguaje con pesos comparables a MMLU, HumanEval o GSM8K, y no se han identificado alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0.0 GB de tamano, 0 descargas y 0 likes; no hay evidencia de que contenga pesos ni de que el motor funcione.
- No se documentan datos de entrenamiento, arquitectura del modelo subyacente ni benchmarks.
- La licencia aparece como `snapkitty-tri-license` en los metadatos y como BSL 1.1 en un badge de la model card; la discrepancia debe resolverse antes de cualquier uso comercial.
- El IDE es exclusivamente Win32 y requiere CMake y MSVC; no hay soporte documentado para Linux o macOS.
- La capa NASM es x86-64, lo que limita el despliegue a esa arquitectura.
- No se especifican sesgos, riesgo de alucinacion ni limitaciones de idioma porque no hay modelo entrenado documentado.
- Las afirmaciones de la model card (50.444 lineas, 142 ficheros, "zero dependencies") no son verificables con la informacion disponible.
- La fecha de creacion (2026-09-03) es posterior a la fecha actual en muchos contextos; conviene verificar la autenticidad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-engine-v2
- Licencia: https://huggingface.co/Snapkitty/sovereign-engine-v2/blob/main/LICENSE.tri
- Repositorio GitHub citado en la model card: https://github.com/SNAPKITTYWEST/sovereign-engine-v2
