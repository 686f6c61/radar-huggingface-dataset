# Pleistocene/ringzero

## Resumen

ringzero es un proyecto experimental que empaqueta un sistema operativo x86-64 con un modelo de lenguaje y un modelo de embeddings ejecutandose en ring 0 (nivel de privilegio del kernel) sobre un unico motor de inferencia escrito en ensamblador. El repositorio `Pleistocene/ringzero` no contiene pesos en formato estandar, sino imagenes de disco arrancables para QEMU/KVM que incluyen el kernel, el bootloader Limine y los pesos ya convertidos al formato propietario del motor (`.asmbin`). El autor publica bajo el identificador Pleistocene y el proyecto se aloja en GitHub en `tcsenpai/ringzero`.

La version actual es la 0.2.0 (denominada "Toolbox Release", en fase beta), que conserva los modelos de la 0.1.3: dos fine-tunes de Qwen3.5 (4B y 2B) especializados en llamadas a herramientas y bautizados como "systemist", un juez de objetivos derivado de `Mapika/decider-0.8b` y el embedder stock Qwen3-Embedding-0.6B. La edicion recomendada es la de 4B con cuantizacion Q4 en las capas MLP y Q8 en las de atencion, que requiere 8 GB de RAM de invitado; la variante de 2B en Q8 necesita 6 GB.

El interes del proyecto es fundamentalmente de investigacion: demuestra que es viable ejecutar un LLM y un modelo de embeddings dentro del propio kernel sin un sistema operativo convencional debajo, usando un motor de inferencia en ensamblador (llm.asm, MIT). No es un modelo para uso general en produccion ni se distribuye como pesos reutilizables en safetensors o GGUF en este repositorio; los pesos en formato estandar estan en repositorios separados de la coleccion "ringzero".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) ejecutado sobre motor de inferencia en ensamblador (llm.asm) en ring 0 |
| Parametros totales | 4B (edicion principal) y 2B (edicion ligera); embedder de 0.6B y juez de 0.8B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 en MLP + Q8 en atencion (edicion 4B); Q8 (edicion 2B); formato propietario `.asmbin` |
| Idiomas soportados | no disponible |
| Licencia | ringzero-bundle (kernel y herramientas GPL-2.0-or-later; motor MIT; pesos Apache-2.0) |
| Formato de pesos | `.asmbin` (formato del motor); safetensors y adaptador LoRA en repositorios separados |

## Arquitectura y entrenamiento

El repositorio distribuye imagenes ISO arrancables, no un checkpoint de modelo. Cada ISO contiene el kernel de ringzero, el bootloader Limine y los pesos convertidos al formato `.asmbin` que el kernel carga. El motor de inferencia es llm.asm de alesha-pro (licencia MIT), escrito en ensamblador, y ejecuta tanto el LLM como el embedder dentro del propio kernel. Los modelos subyacentes son Qwen3.5-4B y Qwen3.5-2B, sobre los que se han aplicado fine-tunes especificos para llamadas a herramientas (los "systemist"), y un juez de objetivos basado en decider-0.8b de Mapika. El embedder es Qwen3-Embedding-0.6B sin modificar.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en los fine-tunes. La innovacion tecnica destacable es la ejecucion del modelo en ring 0 sobre un motor en ensamblador, lo que elimina la capa de sistema operativo y las dependencias de runtime habituales (CUDA, PyTorch, vLLM). La release 0.2.0 anade programas preinstalados que se ejecutan sobre Wasmtime, un compilador de C en el disco de datos, una red cliente (DHCP, DNS, ping, HTTPS), un escritorio grafico y eventos de kernel, estos dos ultimos desactivados por defecto.

## Capacidades

- Generacion de texto y razonamiento dentro del propio kernel, sin sistema operativo anfitrion.
- Llamadas a herramientas (tool calling) mediante los fine-tunes "systemist" de Qwen3.5.
- Evaluacion de objetivos mediante un juez dedicado (decider-0.8b), desactivado por defecto y activable con `!set judge on`.
- Generacion de embeddings con Qwen3-Embedding-0.6B para busqueda semantica u operaciones internas.
- Ejecucion de programas precompilados sobre Wasmtime (python3, sqlite3, jq, lua, QuickJS, ripgrep, coreutils, editor, compilador de C).
- Red cliente basica: DHCP, DNS, ping y peticiones HTTPS.
- Escritorio grafico y eventos de kernel (ambos desactivados por defecto).
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en sistemas operativos asistidos por IA: el proyecto permite estudiar como un LLM interactua con las llamadas al sistema y el planificador del kernel, al ejecutarse en ring 0 sobre el propio kernel.
- Experimentacion con motores de inferencia de bajo nivel: sirve para evaluar el rendimiento de un motor en ensamblador frente a runtimes convencionales en un entorno controlado con QEMU/KVM.
- Pruebas de tool calling en entornos aislados: los fine-tunes "systemist" permiten validar flujos de llamadas a herramientas sin depender de infraestructura cloud, dentro de una maquina virtual.
- Demostraciones de sistemas autonomos embebidos: la combinacion de LLM, embedder y juez de objetivos sobre un unico motor ilustra arquitecturas de agentes que caben en 6-8 GB de RAM.
- Formacion y divulgacion: las imagenes ISO arrancables facilitan explicar el funcionamiento interno de un LLM a nivel de kernel en cursos o talleres, sin necesidad de GPUs.
- Evaluacion de seguridad: al ejecutar el modelo en ring 0, el proyecto es un banco de pruebas para analizar riesgos de aislamiento y superficies de ataque cuando la inferencia comparte privilegios con el kernel.
- Desarrollo de entornos de computacion sin sistema operativo: util para prototipar aplicaciones que requieran un stack minimo con capacidades de lenguaje natural y ejecucion de programas Wasm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM de invitado: 8 GB para la edicion 4B (Q4 MLP, Q8 atencion); 6 GB para la edicion 2B (Q8).
- CPU: requiere AVX2, FMA y F16C. No se menciona uso de GPU; la inferencia es en CPU dentro de la maquina virtual.
- Entorno de ejecucion: QEMU/KVM con las lineas de comando documentadas en `docs/BETA.md` del repositorio.
- GPU recomendadas: no disponible (el proyecto no describe aceleracion por GPU).
- Cabe en hardware de consumo: si, siempre que la CPU soporte AVX2, FMA y F16C y se disponga de la RAM indicada.
- Opciones de despliegue: arranque de las imagenes ISO en QEMU/KVM; generacion de imagenes propias con `make iso MODEL=path` a partir de los ficheros `.asmbin`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. ringzero no es un modelo en el sentido convencional, sino un paquete de sistema operativo con modelos embebidos en formato propietario; no se han identificado en la informacion proporcionada alternativas comparables de la misma categoria.

## Limitaciones y advertencias

- El repositorio contiene imagenes de disco y pesos en formato propietario (`.asmbin`), no checkpoints en safetensors o GGUF; para reutilizar los pesos en formato estandar hay que acudir a los repositorios separados de la coleccion "ringzero".
- Version beta (0.2.0): el propio autor la etiqueta como beta, por lo que no es apta para produccion.
- Ejecucion en ring 0: el modelo comparte privilegios con el kernel, lo que amplia la superficie de ataque y complica el aislamiento.
- Requiere CPU con AVX2, FMA y F16C; no se documenta soporte de GPU.
- Idiomas soportados y longitud de contexto no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables por herencia de los modelos base Qwen3.5 y decider-0.8b.
- Licencia "ringzero-bundle": el kernel y las herramientas son GPL-2.0-or-later, el motor es MIT y los pesos Apache-2.0; conviene revisar `LICENSE.md` antes de cualquier uso comercial o redistribucion.
- Los ficheros del motor no han cambiado desde la version 0.1.3; las imagenes 0.1.0 a 0.1.3 siguen en el repositorio con sus checksums en las releases de GitHub.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pleistocene/ringzero
- Repositorio GitHub: https://github.com/tcsenpai/ringzero
- Sitio web del proyecto: https://tcsenpai.github.io/ringzero-site/
- Fine-tune 4B: https://huggingface.co/Pleistocene/ringzero-qwen3.5-4b-systemist
- Fine-tune 2B: https://huggingface.co/Pleistocene/ringzero-qwen3.5-2b-systemist
- Juez de objetivos: https://huggingface.co/Pleistocene/ringzero-decider-0.8b-judge
- Motor de inferencia llm.asm: https://github.com/alesha-pro/llm.asm
- Revision 0.1.2 de los ficheros del motor: https://huggingface.co/Pleistocene/ringzero/tree/6f17de051947/models
