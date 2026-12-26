# pefman/qwen4-35b-a3b-nvfp4-v3-phonon

## Resumen

Qwen4-35B-A3B-NVFP4 en formato Phonon v3 es un paquete de pesos preconvertidos del modelo `nvidia/Qwen4-35B-A3B-NVFP4` (a su vez derivado de `Qwen/Qwen4-35B-A3B`), publicado por el usuario `pefman` para su uso directo con el motor de inferencia Phonon, un runtime CUDA orientado a GPUs NVIDIA Blackwell. El modelo es un mixture-of-experts disperso con unos 3.000 millones de parametros activos por token, lo que permite ejecutar un modelo de 35B en tarjetas consumer de 16 GB con hasta 128K tokens de contexto.

La relevancia de este paquete concreto reside en el formato: la version v3 mantiene los pesos de la v2 sin cambios byte a byte y anade un perfil de "calentura" de expertos (expert hotness profile) embebido en la cabecera, que el motor emplea para colocar en VRAM los expertos mas usados desde el arranque. Incluye ademas un drafter de decodificacion especulativa (DFlash 2) dentro del propio pack y un servidor HTTP compatible con la API de OpenAI.

El repo ocupa 33,6 GB, se distribuye bajo licencia Apache 2.0 y declara unicamente el idioma ingles. Es un artefacto de despliegue, no un modelo entrenado desde cero: toda la innovacion esta en el formato de empaquetado y en la integracion con el motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: 40 capas (30 Gated DeltaNet + 10 sparse attention), 256 expertos con enrutamiento top-8 |
| Parametros totales | ~35B (denominacion del modelo; cifra exacta no disponible) |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 128K tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos; INT8 per-row en proyecciones densas; FP8 E4M3 per-row en pesos de mezcla hyper-connection; IQ4_NL para la tabla n-gram; BF16 en embeddings; drafter DFlash 2 en INT8 |
| Idiomas soportados | Ingles (unico declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Phonon v3 (`.phonon`, fichero unico de 31,27 GiB); no se publican safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo subyacente combina 30 capas Gated DeltaNet con 10 capas de atencion dispersa, dentro de un esquema de mezcla de expertos de 256 expertos y top-8 por capa. La cuantizacion es heterogenea: los expertos se almacenan en NVFP4 con escalas pre-tileadas en el layout que consumen los tensor cores de Blackwell, las proyecciones densas en INT8 por fila, los pesos de mezcla de hyper-connection en FP8 E4M3 y los embeddings en BF16. La tabla n-gram usa IQ4_NL. En prefill, las proyecciones densas se ejecutan como INT8 W8A8 sobre tensor cores.

No se dispone de informacion sobre el corpus de preentrenamiento del modelo base (numero de tokens, composicion, fases de RLHF o DPO); estos datos corresponden a la model card de Qwen y no aparecen en la informacion proporcionada. Lo que si se documenta es el proceso de construccion del pack: se genera a partir del pack v2 con `phonon repack ... --to v3 --expert-profile <profile>`, copiando cada seccion de pesos byte a byte con verificacion de hashes BLAKE3 y SHA-256, y se anade el perfil de expertos calibrado sobre un corpus multidominio (prosa, codigo, matematicas y chat). El perfil solo influye en la colocacion inicial de expertos entre VRAM y RAM de host, no en las salidas del modelo.

Otras tecnicas del formato: layout expert-major con cada experto en un bloque contiguo alineado a 4 KiB (gate y up adyacentes), secciones diferenciadas hot/warm/cold para densos, expertos, tabla n-gram y drafter, carga zero-copy con secciones alineadas a 2 MiB, y decodificacion especulativa con el drafter DFlash 2 (5 capas, INT8) que propone varios tokens y el modelo verifica en una pasada; el modo greedy produce salida identica a la decodificacion normal y el motor desactiva el drafting cuando no aporta.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con ventana de hasta 128K tokens.
- Razonamiento y resolucion de tareas en codigo y matematicas, segun el perfil de calibracion multidominio del modelo base (sin resultados de benchmark publicados en este repo).
- Decodificacion especulativa integrada mediante el drafter DFlash 2 incluido en el pack.
- Servidor HTTP compatible con OpenAI dentro de Phonon, lo que habilita clientes y herramientas existentes sin adaptadores.
- Gestion de memoria por capas (hot/warm/cold) con offload de expertos a RAM de host y respaldo en SSD.
- Capacidades de tool calling, function calling, agentes, vision o audio: no disponibles en la informacion proporcionada (el modelo se declara text-only).

## Casos de uso

- Asistente conversacional de contexto largo: con 128K tokens de ventana y unos 3B de parametros activos, el modelo puede mantener hilos extensos (documentacion tecnica, historiales de incidencia) en una sola GPU consumer Blackwell de 16 GB.
- Generacion de codigo en estaciones de trabajo locales: al ejecutarse en una RTX 50-series con 16 GB y exponer una API compatible con OpenAI, se integra en plugins de IDE y scripts de autocompletado sin depender de la nube.
- Procesamiento de documentos extensos: resumen, extraccion de entidades y preguntas y respuestas sobre contratos o informes que superen la ventana tipica de 8K-32K, aprovechando el contexto de 128K.
- Servicio interno de chat para equipos pequenos: el servidor HTTP de Phonon permite levantar un endpoint compatible con OpenAI en una unica maquina, con perfil de expertos embebido que reduce el tiempo de arranque en frio.
- Prototipado e investigacion de MoE cuantizado: el pack sirve como referencia reproducible para estudiar el efecto de NVFP4, INT8 y FP8 sobre un MoE de 256 expertos, con verificacion de hashes y quality card incluidos.
- Evaluacion de decodificacion especulativa: al incluir el drafter DFlash 2 y el conmutador automatico de drafting, permite medir ganancias de throughput en tareas de generacion greedy sin cambiar el resultado.
- Despliegue con memoria limitada: con 12 GB de VRAM como minimo declarado y offload a RAM de host (32-64 GB recomendados), es viable en equipos con GPU de gama media y mucha RAM de sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que el pack supera las puertas de calidad de Phonon (comparacion teacher-forced de distribuciones con divergencia KL y acuerdo top-1, y comprobacion de precision greedy en tareas) con resultados equivalentes al pack v2, pero no se aportan cifras concretas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM: 16 GB o mas recomendados; minimo declarado de 12 GB.
- GPU: NVIDIA Blackwell (`sm_120`, serie RTX 50). No hay soporte documentado para A100, H100 ni RTX 4090 en este pack.
- RAM de sistema: 32 GB o mas recomendados para offload de expertos; 64 GB permite mantener todos los expertos descargados y la tabla n-gram en RAM; minimo de 16 GB con respaldo en SSD.
- Disco: ~32 GiB libres para el pack y los ficheros del tokenizador.
- CUDA: Linux x86-64 con toolkit (`nvcc` 12.8 o superior; probado con CUDA 13.5).
- Software: Phonon 2.3.0 o posterior; el motor se compila con `cargo install --path phonon-cli` desde el repositorio.
- Opciones de despliegue: motor Phonon con servidor HTTP compatible con OpenAI. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.phonon` es propietario del motor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| pefman/qwen4-35b-a3b-nvfp4-v3-phonon | ~35B totales, ~3B activos | 128K | Phonon v3 / Phonon 2.3.0+ | Apache 2.0 | Perfil de expertos y drafter DFlash 2 embebidos |
| nvidia/Qwen4-35B-A3B-NVFP4 | ~35B totales, ~3B activos | no disponible | NVFP4 (modelo base de la cuantizacion) | no disponible en la informacion | Fuente directa del pack |
| Qwen/Qwen4-35B-A3B | ~35B totales, ~3B activos | no disponible | Pesos originales | no disponible en la informacion | Modelo base sin cuantizar |
| pefman pack en formato Phonon v2 | ~35B totales, ~3B activos | 128K | Phonon v2 | Apache 2.0 | Mismos pesos byte a byte, sin perfil de expertos en cabecera |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada; la unica diferencia documentada entre v2 y v3 es la cabecera con el perfil de expertos.

## Limitaciones y advertencias

- Solo ingles declarado: no hay soporte multilingue documentado, por lo que el uso en castellano no esta garantizado.
- Dependencia total del motor Phonon y de GPUs NVIDIA Blackwell: el formato `.phonon` no es portable a vLLM, llama.cpp ni a hardware no Blackwell.
- Requiere compilar el motor desde el repositorio (Rust y CUDA toolkit 12.8+), lo que anade friccion operativa frente a formatos como GGUF.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en este repo.
- El perfil de expertos esta calibrado sobre un corpus concreto (prosa, codigo, matematicas y chat); cargas de trabajo muy distintas pueden reducir la tasa de acierto de la cache de expertos en el arranque.
- Con 12 GB de VRAM y 16 GB de RAM el rendimiento dependera del offload a SSD, con latencia potencialmente alta.
- La licencia Apache 2.0 del pack cubre el artefacto, pero conviene verificar las condiciones del modelo base `Qwen/Qwen4-35B-A3B` antes de uso comercial, ya que no aparecen en la informacion proporcionada.
- Repositorio sin descargas ni likes en el momento de la consulta y creado el mismo dia: no hay evidencia publica de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/pefman/qwen4-35b-a3b-nvfp4-v3-phonon
- Modelo base cuantizado: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Phonon: https://github.com/pefman/phonon
- Quality card (relativa al repo): quality-card.md y quality-card.json
- Banner: https://raw.githubusercontent.com/pefman/phonon/main/docs/assets/banner.jpg
