# William-WSDS/Muse-Glimmer-1.5-30B-BF16-GGUF

## Resumen

Muse-Glimmer-1.5-30B-BF16-GGUF es una conversion a formato GGUF en precision BF16 del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario William-WSDS. Se trata de un repositorio de redistribucion: el autor no ha entrenado ni ajustado el modelo, solo ha ejecutado la herramienta oficial `convert_hf_to_gguf.py` de llama.cpp (tag `b13494`) sobre el checkpoint original de Meta para producir dos ficheros consumibles por llama.cpp.

El modelo base es un transformer multimodal de tipo image-text-to-text con arquitectura propietaria `muse-glimmer`, 52 capas y una ventana de contexto de 1.048.576 tokens. La innovacion arquitectonica principal es un patron de atencion hibrido: una de cada cuatro capas atiende al prompt completo y las 39 restantes atienden a una ventana deslizante de 2.048 tokens, lo que permite contexto de un millon de tokens con coste cuadratico reducido.

Su relevancia practica es acotada: el repositorio existe para que embraOS (un sistema operativo de Ward-Software-Defined-Systems) pueda descargar y fijar por hash dos ficheros GGUF de precision completa, sin cuantizacion, para ejecucion local con llama.cpp. Tiene 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse-glimmer` (transformer con atencion hibrida: 1 de cada 4 capas con atencion completa, 39 capas con ventana deslizante de 2.048 tokens) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,85 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | BF16 (sin cuantizacion); el autor referencia una version de 4 bits en William-WSDS/Muse-Glimmer-1.5-30B-GGUF |
| Idiomas soportados | no disponible en la model card (el autor menciona pruebas de tokenizacion en veinte idiomas y codigo, sin listarlos) |
| Licencia | Apache-2.0, con aplicacion adicional de la Muse Glimmer Usage Policy de Meta |
| Formato de pesos | GGUF (BF16), mas un fichero proyector `mmproj` en BF16 para vision |
| Capas | 52 |
| Tensores (modelo) | 731 (418 en BF16, 53.126 MiB; 313 en F32, 5 MiB) |
| Tensores (proyector) | 810 (303 en BF16, 3.657 MiB; 507 en F32, 17 MiB) |
| Tipo de proyector | `muse-glimmer-1.5` |
| Tamano del modelo en disco | 55.725.521.152 bytes (aproximadamente 51,9 GiB) |
| Tamano del proyector en disco | 3.852.786.816 bytes (aproximadamente 3,59 GiB) |
| Tamano total del repo | 59,6 GB |

## Arquitectura y entrenamiento

La arquitectura `muse-glimmer` es un transformer de 52 capas con un esquema de atencion hibrido poco habitual: cada cuarta capa realiza atencion completa sobre todo el contexto, mientras que las 39 capas restantes operan sobre una ventana deslizante de 2.048 tokens. Esta combinacion es la que hace viable una ventana de 1.048.576 tokens sin un coste de atencion cuadratico sobre el total del contexto. El modelo incluye un proyector de vision (`mmproj`) que permite entrada de imagenes, con un limite indicado de 4.096 tokens por imagen segun la model card de Meta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO: la model card de esta conversion no lo detalla y el autor remite a la model card original de Meta. El modelo tiene un modo de razonamiento siempre activo, controlado mediante el parametro `reasoning_effort` con valores `low`, `medium`, `high` y `xhigh` (por defecto `xhigh`); el servidor rechaza `minimal` y `max` con HTTP 400.

Un detalle tecnico relevante de la conversion: el tokenizador se leyo con transformers 5.26.0 (la version 4.57.6 no soporta esta configuracion). El conversor etiqueta el tokenizador como `llama4` donde el fichero de Meta indica `inkling2`; la unica diferencia funcional en llama.cpp es que `inkling2` respeta `ignore_merges`. El autor verifico que ambos ficheros producen los mismos tokens sobre 89.856 lineas de texto en veinte idiomas y codigo (1,7 millones de tokens). Ademas, los 313 tensores no cuantizados (pesos de normalizacion) coinciden exactamente con el checkpoint de precision completa, mientras que el fichero de 4 bits de Meta proviene de un checkpoint entrenado a 4 bits y difiere ligeramente.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat incluida en el fichero.
- Comprension de imagenes (pipeline image-text-to-text) mediante el proyector `mmproj`, hasta 4.096 tokens por imagen segun Meta (embraOS lo limita a 1.024).
- Razonamiento explicito siempre activo, con nivel de esfuerzo configurable (`low`, `medium`, `high`, `xhigh`).
- Contexto de un millon de tokens, adecuado para documentos y conversaciones muy largas.
- Procesamiento de codigo y de texto multilingue (el autor verifico tokenizacion en veinte idiomas y codigo, aunque no lista cuales).
- Compatibilidad con endpoints y servidores compatibles con llama.cpp (`llama-server`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el modo de razonamiento configurable lo hace plausible; no confirmado en la documentacion.

## Casos de uso

- Ejecucion local en embraOS como modelo nativo experimental: el sistema operativo descarga estos dos ficheros, los fija por sha256 y los sirve con el llama.cpp integrado en la imagen del sistema. Es el caso de uso para el que el repositorio fue creado explicitamente.
- Analisis de documentos extensos: la ventana de 1.048.576 tokens permite cargar libros completos, expedientes o bases de codigo en una sola peticion sin troceado ni recuperacion externa, con la atencion hibrida manteniendo el coste manejable.
- Asistente multimodal de escritorio: con el proyector `mmproj` el modelo puede describir capturas de pantalla, diagramas o fotografias en un flujo conversacional local, sin enviar datos a la nube.
- Razonamiento con presupuesto de computo ajustable: el parametro `reasoning_effort` permite usar `low` para consultas rapidas y `xhigh` para problemas complejos de matematicas o logica dentro del mismo despliegue.
- Referencia de precision para validacion de cuantizaciones: al estar en BF16 y conservar los pesos de normalizacion exactos del checkpoint, sirve para medir la degradacion de las versiones de 4 bits comparando salidas sobre el mismo prompt.
- Reproducibilidad y auditoria de despliegues: los sha256 publicados de ambos ficheros permiten verificar integridad en pipelines de aprovisionamiento de infraestructura, un requisito habitual en entornos regulados.
- Procesamiento de codigo en local: el autor verifico tokenizacion sobre codigo en veinte idiomas; el modelo puede integrarse en editores o pipelines internos donde no se permite salida a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento son mediciones de velocidad de llama.cpp reportadas por el autor en un procesador x86 con AVX2: lectura de prompt a 4,0 tokens por segundo y generacion a 1,2 tokens por segundo, frente a 14 y 3,4 tokens por segundo respectivamente con el fichero de 4 bits. El autor indica que el modelo es rapido solo cuando una GPU lo mantiene en memoria.

## Requisitos de hardware

- VRAM estimada: el fichero de modelo ocupa 51,9 GiB y el proyector 3,59 GiB, unos 55,5 GiB en total. En BF16 sin cuantizar, la inferencia completa en GPU requiere del orden de 56-60 GiB de VRAM, lo que implica GPU de 80 GB (A100 80GB, H100 80GB) o reparto entre varias GPU.
- GPU recomendadas: A100 80GB, H100 80GB, H200; en consumer, no cabe en una RTX 4090 (24 GB) en BF16. Para consumer habria que usar la version de 4 bits referenciada por el autor (William-WSDS/Muse-Glimmer-1.5-30B-GGUF), que rondaria los 15-16 GB y si cabria en una RTX 4090 o RTX 3090.
- CPU: llama.cpp multiplica pesos BF16 con vectorizacion en x86 desde AVX y en GPU via CUDA y Vulkan. En Arm o en x86 sin AVX la multiplicacion es escalar, con rendimiento muy bajo. El servidor no copia el fichero: multiplica los pesos donde estan, por lo que la maquina necesita los 52 GiB libres como memoria ademas de la memoria propia del servidor.
- Opciones de despliegue: `llama-server` de llama.cpp (build `b13494` o superior), con `--mmproj` para vision y `--image-max-tokens 1024`. Compatible con endpoints. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: en x86 con AVX2, 4,0 tokens/s de lectura de prompt y 1,2 tokens/s de generacion en BF16; 14 y 3,4 tokens/s con el fichero de 4 bits. No hay datos de throughput en GPU.
- Nota: el proyector tambien es BF16, por lo que el modelo exige GPU o CPU x86 con AVX en cualquier caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-BF16-GGUF (este repo) | 27,85 mil millones | 1.048.576 | Texto + imagen | Apache-2.0 + Usage Policy de Meta | GGUF BF16, llama.cpp |
| meta-models/Muse-Glimmer-1.5-30B | 27,85 mil millones | 1.048.576 | Texto + imagen | Apache-2.0 + Usage Policy de Meta | Pesos originales de Meta (safetensors) |
| William-WSDS/Muse-Glimmer-1.5-30B-GGUF | 27,85 mil millones | 1.048.576 | Texto + imagen | Apache-2.0 + Usage Policy de Meta | GGUF 4 bits, un cuarto del tamano |
| Otros modelos de ~30B con vision y contexto largo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con el checkpoint original de Meta y con la cuantizacion de 4 bits del mismo autor: mismos tensores y tokenizador, con diferencias en precision (BF16 frente a 4 bits), tamano (55,7 GB frente a aproximadamente un cuarto) y velocidad (1,2 frente a 3,4 tokens/s en el mismo hardware x86). No se dispone de datos para comparar con modelos de otras familias.

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion independiente de la conversion.
- Requisitos de memoria elevados: 52 GiB libres de memoria para el modelo mas 3,6 GiB del proyector; en BF16 no cabe en GPU consumer.
- Rendimiento bajo en CPU: 1,2 tokens/s de generacion en x86 con AVX2 lo hace impracticable para uso interactivo sin GPU.
- Dependencia de version: el autor fija la build `b13494` de llama.cpp y transformers 5.26.0; el tokenizador se etiqueta como `llama4` en lugar de `inkling2`, con una diferencia conocida en la regla `ignore_merges` que el autor verifico sin efecto sobre 1,7 millones de tokens de prueba.
- El modo de razonamiento esta siempre activo y por defecto en `xhigh`, lo que incrementa latencia y consumo de tokens; valores `minimal` y `max` devuelven HTTP 400 y cualquier otro valor distinto de los cuatro admitidos provoca HTTP 500 en la plantilla de chat.
- Licencia: Apache-2.0, pero con la Muse Glimmer Usage Policy de Meta aplicada de forma adicional; conviene revisar `USAGE_POLICY.md` antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card de esta conversion; al ser una copia sin ajuste, hereda los del modelo base.
- Idiomas: no se lista el conjunto soportado; solo se menciona verificacion de tokenizacion en veinte idiomas sin identificarlos.
- La model card de este repositorio esta truncada en la informacion proporcionada (la seccion de licencia y terminos queda cortada), por lo que pueden faltar condiciones adicionales.
- Fecha de creacion del repositorio: 22 de diciembre de 2026, con actualizacion el mismo dia; no hay historial de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/William-WSDS/Muse-Glimmer-1.5-30B-BF16-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version de 4 bits del mismo autor: https://huggingface.co/William-WSDS/Muse-Glimmer-1.5-30B-GGUF
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Muse Glimmer Usage Policy: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- embraOS: https://github.com/Ward-Software-Defined-Systems/embraOS
