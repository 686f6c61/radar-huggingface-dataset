# ReadyArt/EXL2.5-Quants-Use-The-Branches

## Resumen

`ReadyArt/EXL2.5-Quants-Use-The-Branches` es un repositorio de Hugging Face que actúa como contenedor de múltiples modelos cuantizados en formato EXL2.5, cada uno alojado en su propia rama (revisión) del repositorio. No es un modelo en sí, sino una distribucion de cuantizaciones producidas con el fork de ExLlamaV2 desarrollado por ReadyArt, que anade al contenedor EXL2 clasico rotacion de incoherencia Hadamard por tensor, proteccion de canales AWQ y una ruta rapida de GEMM sin ramas optimizada para Ampere (SM86).

La relevancia de este repositorio radica en el formato EXL2.5, orientado a mejorar la relacion calidad-por-bit y la velocidad de inferencia frente a EXL2 clasico. Sin embargo, y de forma critica, los tensores EXL2.5 solo pueden cargarse con los forks de ReadyArt de ExLlamaV2 y tabbyAPI: el exllamav2 de turboderp y el tabbyAPI de theroyallab no soportan este formato. El repositorio ocupa 330,0 GB en total y no especifica en la informacion disponible que modelo base subyace a cada rama, ni parametros, contexto o licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (depende del modelo base de cada rama) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL2.5 (contenedor EXL2 con rotacion Hadamard por tensor, proteccion AWQ y fast-path GEMM); niveles de bits por rama no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible (los pesos heredan la licencia del modelo base de cada rama) |
| Formato de pesos | EXL2.5 (contenedor EXL2 extendido, tensores HAD/AWQ uniform fast-path) |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura ni entrenamiento propios: es un conjunto de cuantizaciones. El formato EXL2.5 parte del contenedor de ficheros de EXL2 y anade tres componentes tecnicos: rotacion de incoherencia Hadamard aplicada por tensor, proteccion de canales mediante AWQ y una implementacion de GEMM sin ramas (branchless fast-path) ajustada para la arquitectura Ampere de NVIDIA, en concreto SM86 (RTX 3090). El autor indica que el resultado es una mejor calidad por bit y una inferencia mas rapida que EXL2 clasico.

No se dispone de informacion sobre el modelo o modelos originales cuantizados, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que todo ello corresponde al modelo base y no se detalla en la model card del repositorio. La atribucion del formato corresponde a los forks de ReadyArt sobre ExLlamaV2 (turboderp) y tabbyAPI (theroyallab), a los que se anaden el propio formato EXL2.5, inferencia con tensor paralelo/multiproceso (MP/TP) y decodificacion especulativa.

## Capacidades

- Generacion de texto: heredada del modelo base cuantizado en cada rama; no se detalla que capacidades concretas ofrece cada uno.
- Razonamiento, codigo y matematicas: no disponible (depende del modelo base).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no disponibles.
- Inferencia multi-GPU mediante tensor paralelo (`tensor_parallel: true` con `tensor_parallel_backend: mp`) en el fork de tabbyAPI.
- Decodificacion especulativa soportada por los forks de ReadyArt.
- Seleccion de modelo por rama (revision) dentro de un mismo repositorio de Hugging Face.

## Casos de uso

- Servicio de inferencia local en RTX 3090: el formato EXL2.5 esta ajustado para SM86 y puede servirse via el fork de tabbyAPI con una configuracion `config.yml` minima (`backend: exllamav2`, `model_dir` apuntando a la rama descargada).
- Despliegue multi-GPU de modelos cuantizados grandes: el fork de tabbyAPI habilita `tensor_parallel: true` con backend `mp`, permitiendo repartir un modelo que no cabe en una sola GPU.
- Laboratorios de evaluacion de cuantizacion: util para comparar calidad-por-bit de EXL2.5 frente a EXL2 clasico en el mismo modelo base.
- Entornos de investigacion con hardware Ampere: escenarios donde se busca maximizar throughput en GPUs SM86 sin recurrir a otros runtimes.
- Repositorio de distribucion interna: al agrupar varios modelos en ramas, un equipo puede mantener un unico punto de descarga y versionar cada cuantizacion como revision.
- Pruebas de decodificacion especulativa: los forks incorporan esta funcion, por lo que el repositorio sirve para validar latencias con y sin speculative decoding.
- Pipeline de descarga automatizada: mediante `hf download <repo-id> --revision <branch-name>` o `snapshot_download` con `revision`, se puede integrar la seleccion de rama en scripts de aprovisionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma cualitativamente que EXL2.5 ofrece "mejor calidad por bit y una inferencia mas rapida que EXL2 clasico", sin cifras, modelos de referencia ni metodologia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamano del modelo base y del nivel de cuantizacion de cada rama).
- GPU recomendadas: NVIDIA Ampere, en concreto SM86 (RTX 3090), unica arquitectura construida y probada segun el autor. Otras arquitecturas no han sido testadas.
- Cabe en GPU de consumo: si, el formato esta ajustado a la RTX 3090 (SM86), siempre que la cuantizacion de la rama quepa en sus 24 GB de VRAM; el resto de modelos consumer no estan testados.
- Opciones de despliegue: exclusivamente los forks de ReadyArt de ExLlamaV2 (rama `ReadyArt`) y tabbyAPI (rama `ReadyArt`). El exllamav2 y el tabbyAPI upstream no pueden cargar tensores EXL2.5. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Compilacion: es necesario compilar la extension CUDA del fork de ExLlamaV2 (por ejemplo, con `TORCH_CUDA_ARCH_LIST="8.6"` para RTX 3090) e instalar tabbyAPI contra ella.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo / formato | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXL2.5 (ReadyArt) | Segun modelo base de cada rama | No disponible | Sin benchmarks publicados; el autor afirma mejora frente a EXL2 clasico | Heredada del modelo base | Solo forks de ReadyArt (ExLlamaV2, tabbyAPI) |
| EXL2 clasico (turboderp) | Segun modelo base | Segun modelo base | Referencia ampliamente usada en cuantizacion GPU | Heredada del modelo base | exllamav2, tabbyAPI y clientes compatibles |
| GGUF (llama.cpp) | Segun modelo base | Segun modelo base | Ampliamente documentado en el ecosistema llama.cpp | Heredada del modelo base | llama.cpp, Ollama, LM Studio y otros |
| No disponible | - | - | - | - | - |

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores EXL2.5 no se cargan en exllamav2 ni tabbyAPI upstream; sin los forks de ReadyArt el repositorio es inutilizable.
- Hardware limitado: solo SM86 (RTX 3090) esta construido y probado; otras arquitecturas (Hopper, Ada, AMD) no estan testadas y el fast-path GEMM esta afinado para Ampere.
- Falta de documentacion del modelo base: la model card no indica que modelos contiene ni en que ramas, por lo que no se pueden evaluar parametros, contexto, idiomas ni capacidades sin inspeccionar cada revision.
- Licencia no disponible en el repositorio: los pesos heredan la licencia del modelo base, que debe verificarse en la rama correspondiente antes de cualquier uso comercial.
- Ausencia de benchmarks: no hay mediciones publicadas de calidad ni de rendimiento que respalden las afirmaciones del autor.
- Riesgo de alucinacion: no disponible, dependera del modelo base.
- Sesgos conocidos: no disponibles.
- Tamano del repositorio: 330,0 GB en total; la descarga completa no es practica y obliga a seleccionar ramas concretas.
- Mantenimiento y adopcion: 0 descargas y 0 likes en el momento de la consulta; el formato depende de un fork con soporte comunitario reducido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ReadyArt/EXL2.5-Quants-Use-The-Branches
- Fork de ExLlamaV2 (rama `ReadyArt`): https://github.com/Ready-Art/exllamav2-Fork
- Fork de tabbyAPI (rama `ReadyArt`): https://github.com/Ready-Art/tabbyAPI-Fork
- ExLlamaV2 upstream: https://github.com/turboderp/exllamav2
- tabbyAPI upstream: https://github.com/theroyallab/tabbyAPI
